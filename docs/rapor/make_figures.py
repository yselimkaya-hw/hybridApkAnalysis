#!/usr/bin/env python3
"""Makale ve sunum için Türkçe, tek tip grafikleri üretir (docs/rapor/figs/)."""
from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "figs"
OUT.mkdir(parents=True, exist_ok=True)

ACCENT = "#257de0"
ACCENT_DARK = "#1b5fae"
ACCENT_LIGHT = "#a9cdf5"
GRAY = "#b5b5b5"
GRAY_DARK = "#7a7a7a"
TEXT = "#191919"
TEXT2 = "#666666"
CLASSES = ["Benign", "Adware", "Banking", "SMS", "Riskware"]

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.edgecolor": "#d0d0d0",
        "axes.labelcolor": TEXT2,
        "xtick.color": TEXT2,
        "ytick.color": TEXT,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.titleweight": "bold",
        "axes.titlesize": 13,
        "axes.titlecolor": TEXT,
        "savefig.dpi": 200,
        "savefig.bbox": "tight",
    }
)


def save(fig, name):
    fig.savefig(OUT / name, facecolor="white")
    plt.close(fig)


# 1) Mimari diyagramı -------------------------------------------------------
def fig_architecture():
    fig, ax = plt.subplots(figsize=(12.5, 4.8))
    ax.set_xlim(0, 125)
    ax.set_ylim(0, 48)
    ax.axis("off")

    def box(x, y, w, h, title, sub, fc="#eef5fd", ec=ACCENT):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.5", fc=fc, ec=ec, lw=1.4))
        ax.text(x + w / 2, y + h * 0.68, title, ha="center", va="center", fontsize=10, weight="bold", color=TEXT)
        ax.text(x + w / 2, y + h * 0.30, sub, ha="center", va="center", fontsize=8.3, color=TEXT2, linespacing=1.3)

    def arrow(x1, y1, x2, y2):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="-|>", color=GRAY_DARK, lw=1.3))

    ax.add_patch(FancyBboxPatch((0.5, 0.5), 124, 47, boxstyle="round,pad=0,rounding_size=2", fc="white", ec="#d0d0d0", lw=1, ls="--"))
    ax.text(2.5, 44.6, "Host (Arch Linux, KVM/libvirt)", fontsize=9.5, color=TEXT2, weight="bold")

    box(3, 28, 18, 11, "APK Envanteri", "SHA-256, ABI,\nminSdk (01)")
    box(3, 7, 18, 11, "Statik Analiz", "Androguard,\n76 öznitelik (02)")
    arrow(12, 28, 12, 18.6)

    ax.add_patch(FancyBboxPatch((26, 3), 50, 39, boxstyle="round,pad=0,rounding_size=2", fc="#fafafa", ec=GRAY_DARK, lw=1.2))
    ax.text(51, 39.6, "İzole Ubuntu Server 24.04 VM", ha="center", fontsize=9.5, color=TEXT, weight="bold")
    ax.text(51, 36.9, "malware-isolated ağ · internet yok", ha="center", fontsize=8.5, color=TEXT2)
    for i, name in enumerate(["Redroid 1", "Redroid 2", "Redroid 6"]):
        x = 29 + i * 15.6 + (1.5 if i == 2 else 0)
        box(x, 19, 12.5, 13, name, "Android 11\nARM köprüsü\n+ strace", fc="white")
    ax.text(58.2, 25.5, "…", fontsize=15, color=TEXT2, ha="center")
    ax.text(51, 13.8, "Her APK: temiz container · 180 sn · monkey", ha="center", fontsize=8.8, color=TEXT)
    ax.text(51, 9.4, "PID filtreli logcat + strace · docker stats", ha="center", fontsize=8.8, color=TEXT)
    ax.text(51, 5.4, "03_dynamic_runner.py · 6 paralel slot", ha="center", fontsize=8.2, color=TEXT2)
    arrow(21.4, 33.5, 28.5, 29)

    box(81, 28, 19, 11, "Log Ayrıştırıcı", "53 dinamik öznitelik\nölçülemeyen → NaN (04)")
    arrow(76.4, 31, 80.6, 32)
    box(81, 7, 19, 11, "Hibrit Şema", "129 öznitelik,\nSHA-256 ile birleşim")
    arrow(90.5, 28, 90.5, 18.6)
    arrow(21.4, 12.5, 80.6, 12.5)

    box(104, 7, 18, 11, "RF / XGBoost", "Grup-güvenli bölme,\nablation, SHAP (05)")
    arrow(100.4, 12.5, 103.6, 12.5)
    box(104, 28, 18, 11, "Streamlit", "Yeni APK → aynı\nboru hattı → tahmin")
    arrow(113, 18.6, 113, 27.6)
    save(fig, "fig_mimari.png")


