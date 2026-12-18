#!/usr/bin/env python3
"""minSdkVersion / targetSdkVersion / maxSdkVersion analysis per class.

Reads every valid APK in data/inventory.csv, extracts the three <uses-sdk>
attributes from AndroidManifest.xml, and writes:
  results/sdk_versions.csv          per-APK values
  results/sdk_summary.md / .json    per-class summary (missing rates, medians, thresholds)
  results/sdk_distribution.png      per-class box plot of min/target SDK
"""
from __future__ import annotations

import json
import logging
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CLASSES = ["Benign", "Adware", "Banking", "SMS", "Riskware"]


def _int(v):
    try:
        return int(str(v).strip())
    except Exception:
        return None


def extract(path: str) -> dict:
    logging.disable(logging.CRITICAL)
    try:
        from loguru import logger
        logger.remove()
    except Exception:
        pass
    from androguard.core.apk import APK

    out = {"file_path": path, "min_sdk": None, "target_sdk": None, "max_sdk": None, "err": ""}
    try:
        a = APK(path)
        out["min_sdk"] = _int(a.get_min_sdk_version())
        out["target_sdk"] = _int(a.get_target_sdk_version())
        out["max_sdk"] = _int(a.get_max_sdk_version())
    except Exception as e:  # noqa: BLE001
        out["err"] = type(e).__name__
    return out


def main() -> None:
    inv = pd.read_csv(ROOT / "data" / "inventory.csv")
    inv = inv[inv["is_valid"] == 1] if inv["is_valid"].dtype != object else inv[inv["is_valid"].astype(str).isin(["1", "True"])]
    paths = inv["file_path"].tolist()
    with ProcessPoolExecutor(max_workers=8) as ex:
        rows = list(ex.map(extract, paths, chunksize=8))
    df = inv[["sha256", "label", "file_path"]].merge(pd.DataFrame(rows), on="file_path")
    df.drop(columns=["file_path"]).to_csv(ROOT / "results" / "sdk_versions.csv", index=False)

    summ = []
    for c in CLASSES:
        s = df[df.label == c]
        n = len(s)
        summ.append({
            "class": c,
            "n": n,
            "min_sdk_median": float(s.min_sdk.median()),
            "min_sdk_le_9_pct": round(100 * (s.min_sdk <= 9).sum() / n, 1),
            "target_sdk_missing_pct": round(100 * s.target_sdk.isna().sum() / n, 1),
            "target_sdk_median": float(s.target_sdk.median()) if s.target_sdk.notna().any() else None,
            "target_sdk_ge_23_pct_of_declared": round(100 * (s.target_sdk >= 23).sum() / max(1, s.target_sdk.notna().sum()), 1),
            "max_sdk_declared_pct": round(100 * s.max_sdk.notna().sum() / n, 1),
            "max_sdk_values": sorted(set(int(v) for v in s.max_sdk.dropna())),
        })
    (ROOT / "results" / "sdk_summary.json").write_text(json.dumps(summ, indent=2, ensure_ascii=False))
    md = ["| Sınıf | n | min_sdk medyan | min_sdk ≤ 9 (%) | target_sdk yok (%) | target_sdk medyan | target ≥ 23 (%) | max_sdk var (%) |",
          "|---|---|---|---|---|---|---|---|"]
    for r in summ:
        md.append(f"| {r['class']} | {r['n']} | {r['min_sdk_median']:.0f} | {r['min_sdk_le_9_pct']} | {r['target_sdk_missing_pct']} | "
                  f"{r['target_sdk_median'] if r['target_sdk_median'] is not None else '-'} | {r['target_sdk_ge_23_pct_of_declared']} | {r['max_sdk_declared_pct']} |")
    (ROOT / "results" / "sdk_summary.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    print("errors:", (df.err != "").sum())


if __name__ == "__main__":
    main()
