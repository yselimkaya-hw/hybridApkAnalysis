# APK Statik ve Dinamik Güvenlik Bulguları Raporu

Toplam temiz (`SUCCESS`) analiz edilen APK sayısı: **926**

## 1. Sınıf Bazlı Özet

| Sınıf | APK | Dış Ağ Bağlantısı Yapan | Komut (`execve`) Çalıştıran | Hassas Dosya Erişimi Olan | Gömülü URL İçeren |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Benign | 201 | 90 | 10 | 192 | 196 |
| Adware | 201 | 62 | 23 | 185 | 176 |
| Banking | 122 | 28 | 12 | 81 | 76 |
| SMS | 202 | 7 | 0 | 108 | 63 |
| Riskware | 200 | 113 | 40 | 169 | 118 |

## 2. Sınıflara Göre Öne Çıkan Somut Zararlı / Uygulama Aktiviteleri

### Benign (En Aktif İlk 5 Örnek)

#### `com.zdvdev.sef` (`75bd8215c04d` | ABI: `pure-java`)
- **Koşum:** Monkey `1200` | Logcat `103` satır | Strace `25119` sistem çağrısı
- **Statik İzinler:** RECEIVE_BOOT_COMPLETED
- **Manifest Bileşenleri:** BOOT_RECEIVER (1)
- **Kodda Gömülü URL'ler:** `https://fabric.io/sign_up` | `http://plus.google.com/` | `http://www.google.com` | `https://csi.gstatic.com/csi`
- **Kodda Gömülü IP'ler:** `1.1.5.119`, `1.3.11.119`, `1.3.7.119`, `2.3.9.119`
- **Dinamik Ağ Girişimleri (`connect`):** `2001:4860:4860::8888:443` (2x)
- **Çalıştırılan Komutlar (`execve`):** `"/system/bin/su", ["su"]`; `"/apex/com.android.art/bin/sh", ["sh"]`; `"/system_ext/bin/sh", ["sh"]`; `"/system/bin/cat", ["cat", "/proc/sys/kernel/random/read_wak"...]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.zdvdev.sef/app_webview/webview_data.lock`, `/data/user/0/com.zdvdev.sef/app_webview/pref_store`, `/data/user/0/com.zdvdev.sef/app_webview/.org.chromium.Chromium.lPnNRb`, `/data/user/0/com.zdvdev.sef/cache/WebView/font_unique_name_table.pb`, `/data/user/0/com.zdvdev.sef/app_webview/Default/Preferences`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 02:01:45.096  1824  1824 W GooglePlayServicesUtil: 	at com.google.android.gms.ads.internal.util.client.a.b(Unknown Source:4)`
  - `12-15 02:01:45.096  1824  1824 W GooglePlayServicesUtil: 	at com.google.android.gms.ads.internal.client.ai.a(Unknown Source:5)`
  - `12-15 02:01:45.096  1824  1824 W GooglePlayServicesUtil: 	at com.google.android.gms.ads.j.a(Unknown Source:41)`

#### `com.fluik.OfficeJerkFree` (`c5ac438741f9` | ABI: `armeabi|armeabi-v7a`)
- **Koşum:** Monkey `1250` | Logcat `1975` satır | Strace `20826` sistem çağrısı
- **Statik İzinler:** SYSTEM_ALERT_WINDOW, READ_PHONE_STATE, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, WRITE_EXTERNAL_STORAGE
- **Kodda Gömülü URL'ler:** `http://developer.android.com/google/play-services/setup.html` | `https://code.google.com/p/android/issues/detail?id=10789` | `http://code.google.com/p/android/issues/detail?id=10789` | `https://fabric.io/sign_up`
- **Kodda Gömülü IP'ler:** `1.1.4.92`, `1.3.10.97`, `1.3.6.1`, `1.3.6.97`
- **Çalıştırılan Komutlar (`execve`):** `"/system/bin/getprop", ["getprop", "ro.product.manufacturer"]`; `"/system/bin/getprop", ["getprop", "ro.product.model"]`; `"/system/bin/getprop", ["getprop", "ro.product.cpu.abi"]`; `"/system/bin/sh", ["sh", "-c", "getprop ro.product.manufacturer"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.fluik.OfficeJerkFree/files/.Fabric/com.crashlytics.sdk.android.crashlytics-core`, `/data/user/0/com.fluik.OfficeJerkFree/files/.Fabric`, `/data/user/0/com.fluik.OfficeJerkFree/files`, `/data/user/0/com.fluik.OfficeJerkFree/shared_prefs/com.crashlytics.prefs.xml`, `/data/user/0/com.fluik.OfficeJerkFree/files/.Fabric/com.crashlytics.sdk.android.crashlytics-core/6B20D45C02B3-0001-072A-54741A59EA83BeginSession.cls_temp`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 05:47:08.774  1834  1834 E libpz   : couldn't get URLStreamHandler for: http://www.google.com`
  - `12-15 05:47:08.859  1834  1834 E TapjoyLog:TapjoyConnect: Type=SDK_ERROR;Message=Device ID is NULL`
  - `12-15 05:47:08.859  1834  1834 E TapjoyLog:TapjoyConnect: Type=SDK_ERROR;Message=Device serial number is empty or an emulator`

#### `com.maz.nrdigital` (`478bc667f3cb` | ABI: `pure-java`)
- **Koşum:** Monkey `1200` | Logcat `573` satır | Strace `24319` sistem çağrısı
- **Statik İzinler:** WRITE_EXTERNAL_STORAGE
- **Kodda Gömülü URL'ler:** `http://www.google.co.jp/search?q=` | `https://github.com/onepf/OpenIAB/blob/master/README.md` | `http://xml.evernote.com/pub/enml2.dtd` | `https://dev.twitter.com/pages/auth`
- **Kodda Gömülü IP'ler:** `1.0.0.0`, `1.3.6.1`
- **Dinamik Ağ Girişimleri (`connect`):** `2001:4860:4860::8888:443` (1x)
- **Çalıştırılan Komutlar (`execve`):** `"/product/bin/top", ["top", "-d", "1", "-n", "1"]`; `"/apex/com.android.runtime/bin/top", ["top", "-d", "1", "-n", "1"]`; `"/apex/com.android.art/bin/top", ["top", "-d", "1", "-n", "1"]`; `"/system_ext/bin/top", ["top", "-d", "1", "-n", "1"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.maz.nrdigital/shared_prefs/mp_preferences.xml`, `/data/user/0/com.maz.nrdigital/shared_prefs/mParticlePrefs.xml`, `/dev/__properties__/u:object_r:binder_cache_telephony_server_prop:s0`, `/data/user/0/com.maz.nrdigital/databases/mparticle.db-journal`, `/data/user/0/com.maz.nrdigital/databases`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 00:28:57.468  1816  1842 W ContextImpl: Implicit intents with startService are not safe: Intent { act=com.google.android.gms.analytics.service.START (has extras) } android.co`
  - `12-15 00:29:02.476  1816  1961 W GAV2    : Thread[Service Reconnect,5,main]: Service unavailable (code=1), using local store.`
  - `12-15 00:29:04.634  1816  1946 I AmazonHttpClient: java.net.UnknownHostException: Unable to resolve host "help.mazdigital.com.s3.amazonaws.com": No address associated with hostname`

#### `com.flyersoft.moonreader` (`413fd46712cd` | ABI: `armeabi|armeabi-v7a|mips|x86`)
- **Koşum:** Monkey `1250` | Logcat `115` satır | Strace `19414` sistem çağrısı
- **Statik İzinler:** READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE
- **Kodda Gömülü URL'ler:** `http://opds-spec.org/specs/opds-catalog-1-1-20110627/` | `http://169.254.169.254` | `http://baike.baidu.com/search?word=%s&ie=utf-8` | `http://dictionary.com/browse/%s`
- **Kodda Gömülü IP'ler:** `192.168.1.100`, `169.254.169.254`
- **Dinamik Ağ Girişimleri (`connect`):** `2001:4860:4860::8888:443` (2x)
- **Çalıştırılan Komutlar (`execve`):** `"/product/bin/mount", ["mount"]`; `"/apex/com.android.runtime/bin/mount", ["mount"]`; `"/apex/com.android.art/bin/mount", ["mount"]`; `"/system_ext/bin/mount", ["mount"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.flyersoft.moonreader/shared_prefs/theme_Day 1.xml`, `/data/user/0/com.flyersoft.moonreader/shared_prefs/theme_Day 2.xml`, `/data/user/0/com.flyersoft.moonreader/shared_prefs/theme_Day 3.xml`, `/data/user/0/com.flyersoft.moonreader/shared_prefs/theme_Day Theme.xml`, `/data/user/0/com.flyersoft.moonreader/shared_prefs/theme_Night 1 (True black).xml`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 00:05:36.731  1831  1831 W GooglePlayServicesUtil: 	at com.google.android.gms.ads.internal.util.client.zza.zzQ(Unknown Source:4)`
  - `12-15 00:05:36.731  1831  1831 W GooglePlayServicesUtil: 	at com.google.android.gms.ads.internal.client.zzl.zza(Unknown Source:6)`
  - `12-15 00:05:36.731  1831  1831 W GooglePlayServicesUtil: 	at com.google.android.gms.ads.internal.client.zzl.zza(Unknown Source:11)`

#### `com.prestigio.ereader` (`7662d09daab4` | ABI: `armeabi`)
- **Koşum:** Monkey `1200` | Logcat `669` satır | Strace `16006` sistem çağrısı
- **Statik İzinler:** READ_PHONE_STATE, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE, RECEIVE_BOOT_COMPLETED
- **Manifest Bileşenleri:** ACCESSIBILITY_SERVICE
- **Kodda Gömülü URL'ler:** `https://play.google.com/store/apps/details?id=com.prestigio.ereader/` | `https://developers.facebook.com/docs/sharing/android` | `http://goo.gl/8Rd3yj` | `https://developers.facebook.com/docs/android/getting-started`
- **Çalıştırılan Komutlar (`execve`):** `"/product/bin/mount", ["mount"]`; `"/apex/com.android.runtime/bin/mount", ["mount"]`; `"/apex/com.android.art/bin/mount", ["mount"]`; `"/system_ext/bin/mount", ["mount"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.prestigio.ereader/databases/google_analytics_v4.db-journal`, `/data/user/0/com.prestigio.ereader/databases`, `/storage/emulated/0`, `/data/user/0/com.prestigio.ereader/shared_prefs/com.prestigio.ereader_preferences.xml`, `/storage/emulated/0/Books/Prestigio eReader short user guide.epub`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 02:07:03.675  1828  1828 W GAv4    : AnalyticsReceiver is not registered or is disabled. Register the receiver for reliable dispatching on non-Google Play devices. See http:/`
  - `12-15 02:07:03.695  1828  1928 W GAv4    : AnalyticsService not registered in the app manifest. Hits might not be delivered reliably. See http://goo.gl/8Rd3yj for instructions.`
  - `12-15 02:07:16.233  1828  2030 W System.err: org.apache.http.conn.ConnectTimeoutException`

### Adware (En Aktif İlk 5 Örnek)

