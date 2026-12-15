"""Canlı APK Tarama Paneli — Redroid Tabanlı Hibrit Android Zararlı Yazılım Tespit Sistemi.

Çalıştırma:
    source .venv/bin/activate
    VM_IP=192.168.120.20 VM_USER=$USER streamlit run app/streamlit_app.py
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pipeline  # noqa: E402

RESULTS_DIR = pipeline.PROJECT_ROOT / "results"

STATUS_UI = {
    pipeline.STATUS_SUCCESS: ("Başarılı", "#1f7a3a", "#e6f4ea"),
    pipeline.STATUS_PARTIAL: ("Eksik (Partial)", "#8a5a00", "#fff4dc"),
    pipeline.STATUS_FAILED: ("Başarısız", "#a4262c", "#fdecea"),
    pipeline.STATUS_SKIPPED: ("Atlandı", "#555555", "#f0f0f0"),
}

KEY_STATIC_FLAGS = {
    "static_perm_SEND_SMS": "SMS gönderme izni",
    "static_perm_RECEIVE_SMS": "SMS alma izni",
    "static_perm_READ_SMS": "SMS okuma izni",
    "static_perm_SYSTEM_ALERT_WINDOW": "Ekran üstü (overlay) izni",
    "static_perm_BIND_ACCESSIBILITY_SERVICE": "Erişilebilirlik servisi izni",
    "static_perm_BIND_DEVICE_ADMIN": "Cihaz yöneticisi izni",
    "static_perm_REQUEST_INSTALL_PACKAGES": "Paket yükleme izni",
    "static_perm_READ_CONTACTS": "Rehber okuma izni",
    "static_perm_READ_CALL_LOG": "Arama kaydı okuma izni",
    "static_perm_RECEIVE_BOOT_COMPLETED": "Açılışta otomatik başlama",
    "static_has_accessibility_service": "Erişilebilirlik servisi tanımlı",
    "static_has_device_admin": "Cihaz yöneticisi tanımlı",
    "static_api_dex_class_loader": "Dinamik kod yükleme (DexClassLoader)",
    "static_api_runtime_exec": "Kabuk komutu çalıştırma (Runtime.exec)",
}

st.set_page_config(page_title="Hibrit APK Tarama Paneli", page_icon="🛡️", layout="wide")


def badge(status: str, prefix: str = "") -> str:
    label, fg, bg = STATUS_UI.get(status, (status, "#333", "#eee"))
    return (
        f"<span style='background:{bg};color:{fg};border:1px solid {fg};border-radius:6px;"
        f"padding:3px 10px;font-weight:600;font-size:0.95rem'>{prefix}{label}</span>"
    )


def is_true(value) -> bool:
    return str(value).strip().lower() in ("1", "1.0", "true")


@st.cache_resource(show_spinner=False)
def cached_bundle():
    return pipeline.load_model_bundle()


# --------------------------------------------------------------------------- #
# Sidebar: analysis environment
# --------------------------------------------------------------------------- #
with st.sidebar:
    st.header("Analiz Ortamı")
    use_dynamic = st.toggle("Dinamik analiz (izole VM + Redroid)", value=True)
    vm_ip = st.text_input("VM IP", value=os.environ.get("VM_IP", "192.168.120.20"), disabled=not use_dynamic)
    vm_user = st.text_input("VM kullanıcı", value=os.environ.get("VM_USER", os.environ.get("USER", "")), disabled=not use_dynamic)
    duration = st.select_slider(
        "Gözlem süresi (sn)", options=[60, 180, 300], value=180, disabled=not use_dynamic,
        help="Madde 8: standart süre 180 sn. 60/300 yalnızca süre karşılaştırması içindir.",
    )
    if use_dynamic and st.button("VM bağlantısını test et"):
        ok, msg = pipeline.check_vm(pipeline.VMConfig(ip=vm_ip, user=vm_user))
        (st.success if ok else st.error)(msg)

    st.divider()
    try:
        bundle, schema = cached_bundle()
        m = bundle.get("metrics", {})
        st.caption(
            f"Model: **{bundle.get('model_name')}** · {len(bundle['feature_columns'])} öznitelik  \n"
            f"Macro-F1 {m.get('macro_f1', '–')} · Accuracy {m.get('accuracy', '–')}  \n"
            f"Bölme: {bundle.get('split_strategy', '–')}"
        )
    except Exception as exc:  # noqa: BLE001
        st.error(f"Model yüklenemedi: {exc}")

# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
st.title("🛡️ Hibrit Android Zararlı Yazılım Tarama Paneli")
st.caption(
    "Envanter → Statik (Androguard) → 180 sn izole Redroid (logcat + strace + monkey) → "
    "ortak öznitelik şeması → RF/XGBoost → SHAP. Sınıflar: Benign, Adware, Banking, SMS, Riskware."
)

tab_scan, tab_model = st.tabs(["APK Tara", "Model Performansı"])

with tab_scan:
    uploaded = st.file_uploader("Analiz edilecek APK", type=["apk"])
    start = st.button("Analizi başlat", type="primary", disabled=uploaded is None)

    if start and uploaded is not None:
        vm_cfg = pipeline.VMConfig(ip=vm_ip, user=vm_user, duration_sec=int(duration)) if use_dynamic else None
        with st.status("Analiz çalışıyor...", expanded=True) as status_box:
            result = pipeline.analyze_apk(uploaded.name, uploaded.getvalue(), vm_cfg, progress=st.write)
            status_box.update(label="Analiz tamamlandı", state="complete", expanded=False)
        st.session_state["result"] = result

    result: pipeline.AnalysisResult | None = st.session_state.get("result")
    if result is not None:
        inv = result.inventory
        st.subheader(inv.get("package_name") or result.file_name)
        st.markdown(
            f"{badge(result.overall_status, 'Analiz durumu: ')} &nbsp; "
            f"{badge(result.static_status, 'Statik: ')} &nbsp; {badge(result.dynamic_status, 'Dinamik: ')}",
            unsafe_allow_html=True,
        )
        st.caption(f"SHA-256: `{result.sha256}`")
        for reason in result.overall_reasons:
            st.warning(reason)

        if result.prediction is None:
            st.error("Analiz başarısız olduğu için sınıf tahmini üretilmedi.")
        else:
            c1, c2 = st.columns([1, 2])
            with c1:
                st.metric("Tahmin edilen sınıf", result.prediction, f"%{result.probabilities[result.prediction] * 100:.1f} olasılık", delta_color="off")
                if result.missing_feature_ratio:
                    st.caption(f"Ölçülemeyen öznitelik oranı: %{result.missing_feature_ratio * 100:.0f} (NaN olarak verildi, 0 değil).")
                if result.overall_status == pipeline.STATUS_PARTIAL:
                    st.info("Eksik analizden üretilen tahmin; güvenilirliği tam analize göre düşüktür.")
            with c2:
                prob_df = pd.DataFrame({"Sınıf": list(result.probabilities), "Olasılık": list(result.probabilities.values())})
                st.bar_chart(prob_df, x="Sınıf", y="Olasılık", horizontal=True, height=230)

            st.markdown("#### Kararı etkileyen öznitelikler (SHAP)")
            st.caption(f"Pozitif değer modelin **{result.prediction}** tahminini güçlendirir, negatif değer zayıflatır.")
            shap_df = pd.DataFrame(result.shap_top)
            if not shap_df.empty:
                st.dataframe(
                    shap_df.rename(columns={"feature": "Öznitelik", "value": "Değer", "shap": "SHAP", "direction": "Etki"}),
                    hide_index=True,
                    width="stretch",
                )

        d1, d2 = st.columns(2)
        with d1:
            st.markdown("#### Statik bulgular")
            sr = result.static_row
            flags = [label for key, label in KEY_STATIC_FLAGS.items() if is_true(sr.get(key, ""))]
            st.write(
                f"İzin sayısı: **{sr.get('static_num_permissions_total', '–')}** "
                f"(tehlikeli: {sr.get('static_num_dangerous_permissions', '–')}) · "
                f"Min/Target SDK: {inv.get('min_sdk', '–')}/{inv.get('target_sdk', '–')} · ABI: {inv.get('abis', '–')}"
            )
            st.write("\n".join(f"- {f}" for f in flags) if flags else "Öne çıkan riskli izin/API yok.")
        with d2:
            st.markdown("#### Dinamik koşum")
            rec = result.dynamic_record
            if rec:
                st.write(
                    f"Başlatma: **{rec.get('launch_method') or '–'}** · PID: {rec.get('app_pid') or '–'}  \n"
                    f"Monkey olayı: **{rec.get('monkey_events_injected', 0)}** · Süre: {rec.get('duration_sec', 0)} sn  \n"
                    f"logcat satırı: {rec.get('logcat_lines', 0)} · strace satırı: {rec.get('strace_lines', 0)}  \n"
                    f"Ort. CPU: %{rec.get('avg_cpu_pct') or '–'} · Maks. RAM: {rec.get('max_mem_mb') or '–'} MB"
                )
                dr = result.dynamic_row
                if dr:
                    st.write(
                        f"Ağ bağlantısı (connect): {dr.get('dyn_st_inet_connect_count', '–')} · "
                        f"Farklı uzak IP: {dr.get('dyn_st_unique_remote_ips', '–')} · "
                        f"Kabuk komutu: {dr.get('dyn_st_exec_shell_count', '–')} · "
                        f"Hassas dosya erişimi: {dr.get('dyn_st_sensitive_file_open_count', '–')}"
                    )
            else:
                st.write(result.dynamic_error or "Dinamik analiz yapılmadı.")

        st.download_button(
            "Raporu indir (JSON)",
            data=json.dumps(result.to_report(), indent=2, ensure_ascii=False, default=str),
            file_name=f"{result.sha256[:12]}_rapor.json",
            mime="application/json",
        )

with tab_model:
    st.markdown("Eğitim sonuçları `results/` klasöründen okunur (`05_train_evaluate.py` her çalıştığında güncellenir).")
    report = RESULTS_DIR / "classification_report.txt"
    if report.is_file():
        st.code(report.read_text(encoding="utf-8"), language="text")
    ablation = RESULTS_DIR / "ablation_results.csv"
    if ablation.is_file():
        st.markdown("#### Ablation çalışması")
        st.dataframe(pd.read_csv(ablation), hide_index=True, width="stretch")
    imgs = [p for p in ("confusion_matrix_rf.png", "confusion_matrix_xgb.png", "ablation_comparison.png", "shap_summary.png") if (RESULTS_DIR / p).is_file()]
    for col, img in zip(st.columns(2) * 2, imgs):
        col.image(str(RESULTS_DIR / img), caption=img, width="stretch")
