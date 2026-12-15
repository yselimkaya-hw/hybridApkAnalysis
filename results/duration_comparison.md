# Analiz Süresi Kıyaslaması (60 / 180 / 300 sn)

Her APK izole Redroid'de tek seferde 300 sn koşuldu; parser aynı logların ilk 60, 180 ve 300 sn kesitlerini ayrıştırdı. SUCCESS koşum sayısı: **49** (Benign: 11, Adware: 10, Banking: 7, SMS: 11, Riskware: 10).

| Kapsam | Metrik | 60 sn | 180 sn | 300 sn |
| :--- | :--- | ---: | ---: | ---: |
| Tümü | Syscall kapsama (300 sn'ye göre) % | 53.6 | 78.8 | 100.0 |
| Tümü | Ort. syscall sayısı | 4939.3 | 10970.5 | 16119.6 |
| Tümü | Ort. logcat satırı | 417.6 | 618.1 | 797.0 |
| Tümü | Ağ bağlantısı yapan APK % | 22.9 | 25.0 | 27.1 |
| Tümü | Ort. farklı uzak IP | 0.3 | 0.3 | 0.4 |
| Tümü | Kabuk komutu çalıştıran APK % | 4.2 | 4.2 | 4.2 |
| Tümü | Hassas dosyaya erişen APK % | 83.3 | 83.3 | 83.3 |
| Tümü | Emülatör/analiz kontrolü yapan APK % | 16.7 | 16.7 | 16.7 |
| Tümü | Reklam SDK logu üreten APK % | 20.4 | 20.4 | 20.4 |
| Tümü | SMS/telefon logu üreten APK % | 22.4 | 24.5 | 24.5 |

Sınıf bazlı ayrıntı: `duration_comparison.csv`