#### `cn.hongxiu.singlebook330948` (`86974f6d3c5a` | ABI: `pure-java`)
- **Koşum:** Monkey `1150` | Logcat `311` satır | Strace `14250` sistem çağrısı
- **Statik İzinler:** READ_SMS, SYSTEM_ALERT_WINDOW, READ_CONTACTS, CALL_PHONE, READ_PHONE_STATE, RECORD_AUDIO, CAMERA, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, READ_EXTERNAL_STORAGE
- **Manifest Bileşenleri:** BOOT_RECEIVER (1)
- **Kodda Gömülü URL'ler:** `http://www.admarket.mobi/ftad/apiadreq` | `http://122.225.32.34:8088/p/?` | `http://ad-count.adwo.com/dl` | `http://adserving.imMob.cn/queryad?adu=%s&uid=%s&at=1&ua=%s&sh=48&sw=320&ip=%s&mod=3&rf=2&pv=2.1&gmo=+8`
- **Kodda Gömülü IP'ler:** `10.0.0.172`, `10.0.0.200`, `122.225.32.34`
- **Dinamik Ağ Girişimleri (`connect`):** `2001:4860:4860::8888:443` (1x)
- **Çalıştırılan Komutlar (`execve`):** `"/product/bin/logcat", ["logcat", "-d", "-v", "raw", "-s", "AndroidRuntime:E", "-p", "cn.hongxiu.singlebook330948"]`; `"/apex/com.android.runtime/bin/logcat", ["logcat", "-d", "-v", "raw", "-s", "AndroidRuntime:E", "-p", "cn.hongxiu.singlebook330948"]`; `"/apex/com.android.art/bin/logcat", ["logcat", "-d", "-v", "raw", "-s", "AndroidRuntime:E", "-p", "cn.hongxiu.singlebook330948"]`; `"/system_ext/bin/logcat", ["logcat", "-d", "-v", "raw", "-s", "AndroidRuntime:E", "-p", "cn.hongxiu.singlebook330948"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/cn.hongxiu.singlebook330948/databases/comicDB1-journal`, `/data/user/0/cn.hongxiu.singlebook330948/databases`, `/data/user/0/cn.hongxiu.singlebook330948/shared_prefs/mobclick_agent_state_cn.hongxiu.singlebook330948.xml`, `/dev/__properties__/u:object_r:binder_cache_telephony_server_prop:s0`, `/proc/cpuinfo`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 03:15:03.975  1804  1920 W System.err: java.net.UnknownHostException: Unable to resolve host "pic.hongxiu.com": No address associated with hostname`
  - `12-15 03:15:03.981  1804  1920 W System.err: 	at com.android.okhttp.internal.http.RouteSelector.resetNextInetSocketAddress(RouteSelector.java:178)`
  - `12-15 03:15:03.984  1804  1920 W System.err: 	at com.android.okhttp.internal.http.StreamAllocation.findConnection(StreamAllocation.java:176)`

#### `cn.com.lw.LS_02_apple` (`c87759355023` | ABI: `pure-java`)
- **Koşum:** Monkey `1000` | Logcat `309` satır | Strace `10589` sistem çağrısı
- **Statik İzinler:** READ_PHONE_STATE, RECORD_AUDIO, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE, RECEIVE_BOOT_COMPLETED, GET_TASKS
- **Manifest Bileşenleri:** BOOT_RECEIVER (1)
- **Kodda Gömülü URL'ler:** `http://feedback.whalecloud.com/feedback` | `http://feedback.whalecloud.com/feedback/feedbacks` | `http://feedback.whalecloud.com/feedback/reply` | `http://www.umeng.co/api/check_app_update`
- **Kodda Gömülü IP'ler:** `10.0.0.172`, `10.0.0.200`
- **Dinamik Ağ Girişimleri (`connect`):** `2001:4860:4860::8888:443` (1x)
- **Çalıştırılan Komutlar (`execve`):** `"/product/bin/logcat", ["logcat", "-d", "-v", "raw", "-s", "AndroidRuntime:E", "-p", "cn.com.lw.LS_02_apple"]`; `"/apex/com.android.runtime/bin/logcat", ["logcat", "-d", "-v", "raw", "-s", "AndroidRuntime:E", "-p", "cn.com.lw.LS_02_apple"]`; `"/apex/com.android.art/bin/logcat", ["logcat", "-d", "-v", "raw", "-s", "AndroidRuntime:E", "-p", "cn.com.lw.LS_02_apple"]`; `"/system_ext/bin/logcat", ["logcat", "-d", "-v", "raw", "-s", "AndroidRuntime:E", "-p", "cn.com.lw.LS_02_apple"]`
- **Hassas Dosya Erişimleri (`openat`):** `/storage/emulated/0/Android/custom.dat`, `/data/user/0/cn.com.lw.LS_02_apple/app_webview/webview_data.lock`, `/data/user/0/cn.com.lw.LS_02_apple/shared_prefs/waterMelon.xml`, `/data/user/0/cn.com.lw.LS_02_apple/shared_prefs/WebViewChromiumPrefs.xml`, `/data/user/0/cn.com.lw.LS_02_apple/app_webview/pref_store`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 06:14:25.962  1822  1822 D APP_SDK : AppId is setted by manifest, the value is: 266b5e4485eccbc3dc224e81927c6b18`
  - `12-15 06:14:25.962  1822  1822 D APP_SDK : App_Pid is setted by manifest, the value is: gfan`
  - `12-15 06:14:25.976  1822  1822 D APP_SDK : The net is: ethernet`

#### `net.hidroid.nwypfkxne` (`3fcf12e1546a` | ABI: `armeabi`)
- **Koşum:** Monkey `1300` | Logcat `4498` satır | Strace `34813` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, READ_SMS, WRITE_SMS, RECEIVE_MMS, RECEIVE_WAP_PUSH, SYSTEM_ALERT_WINDOW, READ_CONTACTS, WRITE_CONTACTS, READ_CALL_LOG
- **Manifest Bileşenleri:** BOOT_RECEIVER (2), SMS_RECEIVER (2), ACCESSIBILITY_SERVICE
- **Kodda Gömülü URL'ler:** `http://api2.sharesdk.cn:5566/conf` | `http://api2.sharesdk.cn:5566/date` | `http://api2.sharesdk.cn:5566/log` | `http://api2.sharesdk.cn:5566/data`
- **Kodda Gömülü IP'ler:** `10.0.0.172`
- **Çalıştırılan Komutlar (`execve`):** `"/product/bin/su", ["su"]`; `"/apex/com.android.runtime/bin/su", ["su"]`; `"/apex/com.android.art/bin/su", ["su"]`; `"/system_ext/bin/su", ["su"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/net.hidroid.nwypfkxne/shared_prefs/mobclick_agent_state_net.hidroid.nwypfkxne.xml`, `/data/user/0/net.hidroid.nwypfkxne/shared_prefs/net.hidroid.nwypfkxne_preferences.xml`, `/storage/emulated/0/HiDroid_Net/HiManager/backup/shared_prefs`, `/storage/emulated/0/HiDroid_Net/HiManager/backup/databases`, `/data/user/0/net.hidroid.nwypfkxne/files/mobclick_agent_cached_net.hidroid.nwypfkxne`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 00:20:28.782  1820  1820 I System.out: net.hidroid.nwypfkxne.ui.net.NetConnect`
  - `12-15 00:20:28.782  1820  1820 I System.out: clz:class net.hidroid.nwypfkxne.ui.net.NetConnect`
  - `12-15 00:20:28.785  1820  1820 I System.out: net.hidroid.nwypfkxne.ui.net.WifiConnector`

#### `com.windrey.AnimalLink` (`82de8826ce0f` | ABI: `pure-java`)
- **Koşum:** Monkey `1100` | Logcat `426` satır | Strace `37636` sistem çağrısı
- **Statik İzinler:** READ_PHONE_STATE, WRITE_EXTERNAL_STORAGE, RECEIVE_BOOT_COMPLETED, GET_TASKS
- **Manifest Bileşenleri:** BOOT_RECEIVER (1)
- **Kodda Gömülü URL'ler:** `http://ads.wapx.cn` | `http://ads.wapx.cn/action/` | `http://ads.wapx.cn/action/user_info` | `http://app.wapx.cn`
- **Kodda Gömülü IP'ler:** `10.0.0.172`
- **Dinamik Ağ Girişimleri (`connect`):** `2001:4860:4860::8888:443` (1x)
- **Çalıştırılan Komutlar (`execve`):** `"/product/bin/logcat", ["logcat", "-c"]`; `"/apex/com.android.runtime/bin/logcat", ["logcat", "-c"]`; `"/apex/com.android.art/bin/logcat", ["logcat", "-c"]`; `"/system_ext/bin/logcat", ["logcat", "-c"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.windrey.AnimalLink/shared_prefs/mobclick_agent_state_com.windrey.AnimalLink.xml`, `/storage/emulated/0`, `/storage/emulated/0/Android/Package.dat`, `/data/user/0/com.windrey.AnimalLink/shared_prefs/PushFlag.xml`, `/data/user/0/com.windrey.AnimalLink/shared_prefs/Start_Tag.xml`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 03:07:01.627  1833  1833 I MobclickAgent: java.lang.SecurityException: WifiService: Neither user 10116 nor current process has android.permission.ACCESS_WIFI_STATE.`
  - `12-15 03:07:01.627  1833  1833 I MobclickAgent: 	at android.net.wifi.IWifiManager$Stub$Proxy.getConnectionInfo(IWifiManager.java:2305)`
  - `12-15 03:07:01.627  1833  1833 I MobclickAgent: 	at android.net.wifi.WifiManager.getConnectionInfo(WifiManager.java:2758)`

#### `cn.hongxiu.singlebook89957` (`0ac36a24aa3d` | ABI: `pure-java`)
- **Koşum:** Monkey `1250` | Logcat `212` satır | Strace `13918` sistem çağrısı
- **Statik İzinler:** READ_CONTACTS, CALL_PHONE, READ_PHONE_STATE, RECORD_AUDIO, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE, KILL_BACKGROUND_PROCESSES
- **Kodda Gömülü URL'ler:** `http://www.umeng.com` | `http://www.gstatic.com/afma/sdk-core-v40.js` | `http://a.admob.com/f0?` | `http://ad-count.adwo.com/dl`
- **Kodda Gömülü IP'ler:** `10.0.0.172`, `10.0.0.200`
- **Çalıştırılan Komutlar (`execve`):** `"/product/bin/logcat", ["logcat", "-d", "-v", "raw", "-s", "AndroidRuntime:E", "-p", "cn.hongxiu.singlebook89957"]`; `"/apex/com.android.runtime/bin/logcat", ["logcat", "-d", "-v", "raw", "-s", "AndroidRuntime:E", "-p", "cn.hongxiu.singlebook89957"]`; `"/apex/com.android.art/bin/logcat", ["logcat", "-d", "-v", "raw", "-s", "AndroidRuntime:E", "-p", "cn.hongxiu.singlebook89957"]`; `"/system_ext/bin/logcat", ["logcat", "-d", "-v", "raw", "-s", "AndroidRuntime:E", "-p", "cn.hongxiu.singlebook89957"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/cn.hongxiu.singlebook89957/databases/comicDB1-journal`, `/data/user/0/cn.hongxiu.singlebook89957/databases`, `/data/user/0/cn.hongxiu.singlebook89957/shared_prefs/mobclick_agent_state_cn.hongxiu.singlebook89957.xml`, `/dev/__properties__/u:object_r:binder_cache_telephony_server_prop:s0`, `/proc/cpuinfo`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-14 22:07:21.944  1794  1900 W System.err: java.net.UnknownHostException: Unable to resolve host "pic.hongxiu.com": No address associated with hostname`
  - `12-14 22:07:21.945  1794  1900 W System.err: 	at com.android.okhttp.internal.http.RouteSelector.resetNextInetSocketAddress(RouteSelector.java:178)`
  - `12-14 22:07:21.946  1794  1900 W System.err: 	at com.android.okhttp.internal.http.StreamAllocation.findConnection(StreamAllocation.java:176)`

### Banking (En Aktif İlk 5 Örnek)

#### `com.picotory.voicesphere` (`0c62ef3371d2` | ABI: `pure-java`)
- **Koşum:** Monkey `300` | Logcat `93` satır | Strace `12812` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, READ_SMS, WRITE_SMS, READ_CONTACTS, WRITE_CONTACTS, READ_CALL_LOG, PROCESS_OUTGOING_CALLS, CALL_PHONE, READ_PHONE_STATE
- **Manifest Bileşenleri:** BOOT_RECEIVER (2), SMS_RECEIVER (1), DEVICE_ADMIN
- **Kodda Gömülü URL'ler:** `http://www.antivirus-pro.us/downloads/list.txt`
- **Çalıştırılan Komutlar (`execve`):** `"/system/bin/stat", ["stat", "/sbin/su"]`; `"/system/bin/stat", ["stat", "/system/bin/su"]`; `"/system/bin/stat", ["stat", "/system/xbin/su"]`; `"/system/bin/stat", ["stat", "/data/local/xbin/su"]`
- **Hassas Dosya Erişimleri (`openat`):** `/dev/__properties__/u:object_r:binder_cache_telephony_server_prop:s0`, `/data/user/0/com.picotory.voicesphere/shared_prefs/1.xml`, `/data/user/0/com.picotory.voicesphere/shared_prefs/s.xml`, `/data/user/0/com.picotory.voicesphere/databases/a`, `/data/user/0/com.picotory.voicesphere/databases/a-journal`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-14 21:59:45.502  1625  1625 W System.err: java.net.UnknownHostException: Unable to resolve host "www.antivirus-pro.us": No address associated with hostname`
  - `12-14 21:59:45.507  1625  1625 W System.err: 	at com.android.okhttp.internal.http.RouteSelector.resetNextInetSocketAddress(RouteSelector.java:178)`
  - `12-14 21:59:45.513  1625  1625 W System.err: 	at com.android.okhttp.internal.http.StreamAllocation.findConnection(StreamAllocation.java:176)`

#### `com.orangeery.babbleharbor` (`427fd1c85b2d` | ABI: `pure-java`)
- **Koşum:** Monkey `50` | Logcat `88` satır | Strace `5000` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, READ_SMS, WRITE_SMS, READ_CONTACTS, WRITE_CONTACTS, READ_CALL_LOG, PROCESS_OUTGOING_CALLS, CALL_PHONE, READ_PHONE_STATE
- **Manifest Bileşenleri:** BOOT_RECEIVER (2), SMS_RECEIVER (1), DEVICE_ADMIN
- **Kodda Gömülü URL'ler:** `http://www.antivirus-pro.us/downloads/list.txt`
- **Çalıştırılan Komutlar (`execve`):** `"/system/bin/stat", ["stat", "/sbin/su"]`; `"/system/bin/stat", ["stat", "/system/bin/su"]`; `"/system/bin/stat", ["stat", "/system/xbin/su"]`; `"/system/bin/stat", ["stat", "/data/local/xbin/su"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.orangeery.babbleharbor/databases/a-journal`, `/data/user/0/com.orangeery.babbleharbor/databases`, `/data/user/0/com.orangeery.babbleharbor/app_webview/webview_data.lock`, `/data/user/0/com.orangeery.babbleharbor/app_webview/pref_store`, `/data/user/0/com.orangeery.babbleharbor/app_webview/.org.chromium.Chromium.bI4xSB`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 00:21:23.394  1819  1819 W System.err: java.net.UnknownHostException: Unable to resolve host "www.antivirus-pro.us": No address associated with hostname`
  - `12-15 00:21:23.398  1819  1819 W System.err: 	at com.android.okhttp.internal.http.RouteSelector.resetNextInetSocketAddress(RouteSelector.java:178)`
  - `12-15 00:21:23.401  1819  1819 W System.err: 	at com.android.okhttp.internal.http.StreamAllocation.findConnection(StreamAllocation.java:176)`

#### `com.venuechart.bubblehorde` (`4fec27426694` | ABI: `pure-java`)
- **Koşum:** Monkey `50` | Logcat `122` satır | Strace `5326` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, READ_SMS, WRITE_SMS, READ_CONTACTS, WRITE_CONTACTS, READ_CALL_LOG, PROCESS_OUTGOING_CALLS, CALL_PHONE, READ_PHONE_STATE
- **Manifest Bileşenleri:** BOOT_RECEIVER (2), SMS_RECEIVER (1), DEVICE_ADMIN
- **Kodda Gömülü URL'ler:** `http://www.antivirus-pro.us/downloads/list.txt`
- **Çalıştırılan Komutlar (`execve`):** `"/system/bin/stat", ["stat", "/sbin/su"]`; `"/system/bin/stat", ["stat", "/system/bin/su"]`; `"/system/bin/stat", ["stat", "/system/xbin/su"]`; `"/system/bin/stat", ["stat", "/data/local/xbin/su"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.venuechart.bubblehorde/databases/a-journal`, `/data/user/0/com.venuechart.bubblehorde/databases`, `/data/user/0/com.venuechart.bubblehorde/app_webview/webview_data.lock`, `/data/user/0/com.venuechart.bubblehorde/app_webview/pref_store`, `/data/user/0/com.venuechart.bubblehorde/app_webview/.org.chromium.Chromium.wdPNnC`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 01:01:13.063  1828  1828 W System.err: java.net.UnknownHostException: Unable to resolve host "www.antivirus-pro.us": No address associated with hostname`
  - `12-15 01:01:13.064  1828  1828 W System.err: 	at com.android.okhttp.internal.http.RouteSelector.resetNextInetSocketAddress(RouteSelector.java:178)`
  - `12-15 01:01:13.065  1828  1828 W System.err: 	at com.android.okhttp.internal.http.StreamAllocation.findConnection(StreamAllocation.java:176)`

#### `com.digismith.azugroup` (`7c16693e9979` | ABI: `pure-java`)
- **Koşum:** Monkey `150` | Logcat `90` satır | Strace `9830` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, READ_SMS, WRITE_SMS, READ_CONTACTS, WRITE_CONTACTS, READ_CALL_LOG, PROCESS_OUTGOING_CALLS, CALL_PHONE, READ_PHONE_STATE
- **Manifest Bileşenleri:** BOOT_RECEIVER (2), SMS_RECEIVER (1), DEVICE_ADMIN
- **Kodda Gömülü URL'ler:** `http://www.antivirus-pro.us/downloads/list.txt`
- **Çalıştırılan Komutlar (`execve`):** `"/system/bin/stat", ["stat", "/system/bin/su"]`; `"/system/bin/stat", ["stat", "/system/xbin/su"]`; `"/system/bin/stat", ["stat", "/data/local/xbin/su"]`; `"/system/bin/stat", ["stat", "/data/local/bin/su"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.digismith.azugroup/app_webview/webview_data.lock`, `/data/user/0/com.digismith.azugroup/app_webview/pref_store`, `/data/user/0/com.digismith.azugroup/app_webview/.org.chromium.Chromium.xVhb6E`, `/data/user/0/com.digismith.azugroup/cache/WebView/font_unique_name_table.pb`, `/data/user/0/com.digismith.azugroup/shared_prefs/WebViewChromiumPrefs.xml`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 02:59:51.291  1827  1827 W System.err: java.net.UnknownHostException: Unable to resolve host "www.antivirus-pro.us": No address associated with hostname`
  - `12-15 02:59:51.292  1827  1827 W System.err: 	at com.android.okhttp.internal.http.RouteSelector.resetNextInetSocketAddress(RouteSelector.java:178)`
  - `12-15 02:59:51.293  1827  1827 W System.err: 	at com.android.okhttp.internal.http.StreamAllocation.findConnection(StreamAllocation.java:176)`

#### `com.baidu.pay2` (`5fb15c020be4` | ABI: `pure-java`)
- **Koşum:** Monkey `1250` | Logcat `634` satır | Strace `14135` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, READ_SMS, WRITE_SMS, SYSTEM_ALERT_WINDOW, CALL_PHONE, READ_PHONE_STATE, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, WRITE_EXTERNAL_STORAGE
- **Manifest Bileşenleri:** BOOT_RECEIVER (1), SMS_RECEIVER (1)
- **Kodda Gömülü URL'ler:** `http://103.10.87.143/sy/dianxin_getThirdChargeCodeAndPayDetail_html.jsp` | `http://139.196.191.85:8080/WAP/pzjjzn/` | `http://139.196.191.85:8080/WAP/pzjjzn/index.aspx` | `http://192.168.1.100:8004/yichuwm`
- **Kodda Gömülü IP'ler:** `10.0.0.172`, `10.0.0.200`, `103.10.87.143`, `139.196.191.85`
- **Dinamik Ağ Girişimleri (`connect`):** `192.168.1.100:8004` (30x)
- **Çalıştırılan Komutlar (`execve`):** `"/product/bin/busybox", ["busybox", "ifconfig"]`; `"/apex/com.android.runtime/bin/busybox", ["busybox", "ifconfig"]`; `"/apex/com.android.art/bin/busybox", ["busybox", "ifconfig"]`; `"/system_ext/bin/busybox", ["busybox", "ifconfig"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.baidu.pay2/shared_prefs/yc.paysdk.xml`, `/data/user/0/com.baidu.pay2/shared_prefs/sdk.xml`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 01:37:27.710  1808  1867 I pay     : req:http://192.168.1.100:8004/yichuwm/pinterface/PhoneAPIAction!init?packId=9&iccid=null&canpay=true&sdkReleaseVersion=2.2&sdk_version=30`
  - `12-15 01:37:34.884  1808  1867 I pay     : rsp:err: Failed to connect to /192.168.1.100:8004`
  - `12-15 01:37:34.887  1808  1867 I pay     : req:http://192.168.1.100:8004/yichuwm/pinterface/PhoneAPIAction!SaveSDKLog`

### SMS (En Aktif İlk 5 Örnek)

#### `ngjvnpslnp.iplhmk` (`7bd9e1530c36` | ABI: `pure-java`)
- **Koşum:** Monkey `1100` | Logcat `198` satır | Strace `27669` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, READ_SMS, SYSTEM_ALERT_WINDOW, READ_PHONE_STATE, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, WRITE_EXTERNAL_STORAGE, RECEIVE_BOOT_COMPLETED
- **Manifest Bileşenleri:** BOOT_RECEIVER (1), SMS_RECEIVER (1)
- **Dinamik Ağ Girişimleri (`connect`):** `2001:4860:4860::8888:443` (1x)
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/ngjvnpslnp.iplhmk/app_webview/webview_data.lock`, `/data/user/0/ngjvnpslnp.iplhmk/app_webview/pref_store`, `/data/user/0/ngjvnpslnp.iplhmk/shared_prefs/WebViewChromiumPrefs.xml`, `/data/user/0/ngjvnpslnp.iplhmk/app_webview/.org.chromium.Chromium.2e9oqL`, `/data/user/0/ngjvnpslnp.iplhmk/cache/WebView/font_unique_name_table.pb`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 03:14:27.433  1810  1810 W System.err: Caused by: java.net.UnknownHostException: Unable to resolve host "gaagirri.com": No address associated with hostname`
  - `12-15 03:14:27.435  1810  1810 W System.err: 	at org.apache.http.impl.conn.DefaultClientConnectionOperator.openConnection(DefaultClientConnectionOperator.java:142)`
  - `12-15 03:15:37.574  1810  1810 W System.err: Caused by: java.net.UnknownHostException: Unable to resolve host "m-001.net": No address associated with hostname`

#### `ngjvnpslnp.iplhmk` (`e48230978c50` | ABI: `pure-java`)
- **Koşum:** Monkey `1150` | Logcat `207` satır | Strace `29941` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, READ_SMS, SYSTEM_ALERT_WINDOW, READ_PHONE_STATE, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, WRITE_EXTERNAL_STORAGE, RECEIVE_BOOT_COMPLETED
- **Manifest Bileşenleri:** BOOT_RECEIVER (1), SMS_RECEIVER (1)
- **Dinamik Ağ Girişimleri (`connect`):** `2001:4860:4860::8888:443` (1x)
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/ngjvnpslnp.iplhmk/app_webview/webview_data.lock`, `/data/user/0/ngjvnpslnp.iplhmk/app_webview/pref_store`, `/data/user/0/ngjvnpslnp.iplhmk/shared_prefs/WebViewChromiumPrefs.xml`, `/data/user/0/ngjvnpslnp.iplhmk/app_webview/Default/Preferences`, `/data/user/0/ngjvnpslnp.iplhmk/cache/WebView/font_unique_name_table.pb`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 07:06:08.572  1790  1790 W System.err: Caused by: java.net.UnknownHostException: Unable to resolve host "gaagirri.com": No address associated with hostname`
  - `12-15 07:06:08.573  1790  1790 W System.err: 	at org.apache.http.impl.conn.DefaultClientConnectionOperator.openConnection(DefaultClientConnectionOperator.java:142)`
  - `12-15 07:07:18.650  1790  1790 W System.err: Caused by: java.net.UnknownHostException: Unable to resolve host "m-001.net": No address associated with hostname`

#### `pmjwjd.ijtyuoo` (`1b41f7f3d25b` | ABI: `pure-java`)
- **Koşum:** Monkey `1150` | Logcat `278` satır | Strace `27639` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, READ_SMS, SYSTEM_ALERT_WINDOW, READ_CONTACTS, READ_PHONE_STATE, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, WRITE_EXTERNAL_STORAGE, RECEIVE_BOOT_COMPLETED
- **Manifest Bileşenleri:** BOOT_RECEIVER (1), SMS_RECEIVER (1)
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/pmjwjd.ijtyuoo/app_webview/webview_data.lock`, `/data/user/0/pmjwjd.ijtyuoo/app_webview/pref_store`, `/data/user/0/pmjwjd.ijtyuoo/app_webview/.org.chromium.Chromium.X8HWGN`, `/data/user/0/pmjwjd.ijtyuoo/cache/WebView/font_unique_name_table.pb`, `/data/user/0/pmjwjd.ijtyuoo/app_webview/Default/Preferences`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-14 22:54:16.775  1804  1804 W System.err: Caused by: java.net.UnknownHostException: Unable to resolve host "m-001.net": No address associated with hostname`
  - `12-14 22:54:16.776  1804  1804 W System.err: 	at org.apache.http.impl.conn.DefaultClientConnectionOperator.openConnection(DefaultClientConnectionOperator.java:142)`
  - `12-14 22:54:37.997  1804  2096 E sdman   : Sending SMS message to: 8903`

#### `yhonvqb.qaolckwnvj` (`0435ad611600` | ABI: `pure-java`)
- **Koşum:** Monkey `1150` | Logcat `75` satır | Strace `55240` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_PHONE_STATE, CAMERA, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, WRITE_EXTERNAL_STORAGE
- **Manifest Bileşenleri:** SMS_RECEIVER (1)
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/yhonvqb.qaolckwnvj/app_webview/pref_store`, `/data/user/0/yhonvqb.qaolckwnvj/app_webview/.org.chromium.Chromium.4QsKoU`, `/data/user/0/yhonvqb.qaolckwnvj/cache/WebView/font_unique_name_table.pb`, `/data/user/0/yhonvqb.qaolckwnvj/app_webview/Default/Preferences`, `/data/user/0/yhonvqb.qaolckwnvj/app_webview/Default/Web Data`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-14 21:52:15.565  1811  2051 E jlui    : sssss Sending one sms  curSms = 1, number: 5373, text: 42788951 85225616812`
  - `12-14 21:52:15.575  1811  2051 E jlui    : sssss success sending sms`
  - `12-14 21:52:15.763  1811  2051 E jlui    : ccccc Checking if another one sms can be sent:`

#### `yhonvqb.qaolckwnvj` (`0a327026a124` | ABI: `pure-java`)
- **Koşum:** Monkey `1150` | Logcat `74` satır | Strace `50323` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_PHONE_STATE, CAMERA, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, WRITE_EXTERNAL_STORAGE
- **Manifest Bileşenleri:** SMS_RECEIVER (1)
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/yhonvqb.qaolckwnvj/app_webview/webview_data.lock`, `/data/user/0/yhonvqb.qaolckwnvj/app_webview/pref_store`, `/data/user/0/yhonvqb.qaolckwnvj/app_webview/.org.chromium.Chromium.3JcXrT`, `/data/user/0/yhonvqb.qaolckwnvj/cache/WebView/font_unique_name_table.pb`, `/data/user/0/yhonvqb.qaolckwnvj/shared_prefs/WebViewChromiumPrefs.xml`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-14 22:04:10.998  1826  2048 E jlui    : sssss Sending one sms  curSms = 1, number: 5373, text: 42788901 320787443242`
  - `12-14 22:04:11.007  1826  2048 E jlui    : sssss success sending sms`
  - `12-14 22:04:11.251  1826  2048 E jlui    : ccccc Checking if another one sms can be sent:`

### Riskware (En Aktif İlk 5 Örnek)