# 2) Sınıf bazında koşum durumu ---------------------------------------------
def fig_run_status():
    counts = defaultdict(Counter)
    with open(ROOT / "data/dynamic_run_manifest.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            counts[r["label"]][r["status"]] += 1
    fig, ax = plt.subplots(figsize=(8.5, 3.6))
    order = list(reversed(CLASSES))
    left = [0] * len(order)
    specs = [("SUCCESS", ACCENT, "Başarılı (SUCCESS)"), ("PARTIAL", ACCENT_LIGHT, "Eksik (PARTIAL)"), ("FAILED", GRAY, "Başarısız (FAILED)")]
    for key, color, lab in specs:
        vals = [counts[c][key] for c in order]
        ax.barh(order, vals, left=left, color=color, edgecolor="white", linewidth=2, height=0.62, label=lab)
        for i, v in enumerate(vals):
            if v >= 12:
                ax.text(left[i] + v / 2, i, str(v), ha="center", va="center", fontsize=9.5,
                        color="white" if key == "SUCCESS" else TEXT)
        left = [a + b for a, b in zip(left, vals)]
    ax.set_xlabel("Koşum sayısı")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.2), ncol=3, frameon=False, fontsize=9.5)
    ax.xaxis.grid(True, color="#eeeeee")
    ax.set_axisbelow(True)
    save(fig, "fig_kosum_durumu.png")


# 3) Ablation ---------------------------------------------------------------
NAMES = {
    "Static_Only": "Yalnız statik",
    "Logcat_Only": "Yalnız logcat",
    "Strace_Only": "Yalnız strace",
    "Dynamic_Only": "Yalnız dinamik",
    "Static_Plus_Logcat": "Statik + logcat",
    "Static_Plus_Strace": "Statik + strace",
    "Full_Hybrid": "Tam hibrit",
}


def fig_ablation():
    rows = list(csv.DictReader(open(ROOT / "results/ablation_results.csv", encoding="utf-8")))
    rf = [r for r in rows if r["model"] == "RandomForest"]
    rf.sort(key=lambda r: float(r["macro_f1"]))
    labels = [NAMES[r["subset"]] for r in rf]
    vals = [float(r["macro_f1"]) for r in rf]
    colors = [ACCENT if "Static" in r["subset"] or r["subset"] == "Full_Hybrid" else GRAY for r in rf]
    fig, ax = plt.subplots(figsize=(8.5, 3.9))
    ax.barh(labels, vals, color=colors, height=0.6)
    for i, v in enumerate(vals):
        ax.text(v + 0.008, i, f"{v:.3f}", va="center", fontsize=9.5, color=TEXT)
    ax.set_xlim(0, 1.0)
    ax.set_xlabel("Macro-F1 (Random Forest, aynı test kümesi, n=185)")
    ax.xaxis.grid(True, color="#eeeeee")
    ax.set_axisbelow(True)
    ax.text(0.02, -0.22, "Mavi: statik öznitelik içeren kümeler · Gri: yalnız dinamik kümeler",
            transform=ax.transAxes, fontsize=8.5, color=TEXT2)
    save(fig, "fig_ablation.png")


# 4) Sınıf bazında F1 ---------------------------------------------------------
def fig_class_f1():
    f1 = {"Benign": 0.9250, "Adware": 0.9213, "Banking": 0.7917, "SMS": 0.9610, "Riskware": 0.8947}
    fig, ax = plt.subplots(figsize=(7.5, 3.2))
    order = sorted(CLASSES, key=lambda c: f1[c])
    ax.barh(order, [f1[c] for c in order], color=[GRAY if c == "Banking" else ACCENT for c in order], height=0.6)
    for i, c in enumerate(order):
        ax.text(f1[c] + 0.008, i, f"{f1[c]:.3f}", va="center", fontsize=9.5)
    ax.set_xlim(0, 1.05)
    ax.set_xlabel("F1-score (Tam hibrit Random Forest)")
    ax.xaxis.grid(True, color="#eeeeee")
    ax.set_axisbelow(True)
    save(fig, "fig_sinif_f1.png")


