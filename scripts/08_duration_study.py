#!/usr/bin/env python3
"""Analiz süresi kıyaslaması (Geliştirme Önerisi #3): 60 / 180 / 300 sn.

Akış:
  1) python3 scripts/08_duration_study.py prepare        # sınıf başı 10 APK seç -> data/duration_study_inventory.csv
  2) ./scripts/run_vm_dynamic.sh --duration-study        # 50 APK'yı tek seferde 300 sn koş -> data/duration_study/
  3) python3 scripts/08_duration_study.py analyze        # aynı loglardan 60/180/300 sn kesitlerini karşılaştır

Her APK tek kez 300 sn koşulduğu için kesitler aynı oturumun önekleridir; fark yalnızca gözlem süresinden kaynaklanır.
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import random
import sys
from pathlib import Path
from statistics import mean
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OFFICIAL_CLASSES = ["Benign", "Adware", "Banking", "SMS", "Riskware"]
CUTOFFS = (60, 180, 300)
STUDY_DIR = PROJECT_ROOT / "data" / "duration_study"


def load_parser_module():
    path = PROJECT_ROOT / "scripts" / "04_parse_and_merge.py"
    spec = importlib.util.spec_from_file_location("parse_and_merge", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def num(value: Any) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def cmd_prepare(args: argparse.Namespace) -> int:
    rows_by_class: dict[str, list[dict[str, str]]] = {c: [] for c in OFFICIAL_CLASSES}
    with args.inventory_csv.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames or []
        for row in reader:
            if (
                row.get("is_valid") == "True"
                and row.get("is_duplicate_sha256") != "True"
                and row.get("has_label_conflict") != "True"
                and row.get("abi_compat_arm_bridge", "True") == "True"
                and row.get("has_launcher_activity", "True") == "True"
                and row.get("label") in rows_by_class
            ):
                rows_by_class[row["label"]].append(row)

    rng = random.Random(args.seed)
    picked: list[dict[str, str]] = []
    for cls in OFFICIAL_CLASSES:
        pool = sorted(rows_by_class[cls], key=lambda r: r["sha256"])
        rng.shuffle(pool)
        # Over-sample a little so FAILED runs can be replaced up to target=per_class SUCCESS
        picked.extend(pool[: args.per_class + args.spare])
        print(f"  {cls:<9}: {min(len(pool), args.per_class + args.spare)} aday")

    args.out_csv.parent.mkdir(parents=True, exist_ok=True)
    with args.out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(picked)
    print(f"Saved {len(picked)} rows -> {args.out_csv}")
    print("Sonraki adım: ./scripts/run_vm_dynamic.sh --duration-study --workers 6")
    return 0


METRICS = [
    # (output name, feature key, aggregation)
    ("Ort. syscall sayısı", "dyn_st_total_syscalls", "mean"),
    ("Ort. logcat satırı", "dyn_lc_total_lines", "mean"),
    ("Ağ bağlantısı yapan APK %", "dyn_st_inet_connect_count", "pct_pos"),
    ("Ort. farklı uzak IP", "dyn_st_unique_remote_ips", "mean"),
    ("Kabuk komutu çalıştıran APK %", "dyn_st_exec_shell_count", "pct_pos"),
    ("Hassas dosyaya erişen APK %", "dyn_st_sensitive_file_open_count", "pct_pos"),
    ("Emülatör/analiz kontrolü yapan APK %", "dyn_st_evasion_probe_count", "pct_pos"),
    ("Reklam SDK logu üreten APK %", "dyn_lc_kw_ad_sdk", "pct_pos"),
    ("SMS/telefon logu üreten APK %", "dyn_lc_kw_sms_telephony", "pct_pos"),
]


def aggregate(values: list[float], how: str) -> float | None:
    if not values:
        return None
    if how == "pct_pos":
        return round(100.0 * sum(1 for v in values if v > 0) / len(values), 1)
    return round(mean(values), 1)


def cmd_analyze(args: argparse.Namespace) -> int:
    pm = load_parser_module()
    manifest = args.study_dir / "dynamic_run_manifest.csv"
    logs_dir = args.study_dir / "dynamic_logs"
    if not manifest.is_file():
        print(f"[ERROR] {manifest} yok. Önce: ./scripts/run_vm_dynamic.sh --duration-study", file=sys.stderr)
        return 1

    with manifest.open(newline="", encoding="utf-8") as f:
        runs = [r for r in csv.DictReader(f) if r.get("status") == "SUCCESS"]
    if not runs:
        print("[ERROR] Kıyaslanacak SUCCESS koşum yok.", file=sys.stderr)
        return 1

    # features[cutoff][sha] -> parsed feature dict
    features: dict[int, dict[str, dict[str, Any]]] = {c: {} for c in CUTOFFS}
    for run in runs:
        sha = run["sha256"]
        for c in CUTOFFS:
            row: dict[str, Any] = {}
            row.update(pm.parse_logcat_file(logs_dir / f"{sha}_logcat.txt", max_elapsed_sec=float(c)))
            row.update(pm.parse_strace_file(logs_dir / f"{sha}_strace.log", max_elapsed_sec=float(c)))
            row["label"] = run.get("label", "")
            features[c][sha] = row

    out_rows: list[dict[str, Any]] = []
    for scope in ["Tümü", *OFFICIAL_CLASSES]:
        for name, key, how in METRICS:
            rec: dict[str, Any] = {"kapsam": scope, "metrik": name}
            for c in CUTOFFS:
                vals = [
                    v
                    for r in features[c].values()
                    if (scope == "Tümü" or r["label"] == scope) and (v := num(r.get(key))) is not None
                ]
                rec[f"{c}s"] = aggregate(vals, how)
            out_rows.append(rec)

    # Davranış yakalama oranı: 300 sn'de görülen syscall'ların ne kadarı 60/180 sn'de yakalanmış
    coverage: dict[str, Any] = {"kapsam": "Tümü", "metrik": "Syscall kapsama (300 sn'ye göre) %"}
    for c in CUTOFFS:
        ratios = []
        for sha, r300 in features[300].items():
            base = num(r300.get("dyn_st_total_syscalls"))
            cur = num(features[c][sha].get("dyn_st_total_syscalls"))
            if base and base > 0 and cur is not None:
                ratios.append(cur / base)
        coverage[f"{c}s"] = round(100.0 * mean(ratios), 1) if ratios else None
    out_rows.insert(0, coverage)

    args.results_dir.mkdir(parents=True, exist_ok=True)
    out_csv = args.results_dir / "duration_comparison.csv"
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["kapsam", "metrik", *[f"{c}s" for c in CUTOFFS]])
        w.writeheader()
        w.writerows(out_rows)

    per_class = {cls: sum(1 for r in runs if r.get("label") == cls) for cls in OFFICIAL_CLASSES}
    md = [
        "# Analiz Süresi Kıyaslaması (60 / 180 / 300 sn)",
        "",
        f"Her APK izole Redroid'de tek seferde 300 sn koşuldu; parser aynı logların ilk 60, 180 ve 300 sn kesitlerini ayrıştırdı. "
        f"SUCCESS koşum sayısı: **{len(runs)}** ({', '.join(f'{k}: {v}' for k, v in per_class.items())}).",
        "",
        "| Kapsam | Metrik | 60 sn | 180 sn | 300 sn |",
        "| :--- | :--- | ---: | ---: | ---: |",
    ]
    for r in out_rows:
        if r["kapsam"] != "Tümü":
            continue
        md.append(f"| {r['kapsam']} | {r['metrik']} | {r['60s']} | {r['180s']} | {r['300s']} |")
    md += ["", f"Sınıf bazlı ayrıntı: `{out_csv.name}`"]
    (args.results_dir / "duration_comparison.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (args.results_dir / "duration_comparison.json").write_text(
        json.dumps({"runs": len(runs), "per_class": per_class, "rows": out_rows}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        pct_rows = [r for r in out_rows if r["kapsam"] == "Tümü" and r["metrik"].endswith("%")]
        fig, ax = plt.subplots(figsize=(10, 5.5))
        width = 0.26
        xs = range(len(pct_rows))
        for i, c in enumerate(CUTOFFS):
            ax.bar([x + (i - 1) * width for x in xs], [r[f"{c}s"] or 0 for r in pct_rows], width, label=f"{c} sn")
        ax.set_xticks(list(xs))
        ax.set_xticklabels([r["metrik"].replace(" %", "") for r in pct_rows], rotation=25, ha="right", fontsize=8)
        ax.set_ylabel("%")
        ax.set_title("Gözlem süresine göre yakalanan davranışlar")
        ax.legend()
        fig.tight_layout()
        fig.savefig(args.results_dir / "duration_comparison.png", dpi=150)
        plt.close(fig)
    except ImportError:
        print("[WARN] matplotlib yok, grafik atlandı.", file=sys.stderr)

    print("\n".join(md))
    return 0


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    pp = sub.add_parser("prepare", help="Sınıf başı örneklem envanteri oluştur.")
    pp.add_argument("--inventory-csv", type=Path, default=PROJECT_ROOT / "data" / "inventory.csv")
    pp.add_argument("--out-csv", type=Path, default=PROJECT_ROOT / "data" / "duration_study_inventory.csv")
    pp.add_argument("--per-class", type=int, default=10)
    pp.add_argument("--spare", type=int, default=6, help="FAILED koşumların yerine geçecek yedek aday sayısı.")
    pp.add_argument("--seed", type=int, default=42)

    pa = sub.add_parser("analyze", help="60/180/300 sn kesitlerini karşılaştır.")
    pa.add_argument("--study-dir", type=Path, default=STUDY_DIR)
    pa.add_argument("--results-dir", type=Path, default=PROJECT_ROOT / "results")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    return cmd_prepare(args) if args.cmd == "prepare" else cmd_analyze(args)


if __name__ == "__main__":
    raise SystemExit(main())
