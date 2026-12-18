# PROJECT_HANDOFF — Redroid Tabanlı Hibrit Android Zararlı Yazılım Tespit Sistemi

> **Yeni Sohbette Devam Talimatı:**
> Linux (Ubuntu) ortamında yeni bir sohbet açtığınızda şu komutu verin:
> *"Bu klasördeki `PROJECT_HANDOFF.md` dosyasını oku ve kaldığımız yerden adım adım devam edelim."*

---

## 1. Proje Kimliği, Ekip ve Hedef
- **Ders:** Mobil Güvenlik
- **Ders Sorumlusu:** Dr. Ömer Kiraz (Projeyi ve BRD'yi onayladı; aşağıda listelenen 15 zorunlu madde + 4 geliştirme önerisi ile kesin teknik çerçeveyi verdi.)
- **Proje Ekibi (2 Kişi):**
  - **Eren Kaptan:** Veri seti hazırlığı, APK envanteri, Statik analiz (`Androguard`), Hibrit ML (`Random Forest` / `XGBoost`), SHAP & Ablation deneyleri, rapor.
  - **Yavuz Selim Kaya:** İzole Ubuntu Server VM + Docker `Redroid` kurulumu, paralel dinamik otomasyon (`ADB`, `monkey`, `logcat`, `strace`), Log Parser, `Streamlit` canlı tarama paneli.
  - **Ortak:** 1.000+ APK'nın dinamik koşumu (500 + 500 paylaşım) ve final sunumu.
- **Süre / Takvim:** 4 haftalık uygulama planı (`BRD-MOBSEC-2026-001`).
- **Beklenen Özgün Katkı (Hocanın Tanımı):** Redroid üzerinde statik ve dinamik analiz gerçekleştirebilen, eğitilmiş makine öğrenmesi modeliyle yeni APK'ları 5 sınıfta sınıflandırabilen uçtan uca bir sistemin geliştirilmesi.

---

## 2. Donanım ve Çalışma Ortamı Kararı
- **Kullanıcı Donanımı (Eren):** 16 GB toplam RAM, Dual-Boot Ubuntu (~120 GB boş disk alanı).
- **Seçilen Mimari (Windows yerine Dual-Boot Ubuntu):**
  - **Host:** Dual-boot Ubuntu masaüstü (~1.5–2 GB RAM kullanımı).
  - **İzole VM (Hocanın 10. maddesi):** Host Ubuntu içinde **KVM (`virt-manager` / CLI)** ile kurulmuş ekransız **Ubuntu Server 24.04 VM** (~12 GB RAM ayrılacak, yerel ağdan izole ve kontrollü ağ kurallarıyla).
  - **Sandbox:** İzole VM içinde **Docker + `Redroid` (Android 11 x86_64 + ARM çeviri desteği)** container'ları.
  - **Paralellik:** Her kişi 6–8 paralel Redroid container çalıştırarak 1.000 APK × 180 sn koşumunu **~3–4 saatte** tamamlayacaktır. Her APK sonrası container silinip (`docker rm -f`) sıfırdan başlatılır.

---

## 3. Veri Seti Durumu
- **Kaynak:** **CICMalDroid 2020** resmi ham `/APKs` portalı (`unb.ca` / `cicresearch.ca`).
- **İndirilen/İndirilecek Arşivler:**
  - `Adware.tar.gz`
  - `Banking.tar.gz`
  - `Benign.tar.gz`
  - `Riskware.tar.gz`
  - `SMS2.tar.gz` (`SMS2 (copy)2.zip` indirilmeyecek, kopya)
  - `unzip password`
- **Orijinal Etiketler (Madde 5 — değiştirilmeyecek):**
  - `Benign`, `Adware`, `Banking`, `SMS`, `Riskware` (`Spyware` adı eklenmeyecek).
- **Örneklem Stratejisi:** 17.000+ APK içeren tüm arşivleri diske açmak yerine Python ile her arşivden **350–400 aday APK** seçilerek çıkarılacak; bozuk ve ABI-uyumsuz olanlar elendikten sonra **sınıf başı >= 200 temiz APK (toplam >= 1.000 APK)** hedeflenecektir.

---

## 4. Hocanın 15 Zorunlu Maddesi ve Teknik Karşılıkları

| No | Hocanın İstediği Şart | Teknik Uygulama Karşılığı |
| :--- | :--- | :--- |
| **1** | Redroid ortamında APK işlemci mimarisi (ABI) uyumluluğu kontrol edilmeli | `01_inventory_validate.py` ile `lib/` klasöründen ABI (`arm64-v8a`, `armeabi-v7a`, `x86`, `x86_64`, `pure-java`) ve `minSdk/targetSdk` çıkarılacak; uyumsuzlar ayrılacak. |
| **2** | Logcat ve Strace kayıtlarından analiz edilen uygulamaya ait veriler ayrıştırılmalı | Kurulum öncesi `adb logcat -c`; başlatma sonrası hedef paketin PID'si alınıp `logcat` ve `strace` yalnızca o PID/paket için filtrelenecek. |
| **3** | Uygulamanın başarıyla başlatıldığı ve Monkey ile etkileşim aldığı doğrulanmalı | Script; kurulum başarısını, canlı PID oluşumunu (`pidof`), `monkey` çıkışındaki `Events injected > 0` sayısını ve 180 sn süreyi doğrulayıp kaydedecek. |
| **4** | Statik ve dinamik öznitelikler ortak bir öznitelik şemasında birleştirilmeli | Eğitim setinden çıkan kesin sütun sırası ve tipleri `models/feature_schema.json` dosyasında saklanacak; canlı analiz bu şemaya birebir hizalanacak. |
| **5** | `Riskware` ve `Spyware` sınıfları veri setinin orijinal etiketlerine uygun değerlendirilmeli | Sadece CICMalDroid 2020'nin orijinal 5 sınıfı (`Benign`, `Adware`, `Banking`, `SMS`, `Riskware`) kullanılacak. |
| **6** | Eğitilmiş model kaydedilmeli ve Streamlit'ten yüklenen yeni APK aynı süreçten geçmeli | `model.joblib` + `feature_schema.json` kaydedilecek; Streamlit paneli yeni `.apk` için aynı envanter → statik → 180 sn Redroid → şema hizalama boru hattını çalıştıracak. |
| **7** | Streamlit arayüzünde sınıf tahmininin yanı sıra analizin `başarılı / başarısız / eksik` durumu gösterilmeli | UI sonuç ekranında durum rozeti (`Başarılı`, `Eksik (Partial)`, `Başarısız`), hata/eksik nedeni ve mümkünse sınıf tahmini açıkça gösterilecek. |
| **8** | Her APK için dinamik analiz süresi 180 saniye olmalı | Dinamik koşum zamanlayıcısı varsayılan `180` saniye olarak sabitlenecek. |
| **9** | Her APK analizinden önce Redroid ortamı temiz başlangıç durumuna getirilmeli | Her APK öncesi yeni temiz `Redroid` container ayağa kaldırılacak (`docker rm -f` + temiz `docker run`), `adb logcat -c` uygulanacak. |
| **10** | Redroid ortamı izole sanal makine içerisinde ve kontrollü ağ koşullarında çalıştırılmalı | Docker + Redroid doğrudan hostta değil, KVM ile kurulmuş izole Ubuntu Server VM içinde çalıştırılacak; yerel LAN erişimi kapatılıp kontrollü/kısıtlı ağ sağlanacak. |
| **11** | Analiz kayıtları APK `SHA-256` değeri üzerinden eşleştirilmeli | Tüm envanter, ham loglar (`<SHA256>_logcat.txt`, `<SHA256>_strace.log`), statik ve dinamik tablolar `sha256` anahtarı ile birleştirilecek. |
| **12** | Başarısız ve eksik analizler ayrı kaydedilmeli; ölçülemeyen öznitelikler `0` olarak değerlendirilmemeli | Durum etiketi (`SUCCESS`, `PARTIAL`, `FAILED`) tutulacak; ölçülemeyen alanlar `0` yerine **`NaN`** bırakılacak; başarısız/eksik kayıtlar `data/failed_or_partial.csv` dosyasına ayrılacak. |
| **13** | Aynı veya ilişkili APK'ların eğitim ve test veri setlerine dağılması engellenmeli | `SHA-256` tekilleştirmeye ek olarak `package_name` ve geliştirici sertifikası (`cert_sha256`) gruplamasıyla `GroupShuffleSplit` / `StratifiedGroupKFold` uygulanacak. |
| **14** | Model performansı `Accuracy`, `Precision`, `Recall`, `F1-score` ve `Confusion Matrix` ile değerlendirilmeli | Eğitim/test scripti tüm bu metrikleri (sınıf bazlı + macro ortalamalar + confusion matrix görselleri) üretecek. |
| **15** | Çalışan kaynak kodlar, analiz çıktıları, deney sonuçları ve Streamlit uygulaması teslim edilmeli | Tüm kodlar, `data/` çıktıları, deney raporları/grafikleri ve çalışan Streamlit uygulaması düzenli repo halinde teslim edilecek. |

---

## 5. Hocanın 4 Geliştirme Önerisi (Yüksek Katkılı Ekler)
1. **SHAP Açıklanabilirlik:** `shap.TreeExplainer` ile model kararını tetikleyen en önemli statik/dinamik özniteliklerin çıkarılması ve Streamlit arayüzünde gösterilmesi.
2. **Ablation Study:** Aynı train/test bölünmesi üzerinde `Sadece Statik`, `Sadece Logcat`, `Sadece Strace`, `Statik + Logcat`, `Statik + Strace` ve `Tam Hibrit` modellerinin kıyaslanması.
3. **Analiz Süresi Kıyaslaması (`60 / 180 / 300 sn`):** Küçük bir örneklemde (ör. 50 APK) tek seferde 300 sn zaman damgalı koşum yapılıp parser'da 60, 180 ve 300 sn kesitlerinin karşılaştırılması.
4. **Kaynak Kullanımı Ölçümü:** Koşum sırasında `docker stats` ile container CPU, RAM ve APK başına analiz süresinin loglanması (imkân olursa küçük bir örneklemle standart Android emülatörü kıyaslaması).

---

## 6. Hedeflenen Proje Klasör ve Script Yapısı

```text
mobil-proje/
├── PROJECT_HANDOFF.md
├── Hibrit_Android_Malware_Tespit_Sistemi_BRD.docx
├── docs/
│   └── VM_REDROID_KURULUM.md          # Host Ubuntu -> KVM izole VM -> Docker Redroid kurulumu
├── data/                              # (.gitignore ile ham APK ve büyük loglar Git'e atılmaz)
│   ├── archives/                      # İndirilen .tar.gz dosyaları
│   ├── raw_apks/                      # Sınıf klasörlerinde çıkarılan aday APK'lar
│   ├── inventory.csv                  # SHA-256, package_name, cert_sha256, sdk, abi, label
│   ├── static_features.csv
│   ├── dynamic_logs/                  # <SHA256>_logcat.txt, <SHA256>_strace.log
│   ├── dynamic_features.csv
│   ├── failed_or_partial.csv          # Başarısız/eksik koşumlar (Madde 12)
│   └── hybrid_dataset.csv
├── scripts/
│   ├── 00_extract_sample.py           # Arşivlerden sınıf başı ~350-400 aday APK çıkarma
│   ├── 01_inventory_validate.py       # SHA-256, SDK, ABI, package_name, cert_sha256 envanteri
│   ├── 02_static_extract.py           # Androguard paralel statik özellik çıkarımı
│   ├── 03_dynamic_runner.py           # Paralel Redroid + ADB + monkey + PID logcat/strace + docker stats
│   ├── 04_parse_and_merge.py          # Log parser + NaN kuralı + SHA-256 birleştirme + şema kaydı
│   └── 05_train_evaluate.py           # Group split + RF/XGBoost + Ablation + SHAP + metrikler
├── models/
│   ├── model.joblib
│   └── feature_schema.json
├── results/                           # Confusion matrix, ablation tabloları, SHAP grafikleri
└── app/
    └── streamlit_app.py               # Canlı APK tarama paneli (durum + tahmin + SHAP bulguları)
```

---

## 7. Mevcut Durum (14.12.2026 itibarıyla — devralan: Yavuz Selim Kaya)

### Tamamlananlar
- Veri: sınıf başı 250, toplam 1.250 APK seçildi (`00`, seed=42); 1.246 geçerli, envanter + ABI kontrolü (`01`) ve statik öznitelikler (`02`) hazır (`data/inventory.csv`, `data/static_features.csv`).
- Dinamik altyapı (`03`, `run_vm_dynamic.sh`), parser (`04`), eğitim + ablation + SHAP (`05`), raporlar (`06`, `07`) çalışır durumda.
- Pilot koşum (Eren): 168 APK → 111 SUCCESS / 29 PARTIAL / 28 FAILED. Ham loglar devredilmediği için çıktılar `pilot_eren/` altında yalnızca referans olarak arşivlendi.

### Devirden sonra yapılan değişiklikler
- Tüm scriptlerdeki sabit `/home/hardalkavun/...` yolları ve `eren` VM kullanıcısı kaldırıldı; yollar scriptin konumundan, VM kullanıcısı `$VM_USER`/`$USER`'dan alınıyor.
- `03_dynamic_runner.py`: pilotta FAILED/PARTIAL koşumların %89'unu (57'de 51) oluşturan iki hataya karşı
  - Başlatma: monkey(LAUNCHER) → `am start -W` (main activity) → `cmd package resolve-activity` sırasıyla, her biri 15 sn PID beklemeli. Başarısızlıkta `logcat -d` → `<sha>_launchfail.txt` ve neden ayrımı (`launch_crashed`, `launch_native_lib_error`, `launch_no_activity`, `launch_no_pid`).
  - Monkey: zaman aşımı 25 → 60 sn; zaman aşımında yetim monkey süreci öldürülüyor ve kısmi olaylar sayılıyor (önceden hata sessizce yutuluyordu). Manifest'e `launch_method`, `monkey_runs_ok`, `monkey_runs_failed` sütunları eklendi.
  - `--single-slot-id` (varsayılan 90): Streamlit tek-APK analizi toplu koşumla çakışmıyor.