#### `com.crh.hidgvk` (`8e9382f99cc5` | ABI: `armeabi`)
- **Koşum:** Monkey `950` | Logcat `1616` satır | Strace `16390` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, READ_SMS, WRITE_SMS, RECEIVE_MMS, SYSTEM_ALERT_WINDOW, READ_PHONE_STATE, CAMERA, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION
- **Manifest Bileşenleri:** BOOT_RECEIVER (1), SMS_RECEIVER (4)
- **Dinamik Ağ Girişimleri (`connect`):** `139.196.6.152:8080` (11x), `116.62.181.149:8088` (8x), `47.104.56.64:9321` (4x), `116.62.181.149:8080` (1x), `115.159.152.136:8090` (1x)
- **Çalıştırılan Komutlar (`execve`):** `"/product/bin/service", ["service", "list"]`; `"/apex/com.android.runtime/bin/service", ["service", "list"]`; `"/apex/com.android.art/bin/service", ["service", "list"]`; `"/system_ext/bin/service", ["service", "list"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.crh.hidgvk/files/Plugin2.apk`, `/data/user/0/com.crh.hidgvk/files/oat/Plugin2.apk.cur.prof`, `/dev/__properties__/u:object_r:binder_cache_telephony_server_prop:s0`, `/data/user/0/com.crh.hidgvk/shared_prefs/abc.xml`, `/storage/emulated/0`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 03:44:47.142  1824  1824 W System.err: java.lang.NoSuchMethodException: com.android.internal.telephony.IPhoneSubInfo$Stub$Proxy.getSubscriberId []`
  - `12-15 03:44:47.648  1824  2019 E AndroidRuntime: FATAL EXCEPTION: Thread-6`
  - `12-15 03:44:47.648  1824  2019 E AndroidRuntime: 	at com.ast.sdk.update.UpdateManager.HTTPConnectPost(UpdateManager.java:136)`

#### `com.vtj.idqdmb` (`afd17ec23409` | ABI: `armeabi`)
- **Koşum:** Monkey `1250` | Logcat `2025` satır | Strace `11406` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, READ_SMS, WRITE_SMS, RECEIVE_MMS, SYSTEM_ALERT_WINDOW, READ_PHONE_STATE, CAMERA, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION
- **Manifest Bileşenleri:** BOOT_RECEIVER (1), SMS_RECEIVER (4)
- **Dinamik Ağ Girişimleri (`connect`):** `139.196.6.152:8080` (9x), `114.215.110.10:9321` (3x), `121.41.8.87:8001` (1x), `116.62.181.149:8088` (1x), `115.159.152.136:8090` (1x)
- **Çalıştırılan Komutlar (`execve`):** `"/product/bin/cat", ["cat", "/proc/cpuinfo"]`; `"/apex/com.android.runtime/bin/cat", ["cat", "/proc/cpuinfo"]`; `"/apex/com.android.art/bin/cat", ["cat", "/proc/cpuinfo"]`; `"/system_ext/bin/cat", ["cat", "/proc/cpuinfo"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.vtj.idqdmb/app_webview/last-exit-info`, `/data/data/com.vtj.idqdmb/UserDefault.xml`, `/data/user/0/com.vtj.idqdmb/shared_prefs/Cocos2dxPrefsFile.xml`, `/data/user/0/com.vtj.idqdmb/files/mode01.dat`, `/data/user/0/com.vtj.idqdmb/files/mode02.dat`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 05:16:07.163  1835  1835 W System.err: java.lang.NoSuchMethodException: com.android.internal.telephony.IPhoneSubInfo$Stub$Proxy.getSubscriberId []`
  - `12-15 05:16:07.367  1835  1961 E AndroidRuntime: FATAL EXCEPTION: Thread-6`
  - `12-15 05:16:07.367  1835  1961 E AndroidRuntime: 	at com.ast.sdk.update.UpdateManager.HTTPConnectPost(UpdateManager.java:136)`

#### `com.wcr.isoyor` (`ce3d4b8260ea` | ABI: `armeabi`)
- **Koşum:** Monkey `1250` | Logcat `1205` satır | Strace `15835` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, READ_SMS, WRITE_SMS, RECEIVE_MMS, SYSTEM_ALERT_WINDOW, READ_PHONE_STATE, CAMERA, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION
- **Manifest Bileşenleri:** BOOT_RECEIVER (1), SMS_RECEIVER (4)
- **Dinamik Ağ Girişimleri (`connect`):** `121.199.50.100:9321` (3x), `121.41.8.87:8001` (2x), `114.215.110.10:9321` (2x), `116.62.181.149:8088` (1x), `115.159.152.136:8090` (1x)
- **Çalıştırılan Komutlar (`execve`):** `"/product/bin/cat", ["cat", "/proc/cpuinfo"]`; `"/apex/com.android.runtime/bin/cat", ["cat", "/proc/cpuinfo"]`; `"/apex/com.android.art/bin/cat", ["cat", "/proc/cpuinfo"]`; `"/system_ext/bin/cat", ["cat", "/proc/cpuinfo"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.wcr.isoyor/app_webview/last-exit-info`, `/data/data/com.wcr.isoyor/UserDefault.xml`, `/data/user/0/com.wcr.isoyor/shared_prefs/Cocos2dxPrefsFile.xml`, `/data/user/0/com.wcr.isoyor/files/mode01.dat`, `/data/user/0/com.wcr.isoyor/files/mode02.dat`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 06:24:12.002  1831  1831 W System.err: java.lang.NoSuchMethodException: com.android.internal.telephony.IPhoneSubInfo$Stub$Proxy.getSubscriberId []`
  - `12-15 06:24:12.248  1831  1956 E AndroidRuntime: FATAL EXCEPTION: Thread-6`
  - `12-15 06:24:12.248  1831  1956 E AndroidRuntime: 	at com.ast.sdk.update.UpdateManager.HTTPConnectPost(UpdateManager.java:136)`

#### `com.hec.qevsej` (`2d8fabe63515` | ABI: `armeabi`)
- **Koşum:** Monkey `1200` | Logcat `1888` satır | Strace `10652` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, READ_SMS, WRITE_SMS, RECEIVE_MMS, READ_PHONE_STATE, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE
- **Manifest Bileşenleri:** BOOT_RECEIVER (1), SMS_RECEIVER (4)
- **Dinamik Ağ Girişimleri (`connect`):** `139.196.6.152:8080` (9x), `112.124.37.167:9321` (2x), `116.62.181.149:8088` (1x), `115.159.152.136:8090` (1x), `114.215.110.10:9321` (1x)
- **Çalıştırılan Komutlar (`execve`):** `"/product/bin/cat", ["cat", "/proc/cpuinfo"]`; `"/apex/com.android.runtime/bin/cat", ["cat", "/proc/cpuinfo"]`; `"/apex/com.android.art/bin/cat", ["cat", "/proc/cpuinfo"]`; `"/system_ext/bin/cat", ["cat", "/proc/cpuinfo"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.hec.qevsej/app_webview/last-exit-info`, `/data/user/0/com.hec.qevsej/app_dex/utopay.jar`, `/data/user/0/com.hec.qevsej/files/bike/zpuWD.jar`, `/data/user/0/com.hec.qevsej/files/Plugin2.apk`, `/data/user/0/com.hec.qevsej/files/sdk.jar`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 00:08:53.162  1830  1830 W System.err: java.lang.NoSuchMethodException: com.android.internal.telephony.IPhoneSubInfo$Stub$Proxy.getSubscriberId []`
  - `12-15 00:08:53.372  1830  1963 E AndroidRuntime: FATAL EXCEPTION: Thread-6`
  - `12-15 00:08:53.372  1830  1963 E AndroidRuntime: 	at com.ast.sdk.update.UpdateManager.HTTPConnectPost(UpdateManager.java:136)`

#### `com.iqe.rnnalk` (`95e06b2eda5b` | ABI: `armeabi`)
- **Koşum:** Monkey `1250` | Logcat `1905` satır | Strace `11180` sistem çağrısı
- **Statik İzinler:** SEND_SMS, RECEIVE_SMS, READ_SMS, WRITE_SMS, RECEIVE_MMS, READ_PHONE_STATE, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE
- **Manifest Bileşenleri:** BOOT_RECEIVER (1), SMS_RECEIVER (4)
- **Dinamik Ağ Girişimleri (`connect`):** `139.196.6.152:8080` (11x), `114.215.110.10:9321` (3x), `116.62.181.149:8088` (1x), `115.159.152.136:8090` (1x), `121.199.50.100:9321` (1x)
- **Çalıştırılan Komutlar (`execve`):** `"/product/bin/cat", ["cat", "/proc/cpuinfo"]`; `"/apex/com.android.runtime/bin/cat", ["cat", "/proc/cpuinfo"]`; `"/apex/com.android.art/bin/cat", ["cat", "/proc/cpuinfo"]`; `"/system_ext/bin/cat", ["cat", "/proc/cpuinfo"]`
- **Hassas Dosya Erişimleri (`openat`):** `/data/user/0/com.iqe.rnnalk/app_webview/last-exit-info`, `/data/user/0/com.iqe.rnnalk/app_dex/utopay.jar`, `/data/user/0/com.iqe.rnnalk/files/ali/pAnDfk.jar`, `/data/user/0/com.iqe.rnnalk/files/Plugin2.apk`, `/data/user/0/com.iqe.rnnalk/files/sdk.jar`
- **Dikkat Çeken `logcat` Kayıtları:**
  - `12-15 04:11:28.141  1826  1826 W System.err: java.lang.NoSuchMethodException: com.android.internal.telephony.IPhoneSubInfo$Stub$Proxy.getSubscriberId []`
  - `12-15 04:11:28.363  1826  1959 E AndroidRuntime: FATAL EXCEPTION: Thread-6`
  - `12-15 04:11:28.363  1826  1959 E AndroidRuntime: 	at com.ast.sdk.update.UpdateManager.HTTPConnectPost(UpdateManager.java:136)`

## 3. Tüm İncelenen APK'ların Özet Tablosu

| Sınıf | SHA-256 (İlk 12) | Paket Adı | Ağ (`connect`) | Komut (`execve`) | İzin Sayısı | Gömülü URL |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| Benign | `75bd8215c04d` | `com.zdvdev.sef` | 2001:4860:4860::8888:443 | 8 | 1 | https://fabric.io/sign_up |
| Benign | `c5ac438741f9` | `com.fluik.OfficeJerkFree` | - | 8 | 5 | http://developer.android.com/google/play-serv |
| Benign | `478bc667f3cb` | `com.maz.nrdigital` | 2001:4860:4860::8888:443 | 5 | 1 | http://www.google.co.jp/search?q= |
| Benign | `413fd46712cd` | `com.flyersoft.moonreader` | 2001:4860:4860::8888:443 | 4 | 2 | http://opds-spec.org/specs/opds-catalog-1-1-2 |
| Benign | `7662d09daab4` | `com.prestigio.ereader` | - | 5 | 4 | https://play.google.com/store/apps/details?id |
| Benign | `9696db1c38f9` | `co.vine.android` | - | 4 | 9 | http://www.google.co.jp/search?q= |
| Benign | `8c60b0083802` | `com.maz.usasport` | - | 5 | 1 | http://www.google.co.jp/search?q= |
| Benign | `02d437b4fa80` | `good.android.xp.radio.Hard.Rock.music` | 2001:4860:4860::8888:443, 164.138.29.82:8014 | 0 | 1 | http://goo.gl/8Rd3yj |
| Benign | `15a5f955f69e` | `com.miniclip.eightballpool` | 8.8.8.8:53, 8.8.8.8:7 | 0 | 6 | http://googleads.g.doubleclick.net/mads/stati |
| Benign | `08cf82c61036` | `com.railyatri.in.mobile` | 2001:4860:4860::8888:443 | 0 | 13 | http://rytr.in/app |
| Benign | `1d51d705b800` | `com.fotoable.locker` | 2001:4860:4860::8888:443 | 0 | 13 | https://ad.apps.fm/MKRcs9u6sAumQX0susrl2K5px4 |
| Benign | `b0cde16327ab` | `com.garmin.android.apps.connectmobile` | 2001:4860:4860::8888:443 | 0 | 10 | https://fabric.io/sign_up |
| Benign | `1386650d58cd` | `com.g123` | 2001:4860:4860::8888:443 | 0 | 9 | http://tinyurl.com/123andr |
| Benign | `064ee998e89e` | `com.SingerKing` | 2001:4860:4860::8888:443 | 0 | 7 | http://m.vpon.com/sdk/vpadn-sdk-core-v1.js |
| Benign | `0305f3b1b1f3` | `chat.lesbiandating` | 2001:4860:4860::8888:443 | 0 | 5 | https://parse.com/help |
| Benign | `50575f5dc623` | `com.whtm.android.weather` | 2001:4860:4860::8888:443 | 0 | 5 | http://cdn.uservoice.com/stylesheets/vendor/t |
| Benign | `822a92d341a3` | `com.atistudios.italk.pl` | - | 5 | 4 | http://www.google.co.jp/search?q= |
| Benign | `8c90984d7a45` | `com.kriv.android.weather` | 2001:4860:4860::8888:443 | 0 | 5 | http://cdn.uservoice.com/stylesheets/vendor/t |
| Benign | `d0d6c79355d8` | `momdad.cute.puppy.lock.screen1` | 2001:4860:4860::8888:443 | 0 | 5 | http://goo.gl/8Rd3yj |
| Benign | `273a521ac39f` | `net.languagecourse.vt.sk` | 2001:4860:4860::8888:443 | 0 | 4 | http://goo.gl/8Rd3yj |
| Benign | `280263f41279` | `com.timehop` | 2001:4860:4860::8888:443 | 0 | 4 | http://tools.android.com/tech-docs/new-build- |
| Benign | `51c275dfacb4` | `com.exmaple.starcamera` | 2001:4860:4860::8888:443 | 0 | 4 | http://goo.gl/8Rd3yj |
| Benign | `6bdc0ce90900` | `ru.litres.android` | 2001:4860:4860::8888:443 | 0 | 4 | http://www.gribuser.ru/xml/fictionbook/2.0/ma |
| Benign | `6d293bf34573` | `com.wte.view` | 2001:4860:4860::8888:443 | 0 | 4 | http://goo.gl/8Rd3yj |
| Benign | `9ae89891b098` | `in.playsimple.word_up` | 2001:4860:4860::8888:443 | 0 | 4 | https://developers.facebook.com/docs/sharing/ |
| Benign | `9e7b4e5e1c74` | `net.languagecourse.vt.it` | 2001:4860:4860::8888:443 | 0 | 4 | http://goo.gl/8Rd3yj |
| Benign | `1cbc241dc0f1` | `com.ratgamer2406.heroeess` | 2001:4860:4860::8888:443 | 0 | 3 | http://goo.gl/8Rd3yj |
| Benign | `3c2233e31558` | `com.fourtechnologies.mynetdiary.ad` | 2001:4860:4860::8888:443 | 0 | 3 | http://goo.gl/8Rd3yj |
| Benign | `5484623d2ab5` | `se.aftonbladet.start` | 2001:4860:4860::8888:443 | 0 | 6 | http://developers.facebook.com/docs/reference |
| Benign | `56c2736d708d` | `english.grammar.test.app` | 2001:4860:4860::8888:443 | 0 | 3 | http://goo.gl/8Rd3yj |
| Benign | `662655445d05` | `com.sharper.yoga` | 2001:4860:4860::8888:443 | 0 | 3 | https://play.google.com/store/apps/details?id |
| Benign | `1298b46af9a5` | `com.vicplay.loveglobe` | 2001:4860:4860::8888:443 | 0 | 2 | http://media.admob.com/sdk-core-v40.js |
| Benign | `4786e48ef30e` | `com.gna.cad` | 2001:4860:4860::8888:443 | 0 | 2 | http://schemas.google.com/g/2005 |
| Benign | `59b984d0f663` | `com.cecropia.violintools` | 2001:4860:4860::8888:443 | 0 | 2 | http://plus.google.com/ |
| Benign | `8543064d3bb1` | `com.lyrebirdstudio.colorizer.lite` | 2001:4860:4860::8888:443 | 0 | 2 | https://play.google.com/store/apps/details?id |
| Benign | `88d3b9636204` | `com.bleacherreport.android.teamstream` | 2001:4860:4860::8888:443 | 0 | 2 | http://ble.ac/teamstream- |
| Benign | `9444a07a3a96` | `com.als.usagetimelines` | 2001:4860:4860::8888:443 | 0 | 2 | http://play.google.com/store/ |
| Benign | `9a2cd39d2148` | `co.pamobile.yugioh.cardmaker` | 2001:4860:4860::8888:443 | 0 | 2 | http://plus.google.com/ |
| Benign | `9db1497a68fa` | `com.lucagrillo.ImageGlitcher` | 2001:4860:4860::8888:443 | 0 | 2 | http://goo.gl/8Rd3yj |
| Benign | `a2eb7c14aeb6` | `com.abaenglish.videoclass` | 2001:4860:4860::8888:443 | 0 | 2 | https://realm.io/docs/java/latest/#rxjava |
| Benign | `ad37cbfdab7f` | `com.pipcamera.activity` | 2001:4860:4860::8888:443 | 0 | 2 | http://goo.gl/8Rd3yj |
| Benign | `cbc2278fe9c9` | `com.ValentinePhotoFramesmmhd` | 2001:4860:4860::8888:443 | 0 | 2 | http://%s:%d/%s |
| Benign | `14f2e0ca8fb3` | `com.mttnow.android.latam.lan.production` | 2001:4860:4860::8888:443 | 0 | 1 | http://goo.gl/8Rd3yj |
| Benign | `19b6299f7f4f` | `com.bjoernbartels.fourplus` | 2001:4860:4860::8888:443 | 0 | 1 | https://www.chartboost.com/support/sdk_downlo |
| Benign | `4f1ddb257c33` | `com.radio.fmradio` | 2001:4860:4860::8888:443 | 0 | 1 | http://goo.gl/8Rd3yj |
| Benign | `6e82c2fcf6ce` | `jp.sblo.pandora.jota.plus` | 2001:4860:4860::8888:443 | 0 | 1 | http://goo.gl/8Rd3yj |
| Benign | `790a002a06c1` | `com.MegaMemeProductions.MEMESoundBoard` | 2001:4860:4860::8888:443 | 0 | 1 | http://goo.gl/8Rd3yj |
| Benign | `7ac8358f1276` | `com.house.noranuko.mediarescanner` | 2001:4860:4860::8888:443 | 0 | 1 | http://noranuk0.a.la9.jp/android/media_re_sca |
| Benign | `89a1f681b76c` | `com.hongoapps.imgkawaii` | 2001:4860:4860::8888:443 | 0 | 1 | http://imageneschidas.click/ |
| Benign | `9a88b942f74d` | `com.lyrebirdstudio.instasquare` | 2001:4860:4860::8888:443 | 0 | 1 | https://play.google.com/store/apps/details?id |
| Benign | `9e61e8e4063c` | `com.thegalz.hintswhosyourdaddy` | 2001:4860:4860::8888:443 | 0 | 1 | http://goo.gl/naFqQk |
| Benign | `a33a0fa8e41b` | `com.contextlogic.wishlocal` | 2001:4860:4860::8888:443 | 0 | 7 | http://developers.facebook.com/docs/reference |
| Benign | `b143276e6082` | `net.dotpicko.dotpict` | 2001:4860:4860::8888:443 | 0 | 1 | http://goo.gl/8Rd3yj |
| Benign | `b1868871b655` | `net.andromo.dev58853.app253625` | 2001:4860:4860::8888:443 | 0 | 1 | http://www.andromo.com/profiles/lawrence72117 |
| Benign | `d20fe5c82190` | `com.linkedin.android` | 2001:4860:4860::8888:53 | 0 | 4 | https://www.slideshare.net/slideshow/embed_co |
| Benign | `2e3429a5f432` | `mic.game.extremetrickshot` | 2001:4860:4860::8888:443 | 0 | 0 | http://plus.google.com/ |
| Benign | `539ad3b8dc1b` | `com.gamma.bubblelevel` | 2001:4860:4860::8888:443 | 0 | 0 | http://goo.gl/8Rd3yj |
| Benign | `80b95592157e` | `com.easy.currency.extra.androary` | 2001:4860:4860::8888:443 | 0 | 0 | http://goo.gl/8Rd3yj |
| Benign | `850077669817` | `app.com.binauralbeatsapp.com.binauralbeats` | 2001:4860:4860::8888:443 | 0 | 0 | http://goo.gl/8Rd3yj |
| Benign | `9455a8cf31ba` | `com.WhoVisitedMyFacebook.app` | 2001:4860:4860::8888:443 | 0 | 0 | https://developers.facebook.com/docs/sharing/ |
| Benign | `9686237a3a4e` | `com.mobileanarchy.dividendsdashboard` | 2001:4860:4860::8888:443 | 0 | 0 | http://goo.gl/8Rd3yj |
| Benign | `a153197d41eb` | `com.minionrush.DespicableMe.RushMinionsefinc` | 2001:4860:4860::8888:443 | 0 | 0 | http://plus.google.com/ |
| Benign | `d4c3a66a0627` | `com.budakko.electricscreen` | 2001:4860:4860::8888:443 | 0 | 0 | http://goo.gl/8Rd3yj |
| Benign | `584de4b65fdb` | `com.piriform.ccleaner` | - | 0 | 11 | http://goo.gl/8Rd3yj |
| Benign | `68966dbaf635` | `com.texty.sms` | - | 0 | 11 | http://mightytext.net/beta |
| Benign | `56acbe4f9c59` | `xyz.studiox.pixels` | 2001:4860:4860::8888:443 | 0 | 1 | http://goo.gl/8Rd3yj |
| Benign | `8cce74702d17` | `com.abc.overcraft` | 2001:4860:4860::8888:443 | 0 | 1 | http://goo.gl/8Rd3yj |
| Benign | `349260b805cb` | `com.tippydeveloper.guideforhappywheels` | 2001:4860:4860::8888:443 | 0 | 0 | http://plus.google.com/ |
| Benign | `361dc556e019` | `com.eyefi.android.mobi` | - | 0 | 9 | http://www.topografix.com/GPX/1/1 |
| Benign | `3fa70ff72485` | `com.faadooengineers.free_basicelectronicsengineering` | 2001:4860:4860::8888:443 | 0 | 3 | https://play.google.com/store/apps/details?id |
| Benign | `591d1c5d4ec3` | `com.clean.security.memory.booster.battery` | - | 0 | 9 | https://fabric.io/sign_up |
| Benign | `665946f55f97` | `com.to.optimizer` | - | 0 | 9 | https://developers.facebook.com/docs/sharing/ |
| Benign | `20bccc4dc678` | `ru.gaylesbian.yusecrets` | 2001:4860:4860::8888:443 | 0 | 8 | https://developers.facebook.com/docs/sharing/ |
| Benign | `2e1f30025434` | `com.invoice2go.invoice2goplus` | - | 0 | 8 | http://schemas.xmlsoap.org/soap/envelope/ |
| Benign | `5f1cef72e01d` | `com.progexpert.tmc` | 2001:4860:4860::8888:443 | 1 | 1 | http://developers.facebook.com/docs/reference |
| Benign | `0380c2fc780f` | `com.hi5.app` | - | 0 | 7 | https://api.sandbox.paypal.com/v1/vault/credi |
| Benign | `22f073dd2419` | `be.basecompany.base.mybase` | - | 0 | 7 | http://developers.facebook.com/docs/reference |
| Benign | `a51ef05c49a9` | `com.gpsmycity.android.u22` | - | 0 | 7 | http://www.google.co.jp/search?q= |
| Benign | `ca18b05443ee` | `com.who.viewed_my_fbook_profile` | 2001:4860:4860::8888:443 | 0 | 4 | https://developers.facebook.com/docs/sharing/ |
| Benign | `dcbe490a86bc` | `com.antakiojuice.fremleckatapp` | 2001:4860:4860::8888:443 | 0 | 4 | http://host/path |
| Benign | `0fcdcf873e2b` | `com.ilixa.ebp` | - | 1 | 2 | http://goo.gl/8Rd3yj |
| Benign | `3a6983e872ed` | `com.tranzmate` | - | 0 | 6 | https://developers.facebook.com/docs/sharing/ |
| Benign | `3f6648d47aa6` | `com.bendigi.Mortgage` | - | 0 | 6 | https://parse.com/help |
| Benign | `620e782c24fd` | `au.com.penguinapps.android.babyphone` | 2001:4860:4860::8888:443 | 0 | 3 | http://goo.gl/naFqQk |
| Benign | `b38c10397eff` | `com.zoho.expense` | 2001:4860:4860::8888:443 | 0 | 3 | http://goo.gl/8Rd3yj |
| Benign | `cb7a9a335020` | `com.microphone.earspy` | 2001:4860:4860::8888:443 | 0 | 3 | http://developer.android.com/google/play-serv |
| Benign | `037957846522` | `com.dawanda.shopping` | 2001:4860:4860::8888:443 | 0 | 2 | https://developers.facebook.com/docs/sharing/ |
| Benign | `20dc0eb73cde` | `com.northghost.touchvpn` | - | 0 | 5 | http://logback.qos.ch/codes.html#socket_no_ho |
| Benign | `3cc4dc1f1443` | `com.namshi.android` | - | 0 | 5 | http://goo.gl/8Rd3yj |
| Benign | `83a0ccd1cf36` | `com.zoosk.zoosk` | - | 0 | 5 | http://svcs.paypal.com/mobile/adapter/types/p |
| Benign | `8ca2e7096401` | `comm.cchong.BloodAssistant` | - | 0 | 5 | http://121.8.233.43:6012/download/1.crl |
| Benign | `ba09c4b44995` | `com.faadooengineers.free_ae` | 2001:4860:4860::8888:443 | 0 | 2 | https://play.google.com/store/apps/details?id |
| Benign | `c422bd232f45` | `com.zeryainc.photoeditmirror` | 2001:4860:4860::8888:443 | 0 | 2 | http://goo.gl/naFqQk |
| Benign | `c978f6841380` | `com.conard.nerosinfernoslots` | - | 0 | 5 | http://developers.google.com/games/services/a |
| Benign | `565d1a103c46` | `com.elearning.learnenglish` | 2001:4860:4860::8888:443 | 0 | 1 | http://goo.gl/naFqQk |
| Benign | `607a281824ee` | `com.subsplash.thechurchapp.journeyraleigh` | - | 0 | 4 | http://%s.subsplash.com/apps/%s/setup?device= |
| Benign | `82e4a498ecce` | `com.bookpalcomics.secretlove` | - | 0 | 4 | http://goo.gl/8Rd3yj |
| Benign | `8d647ab030cc` | `com.clicklab.nature.photo.frame` | 2001:4860:4860::8888:443 | 0 | 4 | http://goo.gl/8Rd3yj |
| Benign | `9dc4673e21f5` | `com.vent` | - | 0 | 4 | http://goo.gl/8Rd3yj |
| Benign | `b7397039b436` | `fr.redshift.nrj` | - | 0 | 7 | https://developers.facebook.com/docs/sharing/ |
| Benign | `118c87b2282d` | `com.softwego.lockscreen` | 2001:4860:4860::8888:443 | 0 | 3 | http://plus.google.com/ |
| Benign | `4271895d4021` | `com.baloota.dumpster` | - | 0 | 3 | http://logback.qos.ch/codes.html#socket_no_ho |
| Benign | `46686d5365d2` | `com.internetprojects.greekmythology` | 2001:4860:4860::8888:443 | 0 | 0 | http://goo.gl/8Rd3yj |
| Benign | `4ce4d9ce2e45` | `TW.App.Che` | - | 0 | 3 | http://www.facebook.com/ikarifans/ |
| Benign | `5f87107d492f` | `nl.sanomamedia.android.nu` | - | 0 | 3 | https://developers.facebook.com/docs/sharing/ |
| Benign | `a0283fc12743` | `com.collectorz.javamobile.android.movies` | - | 0 | 3 | http://connect.collectorz.com/eula |
| Benign | `c24ebf226f08` | `com.tbig.playerprotrial` | - | 0 | 6 | http://www.apple.com/DTDs/PropertyList-1.0.dt |
| Benign | `c5385e11be4d` | `com.freerange360.mpp.GOAL` | - | 0 | 3 | http://admarvel.s3.amazonaws.com/btn_bg_trns. |
| Benign | `034c8a90930c` | `com.projeto.learnsing` | - | 0 | 2 | http://host/path |
| Benign | `17409dadbe8c` | `com.asos.app` | - | 0 | 2 | http://cdn.gigya.com/JS/gigya.js?apikey=%s |
| Benign | `34c5986394e4` | `be.persgroep.android.news.mobilead` | - | 0 | 2 | http://goo.gl/8Rd3yj |
| Benign | `47627b04c1ae` | `com.lemonde.androidapp` | - | 0 | 2 | http://cdn.uservoice.com/stylesheets/vendor/t |
| Benign | `48ab8d58d38f` | `dk.alxb.evedroid` | - | 0 | 2 | http://bit.ly/1UlYfrA |
| Benign | `51b30fd77fba` | `com.racechrono.app` | - | 0 | 5 | http://www.racechrono.com/ |
| Benign | `6c5f9e516d3f` | `memorycontroller.games.petrov.memorycontroller` | - | 0 | 5 | https://z.moatads.com/ |
| Benign | `83549c214660` | `ru.crazybit.experiment` | - | 0 | 2 | http://www.youtube.com/embed/ |
| Benign | `94054b55462f` | `uk.gov.cityoflondon.visitortrail` | 2001:4860:4860::8888:443 | 0 | 5 | - |
| Benign | `a910cc65623d` | `com.piksoft.turboscan.free` | - | 0 | 2 | http://goo.gl/8Rd3yj |
| Benign | `0fc1972d048f` | `com.puissantapps.bugsmasher.free` | 2001:4860:4860::8888:443 | 0 | 1 | https://fabric.io/sign_up |
| Benign | `2b7e6aafe3dc` | `com.valvesoftware.android.steam.community` | 2001:4860:4860::8888:443 | 0 | 1 | http://api-beta.steampowered.com:80 |
| Benign | `518971f7f3b0` | `com.apartments.mobile.android` | - | 0 | 7 | http://www.walkscore.com/ |
| Benign | `73ea989ae16b` | `com.nbaimd.gametime.nba2011` | - | 0 | 4 | https://developers.facebook.com/docs/sharing/ |
| Benign | `7caf7615d6c1` | `com.windyty.android` | - | 0 | 1 | http://goo.gl/naFqQk |
| Benign | `cc15aaad51d8` | `com.signaltalk.mji` | - | 0 | 1 | http://goo.gl/naFqQk |
| Benign | `02da49f8da8b` | `com.aff.index.main` | - | 0 | 3 | http://index.hu/mindekozben |
| Benign | `42de3e55e8f0` | `com.tappple.followersplus` | 2001:4860:4860::8888:443 | 0 | 3 | https://fabric.io/sign_up |
| Benign | `a16ee804077e` | `com.kidsapps.xylophonekids` | 2001:4860:4860::8888:443 | 0 | 0 | http://goo.gl/naFqQk |
| Benign | `bf2737152636` | `air.com.zyncstudio.BabiesWithNanny` | 2001:4860:4860::8888:443 | 0 | 0 | http://airdownload2.adobe.com/air? |
| Benign | `d80c5bb5afb1` | `com.hssn.anatomyfree` | 2001:4860:4860::8888:443 | 0 | 0 | http://schema.org/Thing |
| Benign | `26ba4b0f8bc9` | `com.monster.android.Views` | - | 0 | 2 | http://developers.facebook.com/docs/reference |
| Benign | `80dbfd520c90` | `com.ubercab.driver` | - | 0 | 11 | https://partners.uber.com/rewards |
| Benign | `b820a272c70c` | `digifit.virtuagym.client.android` | - | 0 | 5 | https://developers.facebook.com/docs/sharing/ |
| Benign | `2f9d2a23fdb6` | `com.jimdo` | - | 0 | 1 | http://goo.gl/8Rd3yj |
| Benign | `40ba0da89718` | `com.loopnet.android` | - | 0 | 5 | http://goo.gl/8Rd3yj |
| Benign | `531f3da80e0a` | `com.rovio.angrybirdsfriends` | 8.8.8.8:53 | 0 | 1 | http://developers.google.com/games/services/a |
| Benign | `53fecd8bf051` | `com.aqreadd.lw.valentines.gle.lite` | 2001:4860:4860::8888:443 | 0 | 1 | http://www.amazon.com/gp/mas/dl/android?p= |
| Benign | `a3c9f9d8c8ba` | `it.mm.android.relaxrain` | 2001:4860:4860::8888:443 | 0 | 1 | http://www.amazon.com/gp/mas/dl/android?p= |
| Benign | `d8d65bbe4942` | `com.locstrwhsmithsd` | 2001:4860:4860::8888:443 | 0 | 1 | https://parse.com/help |
| Benign | `64d92bd82245` | `com.dev.maqs.guideforpokemongo` | 2001:4860:4860::8888:443 | 0 | 0 | http://plus.google.com/ |
| Benign | `9b539f9a7985` | `com.androidwasabi.app.xray` | 2001:4860:4860::8888:443 | 0 | 0 | http://10.0.2.2 |
| Benign | `d4c751d3628a` | `com.ilikedroid.RouletteCalculator` | 2001:4860:4860::8888:443 | 0 | 0 | http://ads.eurogrand.com/redirect.aspx?pid=19 |
| Benign | `5d362f167a2a` | `com.ikdong.weight` | - | 0 | 2 | http://goo.gl/8Rd3yj |
| Benign | `7c7c0c441cbf` | `com.excelatlife.panic` | - | 0 | 2 | https://market.android.com/details?id= |
| Benign | `ab5584470acc` | `com.sega.kingdomconquestii` | - | 0 | 2 | https://api-pnote.noahapps.jp/ |
| Benign | `3dca399b881a` | `com.clusor.ice` | - | 0 | 10 | http://developers.facebook.com/docs/reference |
| Benign | `77badec5c234` | `com.htsu.hsbcpersonalbanking` | - | 0 | 10 | http://developer.android.com/guide/topics/man |
| Benign | `bb8ac989a4f8` | `baby.com.DisneyCarToys` | - | 0 | 1 | http://play.google.com/store/apps/details |
| Benign | `35156319a5bc` | `cz.aponia.bor3.offlinemaps` | - | 0 | 6 | http://goo.gl/8Rd3yj |
| Benign | `38bebda4ef6e` | `ca.dominospizza` | - | 0 | 6 | http://goo.gl/8Rd3yj |
| Benign | `75fab6133db3` | `br.com.easytaxi` | - | 0 | 3 | http://www.slf4j.org/codes.html#substituteLog |
| Benign | `a885932f8876` | `com.mathletics.android.samsung` | - | 0 | 0 | http://airdownload2.adobe.com/air? |
| Benign | `4f1775a55e4f` | `ru.mail.cloud` | - | 0 | 2 | https://cloud.mail.ru/LA/mobile |
| Benign | `8cc810f93c1e` | `co.id.haji.guide` | - | 0 | 4 | http://goo.gl/8Rd3yj |
| Benign | `b7615f2ba887` | `com.curiosity.curiositystream` | - | 0 | 2 | https://goo.gl/NAOOOI |
| Benign | `168dacedd5fd` | `com.keepsoft.homebuh.lite` | - | 0 | 1 | http://goo.gl/8Rd3yj |
| Benign | `1b68cf4d5f3c` | `com.myhero.fh` | - | 0 | 4 | http://admin.quickblox.com/apps/ |
| Benign | `954c45fa3810` | `com.appxy.pocketexpense` | - | 0 | 4 | https://parse.com/help |
| Benign | `cc0f85bade8a` | `com.districttaco.districttaco.android.app` | - | 0 | 4 | http://data.altbeacon.org/android-distance.js |
| Benign | `b9fac4c6fee1` | `com.vizmanga.android` | - | 0 | 3 | https://www.vizmanga.com/profiles/ |
| Benign | `c84afd538a20` | `com.cekirdekbilgisayar.whatsprofile` | - | 0 | 2 | http://play.google.com/store/apps/details?id= |
| Benign | `5e849f755447` | `com.ikmultimediaus.android.ezvoice` | - | 0 | 5 | http://loopj.com/android-async-http |
| Benign | `2683e7a9ea8c` | `com.wilysis.cellinfolite` | - | 0 | 4 | http://wilysis.com/networkcellinfo |
| Benign | `77ef99cf2f24` | `ak.alizandro.smartaudiobookplayer` | - | 0 | 1 | http://plus.google.com/ |
| Benign | `9ce9ac352815` | `com.dynamikinformatik.guidam` | - | 0 | 5 | http://guidam.fr/ |
| Benign | `85894a8d9624` | `org.rtribe.rtribe` | - | 0 | 3 | https://parse.com/help |
| Benign | `cd7d6f00b2af` | `com.issuu.android.app` | - | 0 | 0 | https://code.google.com/p/android/issues/deta |
| Benign | `a0195d238354` | `com.shipping.tribune` | - | 0 | 1 | https://parse.com/help |
| Benign | `a07b5ed9d472` | `com.expressvpn.vpn` | - | 0 | 1 | http://plus.google.com/ |
| Benign | `99ed25894c6c` | `edu.hkdi.dilwlcalendar` | - | 0 | 0 | http://goo.gl/forms/kTWidQIhEX |
| Benign | `af022ed2ff36` | `mx.cellforce.store` | - | 0 | 5 | http://goo.gl/8Rd3yj |
| Benign | `876404a945d8` | `com.xw.lwallpaper.lifetimelove` | - | 0 | 4 | http://goo.gl/8Rd3yj |
| Benign | `2112bb873992` | `de.swm.mvgfahrinfo.muenchen` | - | 0 | 2 | http://docs.google.com/gview?embedded=true&ur |
| Benign | `466e5211adf4` | `com.igg.android.lordsmobile` | - | 0 | 2 | https://developers.facebook.com/docs/sharing/ |
| Benign | `299f26bf3546` | `com.jbbmobile.jbbfieldcloud` | - | 0 | 4 | http://maps.google.com/maps? |
| Benign | `812ee6d30d28` | `edu.calpoly.android.SloBusMapper` | - | 0 | 3 | http://www.google.co.jp/search?q= |
| Benign | `d67e0be6b20e` | `com.mc2techservices.pccb` | - | 0 | 0 | http://goo.gl/8Rd3yj |
| Benign | `43ebfcd5697f` | `com.practecol.guardzilla2` | - | 0 | 8 | http://172.16.0.27:8080/api/ |
| Benign | `265807d535be` | `bpst.met.sharinganlockscreen` | - | 0 | 5 | - |
| Benign | `8812b1c2fc05` | `com.urbandroid.lux` | - | 0 | 4 | https://play.google.com/store/apps/details?id |
| Benign | `327ed7148ef9` | `com.palachote.seven.seven` | - | 0 | 3 | http://palachote.com/android/app_search_bcd.p |
| Benign | `14dfb6528eff` | `org.myklos.inote` | - | 0 | 9 | http://autodiscover |
| Benign | `1efb9c8a645f` | `com.symplicity.careers` | - | 0 | 4 | https://parse.com/help |
| Benign | `277c63d53a98` | `net.recollect.halifax` | - | 0 | 2 | http://goo.gl/8Rd3yj |
| Benign | `b08330494dbf` | `com.pleco.chinesesystem` | - | 0 | 5 | http://schemas.xmlsoap.org/soap/envelope/ |
| Benign | `05b21894e5ae` | `com.shvagerfm.Breast` | - | 0 | 1 | http://googleads.g.doubleclick.net/mads/stati |
| Benign | `a06b5f385e31` | `come.interracialmatch` | - | 0 | 7 | http://jabber.org/protocol/compress |
| Benign | `096eab69059e` | `browser.flowers2` | - | 0 | 1 | http://goo.gl/8Rd3yj |
| Benign | `836f043f7547` | `com.waterousco.techtool` | - | 0 | 0 | - |
| Benign | `45aee2786bf7` | `com.tregware.radar` | - | 0 | 4 | http://goo.gl/8Rd3yj |
| Benign | `22062dc85681` | `com.pacificalabs.pacifica` | - | 0 | 5 | http://plus.google.com/ |
| Benign | `b896e393cc17` | `mobi.mgeek.DolphinTranslate` | - | 0 | 1 | http://acn.belugaboost.com |
| Benign | `54503a56d1d7` | `com.khalsa.naanakchatasaal` | - | 0 | 2 | http://srigurunanak.org/ |
| Benign | `c542a465f85a` | `com.aoemoji.keyboard` | - | 0 | 3 | http://alog.umeng.com/app_logs |
| Benign | `da201b7db392` | `de.aktiwir.aktibmi` | - | 0 | 2 | http://goo.gl/8Rd3yj |
| Benign | `578363c81d9b` | `com.nove` | - | 0 | 2 | https://developers.facebook.com/docs/sharing/ |
| Benign | `bc52c80e3798` | `com.wizer.newton.demo` | - | 0 | 1 | - |
| Benign | `c3771c838026` | `com.google.android.apps.authenticator2` | - | 0 | 1 | http://plus.google.com/ |
| Benign | `322051e290a8` | `com.eAlimTech.PTIMES` | - | 0 | 4 | http://vrad100.com/api |
| Benign | `db8980d0a11c` | `abcmeasurecorp.com.measureit` | - | 0 | 0 | - |
| Benign | `84f59fdc78b9` | `com.iwaredesigns.mygolf3d` | - | 0 | 3 | http://goo.gl/8Rd3yj |
| Benign | `7b20c79a52f9` | `com.phonegap.dominos` | - | 0 | 1 | http://goo.gl/naFqQk |
| Adware | `86974f6d3c5a` | `cn.hongxiu.singlebook330948` | 2001:4860:4860::8888:443 | 8 | 14 | http://www.admarket.mobi/ftad/apiadreq |
| Adware | `c87759355023` | `cn.com.lw.LS_02_apple` | 2001:4860:4860::8888:443 | 8 | 8 | http://feedback.whalecloud.com/feedback |
| Adware | `3fcf12e1546a` | `net.hidroid.nwypfkxne` | - | 8 | 18 | http://api2.sharesdk.cn:5566/conf |
| Adware | `82de8826ce0f` | `com.windrey.AnimalLink` | 2001:4860:4860::8888:443 | 8 | 4 | http://ads.wapx.cn |
| Adware | `0ac36a24aa3d` | `cn.hongxiu.singlebook89957` | - | 8 | 9 | http://www.umeng.com |
| Adware | `81065dd71e8e` | `cn.hongxiu.singlebook79504` | - | 8 | 9 | http://www.umeng.com |
| Adware | `603edcfee4c8` | `com.whzy.gps.search.name` | 110.76.46.77:80 | 8 | 7 | http://www.gstatic.com/afma/sdk-core-v40.js |
| Adware | `7a064f5aa344` | `com.windrey.AnimalLink` | - | 8 | 4 | http://app.wapx.cn/action/connect/active? |
| Adware | `97a1d6020fa2` | `zsj.android.systemappremover` | - | 8 | 4 | http://wap.casee.cn/mo/SiteAd.ad?b=1&m=&s= |
| Adware | `48a6f8b8d523` | `com.shere.assistivetouch` | - | 8 | 7 | http://file.bmob.cn |
| Adware | `2dba11d4fd4f` | `net.hidroid.privacy` | - | 8 | 13 | http://www.umeng.com |
| Adware | `99620982cc79` | `com.icecoldapps.ushxnridjxmrodkcqtofk` | - | 5 | 6 | http://www.imageshack.us/upload_api.php |
| Adware | `320fe7a92bc6` | `newgame.xmlbx2016` | 218.245.1.198:8060 | 2 | 9 | http://120.25.132.133 |
| Adware | `5fa4fcdc53b5` | `com.wy.screensaver.aqgys1` | 219.234.85.219:80, 211.151.121.41:80 | 0 | 12 | http://www.mumayi.com |
| Adware | `8051668dc4b6` | `com.androidbox.g9lwkdxfcnadm` | - | 5 | 4 | http://www.gstatic.com/afma/sdk-core-v40.js |
| Adware | `d5ea9261bf0c` | `com.speed.player.seemovie.coco` | 2001:4860:4860::8888:443, 100.42.236.40:80 | 0 | 3 | http://d.91.com/ |
| Adware | `2a6191260385` | `com.mm.plugins.contactsprotect.phoneintercept1` | - | 2 | 12 | http://www.gstatic.com/afma/sdk-core-v40.js |
| Adware | `3114042c9e75` | `xx.oo.qqss` | 2001:4860:4860::8888:443 | 0 | 10 | http://cdv_exec/ |
| Adware | `01adc0c41582` | `com.p.wallpaper.c58` | - | 5 | 2 | http://ads.wapx.cn |
| Adware | `00325582d7ca` | `com.light.ddp` | 2001:4860:4860::8888:443 | 0 | 6 | http://www.mumayi.com |
| Adware | `3dff508508df` | `com.nompq.bcdbef12034.animal` | 2001:4860:4860::8888:443 | 0 | 6 | http://www.baidu.com/search/spider.html |
| Adware | `3f7e941fa6a1` | `cn.com.nommv.bcdbbk12009.bee` | 2001:4860:4860::8888:443 | 0 | 6 | http://www.baidu.com/search/spider.html |
| Adware | `6c42cbb92d77` | `com.sostation.size` | 2001:4860:4860::8888:443 | 0 | 6 | http://alog.umeng.co/app_logs |
| Adware | `94004ffc1e71` | `com.andan.myskveog` | 121.199.58.16:8088 | 0 | 6 | http://ugc.map.soso.com/rgeoc/?lnglat=%s,%s&r |
| Adware | `ba7625ccb44a` | `com.vdcam.zsmv` | 2001:4860:4860::8888:443 | 0 | 6 | http://)(.*?)(/$)? |
| Adware | `3708d4a26b2e` | `com.lbeing.word.kaoyan` | 2001:4860:4860::8888:443 | 0 | 11 | http://ads.wapx.cn |
| Adware | `6fb5e7a992d5` | `com.doaspx.Happy` | 2001:4860:4860::8888:443 | 0 | 5 | http://url.cn/UkjGVc |
| Adware | `a9689ac2e35e` | `com.dobi.dgalley287` | - | 1 | 7 | http://alog.umeng.co/app_logs |
| Adware | `b6b57f6bca05` | `movecont2.hrjenglish3` | 2001:4860:4860::8888:443 | 0 | 5 | http://10.0.0.172/pe/s |
| Adware | `c1b0f4496714` | `com.qilesoft.en.new02` | 2001:4860:4860::8888:443 | 0 | 5 | http://alog.umeng.co/app_logs |
| Adware | `d3f4392498d5` | `com.wb.olock20130925001815` | 2001:4860:4860::8888:443 | 0 | 5 | http://www.3g.cn/ |
| Adware | `3e0b445a1d2e` | `info.rguide.gzmtr` | 2001:4860:4860::8888:443 | 0 | 4 | http://www.gstatic.com/afma/sdk-core-v40.js |
| Adware | `51993cca93a7` | `com.zhidong.wajin` | 10.0.0.172:80 | 0 | 4 | http://mta.qq.com/ |
| Adware | `b8a16d12afb5` | `com.tencent.android.pad.iphone5` | 2001:4860:4860::8888:443 | 0 | 4 | http://alog.umeng.co/app_logs |
| Adware | `30411a3a653f` | `chaoliu.nanshi.boy` | 2001:4860:4860::8888:443 | 0 | 3 | http://cdv_exec/ |
| Adware | `4b885890f243` | `com.cjq.appmanager` | 2001:4860:4860::8888:443 | 0 | 3 | http://wanpu.com/client? |
| Adware | `5fe5759f13fc` | `com.qilesoft.en.pword4` | 2001:4860:4860::8888:443 | 0 | 3 | http://download.putclub.com/newupdate/listeni |
| Adware | `64efcf94361f` | `com.example.xiaochu` | 2001:4860:4860::8888:443 | 0 | 3 | http://alog.umeng.co/app_logs |
| Adware | `baa5f4113b6f` | `com.panfang.book` | 2001:4860:4860::8888:443 | 0 | 3 | http://m.dianping.com/ |
| Adware | `bd3206a48b47` | `com.panfang.book` | 2001:4860:4860::8888:443 | 0 | 3 | http://m.dianping.com/ |
| Adware | `0af93460eb34` | `lMaUZt.mKpCH.dtpav` | 2001:4860:4860::8888:443 | 0 | 11 | - |
| Adware | `66f0dd074c34` | `vLUgc.UbUU.nqpTdCb` | 2001:4860:4860::8888:443 | 0 | 11 | - |
| Adware | `12952e8099be` | `com.esatrw.rewty` | - | 0 | 12 | http://anttek.com/store/index_play.htm |
| Adware | `213c4b1a5738` | `com.lbeing.word.kaoyan` | 2001:4860:4860::8888:443 | 0 | 6 | http://ads.wapx.cn |
| Adware | `401413627b70` | `com.greensoft.xiaRiQingLiang` | 2001:4860:4860::8888:443 | 0 | 3 | http://ads.wapx.cn |
| Adware | `81e7d2797c30` | `com.greensoft.qiLongZhu` | 2001:4860:4860::8888:443 | 0 | 3 | http://ads.wapx.cn |
| Adware | `8bf829f2e3d1` | `your.tsayq.website` | 2001:4860:4860::8888:443 | 0 | 3 | http://ads.wapx.cn |
| Adware | `aa6d1c336d99` | `com.mogo.guoshullk` | 2001:4860:4860::8888:443 | 0 | 8 | http://219.234.85.214 |
| Adware | `b2a4c955131d` | `com.anzhuor.com` | - | 0 | 8 | http://www.anzhuor.com/u.php?u= |
| Adware | `c400267521e9` | `org.jq.zmdr` | 61.147.112.27:8000 | 0 | 8 | http://www.mumayi.com |
| Adware | `12fb1925a4ee` | `g.calculator.instax` | 2001:4860:4860::8888:443 | 0 | 4 | http://www.9mi.me |
| Adware | `586720767b0e` | `com.wei.and.third.chess.chall` | - | 0 | 7 | http://alog.umeng.co/app_logs |
| Adware | `071e40d21c0a` | `com.example.off_line_read` | - | 0 | 6 | http://121.14.195.118:10000/cooguogw/recommen |
| Adware | `35206eaf2cdf` | `org.kman.nnbvvccxz` | - | 0 | 5 | - |
| Adware | `1f7c59312e29` | `me.uubook.syntaxen` | - | 0 | 4 | http://ad-count.adwo.com/dl |
| Adware | `618da87b216a` | `com.androidemu.harvekuaida1` | - | 0 | 4 | http://m.dianping.com/ |
| Adware | `79cd77d50593` | `com.androidemu.harvexueren` | - | 0 | 4 | http://m.dianping.com/ |
| Adware | `a9fa23b62077` | `com.yyb.yuanfen` | - | 0 | 4 | - |
| Adware | `aefbba5e49c7` | `com.greensoft.llyjw` | - | 0 | 4 | http://zkq051.chinaw3.com/adReturn.do?s= |
| Adware | `d7049efbcc7b` | `com.dream` | - | 0 | 7 | http://byupdate.duapp.com/rpc |
| Adware | `dbb3c7ffac45` | `com.ps.kickmouse` | - | 0 | 4 | http://219.234.85.214 |
| Adware | `dc24929f575a` | `android.itcyp.coffee.studyen.activity` | - | 0 | 4 | - |
| Adware | `0b863f6214fe` | `com.root.master` | - | 0 | 3 | - |
| Adware | `2bc7b08eaf2d` | `com.root.android.safety` | - | 0 | 3 | - |
| Adware | `3579b91319c1` | `com.mobi.common.main.mla71` | - | 0 | 3 | http://623725950.zsh.cc/xml/AdvertisingContro |
| Adware | `4b904ba54263` | `cn.ahut.character` | - | 0 | 3 | - |
| Adware | `5727df58b963` | `cdh.tradetrack.main` | - | 0 | 3 | http://i.ifeng.com/finance/hq/finance/hq/hs_s |
| Adware | `6ea4e6002837` | `com.mobi.livewallpaper.fzl10` | - | 0 | 3 | http://623725950.zsh.cc/xml/AdvertisingContro |
| Adware | `763d9922ea53` | `com.shengdianxia.pushmy` | - | 0 | 7 | http://update.xinmei365.com:9080/operate/Reco |
| Adware | `7daf8c5f3fe4` | `com.linwinx.dailyword` | - | 0 | 3 | - |
| Adware | `8004fc284541` | `itaogame.imgapp14` | - | 0 | 3 | http://alog.umeng.co/app_logs |
| Adware | `9fbe20476374` | `com.ps.ddp` | - | 0 | 3 | http://ads.wapx.cn |
| Adware | `9fc4860bbcfb` | `com.androidemu.harvehdlshuishang` | - | 0 | 3 | http://m.dianping.com/ |
| Adware | `ac6f8119066a` | `com.mobi.screensaver.xczmiphone3` | - | 0 | 3 | http://623725950.zsh.cc/xml/AdvertisingContro |
| Adware | `0e46b435d1c5` | `com.ps.keepaccount` | 2001:4860:4860::8888:443 | 0 | 5 | http://ads.wapx.cn |
| Adware | `a482db7545df` | `com.ssq.P00010` | 2001:4860:4860::8888:443 | 0 | 2 | http://datachart.500.com/css |
| Adware | `a4cb28447cfe` | `xinhaojianche.android` | 2001:4860:4860::8888:443 | 0 | 5 | http://ads.wapx.cn |
| Adware | `a9925db1a552` | `com.mobileuncle.qxgiwcg` | - | 0 | 9 | http://apk.feeyun.cn/api/widget.php |
| Adware | `d1e930a843c7` | `com.jnkingdom.geatsnake` | 10.0.0.172:80 | 0 | 4 | http://ditu.google.cn/maps?hl=zh&mrt=loc&q=%s |
| Adware | `12d944b3b77e` | `com.kait.shijieshangxiawuqiannian` | - | 0 | 6 | - |
| Adware | `1da5fadcaa81` | `com.kait.olivedream` | - | 0 | 6 | - |
| Adware | `700f284f38b2` | `com.android.apkmanager` | 2001:4860:4860::8888:443 | 0 | 3 | http://ads.wapx.cn |
| Adware | `acda99d3fb4b` | `girl.ggg.rrr` | 2001:4860:4860::8888:443 | 0 | 3 | http://219.234.85.214 |
| Adware | `2acf63821c4e` | `com.wyf.quwen3` | - | 0 | 6 | http://120.196.211.8/mobwin/embed_browser/mob |
| Adware | `42e8b2e2e65a` | `net.loonggg.traintime` | - | 0 | 3 | http://webservice.webxml.com.cn/WebServices/T |
| Adware | `97bfb35785c1` | `com.tseringsoft.notebook` | 2001:4860:4860::8888:443 | 0 | 2 | http://ads.wapx.cn |
| Adware | `261fc4a8cdce` | `com.android.mmreader460` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `36ecab2e3074` | `com.android.mmreader502` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `434b36d8a6a5` | `com.android.mmreader498` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `484f08708f12` | `com.android.mmreader147` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `611e5397c5c9` | `com.minerhao.datou` | - | 0 | 4 | http://ads.wapx.cn |
| Adware | `7836eb04da08` | `com.zhangda.shiyue.er.shuiguorenzhe` | - | 2 | 5 | http://www.gstatic.com/afma/sdk-core-v40.js |
| Adware | `88dba8548ff0` | `com.android.mmreader296` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `a15840097cc5` | `com.android.mmreader285` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `b583cc092cfe` | `dhn.skhcnclnvcaskhd.cvst` | - | 0 | 4 | http://push.wapx.cn/action/iconad/make_status |
| Adware | `b8d79271aad7` | `com.nanoha.MyLockScreen` | - | 0 | 4 | http://ads.wapx.cn |
| Adware | `c1e8e7773936` | `com.android.mmreader874` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `c3f5dceb1b63` | `com.android.mmreader790` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `d2cd9e2e9353` | `com.android.mmreader1190` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `00847524ec1e` | `ggican.timer` | - | 0 | 3 | http://ads.wapx.cn |
| Adware | `2a09c7416fe5` | `com.mogo.guoshullk` | - | 2 | 8 | http://a.admob.com/f0? |
| Adware | `a19903990c9d` | `com.kait.twister` | - | 0 | 6 | - |
| Adware | `c757a997fda1` | `com.mmAlarm.activity` | - | 0 | 3 | http://ads.wapx.cn |
| Adware | `cf479157bfba` | `com.kait.smsSet` | - | 0 | 6 | - |
| Adware | `652c558585cd` | `com.feifei.game.plane` | - | 0 | 12 | http://alog.umeng.co/app_logs |
| Adware | `af89b57356d4` | `cn.nimeizhuomian.iionhdsfug` | - | 0 | 5 | - |
| Adware | `b100add772e3` | `com.quezen.changyouter` | - | 0 | 5 | http://www.kaoiki.com/changyou/andtips.xml |
| Adware | `21a8486f803f` | `com.colorme.game.Dragonball` | - | 0 | 4 | http://218.240.24.9/uchome |
| Adware | `35f73d79094f` | `com.colorme.game.qinshoubenxingceshi` | - | 0 | 4 | http://218.240.24.9/uchome |
| Adware | `c247b7cc81f6` | `gzg.android.jewels` | - | 0 | 4 | - |
| Adware | `c2c1d2689d51` | `com.trustive.rrrtttttyyyy` | - | 0 | 4 | https://secure.trustive.com/hotspotter/accoun |
| Adware | `32fe5a735876` | `com.wphm.englishmeiyuxiguan.activity` | - | 0 | 3 | - |
| Adware | `47b6c5b8b948` | `com.android.mmreader552` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `54e578ccfb55` | `com.example.yujiyi` | - | 0 | 3 | http://192.168.1.201:12345/ad_monitor/uploadR |
| Adware | `6fe69425d803` | `com.android.mmreader586` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `7ce11eddf785` | `com.android.mmreader412` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `cfee6f51df06` | `com.android.mmreader231` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `aded5ffdb07f` | `com.couple.ebook.shqyl` | - | 0 | 5 | http://211.147.212.132:8080/counterfeit/manag |
| Adware | `4302f5d4af24` | `com.app.hero.ui` | - | 0 | 7 | http://open.t.sina.com.cn/ |
| Adware | `5742909913fe` | `com.RunnerGames.game.Jesgtingche` | - | 0 | 7 | http://alog.umeng.com/app_logs |
| Adware | `74311979c8dc` | `com.guanyiru.cwllk` | - | 0 | 7 | http://anzhi.com/soft_687095.html |
| Adware | `7a216ed3c41e` | `com.yyb.huaerchuji` | - | 0 | 4 | - |
| Adware | `cfad2ebc37fa` | `com.qiangfeng.freecell.ads` | - | 0 | 4 | http://media.admob.com/mraid/v1/mraid_app_ban |
| Adware | `317d17d3d3fe` | `com.moon.player.cl` | 124.232.163.230:8088 | 0 | 11 | http://124.232.163.230:8088/unpack/receiveInf |
| Adware | `701b6e746dfb` | `com.roamingsoft.manager` | - | 0 | 3 | http://media.admob.com/sdk-core-v40.js |
| Adware | `00f11f51a89f` | `com.evilsunflower.reader.evilYingyou` | - | 0 | 6 | http://a9.com/-/spec/opensearch/1.1/ |
| Adware | `227bbb7282cc` | `com.android.mmreader28` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `6b869cb1e710` | `cn.album.hitomi.furusaki` | - | 0 | 5 | http://ads.wapx.cn |
| Adware | `78d6cce81c3c` | `com.shirley.pingtu.babypin1` | - | 0 | 5 | http://ads.wapx.cn |
| Adware | `a0de980b1187` | `com.android.app.ewqdsa` | - | 0 | 4 | http://niadmin.nicaipu.com/and/ |
| Adware | `ae0bc1b2ef2b` | `com.sexdevelop.wangcuo` | - | 0 | 6 | http://ads.wapx.cn |
| Adware | `04aafce54bf2` | `com.androidemu.harvemario` | - | 0 | 10 | http://game.shougj.net |
| Adware | `305ae0a5a804` | `com.androidemu.harvehundouluo30` | - | 0 | 10 | http://game.shougj.net |
| Adware | `7b87bc0c041a` | `com.farproc.wifi.analyzer.nature` | - | 0 | 4 | http://ad.anzhi.com/web/ad/%s/%s/%s |
| Adware | `c2a25a414d91` | `lee.edition.charge.wapsw6zt` | - | 0 | 4 | http://ads.wapx.cn |
| Adware | `c721eb155e26` | `android.apk357.novel.heidaofengyunershinian` | - | 2 | 4 | http://120.196.211.8/mobwin/embed_browser/mob |
| Adware | `d7b9ea9646d4` | `com.ss.cosina.game.kickkick` | - | 0 | 5 | http://www.bjtime.cn |
| Adware | `31b2ba2f2c1f` | `com.ps.square` | - | 0 | 4 | http://ads.wapx.cn |
| Adware | `3ca0d39de0a9` | `com.metre.zqw` | - | 0 | 11 | http://alog.umeng.co/app_logs |
| Adware | `a08298a85d9a` | `com.hummingbird.cet46` | - | 0 | 3 | http://ads.wapx.cn |
| Adware | `a8726d22a548` | `com.cosina.game.activity` | - | 0 | 3 | http://maps.google.com/maps?q= |
| Adware | `ab0a824f00e4` | `com.cosina.game.activity` | - | 0 | 3 | http://ads.wapx.cn |
| Adware | `c9f2c62aa15c` | `com.pdragon.weshare` | 42.121.16.196:8081 | 0 | 6 | http://wap.wirelessgz.cn/smtf/phone/IG/airbus |
| Adware | `759b0e1ff925` | `com.LZKapp.meirongMZ` | - | 0 | 3 | http://m.fx120.net/c/1004 |
| Adware | `9d9cc59569aa` | `com.LZKapp.jianfei` | - | 0 | 3 | http://wapbaike.baidu.com/app/jianfei/?uid=57 |
| Adware | `c036dcbb87a4` | `dh.ControlPad.main` | - | 0 | 8 | http://media.admob.com/sdk-core-v40.js |
| Adware | `13058743ab7b` | `com.cloud.android.miniweatherex` | - | 0 | 6 | http://306lab.com/abm/aupload.php |
| Adware | `41168f36a491` | `com.clearapp_bysc` | - | 0 | 5 | http://www.amazon.com/gp/mas/dl/android/ |
| Adware | `5ccba5582f0e` | `com.android.lzy.ringcut` | - | 1 | 7 | http://ad-count.adwo.com/dl |
| Adware | `83c9393f0e8a` | `com.gp.mahjongg` | - | 1 | 7 | http://ads.wapx.cn |
| Adware | `86fde6f59ef9` | `com.mogo.chongwullk` | - | 1 | 7 | http://a.admob.com/f0? |
| Adware | `60e449e2c823` | `com.yunxun.jiaxiaotonga` | - | 0 | 8 | http://map.baidu.com/fwmap/upload/place/icon/ |
| Adware | `d2a83e8edb44` | `sunkay.BookYuanyangdao` | - | 0 | 7 | http://ads.waps.cn/action/adgroup/ad_click? |
| Adware | `082b102aaab4` | `kr.aboy.rishzbeu` | - | 0 | 5 | https://220.103.229.115:444/shop_client/scpro |
| Adware | `670b858ff3ad` | `com.androidemu.harvechidou` | - | 0 | 2 | http://www.romfind.com/nes-roms.html?sid=YONG |
| Adware | `7ed422f9f8d2` | `com.dooqumobile.xinhua` | - | 0 | 3 | http://ads.wapx.cn |
| Adware | `bad067d2b10d` | `com.ps.pintu.view` | - | 0 | 6 | http://gad.ju6666.com/adserver/android/1.0/Ge |
| Adware | `4571aa58ba31` | `com.battery.monkey.ui` | 10.0.0.172:80 | 0 | 8 | http://10.0.0.172/ |
| Adware | `55a25f09acad` | `com.mobi.screensaver.tsj8` | - | 0 | 4 | http://623725950.zsh.cc/xml/AdvertisingContro |
| Adware | `67d2d7f3629a` | `show.bacektballl` | - | 0 | 3 | http://ads.wapx.cn |
| Adware | `038ac7fbe465` | `com.livewallpaper.MZDLDYH9` | - | 0 | 3 | http://623725950.zsh.cc/xml/AdvertisingContro |
| Adware | `97a22f8cf4c4` | `game.ps.an.mncbl2` | - | 0 | 3 | http://ads.wapx.cn |
| Adware | `b8cf2e3cc7c4` | `com.moneng.menu` | - | 0 | 6 | - |
| Adware | `5c99a64cd5e2` | `liuyaokun.game.jumpdino` | - | 0 | 6 | - |
| Adware | `afb7a1c042dd` | `com.azyouxi.saimadaheng1009` | - | 0 | 6 | http://gslreader.googlecode.com/svn/trunk |
| Adware | `13821b8ce748` | `com.dobi.hasten332` | - | 0 | 7 | http://alog.umeng.co/app_logs |
| Adware | `88baf90657a2` | `com.rainbow.CNXQ` | - | 0 | 4 | http://www.gstatic.com/afma/sdk-core-v40.js |
| Adware | `9521142107ef` | `com.km.installer` | - | 0 | 8 | http://mmsc.monternet.com |
| Adware | `a975260826bb` | `com.king.batterytest` | - | 0 | 5 | http://alog.umeng.co/app_logs |
| Adware | `545a6714759d` | `com.ps.llk` | - | 0 | 3 | http://ads.wapx.cn |
| Adware | `ab4b4d65a4c7` | `sunkay.BookBixuejian` | - | 0 | 7 | http://ads.waps.cn/action/adgroup/ad_click? |
| Adware | `1817216e47d6` | `com.anzhi.qsjianfei` | - | 0 | 2 | - |
| Adware | `36d9cf9c73d1` | `com.android.mmreader771` | 110.75.2.108:80 | 0 | 2 | http://www.welovemm.cn |
| Adware | `820c128ec8bf` | `com.zhuaz.pifuganz` | - | 0 | 2 | - |
| Adware | `00d314b2122e` | `net.hidroid.hisurfing` | - | 0 | 5 | http://192.168.1.107/app_v10/uninstall.php |
| Adware | `34ff80271b68` | `com.thinkyeah.smartlockfree` | - | 0 | 13 | http://www.gstatic.com/afma/sdk-core-v40.js |
| Adware | `660f6b9c214c` | `com.chenzhiguangxiyang.livewallpaper` | - | 0 | 5 | - |
| Adware | `a7dafa4e4a1e` | `com.leduoworks.game.colorbrick` | - | 0 | 11 | http://%s:%s/m/topic?id=%s&start=-1&last=true |
| Adware | `1968e8ac04e6` | `com.gp.search` | - | 0 | 8 | http://ads.wapx.cn |
| Adware | `1eac7abecf8d` | `cn.com.gw.livewallpaper_yct` | - | 0 | 4 | http://ads.wapx.cn |
| Adware | `8b9abb1eb864` | `viva.reader4723` | - | 0 | 2 | http://app.dwap.com:8000/action/ |
| Adware | `0726f5bcd768` | `ps.wb.csppxx.lock20120708000919` | - | 0 | 5 | http://ads.wapx.cn |
| Adware | `bca81dbfcc9c` | `com.gp.netscramblefull` | - | 0 | 5 | http://blk.adsmogo.com/blank.ashx?appid=%s&ni |
| Adware | `194068710e21` | `com.android.eagel.magicteach` | - | 0 | 8 | http://api.push.daoyoudao.com/app/down.jsp |
| Adware | `2a93eb58c737` | `com.ps.llk` | - | 0 | 3 | http://maps.google.com/maps?q= |
| Adware | `9156068fc7c4` | `com.example.cebianlan` | - | 0 | 3 | http://gnku.v068114.10000net.cn/myservlet |
| Adware | `24c0db6794a9` | `cn.zilin.library.food.ui` | - | 0 | 5 | http://www.gstatic.com/afma/sdk-core-v40.js |
| Adware | `ad55a3344b93` | `com.gp.monolith` | - | 0 | 5 | http://blk.adsmogo.com/blank.ashx?appid=%s&ni |
| Adware | `06cb35d6acf8` | `com.yqy.wnzs` | - | 0 | 8 | - |
| Adware | `27e7aeac6774` | `com.cjq.wxmap` | - | 0 | 5 | http://ads.wapx.cn |
| Adware | `8214f5057612` | `com.zzz.wnts` | - | 0 | 8 | - |
| Adware | `99ae99aa9944` | `com.zz.wfllzs` | - | 0 | 8 | - |
| Adware | `52468d960bdb` | `com.wangyh.android.changewallpager2` | - | 0 | 3 | http://app.dwap.com:8000 |
| Adware | `cb34bbf446a9` | `googleanzhi.lovekiss` | - | 0 | 2 | http://anforen.com/wp/2013/09/getandroidflash |
| Adware | `a8b23341bbc3` | `com.xbwx` | - | 0 | 2 | http://ads.wapx.cn |
| Adware | `c10aca87b165` | `com.aijifen` | - | 0 | 5 | http://10.0.0.172 |
| Adware | `856693618a8f` | `com.androidemu.neststd2` | - | 0 | 4 | http://ad-count.adwo.com/dl |
| Adware | `0d424ec4633b` | `googleanzhi.pokercard` | - | 0 | 2 | http://anforen.com/wp/2013/09/getandroidflash |
| Adware | `30636a5b8914` | `googlems.rescuedog` | - | 0 | 2 | http://anforen.com/wp/2013/09/getandroidflash |
| Adware | `46cf2c859a89` | `googleanzhi.pointhim` | - | 0 | 2 | http://anforen.com/wp/2013/09/getandroidflash |
| Adware | `4f6989834073` | `googleanzhi.smallants` | - | 0 | 2 | http://anforen.com/wp/2013/09/getandroidflash |
| Banking | `0c62ef3371d2` | `com.picotory.voicesphere` | - | 8 | 15 | http://www.antivirus-pro.us/downloads/list.tx |
| Banking | `427fd1c85b2d` | `com.orangeery.babbleharbor` | - | 8 | 15 | http://www.antivirus-pro.us/downloads/list.tx |
| Banking | `4fec27426694` | `com.venuechart.bubblehorde` | - | 8 | 15 | http://www.antivirus-pro.us/downloads/list.tx |
| Banking | `7c16693e9979` | `com.digismith.azugroup` | - | 7 | 15 | http://www.antivirus-pro.us/downloads/list.tx |
| Banking | `5fb15c020be4` | `com.baidu.pay2` | 192.168.1.100:8004 | 8 | 12 | http://103.10.87.143/sy/dianxin_getThirdCharg |
| Banking | `d673b83a68dc` | `com.baidu.pay3` | 192.168.1.108:8004 | 8 | 12 | http://103.10.87.143/sy/dianxin_getThirdCharg |
| Banking | `c89d725daddc` | `com.locker.maboo.tow` | - | 7 | 8 | http://m.AEDXDRCB.COM/pmsg/api/ |
| Banking | `3386a5a5ee44` | `com.locker.maboo.tow` | - | 6 | 9 | http://alog.umeng.co/app_logs |
| Banking | `36e15c8b6211` | `com.leo.car.taichett` | - | 4 | 15 | http://alog.umeng.co/app_logs |
| Banking | `e95aeb3a62e8` | `com.android.slientinstall` | - | 8 | 1 | - |
| Banking | `41e841ab2935` | `ymezk.votfyo.maltest2` | 203.236.50.71:8008 | 0 | 8 | http://211.154.151.196:8081/tenpay/payment/no |
| Banking | `652cfb5c2ab3` | `guangchikuangchi.com` | 203.236.50.71:8008 | 0 | 8 | http://211.154.151.196:8081/tenpay/payment/no |
| Banking | `74fb12043e8f` | `guangchikuangchi.com` | 203.236.50.71:8008 | 0 | 8 | http://211.154.151.196:8081/tenpay/payment/no |
| Banking | `ad7b91ba4017` | `com.newskin.fireskeleton` | - | 1 | 10 | http://mta.qq.com/ |
| Banking | `d3ab39ff8fd3` | `com.zxly.assist` | - | 1 | 7 | http://assistapp.57.net/InterFace/Cloud.aspx |
| Banking | `ca58a3300d02` | `qfu.wfwhgkemerzo.eislrebmhmf` | 2001:4860:4860::8888:443 | 0 | 12 | - |
| Banking | `c89f0456c8ff` | `com.sdwiurse` | - | 0 | 10 | - |
| Banking | `dfef214a35eb` | `com.newskin.lion` | - | 0 | 10 | http://mta.qq.com/ |
| Banking | `62ec75b07887` | `es.gqjhqwm.arcadexplayarcadeemulator` | 2001:4860:4860::8888:443 | 0 | 3 | http://goo.gl/naFqQk |
| Banking | `e5c0b30bde92` | `com.wild.blackjack.action` | - | 0 | 8 | http://googleads.g.doubleclick.net/mads/stati |
| Banking | `13da4d599eb0` | `com.shiwan.android.lol` | - | 0 | 10 | http://|https://){1}[ |
| Banking | `394f2b1fc945` | `com.kranx.kbl` | - | 0 | 6 | http://developers.facebook.com/docs/reference |
| Banking | `978fe0bdef61` | `com.herocraft.game.scrubs.freemium` | - | 0 | 6 | http://ad.flurry.com/getAndroidApp.do |
| Banking | `9992932c9eb7` | `zoeaai.sbevo.tadkw` | 2001:4860:4860::8888:443 | 0 | 8 | - |
| Banking | `97924f767f01` | `com.fgol.sharkfree` | - | 0 | 4 | http://media.admob.com/sdk-core-v40.js |
| Banking | `97df8addc8f4` | `com.fgol.sharkfreeq2` | - | 0 | 4 | https://graph.facebook.com/oauth/authorize |
| Banking | `98ee0da505a5` | `com.yidian.pregnancy` | - | 0 | 7 | http://hurl.cc/yidian |
| Banking | `9a8285566338` | `com.herocraft.game.scrubs.freemium` | - | 0 | 3 | http://www.youtube.com/watch?v=VH28dJr7sl4 |
| Banking | `201082357a6e` | `com.sdwiurse` | - | 0 | 11 | - |
| Banking | `2a86208f517a` | `com.opgermany.iqtest` | - | 0 | 3 | - |
| Banking | `c344287cd503` | `com.blueium.mybay` | - | 0 | 15 | http://www.antivirus-pro.us/downloads/list.tx |
| Banking | `aad9f3630354` | `com.xiao88` | - | 0 | 11 | http://210.209.116.198/send |
| Banking | `f7acc9ceda6b` | `com.zalove99` | - | 0 | 11 | http://210.209.116.198/send |
| Banking | `38a59f567b3b` | `com.yundong.plugin` | - | 0 | 7 | http://skyhookwireless.com/wps/2005 |
| Banking | `e932c8efd700` | `com.yundong.plugin` | - | 0 | 7 | http://skyhookwireless.com/wps/2005 |
| Banking | `72e0d4fc8f69` | `com.red.tube` | - | 0 | 9 | http://www.redtube.com |
| Banking | `784184ef6763` | `com.saavn.android` | - | 0 | 4 | http://www.saavn.com/mobile |
| Banking | `959a26b1ea01` | `com.shinhan.three` | 101.55.31.132:80 | 0 | 8 | http://101.55.31.132/AddBankPWD.aspx |
| Banking | `a7e7b7186199` | `com.android.tencent.zdevs.bah` | - | 0 | 4 | http://biaozhunshijian.51240.com/ |
| Banking | `97e6e2dbeec0` | `com.hananewbank` | 126.7.187.215:80 | 0 | 4 | http://1.234.38.88:8855/send_bank.php |
| Banking | `bbecf2616dd3` | `com.google.android.ebk.hana.ikbh` | - | 0 | 12 | - |
| Banking | `404f9200ef99` | `com.iqeadmcuzf.jdjgl` | 37.1.207.115:80 | 0 | 10 | - |
| Banking | `5dfec1560187` | `com.iqeadmcuzf.jdjgl` | 37.1.207.115:80 | 0 | 10 | - |
| Banking | `7112a4c5de16` | `com.android.pill` | - | 0 | 16 | http://www.google.com/glm/mmap |
| Banking | `88989beb416f` | `com.iqeadmcuzf.jdjgl` | 37.1.207.115:80 | 0 | 10 | - |
| Banking | `8a5e3a9853c0` | `com.iqeadmcuzf.jdjgl` | 37.1.207.115:80 | 0 | 10 | - |
| Banking | `9887be2e1a89` | `com.iqeadmcuzf.jdjgl` | 37.1.207.115:80 | 0 | 10 | - |
| Banking | `75b2d9c3abc0` | `com.google.game.store` | - | 0 | 6 | http://xdwl1036.gnway.net |
| Banking | `d5928a3c9bf5` | `com.example.myapp` | - | 0 | 11 | http://schemas.xmlsoap.org/soap/encoding/ |
| Banking | `697817c800e2` | `zvy.zpfypq.bbuhtkwvaf` | 185.82.218.12:80 | 0 | 8 | - |
| Banking | `5163f5d85a3a` | `com.google.scc` | - | 0 | 11 | http://androidfofraer.ru/api/?id=1/ |
| Banking | `01859e59a5f7` | `com.trdos.cores` | 37.1.207.31:80 | 0 | 10 | - |
| Banking | `29a75ce7a3b5` | `com.trdos.cores` | 37.1.207.31:80 | 0 | 10 | - |
| Banking | `2b88c0fa0efd` | `com.trdos.cores` | 37.1.207.31:80 | 0 | 10 | - |
| Banking | `3d28f04bd437` | `com.trdos.cores` | 37.1.207.31:80 | 0 | 10 | - |
| Banking | `4a51f3f70726` | `com.iqeadmcuzf.jdjgl` | 37.1.207.115:80 | 0 | 10 | - |
| Banking | `54257b3e6b59` | `com.trdos.cores` | 37.1.207.31:80 | 0 | 10 | - |
| Banking | `5f2b89ba32a6` | `com.trdos.cores` | 37.1.207.31:80 | 0 | 10 | - |
| Banking | `7bd31eb99d22` | `com.trdos.cores` | 37.1.207.31:80 | 0 | 10 | - |
| Banking | `a9c8860c6e17` | `com.trdos.cores` | 37.1.207.31:80 | 0 | 10 | - |
| Banking | `bc9051977c2d` | `com.iqeadmcuzf.jdjgl` | 37.1.207.115:80 | 0 | 10 | - |
| Banking | `f0ebfcf4bea6` | `com.trdos.cores` | 37.1.207.31:80 | 0 | 10 | - |
| Banking | `7b36c4f03116` | `com.shinhan.sbanking` | - | 0 | 8 | http://schemas.xmlsoap.org/soap/encoding/ |
| Banking | `2071e39ce27a` | `com.google` | - | 0 | 11 | http://ec2-54-201-91-62.us-west-2.compute.ama |
| Banking | `d55fa7e786e0` | `com.vivchar.Goldfish` | - | 0 | 5 | http://www.appbrain.com/info/sdk |
| Banking | `f639d48465ee` | `com.trdos.cores` | 37.1.207.31:80 | 0 | 10 | - |
| Banking | `a6598d8086a2` | `com.iPhand.FirstAid` | - | 0 | 4 | http://10.0.0.172:80 |
| Banking | `bdf2ed9114d6` | `com.iPhand.FirstAid` | - | 0 | 4 | http://10.0.0.172:80 |
| Banking | `ec8ee8919b0a` | `kuswhy.ozvhcy.zxzcwp` | - | 0 | 18 | - |
| Banking | `7f7d53587477` | `com.google.android.ebk.hana.ikbh` | - | 0 | 12 | - |
| Banking | `c15bd7f5fc9a` | `ad.notify1` | - | 0 | 3 | - |
| Banking | `525f55391ee2` | `it.sandroid.runu2` | - | 0 | 2 | - |
| Banking | `868ef7a9d885` | `com.aichess.rpg.lineage` | - | 0 | 8 | http://%s:%s/m/topic?id=%s&start=-1&last=true |
| Banking | `698bf5546c5e` | `com.mprotect.ihyundai` | - | 0 | 14 | http://103.1.225.3:8080/numbers/ |
| Banking | `79a64b8e2aac` | `com.inca.nhyundai` | - | 0 | 14 | http://0.0.1.0:8080/numbers/ |
| Banking | `1c97492eb1f2` | `com.android.market` | - | 0 | 13 | - |
| Banking | `2622198d686e` | `com.kb.abc` | - | 0 | 5 | http://heibaikeji.eatuo.com/bank12.php? |
| Banking | `40447ff74d4f` | `com.agilebinary.phonebeagle` | - | 0 | 10 | - |
| Banking | `7e7ff2e79e32` | `com.kbstar.kb.android.star` | - | 0 | 4 | http://%1$s/PhoneManager/services/BankWebServ |
| Banking | `d98cc63f4c09` | `com.example.helloworld` | - | 0 | 11 | http://192.168.1.1:8080/JarMarketService/|htt |
| Banking | `44d82d767448` | `com.zimperium.zanti` | - | 0 | 4 | http://zimperium.com/anti.html |
| Banking | `8d3cbf632662` | `ua.netlizard.egypt` | - | 0 | 1 | - |
| Banking | `f8dc0dbece9e` | `com.an6.update` | - | 0 | 13 | - |
| Banking | `1f0c1d06c107` | `com.google.android.hayaku.mapspecoal` | - | 0 | 12 | http://schemas.xmlsoap.org/soap/encoding/ |
| Banking | `b3441947de27` | `com.google.android.ebk.hana.kakao` | - | 0 | 12 | http://impl.service.server.phonemanager.org |
| Banking | `1ea794049c44` | `com.shi.uyuyp` | - | 0 | 5 | http://s5.bnhwtwhx.info/bank12.php? |
| Banking | `4759f7b3de9e` | `com.kaoeiwk3223` | - | 0 | 10 | http://M.UPLOUS.NET/phon_no.php |
| Banking | `02939992e72a` | `com.google.game.store` | - | 0 | 6 | http://126.15.4.126 |
| Banking | `16f5421f9b14` | `com.android.security` | - | 0 | 9 | - |
| Banking | `3044b434a9ff` | `com.android.security` | - | 0 | 9 | - |
| Banking | `3240f093f171` | `com.google.game.store` | - | 0 | 6 | http://126.65.197.21 |
| Banking | `3f001ecb7920` | `com.android.mal2test` | - | 0 | 9 | - |
| Banking | `4ac5803a7da2` | `com.android.security` | - | 0 | 9 | - |
| Banking | `4e67a4914462` | `com.android.security` | - | 0 | 9 | - |
| Banking | `875387a63464` | `com.android.security` | - | 0 | 9 | - |
| Banking | `c83cd847686c` | `com.android.security` | - | 0 | 9 | - |
| Banking | `d22c095cd658` | `com.android.blackmarket` | - | 0 | 5 | http://chateau-viranel.com/viranelous_nono/in |
| Banking | `f2ffc7fe918b` | `com.sandroid.todonote` | - | 0 | 5 | http://a.admob.com/f0? |
| Banking | `ffe64c04d97c` | `com.android.Mzgrr` | - | 0 | 9 | - |
| Banking | `00e756152938` | `com.kbnewbank` | - | 0 | 4 | http://113.10.137.153/send/send_bank.php |
| Banking | `0b47ba232982` | `com.example.keb` | - | 0 | 4 | https://androidquery.appspot.com |
| Banking | `6e7b3b426861` | `com.xinhannewbank` | - | 0 | 4 | http://113.10.139.209/send/send_bank.php |
| Banking | `0e80d8288f42` | `com.security.service` | - | 0 | 3 | - |
| Banking | `af8c10ee0259` | `com.kb` | - | 0 | 3 | http://1.234.38.89:8858 |
| Banking | `0c93ac61d8aa` | `com.kb.abc` | - | 0 | 5 | http://v3.webok.net/a/bank12.php? |
| Banking | `15e47008f6b5` | `com.wri.tcdvo` | - | 0 | 5 | http://wv5.17nsuttzk.info/bank12.php? |
| Banking | `39934abafddc` | `com.ha.abc` | - | 0 | 5 | http://o.eatuo.com/a/bank12.php? |
| Banking | `5d54a45165d9` | `com.wr.abc` | - | 0 | 5 | http://o.eatuo.com/a/bank12.php? |
| Banking | `68c0885698da` | `com.wr.abc` | - | 0 | 5 | http://stk.itemdb.com/ba/bank12.php? |
| Banking | `9dc5c9223775` | `com.kbsornrals9.abc` | - | 0 | 5 | http://98.126.92.204/bank12.php? |
| Banking | `c29606fe366a` | `com.sh.abc` | - | 0 | 5 | http://stk.itemdb.com/ba/bank12.php? |
| Banking | `ef3e325827e6` | `com.wr.abc` | - | 0 | 5 | http://ddoeew.webok.net/gu/bank12.php? |
| Banking | `f85bf53a26e6` | `com.nhdhdkf.net` | - | 0 | 5 | http://flyboy.kuku.wo.tc/bank12.php? |
| Banking | `7aaa73a19d12` | `org.underdev.penetratepro` | - | 0 | 1 | http://penetrate.underdev.org/s/thomson.servi |
| Banking | `805adf662726` | `org.underdev.penetratepro` | - | 0 | 1 | http://penetrate.underdev.org/s/thomson.servi |
| Banking | `b14d79173913` | `com.android.slientinstall` | - | 0 | 1 | - |
| Banking | `bcd07a5ad7c0` | `com.dnei32` | - | 0 | 4 | http://223.255.198.137/send_bank.php |
| Banking | `d675d7e4c2e8` | `com.android.slientinstall` | - | 0 | 1 | - |
| Banking | `31c683148fa2` | `com.rt.me` | - | 0 | 2 | - |
| Banking | `f381254bc6fa` | `com.security.service` | - | 0 | 2 | - |
| Banking | `2338a5ac7bd1` | `org.underdev.penetratepro` | - | 0 | 1 | http://penetrate.underdev.org/s/thomson.servi |
| Banking | `4f75c7adbc64` | `com.biige.client.android` | - | 0 | 0 | http://www.biige.com |
| SMS | `7bd9e1530c36` | `ngjvnpslnp.iplhmk` | 2001:4860:4860::8888:443 | 0 | 9 | - |
| SMS | `e48230978c50` | `ngjvnpslnp.iplhmk` | 2001:4860:4860::8888:443 | 0 | 9 | - |
| SMS | `1b41f7f3d25b` | `pmjwjd.ijtyuoo` | - | 0 | 10 | - |
| SMS | `0435ad611600` | `yhonvqb.qaolckwnvj` | - | 0 | 9 | - |
| SMS | `0a327026a124` | `yhonvqb.qaolckwnvj` | - | 0 | 9 | - |
| SMS | `35fcc66bbe13` | `ngjvnpslnp.iplhmk` | - | 0 | 9 | - |
| SMS | `3c5b39d3e093` | `yhonvqb.qaolckwnvj` | - | 0 | 9 | - |
| SMS | `6e3d56ee94c0` | `yhonvqb.qaolckwnvj` | - | 0 | 9 | - |
| SMS | `889c1e584eb9` | `ngjvnpslnp.iplhmk` | - | 0 | 9 | - |
| SMS | `97da2b7bd371` | `ngjvnpslnp.iplhmk` | - | 0 | 9 | - |
| SMS | `d14f2e563d48` | `yhonvqb.qaolckwnvj` | - | 0 | 9 | - |
| SMS | `d328d187f4ff` | `ngjvnpslnp.iplhmk` | - | 0 | 9 | - |
| SMS | `155c57d6e1d0` | `vbkoxh.cswnpr` | - | 0 | 8 | - |
| SMS | `2bba69f5994c` | `ynlxcd.cwductjwjc` | - | 0 | 8 | - |
| SMS | `499556e6f78c` | `vbkoxh.cswnpr` | - | 0 | 8 | - |
| SMS | `694a376bbe31` | `ynlxcd.cwductjwjc` | - | 0 | 8 | - |
| SMS | `8166b50ca897` | `vnpysgo.wbwkavy` | - | 0 | 8 | - |
| SMS | `a325de4f7218` | `lbjwhhtdin.veuenar` | - | 0 | 8 | - |
| SMS | `a834ee00fe2a` | `ynlxcd.cwductjwjc` | - | 0 | 8 | - |
| SMS | `189807afba22` | `qffhro.himfnyda` | - | 0 | 7 | - |
| SMS | `a1e3f66b46ad` | `mqojjslefrn.iluqstuseo` | - | 0 | 7 | - |
| SMS | `7e6f546cae52` | `ensufwosr.rokcvyfjtdp` | - | 0 | 9 | - |
| SMS | `c278cdf99b4c` | `ensufwosr.rokcvyfjtdp` | - | 0 | 9 | - |
| SMS | `22d8d19156c5` | `bc.android.install` | - | 0 | 13 | - |
| SMS | `6ebe251bfc61` | `ngjvnpslnp.iplhmk` | - | 0 | 9 | - |
| SMS | `7943fe77b7c0` | `app.apk` | 2001:4860:4860::8888:443 | 0 | 3 | - |
| SMS | `aa994bd6e7e1` | `ngjvnpslnp.iplhmk` | - | 0 | 9 | - |
| SMS | `bc1cdea009ea` | `com.androids.update` | - | 0 | 9 | - |
| SMS | `10f8b48c0d67` | `vbkoxh.cswnpr` | - | 0 | 8 | - |
| SMS | `d8dfbc3a9879` | `ynlxcd.cwductjwjc` | - | 0 | 8 | - |
| SMS | `0c7cf2540035` | `com.suckmebeautiful.com` | - | 0 | 6 | https://androidquery.appspot.com |
| SMS | `8e6832ea5969` | `com.example.service_update_v3` | - | 0 | 10 | http://dlsdcncnew.net/install3_traf.php?op= |
| SMS | `a1f9d2889823` | `dfjg6.Gtr6H` | - | 0 | 6 | - |
| SMS | `8a71495b577d` | `app.six` | - | 0 | 9 | - |
| SMS | `b3ee7c3d1303` | `ovbknnfm.xwscmnoi` | - | 0 | 8 | - |
| SMS | `d097780e72eb` | `lOlOOo.IoOlCIoCllo` | - | 0 | 8 | - |
| SMS | `1b42be1abb8c` | `fhvm.vnnej` | - | 0 | 6 | - |
| SMS | `0111366c67c9` | `ru.mskdev.andrinst` | 91.213.175.176:80 | 0 | 4 | - |
| SMS | `603cda7ac6f0` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `0000764713b2` | `tp5x.WGt12` | - | 0 | 6 | http://m-001.net/i/ |
| SMS | `04da05ebd4f8` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `1ad4f5385ada` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `398dcd2759f4` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `3a85451f35f0` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `58d2028b7e61` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `6146ec2c143a` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `8a5bd78678ab` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `9115a507e6ec` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `c8a20a721cc5` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `d24ec9fcbc77` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `30449a61fce7` | `ru.app.android` | - | 0 | 6 | - |
| SMS | `a30242816d5b` | `com.manufacturatinkov.instman` | 91.213.175.176:80 | 0 | 4 | - |
| SMS | `03b8cd4c4222` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `03d9bfea6502` | `ad.notify1` | - | 0 | 3 | - |
| SMS | `177effc1e7d7` | `ad.notify1` | - | 0 | 3 | - |
| SMS | `c9f4e3bf7056` | `blue.water.ru20160408` | - | 0 | 6 | http://168.235.84.254/api/gcm/register |
| SMS | `21ba173fc6fc` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `2a7da49d0843` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `6c8d96311a90` | `com.egvhreh` | - | 0 | 3 | - |
| SMS | `945af728bec4` | `ru.apps.android` | - | 0 | 6 | - |
| SMS | `df7ef96ad80d` | `com.bluedragon.sa` | - | 0 | 3 | http://192.168.0.12:8080/BoiBaiServer/service |
| SMS | `005b46f64c26` | `com.software.android.install` | - | 0 | 6 | http://waply.ru/contacts.php |
| SMS | `3038a277f468` | `com.software.malataedu.homeworkdog` | - | 0 | 14 | http://api.zuoyegou.com/paygate/notify/alipay |
| SMS | `10059a3bb810` | `ru.mskdev.andrinst` | 91.213.175.176:80 | 0 | 4 | - |
| SMS | `1f834cf683e3` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `258fdabcdd03` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `50c14c19ada4` | `com.bratolubzet.stlstart` | 91.213.175.176:80 | 0 | 4 | - |
| SMS | `5c1ab454683e` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `5d77d6faafdf` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `6e057c7f91c4` | `com.software.application` | - | 0 | 5 | - |
| SMS | `7bcfd38c091e` | `com.google.appinstall` | - | 0 | 6 | - |
| SMS | `7d309aed6c71` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `7e82edf2e8d7` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `86f7ae443970` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `94e23acf78fc` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `950eae16721c` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `9c8f0fad1b46` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `a0822d6266d8` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `ae1377abf175` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `b069d80d8ac8` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `b1762a53d767` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `bf7391582b6c` | `com.software.app` | - | 0 | 5 | - |
| SMS | `c3f599b2d8b4` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `c5d6fc5b02cd` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `cf2e4fe0c444` | `com.software.app` | - | 0 | 5 | - |
| SMS | `74b7dedb59bd` | `ru.installer.droid` | - | 0 | 8 | - |
| SMS | `779f4e838544` | `ovbknnfm.xwscmnoi` | - | 0 | 8 | - |
| SMS | `8ee632c6628e` | `ovbknnfm.xwscmnoi` | - | 0 | 8 | - |
| SMS | `a6a5f7417dea` | `ovbknnfm.xwscmnoi` | - | 0 | 8 | - |
| SMS | `4f49e5344c4a` | `com.apps.android` | - | 0 | 6 | - |
| SMS | `577ad7186dc8` | `ru.android.apps` | - | 0 | 6 | - |
| SMS | `c0fc2b836015` | `com.googleapps.ru` | - | 0 | 6 | - |
| SMS | `389d2b0e3337` | `kimi.app.googletranslate` | - | 0 | 3 | http://mienphitaigame.info |
| SMS | `5bfdf3fb7edc` | `com.software.android.install` | - | 0 | 6 | http://waply.ru/contacts.php |
| SMS | `7129f8d9cfe3` | `com.android.installer.full` | - | 0 | 5 | - |
| SMS | `7bafceb8c9f9` | `com.nullsoft.active` | - | 0 | 6 | http://o5sms.com/api/trace/ |
| SMS | `9163efe05221` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `9c42354a7fd9` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `a086faecd844` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `d205ecdb0bc1` | `com.convertoman.proin` | - | 0 | 5 | http://rukodelniza.ru/phoneconvert/commander. |
| SMS | `d3af6340a8ee` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `e42e62e496bc` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `e59ad625aca8` | `ru.system.android` | - | 0 | 9 | http://qpclick.com/ |
| SMS | `3a82ddf564c0` | `com.android.update` | - | 0 | 8 | - |
| SMS | `7e3b62acdd7d` | `com.depositmobi` | - | 0 | 4 | - |
| SMS | `be169b7cffcb` | `com.depositmobi` | - | 0 | 4 | - |
| SMS | `0ba56840adf1` | `fhvm.vnnej` | - | 0 | 6 | - |
| SMS | `1a7dfc518b6e` | `com.han.phone` | - | 0 | 10 | http://WebXml.com.cn/ |
| SMS | `568069c670ee` | `com.googleapi.cover` | - | 0 | 6 | - |
| SMS | `58ed829d4fbf` | `org.google.app` | - | 0 | 6 | - |
| SMS | `61a0985f5d8d` | `com.depositmobi` | - | 0 | 4 | - |
| SMS | `76f7a5a1b747` | `com.operas.installs` | - | 0 | 3 | - |
| SMS | `94376b83d638` | `com.soft.android.appinstaller` | - | 0 | 3 | http://pomoby.ru/apiget/123 |
| SMS | `adc1c5f16947` | `com.android.adult` | - | 0 | 6 | - |
| SMS | `d542bced593c` | `com.app.android` | - | 0 | 6 | - |
| SMS | `2ab81e4fb2b3` | `com.software.android.install` | - | 0 | 6 | http://waply.ru/contacts.php |
| SMS | `344ac6a54f97` | `Jk7H.PwcD` | - | 0 | 2 | - |
| SMS | `3ffecb10f4f3` | `Jk7H.PwcD` | - | 0 | 2 | - |
| SMS | `72bfe1937f20` | `ad.notify1` | - | 0 | 3 | - |
| SMS | `b380fe9545e6` | `Jk7H.PwcD` | - | 0 | 2 | - |
| SMS | `cab9d6b0eadc` | `com.software.android.install` | - | 0 | 6 | http://androids-market.ru/register/ |
| SMS | `d91460ea4c32` | `Jk7H.PwcD` | - | 0 | 2 | - |
| SMS | `e230af636cf2` | `ad.notify1` | - | 0 | 3 | - |
| SMS | `046ecd12af42` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `0a2fcfaef156` | `eu.margaritasoft.firstdevelop` | - | 0 | 5 | http://joinload.ru/enter.php?auto=1 |
| SMS | `0c221fe6be18` | `com.software.application` | - | 0 | 5 | - |
| SMS | `0e3bc87be1cb` | `com.software.application` | - | 0 | 5 | - |
| SMS | `12513081d23c` | `com.software.application` | - | 0 | 5 | - |
| SMS | `1c47f6f65fde` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `1c8d8eee8419` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `2a3c789e5d05` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `2dbbbc4d6569` | `com.software.app` | - | 0 | 5 | - |
| SMS | `398f26b3d870` | `jp.bravo.honda` | - | 0 | 5 | http://wap4mobi.ru |
| SMS | `3ad08a20f2e3` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `3b26ac457a0e` | `com.software.app` | - | 0 | 5 | - |
| SMS | `3cff4af06708` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `3ff0e4f58a9e` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `4a5804a9db93` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `4cf78bb663ae` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `4f85637857f4` | `com.android.install` | - | 0 | 8 | - |
| SMS | `5019450365d4` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `528f5459eefe` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `62e0138f23d3` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `633c572abc1b` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `6963cfadf84a` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `70a8e2d09dc0` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `749543735990` | `ee.maestro.slaming` | - | 0 | 5 | http://joinmobil.ru |
| SMS | `758266faa7fc` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `787e2cf97c95` | `jp.bravo.honda` | - | 0 | 5 | http://wap4mobi.ru |
| SMS | `7a08de821e5d` | `com.software.application` | - | 0 | 5 | - |
| SMS | `9358ec7fae72` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `961b5b60c6cb` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `983f571484d7` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `a26f918ee2ed` | `com.satismangrooup.stlstart` | - | 0 | 4 | - |
| SMS | `a7ab5a265bf6` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `b48c0ddba3d1` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `bbc8b20ac8da` | `de.docherka.muter` | - | 0 | 5 | http://joinmobil.ru |
| SMS | `bccd49c72fc3` | `com.software.app` | - | 0 | 5 | - |
| SMS | `c5749b282483` | `com.software.app` | - | 0 | 5 | - |
| SMS | `c97ee4891857` | `com.satismangrooup.stlstart` | - | 0 | 4 | - |
| SMS | `cce08b425409` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `d8ed081eed9f` | `com.software.application` | - | 0 | 5 | http://androids-market.ru/register/ |
| SMS | `de3e4ec7af2e` | `com.software.application` | - | 0 | 5 | - |
| SMS | `e5f3464491d6` | `com.software.application` | - | 0 | 5 | - |
| SMS | `3350f12d5f7d` | `net.mybest` | - | 0 | 4 | - |
| SMS | `354eef2d8005` | `software.android` | - | 0 | 3 | - |
| SMS | `387fa245eabb` | `com.depositmobi` | - | 0 | 4 | - |
| SMS | `6ba9f1d1a93b` | `com.depositmobi` | - | 0 | 4 | - |
| SMS | `8c603d0f2372` | `com.depositmobi` | - | 0 | 4 | - |
| SMS | `b7c9b79106c7` | `com.depositmobi` | - | 0 | 4 | - |
| SMS | `c94c391d970a` | `com.depositmobi` | - | 0 | 4 | - |
| SMS | `39d2261327d3` | `com.googleapi.cover` | - | 0 | 6 | - |
| SMS | `3cd3dfe938de` | `com.soft.android.appinstaller` | - | 0 | 3 | http://pomoby.ru/apiget/123 |
| SMS | `434f0e990e1c` | `ru.google.app` | - | 0 | 6 | http://sms911.ru |
| SMS | `46f58cb79bdc` | `com.android.app` | - | 0 | 6 | - |
| SMS | `4c7cff06c30e` | `com.googleapi.cover` | - | 0 | 6 | - |
| SMS | `5204f2f3040f` | `com.googleapi.cover` | - | 0 | 6 | - |
| SMS | `6012c57855b8` | `com.google.app` | - | 0 | 6 | - |
| SMS | `61ff9e862ab1` | `com.android.apps` | - | 0 | 6 | - |
| SMS | `6370c9ce3e08` | `com.apps.android` | - | 0 | 6 | - |
| SMS | `63fa5da346b0` | `ru.app.android` | - | 0 | 6 | - |
| SMS | `654e9d805137` | `com.soft.common` | - | 0 | 3 | - |
| SMS | `7e7e0903ada2` | `com.android.apps` | - | 0 | 6 | - |
| SMS | `888d5c590d91` | `com.android.app` | - | 0 | 6 | - |
| SMS | `a77958021f97` | `com.apps.android` | - | 0 | 6 | - |
| SMS | `a82f0added10` | `com.app.android` | - | 0 | 6 | - |
| SMS | `b80063c7a388` | `net.android.apps` | - | 0 | 6 | - |
| SMS | `b913db485633` | `com.googleapi.cover` | - | 0 | 6 | - |
| SMS | `d9708f8269f8` | `com.android.apps` | - | 0 | 6 | - |
| SMS | `e835a34744bb` | `com.googleapi.cover` | - | 0 | 6 | - |
| SMS | `100eb6eb02ba` | `com.software.marketapp` | - | 0 | 5 | - |
| SMS | `29174c7af802` | `com.googleapi.org` | - | 0 | 5 | - |
| SMS | `34af6910ce02` | `com.software.app` | - | 0 | 5 | - |
| SMS | `3626ff6e6fec` | `com.googleapi.apps` | - | 0 | 5 | - |
| SMS | `7ba3a5c0d7ae` | `com.software.app` | - | 0 | 5 | - |
| SMS | `d627709fa89e` | `com.software.app` | - | 0 | 5 | - |
| SMS | `3a599c2619c1` | `com.kimi.app_taigame` | - | 0 | 3 | - |
| SMS | `79b18de3e791` | `com.soft.android.appinstaller` | - | 0 | 3 | - |
| SMS | `81a6fbe12bdc` | `software.android` | - | 0 | 3 | - |
| SMS | `b8d18baafdc2` | `software.android` | - | 0 | 3 | - |
| SMS | `1036a8d86fd6` | `Jk7H.PwcD` | - | 0 | 2 | - |
| SMS | `4b6c488b47a5` | `sbk.game.free` | - | 0 | 2 | http://mobiaz.net/mobi/imagea.htm |
| Riskware | `8e9382f99cc5` | `com.crh.hidgvk` | 139.196.6.152:8080, 116.62.181.149:8088 | 8 | 14 | - |
| Riskware | `afd17ec23409` | `com.vtj.idqdmb` | 139.196.6.152:8080, 114.215.110.10:9321 | 8 | 14 | - |
| Riskware | `ce3d4b8260ea` | `com.wcr.isoyor` | 121.199.50.100:9321, 121.41.8.87:8001 | 8 | 14 | - |
| Riskware | `2d8fabe63515` | `com.hec.qevsej` | 139.196.6.152:8080, 112.124.37.167:9321 | 8 | 12 | - |
| Riskware | `95e06b2eda5b` | `com.iqe.rnnalk` | 139.196.6.152:8080, 114.215.110.10:9321 | 8 | 12 | - |
| Riskware | `95f6a04174cb` | `com.tjy.xwnbxp` | 139.196.6.152:8080, 121.199.50.100:9321 | 8 | 12 | - |
| Riskware | `333982435a70` | `com.xiuxiu.bliaf` | 112.74.111.56:9039, 139.129.132.111:8001 | 8 | 16 | http://112.5.196.72:13888/ChargedNotify/app? |
| Riskware | `0c2ad2028cc2` | `com.lwn.rftjpi` | 116.62.181.149:8088, 59.110.19.6:9321 | 8 | 14 | - |
| Riskware | `5eb9716f666d` | `com.sow.fkswvr` | 139.196.6.152:8080, 121.199.50.100:9321 | 8 | 12 | - |
| Riskware | `14a3e30a9414` | `com.juyu.live` | 139.129.132.111:8001, 120.26.106.206:8088 | 8 | 16 | http://vov.io |
| Riskware | `958bbb3a959f` | `com.juyu.live` | 139.129.132.111:8001, 120.26.106.206:8088 | 8 | 16 | http://vov.io |
| Riskware | `9efe3f019212` | `com.juyu.live` | 139.129.132.111:8001, 120.26.106.206:8088 | 8 | 16 | http://vov.io |
| Riskware | `dcd99db21ac2` | `com.juyu.live` | 139.129.132.111:8001, 120.26.106.206:8088 | 8 | 16 | http://vov.io |
| Riskware | `7297cb7ccf02` | `com.juyu.live` | 139.129.132.111:8001, 120.26.106.206:8088 | 8 | 14 | http://vov.io |
| Riskware | `d31e438e6939` | `com.liu.smlsfh` | 116.62.181.149:8088, 59.110.19.6:9999 | 8 | 14 | - |
| Riskware | `7133be82c8ff` | `com.mqq.cvshpe` | 116.62.181.149:8088, 59.110.19.6:9321 | 8 | 14 | - |
| Riskware | `9c6c0b7cda3b` | `com.ksz.ambfkb` | 116.62.181.149:8088, 47.104.56.64:9321 | 8 | 14 | - |
| Riskware | `a203e956fe28` | `com.ozk.imrbyo` | 116.62.181.149:8088, 47.104.56.64:9321 | 8 | 14 | - |
| Riskware | `95864957c30d` | `com.asdbvg.asba` | 139.129.132.111:8001, 120.26.106.206:8088 | 4 | 13 | http://wap.tyread.com/identifyingCode |
| Riskware | `024191aedbf1` | `com.nny.ihlhin` | 112.74.111.56:9039, 1.1.1.1:256 | 8 | 14 | - |
| Riskware | `1337f7e2dfd9` | `com.inn.zusfwl` | 112.74.111.56:9039, 116.62.181.149:8088 | 8 | 14 | - |
| Riskware | `22a2ee5f17d1` | `com.jks.gfyems` | 112.74.111.56:9039, 1.1.1.1:256 | 8 | 14 | - |
| Riskware | `28a34e16d924` | `com.eaf.mepntz` | 112.74.111.56:9039, 116.62.181.149:8088 | 8 | 14 | - |
| Riskware | `45c558cb731b` | `com.wnz.hzapuo` | 116.62.181.149:8088, 116.62.181.149:8080 | 8 | 14 | - |
| Riskware | `60746c5009ed` | `com.xpa.nnqyvk` | 112.74.111.56:9039, 1.1.1.1:256 | 8 | 14 | - |
| Riskware | `8c154633aa23` | `com.zvv.vqbysj` | 112.74.111.56:9039, 116.62.181.149:8088 | 8 | 14 | - |
| Riskware | `09cd2516f118` | `com.bei.olsskg` | 116.62.181.149:8088 | 8 | 14 | - |
| Riskware | `0e91035ab0be` | `com.qtc.rllijf` | 116.62.181.149:8088 | 8 | 14 | - |
| Riskware | `13e5a486be69` | `com.gtk.iornkj` | 116.62.181.149:8088 | 8 | 14 | - |
| Riskware | `91eb23d2b41c` | `com.kwl.dmjino` | 116.62.181.149:8088 | 8 | 14 | - |
| Riskware | `a197a370e276` | `com.qfp.wmffol` | 112.74.111.56:9039 | 8 | 14 | - |
| Riskware | `ddb9ff27d924` | `com.rvw.tqcqaq` | 116.62.181.149:8088 | 8 | 14 | - |
| Riskware | `ed531850f5ad` | `com.fey.ibqtvr` | 112.74.111.56:9039 | 8 | 14 | - |
| Riskware | `f5ba8c96d4ea` | `com.lmm.bqvmid` | 112.74.111.56:9039 | 8 | 14 | - |
| Riskware | `02f42913c679` | `com.hippo.ehviewer` | - | 8 | 15 | http://wap.tyread.com/identifyingCode |
| Riskware | `3cb123a7425c` | `xsld.mbb.snbgru.osbfibnb` | - | 8 | 14 | http://wap.tyread.com/identifyingCode |
| Riskware | `9ae22118c155` | `xsld.mbb.brtvfd.aymjnmfk` | - | 8 | 14 | http://wap.tyread.com/identifyingCode |
| Riskware | `1ab7d1135781` | `com.yjc.drhalw` | - | 5 | 14 | - |
| Riskware | `23c250bc8d30` | `ttre.apolo.dataosha` | 139.129.132.111:8001, 114.215.27.211:8012 | 0 | 13 | http://121.40.206.235/do/apiData!doState.shtm |
| Riskware | `0bd8b06ffeae` | `com.ymn.wzrhus` | 139.196.6.152:8080, 59.110.19.6:9999 | 0 | 14 | - |
| Riskware | `12e93fc589df` | `com.nrl.hsmjav` | 139.196.6.152:8080, 59.110.19.6:9999 | 0 | 14 | - |
| Riskware | `2bc027920ef7` | `com.ouu.hthkbt` | 139.196.6.152:8080, 59.110.19.6:9999 | 0 | 14 | - |
| Riskware | `6321b40379af` | `com.dgs.fvxbzv` | 139.196.6.152:8080, 59.110.19.6:9999 | 0 | 14 | - |
| Riskware | `66360b781597` | `com.sru.vzcvcu` | 139.196.6.152:8080, 59.110.19.6:9999 | 0 | 14 | - |
| Riskware | `777f9668176d` | `com.vso.tzmmut` | 139.196.6.152:8080, 59.110.19.6:9999 | 0 | 14 | - |
| Riskware | `a2e8bf1aa4be` | `com.nav.ftkhui` | 139.196.6.152:8080, 59.110.19.6:9999 | 0 | 14 | - |
| Riskware | `c6f5f8530b58` | `com.mhd.ifanph` | 139.196.6.152:8080, 116.62.181.149:8088 | 0 | 14 | - |
| Riskware | `e70c20d8727a` | `com.txd.sqhsmv` | 139.196.6.152:8080, 59.110.19.6:9999 | 0 | 14 | - |
| Riskware | `e7d9e67c330c` | `com.dux.nosnxo` | 139.196.6.152:8080, 59.110.19.6:9999 | 0 | 14 | - |
| Riskware | `f2e55dcaf868` | `com.sfo.njipir` | 139.196.6.152:8080, 59.110.19.6:9999 | 0 | 14 | - |
| Riskware | `f9a67e4afb76` | `com.rlr.nnfazr` | 139.196.6.152:8080, 59.110.19.6:9999 | 0 | 14 | - |
| Riskware | `fdc1671bfb46` | `com.dix.iqmacx` | 139.196.6.152:8080, 59.110.19.6:9999 | 0 | 14 | - |
| Riskware | `96537ee90460` | `com.fruit.zgly` | 121.43.109.148:88, 121.40.167.87:8080 | 0 | 12 | http://121.40.167.87:8080/t.jsp |
| Riskware | `fc06f2033d98` | `com.ksy.cn21` | 113.105.94.141:9888, 121.40.109.196:8088 | 0 | 10 | - |
| Riskware | `f81014d79868` | `com.sf3jowD.owlkvc` | 123.206.207.176:10002 | 0 | 14 | http://114.55.249.11:8700/spApi/getOrderInfo. |
| Riskware | `98865a604330` | `com.aio.downloader` | 2001:4860:4860::8888:443 | 0 | 13 | http://welaf.com/fun/share.php?id= |
| Riskware | `5f3261fa5734` | `melody.billy.joel.cahgu.joh` | 2001:4860:4860::8888:443 | 0 | 8 | http://goo.gl/8Rd3yj |
| Riskware | `619eb050d1cc` | `com.softfun.fastfinger` | 2001:4860:4860::8888:443 | 0 | 4 | http://googleads.g.doubleclick.net/mads/stati |
| Riskware | `a90d709fc479` | `ly.pp.justpiano` | 117.135.141.99:3000 | 0 | 4 | http://mobads.baidu.com:80/cpro/ui/mads.php |
| Riskware | `5730562b7620` | `ykjfn.diqY.Ghjxj` | 115.29.173.224:8082, 27.50.130.152:8102 | 0 | 12 | http://alog.umeng.com/app_logs |
| Riskware | `1c2569ff9648` | `com.mtj.qaomgx` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `461b920c7158` | `com.book2345.reader` | - | 0 | 11 | https://github.com/mcxiaoke/packer-ng-plugin |
| Riskware | `7d105a9a51d2` | `com.ezb.gjqogp` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `8c8faf77569c` | `com.YMH.av` | 2001:4860:4860::8888:443 | 0 | 2 | http://iapp.yx93.com:8881/ |
| Riskware | `c62550863338` | `com.lwj.rfujqw` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `87600c5ef7be` | `com.choujiang300` | 2001:4860:4860::8888:443 | 0 | 6 | http://bbs.e4asoft.com |
| Riskware | `ab9fd722130b` | `com.egfsh` | 2001:4860:4860::8888:443 | 0 | 9 | http://bbs.e4asoft.com |
| Riskware | `0a2e7573db79` | `com.emysi.kkoe.idej` | - | 0 | 8 | - |
| Riskware | `5ee6bc8228f7` | `com.binlelaquanquan` | 2001:4860:4860::8888:443 | 0 | 2 | http://iapp.yx93.com:8881/ |
| Riskware | `b4701390902b` | `com.gzjj.njue` | - | 0 | 8 | - |
| Riskware | `b902c05f113e` | `com.jusebaohe` | - | 0 | 8 | http://tv.cztv.com/vplay/ |
| Riskware | `3147a34f3ee3` | `com.android.app253480` | 2001:4860:4860::8888:443 | 0 | 7 | http://api.cliphot.me |
| Riskware | `3f432bc60c6f` | `com.giwifi.xyc` | 2001:4860:4860::8888:443 | 0 | 4 | http://iapp.yx93.com:8881/ |
| Riskware | `c2bfeccd87d5` | `cn.d.vdfrt.hkb` | - | 0 | 6 | - |
| Riskware | `b14466499b1e` | `mobile.org.blackmart.market` | - | 0 | 5 | http://www.youtube.com/embed/ |
| Riskware | `5db1a5abcf06` | `com.Ay.webapp` | - | 0 | 4 | http://bbs.e4asoft.com |
| Riskware | `1a08d29c1d60` | `com.wac.naktdh` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `1da2b48f7604` | `com.fyq.hqjqes` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `23a34f10d715` | `com.szs.barbun` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `2ba81c1af6ba` | `com.jpi.mtcuvq` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `37d1c6f09d4f` | `com.apr.owmubg` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `3dfe247cb3da` | `com.bol.ktzddo` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `4b80a79a8f2c` | `com.got.ndrnsi` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `5bf7cf277627` | `com.wqj.kubfgy` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `6904aa23c492` | `com.rbm.jhfnzt` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `7149dc2820a9` | `com.utw.tswmlp` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `76bca5f14796` | `com.nty.inzjdq` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `7dba81f41f9f` | `com.L530Ih1I800771au4` | 192.168.18.9:8080 | 0 | 23 | http://115.29.97.128:8010/count.php |
| Riskware | `82e05ac9281e` | `com.btl.cozwsv` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `93755be17477` | `com.bianbianqipao.ju` | 2001:4860:4860::8888:443 | 0 | 6 | http://bbs.e4asoft.com |
| Riskware | `b120ba7a16cb` | `com.aql.xgyhdk` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `baed7bb47724` | `com.tfh.woxyeu` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `bb19b122649b` | `com.vlv.xwjkdc` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `bb2014b52904` | `com.gww.tcppzo` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `e4a18224717c` | `com.gyb.esbrlz` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `f1eeb49aa73c` | `com.fczxt` | 2001:4860:4860::8888:443 | 0 | 6 | http://bbs.e4asoft.com |
| Riskware | `fca583681ffc` | `com.xto.gxaulz` | 116.62.181.149:8088 | 0 | 15 | - |
| Riskware | `0e5b5fa86172` | `mob.wu.hece.fofocuwera` | - | 0 | 6 | http://apk-market.net/l2/1cc938c5f217ad227f44 |
| Riskware | `6a0706858b9c` | `com.bowi.kaqot.nfs.nolimits` | - | 0 | 6 | http://apk-market.net/l2/237fba0d544dda90fe40 |
| Riskware | `e8df7f2df523` | `com.zbtzz.whss` | 2001:4860:4860::8888:443 | 0 | 4 | http://iapp.yx93.com:8881/ |
| Riskware | `0cc167094a3b` | `com.free.appdownload` | 2001:4860:4860::8888:443 | 0 | 2 | http://serialcracksearch.com/ |
| Riskware | `237fbe3d0d7a` | `com.zfvbtz.zfvbtzctkd` | - | 0 | 9 | http://211.154.151.196:8081/tenpay/payment/no |
| Riskware | `fcb9327ba24f` | `com.yourpornapp.app.tnaflix` | - | 0 | 4 | http://www.yourpornapp.com/api/acra.php |
| Riskware | `fd93f62c6642` | `com.qq.djdg` | 121.42.8.181:81 | 0 | 2 | http://app.yx93.com:888/iApp3.aspx?imei= |
| Riskware | `02ec2f83ef60` | `biz.bibnbjiqspzq.zombiedeaddefense` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Zombie |
| Riskware | `0874b9451757` | `edu.stvsekpobcvazb.cookiejam` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Cookie |
| Riskware | `08b6b6bc86d3` | `com.rbfce.nova3freedomedition` | 2001:4860:4860::8888:443 | 0 | 0 | http://wezzx.ru/apkpril?keyword=NOVA |
| Riskware | `108c371ed742` | `net.dgoizzrboarj.legendasura` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Legend |
| Riskware | `1a072d4b2640` | `biz.kdhcqamnesk.fingermyassuk` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Finger |
| Riskware | `1ea851b32223` | `eu.zjtrwngfld.subwaysurferssurf` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Subway |
| Riskware | `337203ddf60e` | `info.zfwptbpr.elevatorescape` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Elevator |
| Riskware | `3b72cd582242` | `com.rsuaagb.coloringforkidchristmas` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Coloring |
| Riskware | `3fbb4e313ec3` | `biz.rofoqkirpsksgk.wwek` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=WWE |
| Riskware | `7369d8db8516` | `com.zu.zu` | 2001:4860:4860::8888:443 | 0 | 0 | - |
| Riskware | `986dc8b2b3ac` | `biz.gvavytzagujco.bsplayer` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Bsplayer |
| Riskware | `9f2ceccee872` | `edu.drausrppvkk.survivalcraftinspectoratenorgeas` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Survival |
| Riskware | `a90f7284d1ef` | `edu.acggveteuicit.diskdiggerpro` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=DiskDigger |
| Riskware | `b3f7f923817a` | `biz.kpaspfzdacvige.syberiafull` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Syberia |
| Riskware | `ba2d74626c76` | `info.ubigulkusozzii.extremeoffroadsuvsimulator` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Extreme |
| Riskware | `ca97f2559982` | `edu.jwnnvvwxn.playwithyourdogdalmatian` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Play |
| Riskware | `d24a820a40b7` | `eu.vsvkmxwselz.subwaysurfersindir` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Subway |
| Riskware | `d4761049e089` | `com.zu.zu` | 2001:4860:4860::8888:443 | 0 | 0 | - |
| Riskware | `e2d39cb7cb3a` | `org.xrghvekyshx.galaxyvoyage` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Galaxy |
| Riskware | `ff2bf2981e97` | `com.uqmlfxuwcjriz.subwaysurfersarabia` | 2001:4860:4860::8888:443 | 0 | 0 | http://sppromo.ru/apps.php?s=Subway |
| Riskware | `06d32f50648e` | `uWWQ.vJCb.Chj` | - | 0 | 23 | - |
| Riskware | `f2086e804cf7` | `ocgfbr.rvVwGbzo.UsLYXH` | 115.29.173.224:8082 | 0 | 12 | http://alog.umeng.com/app_logs |
| Riskware | `27f391c47a57` | `com.yourpornapp.app.yourpornapp` | - | 0 | 4 | http://www.yourpornapp.com/api/acra.php |
| Riskware | `7695ff971fcf` | `com.yourpornapp.app.tnaflix` | - | 0 | 4 | http://goo.gl/8Rd3yj |
| Riskware | `a7fe590bffd4` | `com.pl.xx.ttaxp.yk_yxgl` | - | 0 | 10 | - |
| Riskware | `288cfda788b4` | `com.cjmh.com` | - | 0 | 6 | http://iapp.yx93.com:8881/ |
| Riskware | `32fc31d15676` | `com.androidemu.xuereninfwaps` | - | 0 | 3 | http://www.romfind.com/nes-roms.html?sid=YONG |
| Riskware | `2b595bdb3f87` | `com.lanyanbiaobai.app` | - | 0 | 6 | http://bbs.e4asoft.com |
| Riskware | `656a73b23fee` | `com.nightimebabes_10176.com` | - | 0 | 6 | https://androidquery.appspot.com |
| Riskware | `223c68282153` | `com.guenwr.fsrrjhkb` | - | 0 | 13 | http://%1$s/dc/sync_adr |
| Riskware | `34f3f44be338` | `kcc.football` | - | 0 | 7 | - |
| Riskware | `41f7dea121a2` | `com.mkvxnt.gmvpiziq` | - | 0 | 13 | http://%1$s/dc/sync_adr |
| Riskware | `429608c33176` | `com.uobsnp.qgkzlmuu` | - | 0 | 13 | http://wap.tyread.com/identifyingCode |
| Riskware | `6d9ebc24f742` | `com.scsfdx.mdxofvpj` | - | 0 | 13 | http://wap.tyread.com/identifyingCode |
| Riskware | `6ff3a486da75` | `com.bxkxea.xhenngny` | - | 0 | 13 | http://%1$s/dc/sync_adr |
| Riskware | `8e30cf7ea386` | `com.jlksdh.anxolxoh` | - | 0 | 13 | http://%1$s/dc/sync_adr |
| Riskware | `a21bd30b6c31` | `com.hcpbkc.zuofvwqz` | - | 0 | 13 | http://%1$s/dc/sync_adr |
| Riskware | `abd66c52894d` | `com.ljcchz.uistybxm` | - | 0 | 13 | http://%1$s/dc/sync_adr |
| Riskware | `af0749f49000` | `com.guolingzd.agcall` | - | 0 | 16 | http://202.105.136.106:11314 |
| Riskware | `c31c92c704d4` | `com.gkzvyh.jbvyzdgs` | - | 0 | 13 | http://%1$s/dc/sync_adr |
| Riskware | `cc62549721d3` | `com.nxkajc.seiepmlk` | - | 0 | 13 | http://%1$s/dc/sync_adr |
| Riskware | `cfd554c26914` | `com.android.phonemanager` | - | 0 | 12 | http://alog.umeng.com/app_logs |
| Riskware | `d731745a96c4` | `com.vtwonp.yvmbggcf` | - | 0 | 13 | http://%1$s/dc/sync_adr |
| Riskware | `eb976917d314` | `com.zylwxv.ymdcrjxk` | - | 0 | 13 | http://wap.tyread.com/identifyingCode |
| Riskware | `6b9f8b478ec5` | `com.qzdkz.java` | - | 0 | 3 | http://iapp.yx93.com:8881/ |
| Riskware | `90fd37ea2ca7` | `com.newfruit.game.ff` | - | 0 | 12 | http://10.10.32.105:9092/api/inappMsg/ |
| Riskware | `5707673692a5` | `com.x7knn.rc5cy` | - | 0 | 10 | http://120.26.106.206:8088 |
| Riskware | `1ed7da1aaa0c` | `com.feelingtouch.mpfxizd` | - | 0 | 4 | http://da.mmarket.com/mmsdk/mmsdk?func=mmsdk: |
| Riskware | `6318af394515` | `com.gangayang.ldzj2016gq.sohuwan` | - | 0 | 9 | http://10.10.32.105:9092/api/inappMsg/ |
| Riskware | `7e3b41e7d184` | `com.pretty.white.bp` | - | 0 | 9 | http://10.10.32.105:9092/api/inappMsg/ |
| Riskware | `7f95942a8a6e` | `com.xin.yyzs` | - | 0 | 4 | http://iapp.yx93.com:8881/ |
| Riskware | `06572cb618ce` | `com.metasploit.stage` | 192.168.15.27:8080 | 0 | 14 | - |
| Riskware | `51a57704e4ee` | `com.metasploit.stage` | 172.20.0.130:443 | 0 | 14 | - |
| Riskware | `fe85fcb1e7cf` | `com.stuntcarracer.zx` | 5.45.75.4:80 | 0 | 10 | - |
| Riskware | `125293f3e48e` | `XLM.laosiji` | - | 1 | 6 | http://iapp.yx93.com:8881/ |
| Riskware | `320160c02f28` | `com.lc.cjj` | - | 0 | 3 | http://iapp.yx93.com:8881/ |
| Riskware | `4214a8bdcc62` | `com.hzhawep` | - | 0 | 4 | http://bbs.e4asoft.com |
| Riskware | `a4944b7ec6e4` | `vgasl.mujzna.zunlt.jttyiv` | - | 0 | 7 | - |
| Riskware | `4e6f033536ab` | `cn.net.tencet.qq.weixin.org` | - | 0 | 13 | http://notify.msp.hk/notify.htm |
| Riskware | `a10937116669` | `com.diaoyu.syw` | - | 1 | 2 | http://iapp.yx93.com:8881/ |
| Riskware | `b0435e57793d` | `com.duiwei.grsmlh` | - | 0 | 1 | http://iapp.yx93.com:8881/ |
| Riskware | `f8dbfde145cd` | `com.baoruan.lewan` | - | 0 | 6 | http://3gdh.cn/suggest?type=iphone |
| Riskware | `7db2884cc871` | `com.gbwhatsapp` | - | 0 | 14 | https://foursquare.com/ |
| Riskware | `2153e73701ac` | `s.leng.mm` | - | 0 | 4 | http://app.yx93.com:888/iApp3.aspx?imei= |
| Riskware | `9118ea5026c1` | `com.ble.gumiwk` | - | 0 | 14 | - |
| Riskware | `9bdc9d9cf8c5` | `com.mkz.zcrzws` | - | 0 | 14 | - |
| Riskware | `adbb68c61741` | `com.hjm.wtephg` | - | 0 | 14 | - |
| Riskware | `e16b3002a298` | `android.upgaraa.shah` | - | 0 | 3 | https://api.telegram.org/bot |
| Riskware | `1caa119d00cd` | `com.wzry.com` | - | 0 | 3 | http://iapp.yx93.com:8881/ |
| Riskware | `54aa342d9868` | `com.kongjian.liuyan` | - | 0 | 8 | http://app.yx93.com:888/iApp3.aspx?imei= |
| Riskware | `c32e26ec1f1b` | `com.dh` | - | 0 | 3 | http://iapp.yx93.com:8881/ |
| Riskware | `c54511d543fd` | `com.dashenggame` | - | 0 | 3 | - |
| Riskware | `048add518fe4` | `com.qq.djdg` | - | 0 | 4 | http://app.yx93.com:888/iApp3.aspx?imei= |
| Riskware | `25bfd0792e08` | `com.qq.mpz` | - | 0 | 4 | http://app.yx93.com:888/iApp3.aspx?imei= |
| Riskware | `2d10b7abd63f` | `com.qq.shuazuan` | - | 0 | 4 | http://app.yx93.com:888/iApp3.aspx?imei= |
| Riskware | `40899290ba4d` | `com.qq.qqxjdg` | - | 0 | 4 | http://app.yx93.com:888/iApp3.aspx?imei= |
| Riskware | `fb68baff0688` | `com.ho.gaja.giwepe` | - | 0 | 6 | http://apk-market.net/l2/b5bdde8cfa927e0cc06b |
| Riskware | `05c71d6cd338` | `com.hihi.clash.royale` | - | 0 | 6 | http://apk-market.net/l2/1eefee1c0dde237c4a53 |
| Riskware | `0ed552fcb14d` | `com.video.player.xxx.super.girl.sett` | - | 0 | 1 | - |
| Riskware | `85de232760a4` | `com.chijiyuyin` | - | 0 | 3 | http://iapp.yx93.com:8881/ |
| Riskware | `875a672799ee` | `com.suihun.dqsq` | - | 0 | 2 | http://iapp.yx93.com:8881/ |
| Riskware | `1c1fc5dc1879` | `com.qilin.mcjson` | - | 0 | 2 | http://iapp.yx93.com:8881/ |
| Riskware | `5294ea4c24f0` | `air.liba.clash.royale` | - | 0 | 6 | http://apk-market.net/l2/d23ec6f6d9f725b02265 |
| Riskware | `2aeef8181f0b` | `com.wifihaker.z` | - | 0 | 4 | - |
| Riskware | `56bff4bcc3ef` | `com.newapp` | - | 0 | 4 | http://bbs.e4asoft.com |
| Riskware | `e405c08d1021` | `com.xiao.ht.kum` | - | 0 | 4 | http://211.154.151.196:8081/tenpay/payment/no |
| Riskware | `25470d804bbf` | `com.jbqipao` | - | 0 | 3 | http://iapp.yx93.com:8881/ |
| Riskware | `63a7e42d4e3b` | `com.gbhvg` | - | 0 | 3 | http://iapp.yx93.com:8881/ |
| Riskware | `7e0526fc6834` | `com.xgbs` | - | 0 | 3 | http://iapp.yx93.com:8881/ |
| Riskware | `a7335a2fa5aa` | `com.koksfeehha.bubble0703` | - | 0 | 3 | http://code.google.com |
| Riskware | `eca900d93187` | `com.i7babf9c28a66f7b3` | - | 0 | 3 | http://iapp.yx93.com:8881/ |
| Riskware | `2af9ae48cc4e` | `biz.western.dad.smooth.development` | - | 0 | 1 | https://support.google.com/accounts/topic/310 |
| Riskware | `86bbb04e6d1f` | `com.structure.peace.lake.forget.deer` | - | 0 | 1 | https://support.google.com/accounts/topic/310 |
| Riskware | `a4ad9194093c` | `com.wushang666` | - | 0 | 1 | http://iapp.yx93.com:8881/ |
| Riskware | `df23ee9c0536` | `com.antivirus.web.best.sample.version` | - | 0 | 1 | - |
| Riskware | `ff50664291e4` | `com.fastsystem` | - | 0 | 1 | http://iapp.yx93.com:8881/ |
