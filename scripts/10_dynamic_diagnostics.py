#!/usr/bin/env python3
"""Why did dynamic features add so little? Diagnostics for the report.

1. 5-fold StratifiedGroupKFold CV (same groups as 05) for several feature subsets,
   RF with the same hyper-parameters -> mean +/- std macro-F1 (is the single
   hold-out difference within noise?).
2. Per-class F1 of the Dynamic_Only model (out-of-fold predictions).
3. Static model without SDK features (is the model just learning dataset age?).
4. Behaviour coverage: % of SUCCESS runs per class that show a given behaviour.
Outputs: results/dynamic_diagnostics.json and .md
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import f1_score
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parents[1]
CLASSES = ["Benign", "Adware", "Banking", "SMS", "Riskware"]
SEED = 42

spec = importlib.util.spec_from_file_location("tr", ROOT / "scripts" / "05_train_evaluate.py")
tr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tr)


def rf() -> Pipeline:
    return Pipeline([
        ("imputer", SimpleImputer(strategy="median", add_indicator=True)),
        ("clf", RandomForestClassifier(n_estimators=400, class_weight="balanced", random_state=SEED, n_jobs=-1)),
    ])


def main() -> None:
    schema = json.loads((ROOT / "models" / "feature_schema.json").read_text())
    g = schema["feature_groups"]
    df = pd.read_csv(ROOT / "data" / "hybrid_dataset.csv")
    df = df[df.label.isin(CLASSES)].reset_index(drop=True)
    allf = g["static"] + g["logcat"] + g["strace"] + g["runtime"]
    df[allf] = df[allf].apply(pd.to_numeric, errors="coerce")
    y = df.label.map({c: i for i, c in enumerate(CLASSES)}).values
    groups = tr.build_group_keys(df).values

    sdk = ["static_min_sdk", "static_target_sdk"]
    subsets = {
        "Static_Only": g["static"],
        "Static_Only_no_SDK": [c for c in g["static"] if c not in sdk],
        "Dynamic_Only": g["logcat"] + g["strace"] + g["runtime"],
        "Full_Hybrid": allf,
        "Full_Hybrid_no_SDK": [c for c in allf if c not in sdk],
    }
    cv = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=SEED)
    folds = list(cv.split(df, y, groups))
    res = {"cv": {}, "dynamic_only_per_class_f1": {}, "static_only_per_class_f1": {}, "behaviour_pct": {}}
    oof = {}
    for name, cols in subsets.items():
        scores, pred = [], np.zeros_like(y)
        for tri, tei in folds:
            m = rf().fit(df.loc[tri, cols], y[tri])
            p = m.predict(df.loc[tei, cols])
            pred[tei] = p
            scores.append(f1_score(y[tei], p, average="macro"))
        oof[name] = pred
        res["cv"][name] = {"mean": round(float(np.mean(scores)), 4), "std": round(float(np.std(scores)), 4),
                           "folds": [round(float(s), 4) for s in scores]}
        print(name, res["cv"][name])
    for key, name in [("dynamic_only_per_class_f1", "Dynamic_Only"), ("static_only_per_class_f1", "Static_Only")]:
        f = f1_score(y, oof[name], average=None, labels=range(5))
        res[key] = {c: round(float(v), 3) for c, v in zip(CLASSES, f)}

    beh = {
        "Ağ soketi açtı (inet_socket>0)": df.dyn_st_inet_socket_count > 0,
        "Dış IP'ye connect denedi": df.dyn_st_inet_connect_count > 0,
        "Shell komutu çalıştırdı": df.dyn_st_exec_shell_count > 0,
        "SMS/telefon logu": df.dyn_lc_kw_sms_telephony > 0,
        "Overlay/erişilebilirlik logu": df.dyn_lc_kw_overlay_access > 0,
        "Fatal exception (çöktü)": df.dyn_lc_fatal_exception_count > 0,
        "SecurityException": df.dyn_lc_security_exception_count > 0,
    }
    for k, s in beh.items():
        res["behaviour_pct"][k] = {c: round(100 * float(s[df.label == c].mean()), 1) for c in CLASSES}

    (ROOT / "results" / "dynamic_diagnostics.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    md = ["## 5 katlı gruplu CV (RF, macro-F1)", "", "| Alt küme | Ortalama | Std | Katlar |", "|---|---|---|---|"]
    for k, v in res["cv"].items():
        md.append(f"| {k} | {v['mean']:.3f} | {v['std']:.3f} | {', '.join(f'{x:.3f}' for x in v['folds'])} |")
    md += ["", "## Sınıf bazında F1 (OOF)", "", "| Sınıf | Statik | Dinamik |", "|---|---|---|"]
    for c in CLASSES:
        md.append(f"| {c} | {res['static_only_per_class_f1'][c]} | {res['dynamic_only_per_class_f1'][c]} |")
    md += ["", "## Davranış görülme oranı (%)", "", "| Davranış | " + " | ".join(CLASSES) + " |", "|---" * 6 + "|"]
    for k, v in res["behaviour_pct"].items():
        md.append(f"| {k} | " + " | ".join(str(v[c]) for c in CLASSES) + " |")
    (ROOT / "results" / "dynamic_diagnostics.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
