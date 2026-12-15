# Redroid Tabanlı Hibrit Android Zararlı Yazılım Analiz ve Tespit Sistemi

Linux KVM izole sanal makine + Docker **Redroid (Android 11)** ortamında 180 saniyelik dinamik log (`logcat` + `strace` + `monkey`) ve **Androguard** statik analiz özniteliklerini birleştirerek CICMalDroid 2020'nin 5 sınıfını (`Benign`, `Adware`, `Banking`, `SMS`, `Riskware`) tespit eden uçtan uca hibrit analiz platformu.

## Klasör Yapısı

- `scripts/` — Veri çıkarım, envanter, statik analiz, izole Redroid dinamik koşum, parser/birleştirme, ML/SHAP eğitim ve raporlama scriptleri (`00` → `08` + `run_vm_dynamic.sh`, `inspect_live_apk.sh`)
- `statik_analiz_sonuclari/` — `STATIK_OZET_RAPOR.md`, sınıf bazlı statik özet CSV, `static_features.csv` ve `inventory.csv`
- `dinamik_analiz_sonuclari/` — `DINAMIK_OZET_RAPOR.md`, somut IP/komut/dosya kanıtlarını içeren `apk_security_findings.md`, koşum karnesi (`dynamic_run_manifest.csv`), dinamik öznitelikler ve VM kaynak raporu
- `hibrit_model_sonuclari/` — `hybrid_dataset.csv`, `feature_schema.json`, 7'li Ablation sonuçları, Confusion Matrix ve SHAP grafikleri
- `models/` — Eğitilmiş hibrit model (`model.joblib`) ve öznitelik şeması (`feature_schema.json`)
- `results/` — Deney raporları, Confusion Matrix, Ablation ve SHAP çıktıları
- `docs/` — İzole KVM VM + Docker Redroid kurulum ve operasyon rehberi (`VM_REDROID_KURULUM.md`, Arch host eki `ARCH_HOST_KURULUM.md`)
- `app/` — Streamlit canlı tarama paneli (`streamlit_app.py`) ve tek-APK boru hattı (`pipeline.py`)
- `pilot_eren/` — İlk pilot koşumun arşivlenmiş çıktıları

> **Not:** Ham zararlı `.apk` dosyaları (`data/raw_apks/`), `.tar.gz` arşivleri (`data/archives/`), Python sanal ortamı (`.venv/`) ve büyük ham dinamik loglar (`data/dynamic_logs/`, `data/dynamic_runs.db`) `.gitignore` ile repo dışında tutulmuştur.

## Çalıştırma Sırası

Kurulum: `docs/VM_REDROID_KURULUM.md` (Ubuntu host) veya `docs/ARCH_HOST_KURULUM.md` (Arch host).

```bash
source .venv/bin/activate
python3 scripts/00_extract_sample.py --per-class 250          # data/archives/ -> data/raw_apks/
python3 scripts/01_inventory_validate.py
python3 scripts/02_static_extract.py
./scripts/run_vm_dynamic.sh --pilot --workers 6               # 10 APK pilot doğrulama
./scripts/run_vm_dynamic.sh --full --workers 6                # hedef: sınıf başı 200 SUCCESS
python3 scripts/04_parse_and_merge.py
python3 scripts/05_train_evaluate.py
python3 scripts/06_generate_activity_report.py
python3 scripts/07_organize_summary_folders.py
```

Analiz süresi kıyaslaması (60 / 180 / 300 sn, sınıf başı 10 APK):

```bash
python3 scripts/08_duration_study.py prepare
./scripts/run_vm_dynamic.sh --duration-study --workers 6
python3 scripts/08_duration_study.py analyze                  # results/duration_comparison.*
```

Canlı tarama paneli (yüklenen APK aynı envanter → statik → 180 sn Redroid → şema hizalama hattından geçer):

```bash
VM_IP=<vm-ip> VM_USER=<vm-kullanıcı> streamlit run app/streamlit_app.py
```

Tekil bir APK'yı canlı `scrcpy` ekranı ve gerçek zamanlı `strace` + `logcat` akışıyla izlemek için:

```bash
./scripts/inspect_live_apk.sh <sha256_prefix> --monkey
```

## Pilot Koşum

`pilot_eren/` ilk 168 APK'lık pilot koşumun çıktılarını içerir (ham logları repoda olmadığı için yeniden ayrıştırılamaz,
yalnızca referanstır). Tam koşum sıfırdan yapılır.
