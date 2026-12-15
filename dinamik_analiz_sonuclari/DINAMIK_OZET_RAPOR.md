# Dinamik Analiz Sonuçları Özeti

Bu klasörde izole KVM Ubuntu Server VM (`192.168.120.20`, dış internet ve LAN kapalı) içindeki temiz Redroid (Android 11) container'larında 180 sn koşulan APK çıktıları yer alır.

## Dosyalar
- `apk_security_findings.md`: Her APK'nın bağlandığı gerçek IP:Port, çalıştırdığı `execve` komutu, hassas dosya ve `logcat` kanıtları (**insan gözüyle okunabilir ana rapor**)
- `dinamik_ozet_sinif_bazli.csv`: Sınıflara göre başarı, `monkey`, `logcat`, `strace`, CPU/RAM ve ağ/evasion özetleri
- `dynamic_run_manifest.csv`: Çalıştırılan her APK'nın tek tek koşum karnesi (`SUCCESS`/`PARTIAL`/`FAILED`)
- `dynamic_features.csv`: Loglardan çıkarılan 53 sayısal dinamik öznitelik (`FAILED` olanlar `NaN`)
- `failed_or_partial.csv`: Eksik veya başarısız koşumların ayrı tutulduğu tablo
- `ham_loglar/`: Her APK'ya ait ham `<sha256>_logcat.txt` ve `<sha256>_strace.log` dosyalarının bulunduğu klasör kısayolu

## Koşum ve Kaynak Özeti
- Toplam denenen APK: **1153** | Durum dağılımı: `SUCCESS=926`, `PARTIAL=154`, `FAILED=73`
- Ortalama Android boot süresi: **11.57 sn** | Ortalama toplam koşum: **195.02 sn**
- Container kaynak ortalaması: CPU **%25.88** | Ortalama tepe RAM: **904.37 MB** (en yüksek: **1575.94 MB**)

## Sınıflara Göre Dinamik Karşılaştırma

| Sınıf | Denenen | SUCCESS | PARTIAL | FAILED | Ort. Monkey | Ort. Logcat | Ort. Strace | Ağ (`connect`) Yapan | Shell/Evasion Yapan |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Benign | 211 | 201 | 6 | 4 | 1220 | 492.3 | 24175 | 89 | 16 |
| Adware | 216 | 201 | 3 | 12 | 1149 | 465.6 | 13606 | 62 | 40 |
| Banking | 246 | 122 | 103 | 21 | 978 | 644.2 | 9670 | 28 | 18 |
| SMS | 230 | 202 | 17 | 11 | 1174 | 184.4 | 6737 | 7 | 0 |
| Riskware | 250 | 200 | 25 | 25 | 1182 | 1313.5 | 19329 | 106 | 49 |
