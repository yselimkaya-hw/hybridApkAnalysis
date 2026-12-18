## 5 katlı gruplu CV (RF, macro-F1)

| Alt küme | Ortalama | Std | Katlar |
|---|---|---|---|
| Static_Only | 0.883 | 0.015 | 0.854, 0.894, 0.895, 0.881, 0.890 |
| Static_Only_no_SDK | 0.875 | 0.015 | 0.848, 0.878, 0.896, 0.874, 0.881 |
| Dynamic_Only | 0.692 | 0.052 | 0.711, 0.684, 0.752, 0.597, 0.715 |
| Full_Hybrid | 0.883 | 0.022 | 0.850, 0.899, 0.894, 0.864, 0.908 |
| Full_Hybrid_no_SDK | 0.881 | 0.018 | 0.851, 0.890, 0.894, 0.869, 0.900 |

## Sınıf bazında F1 (OOF)

| Sınıf | Statik | Dinamik |
|---|---|---|
| Benign | 0.932 | 0.753 |
| Adware | 0.931 | 0.693 |
| Banking | 0.72 | 0.46 |
| SMS | 0.951 | 0.786 |
| Riskware | 0.887 | 0.8 |

## Davranış görülme oranı (%)

| Davranış | Benign | Adware | Banking | SMS | Riskware |
|---|---|---|---|---|---|
| Ağ soketi açtı (inet_socket>0) | 47.8 | 31.8 | 29.5 | 3.5 | 53.0 |
| Dış IP'ye connect denedi | 44.3 | 30.8 | 23.0 | 3.5 | 53.0 |
| Shell komutu çalıştırdı | 1.0 | 1.5 | 9.8 | 0.0 | 8.5 |
| SMS/telefon logu | 7.5 | 1.5 | 13.1 | 24.8 | 38.0 |
| Overlay/erişilebilirlik logu | 8.0 | 6.0 | 6.6 | 5.9 | 5.0 |
| Fatal exception (çöktü) | 12.4 | 8.5 | 21.3 | 45.0 | 35.0 |
| SecurityException | 0.5 | 5.0 | 0.8 | 1.0 | 21.0 |