# 5) Karışıklık matrisi (results/confusion_matrix_rf.png ile aynı değerler) ---
def fig_confusion():
    m = [[37, 1, 0, 0, 2], [0, 41, 0, 0, 0], [0, 5, 19, 1, 0], [0, 0, 2, 37, 0], [3, 1, 2, 0, 34]]
    fig, ax = plt.subplots(figsize=(5.6, 4.8))
    ax.imshow(m, cmap="Blues", vmin=0, vmax=45)
    ax.set_xticks(range(5), CLASSES)
    ax.set_yticks(range(5), CLASSES)
    ax.set_xlabel("Tahmin edilen sınıf")
    ax.set_ylabel("Gerçek sınıf")
    for i in range(5):
        for j in range(5):
            v = m[i][j]
            ax.text(j, i, str(v), ha="center", va="center", fontsize=11,
                    color="white" if v > 22 else (TEXT if v else "#bbbbbb"))
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    save(fig, "fig_karisiklik.png")


# 6) SHAP -------------------------------------------------------------------
SHAP_TR = {
    "static_dex_num_methods": "DEX metot sayısı",
    "static_dex_num_classes": "DEX sınıf sayısı",
    "static_api_ad_sdk": "Reklam SDK API'leri",
    "static_min_sdk": "minSdkVersion",
    "static_api_network": "Ağ API'leri",
    "static_dex_num_strings": "DEX string sayısı",
    "static_target_sdk": "targetSdkVersion",
    "static_perm_SEND_SMS": "İzin: SEND_SMS",
    "static_api_package_manager": "PackageManager API'leri",
    "static_api_reflection": "Reflection API'leri",
    "static_str_base64_long_count": "Uzun Base64 string sayısı",
    "static_file_size_kb": "APK boyutu (KB)",
    "static_perm_RECEIVE_SMS": "İzin: RECEIVE_SMS",
    "static_str_su_root_count": "su/root string sayısı",
    "static_api_telephony": "Telefon API'leri",
}


def fig_shap():
    rows = list(csv.DictReader(open(ROOT / "results/shap_top_features.csv", encoding="utf-8")))[:15]
    rows.reverse()
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh([SHAP_TR.get(r["feature"], r["feature"]) for r in rows], [float(r["mean_abs_shap"]) for r in rows],
            color=ACCENT, height=0.62)
    ax.set_xlabel("Ortalama |SHAP| (sınıf olasılığına etki)")
    ax.xaxis.grid(True, color="#eeeeee")
    ax.set_axisbelow(True)
    save(fig, "fig_shap.png")


# 7) Süre kıyaslaması --------------------------------------------------------
def fig_duration():
    rows = [r for r in csv.DictReader(open(ROOT / "results/duration_comparison.csv", encoding="utf-8")) if r["kapsam"] == "Tümü"]
    keep = {
        "Syscall kapsama (300 sn'ye göre) %": "Sistem çağrısı\nkapsamı",
        "Ağ bağlantısı yapan APK %": "Ağ bağlantısı\ndeneyen APK",
        "SMS/telefon logu üreten APK %": "SMS/telefon\nlogu üreten APK",
        "Emülatör/analiz kontrolü yapan APK %": "Emülatör kontrolü\nyapan APK",
        "Hassas dosyaya erişen APK %": "Hassas dosyaya\nerişen APK",
    }
    rows = [r for r in rows if r["metrik"] in keep]
    rows.sort(key=list(keep).index if False else (lambda r: list(keep).index(r["metrik"])))
    fig, ax = plt.subplots(figsize=(9, 3.9))
    w = 0.26
    cols = [("60s", "60 sn", ACCENT_LIGHT), ("180s", "180 sn", ACCENT), ("300s", "300 sn", ACCENT_DARK)]
    for k, (key, lab, col) in enumerate(cols):
        xs = [i + (k - 1) * w for i in range(len(rows))]
        vals = [float(r[key]) for r in rows]
        ax.bar(xs, vals, width=w - 0.03, color=col, label=lab)
        if True:
            for x, v in zip(xs, vals):
                ax.text(x, v + 1.5, f"{v:.0f}", ha="center", fontsize=8, color=TEXT2)
    ax.set_xticks(range(len(rows)), [keep[r["metrik"]] for r in rows], fontsize=9.5)
    ax.set_ylabel("%")
    ax.set_ylim(0, 112)
    ax.legend(frameon=False, ncol=3, loc="upper right", fontsize=9.5)
    ax.yaxis.grid(True, color="#eeeeee")
    ax.set_axisbelow(True)
    save(fig, "fig_sure.png")