- `app/streamlit_app.py` + `app/pipeline.py`: Madde 6, 7 ve Öneri 1 (SHAP) — durum rozetleri, tahmin, olasılıklar, yerel SHAP, JSON rapor.
- `scripts/08_duration_study.py` + `run_vm_dynamic.sh --duration-study`: Öneri 3 (60/180/300 sn).
- `docs/ARCH_HOST_KURULUM.md`: Arch Linux host kurulumu.

### Sıradaki adımlar
1. Host kurulumu (`docs/ARCH_HOST_KURULUM.md`). `.venv` (Python 3.12, sürümler `requirements.txt`'te sabit) **kuruldu**. Eren'in modeli yeni scikit-learn ile açılmadığından pilot model bu ortamda yeniden eğitildi (`models/`, `results/`; orijinaller `pilot_eren/`).
2. ~~APK'lar~~ **Tamam:** Eren'in `raw_apks.tar.gz` arşivi `data/raw_apks/`'a açıldı; 1.250/1.250 APK SHA-256 ile envantere eşleşti, `01`/`02` tekrar gerekmez.
3. VM + izole ağ + Docker + Redroid kurulumu.
4. `run_vm_dynamic.sh --pilot` ile yeni başlatma/monkey mantığını doğrula; FAILED+PARTIAL oranı pilottaki ~%34'ün altına inmeli.
5. `run_vm_dynamic.sh --full --workers 6` (sınıf başı 250 aday ile 200 SUCCESS hedefi; Banking başarı oranı kritik).
6. `08_duration_study.py prepare` → `--duration-study` koşumu → `analyze`.
7. `04` → `05` → `06` → `07`; Streamlit panelini gerçek APK ile uçtan uca test et.
8. Final rapor ve sunum.

### Durum güncellemesi (2026-12-16 00:42)
- `redroid-analysis:11` imajı VM'de hazır (ARM köprüsü libndk + strace 6.8, duman testi geçti).
- VM `malware-isolated` ağında (192.168.120.20), internet erişimi yok (doğrulandı).
- Redroid pilotu: 15 koşum, 14 SUCCESS / 1 PARTIAL (Banking, armeabi, zero_monkey_events). Arşiv: `data/pilot_redroid/`.
- Tam koşum `--full --detach --workers 6` ile başlatıldı (VM içinde pid 50593). İzleme: `./scripts/run_vm_dynamic.sh --status`, sonuç çekme: `--pull-only`.

### Tam koşum tamamlandı (2026-12-15 11:10)
- 1153 koşum: Adware 201 / Banking 122 / Benign 201 / Riskware 200 / SMS 202 SUCCESS.
- Banking'de 103 PARTIAL (çoğu `zero_monkey_events_injected`, uygulama monkey etkileşimini engelliyor).
- `04_parse_and_merge.py` → hibrit veri seti 926 satır, 129 özellik.
- `05_train_evaluate.py` → en iyi model RandomForest (Full Hybrid): Macro-F1 0.899, accuracy 0.908, Benign false alarm 0.075. Static_Only RF Macro-F1 0.894, Dynamic_Only 0.684.
- Sıradaki: süre çalışması (08), 06/07 raporları, Streamlit uçtan uca testi, Banking PARTIAL'ları dahil etme denemesi.

### Süre çalışması + raporlar + Streamlit (2026-12-15 12:20)
- Süre çalışması: 49 SUCCESS APK, 300 sn koşum, 60/180/300 kesitleri → `results/duration_comparison.{md,csv,png}`. Syscall kapsama 60 sn %53.6, 180 sn %78.8; ağ/kabuk/evasion/hassas dosya göstergeleri 60 sn'de büyük ölçüde yakalanıyor. 180 sn seçimi gerekçelendi.
- 06/07 çalıştırıldı → `statik_analiz_sonuclari/`, `dinamik_analiz_sonuclari/`, `hibrit_model_sonuclari/`, `results/apk_security_findings.*` güncel.
- Streamlit uçtan uca test: Banking APK, statik+dinamik SUCCESS, 200 sn, tahmin Banking (0.775), eksik özellik %0. UI health OK, AppTest 0 exception.
- Çalıştırma: `VM_IP=192.168.120.20 .venv/bin/streamlit run app/streamlit_app.py`

### Makale ve sunum (2026-12-15)
- `docs/rapor/Makale_Redroid_Hibrit_Analiz.docx` (10 sayfa) ve `docs/rapor/Sunum_Redroid_Hibrit_Analiz.pptx` (17 slayt, konuşmacı notlu).
- Yeniden üretmek için: `make_figures.py` (proje .venv), `make_paper.py` / `make_slides.py` (python-docx + python-pptx gerekir).

## Hoca geri bildirimi eklemeleri (2026-12-18)
- `scripts/09_sdk_analysis.py` → `results/sdk_versions.csv`, `sdk_summary.{md,json}`: min/target/max SDK sınıf bazında. maxSdk yalnız 8 APK'da tanımlı.
- `scripts/10_dynamic_diagnostics.py` → `results/dynamic_diagnostics.{md,json}`: 5 katlı gruplu CV (statik 0,883 = hibrit 0,883; dinamik 0,692±0,052; SDK hariç statik 0,875), sınıf bazında OOF F1, davranış oranları (SMS %45 çökme, %3,5 ağ).
- Makale: Tablo 2 hiperparametreler, 7.5 SDK sürümleri (minSdk/targetSdk/maxSdk + SHAP açıklaması), 7.7 dinamik neden sınırlı. 14 sayfa.
- Sunum: 3 yeni slayt (hiperparametreler, SDK/SHAP, dinamik neden) → 20 slayt. Yeni şekiller: figs/fig_sdk.png, figs/fig_cv.png.