def fig_sdk():
    """Sınıf bazında targetSdk kategorileri (%100 yığılmış) + minSdk kutu grafiği."""
    rows = list(csv.DictReader(open(ROOT / "results" / "sdk_versions.csv")))
    cats = {c: Counter() for c in CLASSES}
    mins = {c: [] for c in CLASSES}
    for r in rows:
        c = r["label"]
        t = r["target_sdk"]
        if t in ("", "nan"):
            cats[c]["yok"] += 1
        elif float(t) < 23:
            cats[c]["lt23"] += 1
        else:
            cats[c]["ge23"] += 1
        if r["min_sdk"] not in ("", "nan"):
            mins[c].append(float(r["min_sdk"]))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.2), gridspec_kw={"width_ratios": [1.25, 1]})
    parts = [("yok", "targetSdk tanımsız", GRAY), ("lt23", "targetSdk < 23 (izinler kurulumda)", ACCENT_LIGHT),
             ("ge23", "targetSdk ≥ 23 (çalışma zamanı izni)", ACCENT_DARK)]
    left = [0] * len(CLASSES)
    for key, lab, col in parts:
        vals = [100 * cats[c][key] / sum(cats[c].values()) for c in CLASSES]
        a1.barh(CLASSES, vals, left=left, color=col, label=lab, edgecolor="white", linewidth=2, height=0.62)
        for i, v in enumerate(vals):
            if v >= 7:
                a1.text(left[i] + v / 2, i, f"%{v:.0f}", ha="center", va="center", fontsize=9,
                        color="white" if key == "ge23" else TEXT)
        left = [l + v for l, v in zip(left, vals)]
    a1.invert_yaxis()
    a1.set_xlim(0, 100)
    a1.set_xlabel("APK oranı (%)")
    a1.set_title("targetSdkVersion", loc="left")
    a1.legend(frameon=False, fontsize=8.5, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2)
    bp = a2.boxplot([mins[c] for c in CLASSES], orientation="horizontal", patch_artist=True, widths=0.55,
                    medianprops={"color": ACCENT_DARK, "linewidth": 2}, flierprops={"markersize": 3, "markeredgecolor": GRAY_DARK})
    for b in bp["boxes"]:
        b.set(facecolor=ACCENT_LIGHT, edgecolor=ACCENT)
    a2.set_yticks(range(1, 6), CLASSES)
    a2.invert_yaxis()
    a2.set_xlabel("API seviyesi")
    a2.set_title("minSdkVersion", loc="left")
    a2.axvline(9, color=GRAY_DARK, ls="--", lw=1)
    a2.text(9.3, 5.45, "API 9 (Android 2.3)", fontsize=8, color=TEXT2)
    a2.xaxis.grid(True, color="#eeeeee")
    a2.set_axisbelow(True)
    fig.tight_layout()
    save(fig, "fig_sdk.png")


def fig_cv():
    """5 katlı gruplu CV macro-F1 ortalama ± std."""
    d = json.load(open(ROOT / "results" / "dynamic_diagnostics.json"))["cv"]
    names = [("Static_Only", "Yalnız statik"), ("Static_Only_no_SDK", "Statik (SDK hariç)"),
             ("Full_Hybrid", "Tam hibrit"), ("Full_Hybrid_no_SDK", "Hibrit (SDK hariç)"), ("Dynamic_Only", "Yalnız dinamik")]
    fig, ax = plt.subplots(figsize=(8.5, 3.6))
    ys = range(len(names))
    for i, (k, lab) in enumerate(names):
        m, s = d[k]["mean"], d[k]["std"]
        col = GRAY if k == "Dynamic_Only" else ACCENT
        ax.barh(i, m, xerr=s, color=col, height=0.6, error_kw={"ecolor": TEXT2, "capsize": 4, "lw": 1.2})
        for f in d[k]["folds"]:
            ax.plot(f, i, "o", ms=4, color=TEXT, alpha=0.55, zorder=3)
        ax.text(m + s + 0.012, i, f"{m:.3f} ± {s:.3f}".replace(".", ","), va="center", fontsize=9.5, color=TEXT)
    ax.set_yticks(list(ys), [n[1] for n in names])
    ax.invert_yaxis()
    ax.set_xlim(0.5, 1.02)
    ax.set_xlabel("Macro-F1 (5 katlı gruplu çapraz doğrulama; noktalar = katlar)")
    ax.xaxis.grid(True, color="#eeeeee")
    ax.set_axisbelow(True)
    save(fig, "fig_cv.png")


if __name__ == "__main__":
    fig_sdk()
    fig_cv()
    fig_architecture()
    fig_run_status()
    fig_ablation()
    fig_class_f1()
    fig_confusion()
    fig_shap()
    fig_duration()
    print("OK ->", OUT)
