#!/usr/bin/env python3
"""Proje makalesini (Türkçe, .docx) üretir: docs/rapor/Makale_Redroid_Hibrit_Analiz.docx"""
from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = Path(__file__).resolve().parent
FIGS = HERE / "figs"
OUT = HERE / "Makale_Redroid_Hibrit_Analiz.docx"

FONT = "Times New Roman"
GRAY = RGBColor(0x55, 0x55, 0x55)

doc = Document()
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
for side in ("left_margin", "right_margin"):
    setattr(sec, side, Cm(2.3))
sec.top_margin = sec.bottom_margin = Cm(2.2)

st = doc.styles["Normal"]
st.font.name = FONT
st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
st.paragraph_format.space_after = Pt(5)
st.paragraph_format.line_spacing = 1.12

for name, size in (("Heading 1", 13), ("Heading 2", 11.5)):
    h = doc.styles[name]
    h.font.name = FONT
    h.font.size = Pt(size)
    h.font.bold = True
    h.font.color.rgb = RGBColor(0, 0, 0)
    rfonts = h.element.rPr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        h.element.rPr.append(rfonts)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(a), FONT)
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        if rfonts.get(qn(a)) is not None:
            del rfonts.attrib[qn(a)]
    h.paragraph_format.space_before = Pt(12 if name == "Heading 1" else 8)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True

fig_no = [0]
tab_no = [0]


def para(text="", bold_lead=None, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=None, italic=False, after=None):
    p = doc.add_paragraph()
    p.alignment = align
    if bold_lead:
        r = p.add_run(bold_lead)
        r.bold = True
        if size:
            r.font.size = Pt(size)
    r = p.add_run(text)
    r.italic = italic
    if size:
        r.font.size = Pt(size)
    if after is not None:
        p.paragraph_format.space_after = Pt(after)
    return p


def bullets(items):
    for it in items:
        p = doc.add_paragraph(style="List Bullet")
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(2)
        if isinstance(it, tuple):
            p.add_run(it[0]).bold = True
            p.add_run(it[1])
        else:
            p.add_run(it)


def figure(fname, caption, width_cm=16):
    fig_no[0] += 1
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(FIGS / fname), width=Cm(width_cm))
    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = c.add_run(f"Şekil {fig_no[0]}. ")
    r.bold = True
    r.font.size = Pt(9.5)
    r2 = c.add_run(caption)
    r2.font.size = Pt(9.5)
    c.paragraph_format.space_after = Pt(10)
    return fig_no[0]


def shade(cell, hex_fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tcPr.append(shd)


def table(caption, header, rows, widths_cm, bold_rows=(), align_right_from=1, font=9.5, center_cols=None):
    tab_no[0] += 1
    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.keep_with_next = True
    r = c.add_run(f"Tablo {tab_no[0]}. ")
    r.bold = True
    r.font.size = Pt(9.5)
    c.add_run(caption).font.size = Pt(9.5)
    t = doc.add_table(rows=1 + len(rows), cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for j, wcm in enumerate(widths_cm):
        t.columns[j].width = Cm(wcm)
    for i, row in enumerate([header] + rows):
        for j, val in enumerate(row):
            cell = t.rows[i].cells[j]
            cell.width = Cm(widths_cm[j])
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(1)
            centered = (j in center_cols) if center_cols is not None else (j >= align_right_from)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if centered else WD_ALIGN_PARAGRAPH.LEFT
            run = p.add_run(str(val))
            run.font.size = Pt(font)
            if i == 0 or (i - 1) in bold_rows:
                run.bold = True
            if i == 0:
                shade(cell, "E8EEF7")
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return tab_no[0]


# ---------------------------------------------------------------------------
# Başlık
# ---------------------------------------------------------------------------
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("Redroid Tabanlı İzole Ortamda Hibrit (Statik + Dinamik) Analiz ile\nAndroid Zararlı Yazılımlarının Çok Sınıflı Tespiti")
r.bold = True
r.font.size = Pt(16)
t.paragraph_format.space_after = Pt(8)

a = doc.add_paragraph()
a.alignment = WD_ALIGN_PARAGRAPH.CENTER
a.add_run("Eren Kaptan, Yavuz Selim Kaya").font.size = Pt(11.5)
a.paragraph_format.space_after = Pt(0)
b = doc.add_paragraph()
b.alignment = WD_ALIGN_PARAGRAPH.CENTER
rb = b.add_run("Mobil Güvenlik Dersi Dönem Projesi · Ders Sorumlusu: Dr. Ömer Kiraz · Aralık 2026")
rb.font.size = Pt(10)
rb.font.color.rgb = GRAY
b.paragraph_format.space_after = Pt(14)

para(
    "Bu çalışmada, CICMalDroid 2020 veri setinin beş orijinal sınıfına (Benign, Adware, Banking, SMS, Riskware) ait "
    "Android uygulamalarını sınıflandıran uçtan uca bir hibrit analiz sistemi sunulmaktadır. Sistem; Androguard ile "
    "76 statik öznitelik çıkarır, her APK'yı izole bir KVM sanal makinesi içindeki temiz bir Redroid (Android 11) "
    "container'ında 180 saniye boyunca monkey etkileşimiyle çalıştırarak yalnızca hedef sürecin logcat ve strace "
    "kayıtlarından 53 dinamik öznitelik üretir ve bu iki görünümü SHA-256 anahtarıyla 129 boyutlu ortak bir şemada "
    "birleştirir. Altı paralel container ile 1.153 dinamik koşum yaklaşık 10 saatte tamamlanmış; 926 temiz koşum "
    "(%80,3) eğitim için kullanılmıştır. Aynı uygulama ailesinin eğitim ve test kümelerine dağılmasını engelleyen "
    "grup-güvenli bölme ile değerlendirilen Random Forest modeli, 185 örneklik test kümesinde %90,8 doğruluk ve "
    "0,899 Macro-F1 elde etmiştir. Ablation deneyleri sınıflandırma başarısının büyük bölümünün statik özniteliklerden "
    "geldiğini (yalnız statik: 0,894; yalnız dinamik: 0,684 Macro-F1), dinamik özniteliklerin ise tek başına anlamlı "
    "ancak statik görünüme sınırlı ek katkı sağlayan bir sinyal taşıdığını göstermektedir. 5 katlı gruplu çapraz "
    "doğrulamada statik ve hibrit modeller aynı ortalamaya (0,883) ulaşmış; dinamik katkının sınırlı kalmasının nedenleri "
    "(kapalı ağ, SIM/telefon altyapısının olmaması, eski hedef SDK'lı örneklerin Android 11'de çökmesi, rastgele etkileşim) "
    "ölçümlerle incelenmiştir. SHAP'te öne çıkan minSdk/targetSdk özniteliklerinin hem dönemsel bir veri seti farkını hem de "
    "Android 6.0 öncesi izin modelinin kötüye kullanımını yansıttığı gösterilmiştir. 60/180/300 saniyelik süre "
    "karşılaştırması, davranış göstergelerinin büyük ölçüde ilk 60 saniyede ortaya çıktığını, 180 saniyenin ise "
    "300 saniyelik sistem çağrısı izinin %78,8'ini yakaladığını ortaya koymaktadır. Ayrıca Banking örneklerinin "
    "%39'unda (95/246) monkey olay enjeksiyonunun tamamen engellendiği gözlenmiş; bu durum etkileşim engelleyen bir "
    "kaçınma davranışı olarak raporlanmıştır. Eğitilen model, yeni bir APK'yı aynı boru hattından geçirip tahmin, "
    "analiz durumu ve SHAP açıklaması sunan bir Streamlit paneline entegre edilmiştir.",
    bold_lead="Özet — ",
    size=10,
)
para("Android zararlı yazılım, hibrit analiz, Redroid, strace, logcat, Random Forest, SHAP, CICMalDroid 2020",
     bold_lead="Anahtar Kelimeler — ", size=10, italic=True, after=10)

# ---------------------------------------------------------------------------
doc.add_heading("1. Giriş", level=1)
para(
    "Android, mobil işletim sistemleri arasındaki yüksek pazar payı nedeniyle zararlı yazılım geliştiricilerinin "
    "birincil hedefidir. Zararlı uygulamalar yalnızca sayıca artmakla kalmamakta; reklam dolandırıcılığından "
    "bankacılık kimlik bilgisi hırsızlığına, ücretli SMS gönderiminden istenmeyen izin kullanımına kadar farklı "
    "amaçlara hizmet eden ailelere ayrışmaktadır. Bu nedenle bir uygulamanın yalnızca \"zararlı / zararsız\" "
    "olarak işaretlenmesi yerine hangi kategoriye ait olduğunun belirlenmesi, olay müdahalesi ve risk önceliklendirmesi "
    "açısından daha değerlidir."
)
para(
    "Statik analiz (izinler, API çağrıları, DEX yapısı) hızlıdır ve uygulamayı çalıştırmayı gerektirmez; ancak "
    "gizleme (obfuscation), dinamik kod yükleme ve şifrelenmiş yükler karşısında kör kalabilir. Dinamik analiz ise "
    "uygulamanın çalışma anındaki davranışını (sistem çağrıları, ağ bağlantıları, log olayları) gözlemler; buna karşılık "
    "maliyetlidir, emülatör tespiti gibi kaçınma tekniklerine açıktır ve güvenli bir izolasyon altyapısı gerektirir. "
    "İki görünümü birleştiren hibrit yaklaşımlar, her birinin zayıflığını diğerinin gücüyle telafi etmeyi amaçlar."
)
para(
    "Bu projede hedef, Redroid (Docker içinde çalışan Android) üzerinde statik ve dinamik analizi birlikte gerçekleştiren, "
    "eğitilmiş bir makine öğrenmesi modeliyle yeni APK'ları beş sınıfta sınıflandırabilen ve sonucu açıklanabilir biçimde "
    "sunan uçtan uca bir sistem geliştirmektir. Çalışmanın katkıları şunlardır:"
)
bullets(
    [
        ("İzole ve tekrarlanabilir dinamik analiz altyapısı: ", "ağ erişimi kapatılmış bir KVM sanal makinesi içinde, her APK için "
         "sıfırdan başlatılan, ARM→x86 çeviri katmanı ve statik strace içeren özel bir Redroid imajıyla altı paralel analiz slotu."),
        ("Ölçüm disiplini: ", "logcat ve strace kayıtlarının yalnızca hedef uygulamanın PID'ine filtrelenmesi; başarısız ve eksik "
         "koşumların ayrı tutulması ve ölçülemeyen özniteliklerin 0 yerine NaN olarak bırakılması."),
        ("Sızıntısız değerlendirme: ", "geliştirici sertifikası ve paket adına dayalı gruplama ile StratifiedGroupKFold bölmesi."),
        ("Kapsamlı deneyler: ", "yedi öznitelik alt kümesiyle ablation, SHAP açıklanabilirliği, 60/180/300 saniyelik süre "
         "karşılaştırması ve container kaynak kullanımı ölçümü."),
        ("Canlı tarama paneli: ", "yüklenen APK'yı eğitimle birebir aynı boru hattından geçiren Streamlit uygulaması."),
    ]
)

# ---------------------------------------------------------------------------
doc.add_heading("2. İlgili Çalışmalar", level=1)
para(
    "Statik analiz tabanlı tespitte Drebin [1], izinler, API çağrıları ve bileşen bilgilerinden oluşan geniş bir öznitelik "
    "uzayında doğrusal sınıflandırıcıyla yüksek tespit oranları raporlamıştır. MaMaDroid [2] ise API çağrı dizilerini "
    "soyutlanmış Markov zincirleriyle modelleyerek zaman içinde değişen uygulamalara karşı daha dayanıklı bir temsil önermiştir. "
    "Bu çalışmalar statik özniteliklerin güçlü bir ayırt edicilik sağladığını, ancak gizlemeye duyarlı olduğunu göstermektedir."
)
para(
    "Dinamik analiz tarafında TaintDroid [3], hassas verilerin uygulama içinde nasıl aktığını işletim sistemi düzeyinde "
    "izlemiş; CopperDroid [4] ise sistem çağrısı düzeyinde gözlemden yüksek seviyeli Android davranışlarını yeniden "
    "oluşturmuştur. Öte yandan Vidas ve Christin [5] ile Petsas ve ark. [6], zararlı yazılımların emülatör ortamını basit "
    "kontrollerle tespit edip davranışlarını gizleyebildiğini göstermiş; bu da dinamik analizde ortamın gerçekçiliği ve "
    "kaçınma davranışlarının raporlanmasının önemini ortaya koymuştur."
)
para(
    "Çalışmada kullanılan CICMalDroid 2020 veri seti [7], 17.000'den fazla Android örneğini beş kategoride sunmakta ve "
    "orijinal çalışmada dinamik olarak çıkarılan özniteliklerle yarı denetimli derin öğrenme tabanlı kategori sınıflandırması "
    "yapılmaktadır. Bizim yaklaşımımız aynı sınıf tanımlarını koruyarak, Redroid tabanlı hafif ve paralel bir sandbox ile "
    "statik ve dinamik görünümü birleştirmekte; model kararlarını SHAP [8] ile açıklamakta ve ağaç tabanlı Random Forest [9] "
    "ile XGBoost [10] modellerini karşılaştırmaktadır."
)

# ---------------------------------------------------------------------------
doc.add_heading("3. Veri Seti", level=1)
para(
    "Veri seti olarak CICMalDroid 2020'nin resmi ham APK arşivleri kullanılmıştır. Hocanın 5. maddesi gereği yalnızca orijinal "
    "beş etiket (Benign, Adware, Banking, SMS, Riskware) korunmuş, ek sınıf tanımlanmamıştır. Arşivlerin tamamını diske açmak "
    "yerine her sınıftan 250 aday APK seçilerek toplam 1.250 örnek çıkarılmıştır."
)
para(
    "Envanter aşamasında (01_inventory_validate.py) her APK'nın SHA-256 özeti, paket adı, geliştirici sertifikası, "
    "minSdk/targetSdk değerleri ve lib/ klasöründeki yerel kütüphane mimarileri (ABI) çıkarılmıştır. 4 APK geçersiz "
    "(bozuk arşiv veya okunamayan manifest) olarak elenmiş; SHA-256 düzeyinde kopya ya da etiket çakışması bulunmamıştır. "
    "Kalan 1.246 APK'nın 828'i yalnızca Java/Kotlin kodu içerirken (pure-java), 418'i ARM yerel kütüphaneleri barındırmaktadır. "
    "x86_64 Redroid ortamında bu ARM örneklerin çalışabilmesi için imaja libndk_translation çeviri katmanı eklenmiştir (Bölüm 4.2). "
    "Böylece hocanın 1. maddesindeki ABI uyumluluğu, uyumsuz örnekleri dışlamak yerine çalışma ortamını genişleterek sağlanmıştır."
)

# ---------------------------------------------------------------------------
doc.add_heading("4. Sistem Mimarisi", level=1)
para(
    "Sistemin genel akışı Şekil 1'de verilmiştir. Statik analiz ve model eğitimi host makinede; zararlı kodun çalıştırıldığı "
    "dinamik analiz ise yalnızca izole sanal makine içinde yürütülür. Tüm ara çıktılar SHA-256 anahtarıyla eşleştirilir "
    "(madde 11)."
)
figure("fig_mimari.png", "Sistem mimarisi ve veri akışı. Zararlı kod yalnızca izole VM içindeki tek kullanımlık Redroid container'larında çalışır.", 16.4)

doc.add_heading("4.1 İzolasyon ve ağ kontrolü", level=2)
para(
    "Redroid container'ları doğrudan host üzerinde değil, KVM/libvirt ile kurulan Ubuntu Server 24.04 sanal makinesi "
    "(6 vCPU, 10 GB RAM) içinde çalıştırılmıştır (madde 10). Kurulum aşamasında paket ve imaj indirmek için geçici olarak NAT "
    "ağı kullanılmış, analiz başlamadan önce VM'in ağ arayüzü yönlendirme (forward) tanımı olmayan ayrı bir libvirt ağına "
    "(malware-isolated, 192.168.120.0/24) taşınmıştır. Bu ağda VM yalnızca host ile SSH üzerinden haberleşebilir; dış "
    "internete erişim denemelerinin (HTTPS bağlantısı ve ICMP) başarısız olduğu analiz öncesinde doğrulanmıştır. Dolayısıyla "
    "dinamik kayıtlarda görülen ağ bağlantıları başarılı iletişimleri değil, uygulamanın bağlantı kurma girişimlerini temsil eder."
)

doc.add_heading("4.2 Analiz imajı", level=2)
para(
    "Standart Redroid 11 imajı iki açıdan yetersizdir: ARM yerel kütüphaneli uygulamaları çalıştıramaz ve sistem çağrısı izleme "
    "aracı (strace) içermez. Bu nedenle redroid/redroid:11.0.0 tabanı üzerine libndk_translation çeviri katmanı ve statik "
    "derlenmiş strace 6.8 eklenerek redroid-analysis:11 imajı oluşturulmuştur. İmaj, açılış sonrası duman testiyle doğrulanmıştır: "
    "desteklenen ABI listesi x86_64, x86, arm64-v8a, armeabi-v7a ve armeabi'yi içermekte, native bridge olarak libnb.so "
    "yüklenmekte ve strace çalışmaktadır."
)

doc.add_heading("4.3 Dinamik koşum protokolü", level=2)
para("03_dynamic_runner.py her APK için aşağıdaki adımları uygular:")
bullets(
    [
        ("Temiz başlangıç (madde 9): ", "slot'taki önceki container silinir (docker rm -f) ve aynı imajdan yeni bir container "
         "başlatılır; Android açılışı (sys.boot_completed) beklenir ve logcat tamponu temizlenir."),
        ("Kurulum ve başlatma (madde 3): ", "APK adb install ile kurulur, uygulama önce LAUNCHER kategorisine yönelik monkey "
         "komutuyla, başarısız olursa am start ve resolve-activity yöntemleriyle başlatılır. Canlı PID oluşumu yoklama ile doğrulanır."),
        ("Hedefe filtreli kayıt (madde 2): ", "strace -f yalnızca uygulama PID'ine bağlanır, logcat --pid ile yalnızca hedef sürecin "
         "olayları toplanır. Paralel olarak docker stats ile container CPU ve bellek kullanımı örneklenir."),
        ("Etkileşim (madde 3, 8): ", "180 saniye boyunca 60 saniyelik zaman aşımlı monkey turları ile kullanıcı olayları enjekte edilir; "
         "enjekte edilen olay sayısı kaydedilir."),
        ("Durum ataması (madde 12): ", "kurulum veya başlatma başarısızsa FAILED; uygulama çalıştığı halde hiç monkey olayı "
         "enjekte edilemediyse, logcat/strace akışlarından biri boşsa ya da ilk 10 saniyede ölümcül bir istisna oluştuysa PARTIAL; "
         "aksi halde SUCCESS atanır. Başarısızlık nedeni ayrıca kaydedilir."),
    ]
)
para(
    "Altı slot paralel çalışır; her sınıf için 200 SUCCESS hedefine ulaşıldığında o sınıfın kalan adayları atlanır. Koşum "
    "sonuçları SQLite veritabanında tutulduğundan kesinti durumunda kaldığı yerden devam edilebilir."
)

doc.add_heading("4.4 Canlı tarama paneli", level=2)
para(
    "Streamlit panelinde kullanıcı yeni bir APK yüklediğinde, dosya eğitimdeki ile aynı sırayla envanter, statik analiz, izole VM'de "
    "180 saniyelik Redroid koşumu, log ayrıştırma ve feature_schema.json'a göre şema hizalama adımlarından geçirilir (madde 6). "
    "Sonuç ekranında sınıf tahmini ve olasılıkları, statik/dinamik/genel analiz durumu (Başarılı, Eksik, Başarısız) ve nedeni "
    "(madde 7) ile tahmin edilen sınıf için en etkili öznitelikleri gösteren yerel SHAP tablosu sunulur. Ölçülemeyen dinamik "
    "öznitelikler panelde de NaN olarak işaretlenir."
)

# ---------------------------------------------------------------------------
doc.add_heading("5. Öznitelikler", level=1)
table(
    "Hibrit öznitelik şemasının grupları (toplam 129 öznitelik).",
    ["Grup", "Sayı", "İçerik"],
    [
        ["Statik", "76", "32 hassas izin, 13 API grubu (ağ, telefon, SMS, kripto, reflection, reklam SDK vb.), 8 string göstergesi "
         "(su/root, Base64, banka anahtar kelimeleri, gömülü APK/DEX referansı), DEX metot/sınıf/string sayıları, bileşen sayıları, "
         "SDK sürümleri, APK boyutu, yerel kütüphane sayısı"],
        ["Logcat", "19", "Seviyeye göre satır sayıları, hata oranı, benzersiz tag sayısı, ölümcül istisna, güvenlik istisnası, ANR "
         "ve 7 anahtar kelime ailesi (reklam, SMS/telefon, ağ, overlay/erişilebilirlik, kripto/DEX, gizlilik, root/kaçınma)"],
        ["Strace", "30", "18 sistem çağrısının sayısı (openat, connect, execve, clone, ptrace vb.), INET soket/bağlantı sayısı, "
         "benzersiz uzak IP, 80/443 ve 53 portları, kabuk çalıştırma, emülatör/analiz yoklaması, hassas dosya erişimi, başarısız "
         "çağrı sayısı, saniye başına çağrı"],
        ["Çalışma zamanı", "4", "Enjekte edilen monkey olayı, koşum süresi, ortalama CPU, tepe bellek"],
    ],
    [2.6, 1.3, 12.5],
    center_cols={1},
)
para(
    "Dinamik öznitelikler 04_parse_and_merge.py tarafından ham loglardan üretilir. Bir akış ölçülemediğinde (örneğin FAILED "
    "koşum) ilgili tüm öznitelikler boş (NaN) bırakılır; modelde medyan doldurma ile birlikte eksiklik göstergesi sütunları "
    "(SimpleImputer, add_indicator) kullanıldığından \"ölçülmedi\" bilgisi \"sıfır gözlendi\" bilgisinden ayrı tutulur "
    "(madde 12). Eğitimde kullanılan kesin sütun sırası ve gruplar models/feature_schema.json dosyasında saklanır (madde 4)."
)

# ---------------------------------------------------------------------------
doc.add_heading("6. Deney Düzeneği", level=1)
para(
    "Eğitim için yalnızca hem statik hem dinamik analizi SUCCESS olan 926 örnek kullanılmıştır. Aynı uygulamanın farklı "
    "sürümlerinin veya aynı geliştiricinin örneklerinin hem eğitim hem test kümesine düşmesi, performansı yapay olarak "
    "yükseltir (madde 13). Bunu önlemek için her örneğe bir grup anahtarı atanmıştır: geliştirici sertifikası en fazla 20 farklı "
    "paketle ve tek bir etiketle görülüyorsa sertifika, aksi halde (paylaşılan veya test sertifikaları) paket adı kullanılmıştır. "
    "Sonuçta 745 grup oluşmuş (örneklerin 37'si sertifika, 889'u paket adı grubuna atanmıştır) ve StratifiedGroupKFold (k=5) "
    "ile bir kat test kümesi (185 örnek), kalanı eğitim kümesi (741 örnek) olarak ayrılmıştır. Gruplar arasında kesişim olmadığı "
    "kod içinde doğrulanmaktadır."
)
para(
    "İki ağaç tabanlı model karşılaştırılmıştır. Random Forest [9], her biri eğitim kümesinin bootstrap örneklemiyle ve her "
    "bölmede rastgele seçilen bir öznitelik alt kümesiyle büyütülen bağımsız karar ağaçlarının oylamasıdır. XGBoost [10] ise "
    "ağaçları sırayla, her yeni ağaç bir öncekilerin hatasını (kayıp fonksiyonunun gradyanını) düzeltecek şekilde ekleyen bir "
    "gradyan artırma (boosting) yöntemidir. Kullanılan hiperparametreler Tablo 2'de verilmiştir (scikit-learn 1.10, xgboost 3.4). "
    "Değerler literatürde yaygın, aşırı öğrenmeye karşı muhafazakâr başlangıç değerleri olarak önceden sabitlenmiş; test kümesi "
    "üzerinde hiperparametre araması yapılmamıştır. Tabloda \"varsayılan\" olarak işaretlenen değerler kodda açıkça "
    "verilmemiş, kütüphanenin varsayılanı kullanılmıştır."
)
table(
    "Model hiperparametreleri (05_train_evaluate.py, make_models).",
    ["Parametre", "Random Forest", "XGBoost", "Anlamı"],
    [
        ["Ağaç sayısı", "n_estimators = 400", "n_estimators = 400", "Topluluktaki ağaç sayısı"],
        ["Ağaç derinliği", "max_depth = None (sınırsız, varsayılan)", "max_depth = 6", "Bir ağacın en fazla bölme seviyesi"],
        ["Öğrenme oranı", "—", "learning_rate = 0,05", "Her yeni ağacın katkısının küçültülme oranı"],
        ["Satır örnekleme", "bootstrap = True (varsayılan)", "subsample = 0,85", "Her ağacın gördüğü eğitim örneği payı"],
        ["Öznitelik örnekleme", "max_features = \"sqrt\" (varsayılan; bölme başına ≈11)", "colsample_bytree = 0,85",
         "Bölme/ağaç başına aday öznitelik oranı"],
        ["Bölme ölçütü / kayıp", "criterion = \"gini\" (varsayılan)", "objective = multi:softprob, eval_metric = mlogloss",
         "Düğüm saflığı / çok sınıflı log-kayıp"],
        ["Yaprak sınırları", "min_samples_split = 2, min_samples_leaf = 1 (varsayılan)",
         "min_child_weight = 1, gamma = 0, reg_lambda = 1 (varsayılan)", "Bölme ve düzenlileştirme eşikleri"],
        ["Sınıf dengesi", "class_weight = \"balanced\"", "yok (tüm örnekler eşit ağırlıklı)", "Az örnekli sınıfa (Banking) ek ağırlık"],
        ["Eksik değer", "SimpleImputer(median, add_indicator=True)", "yerel (sparsity-aware bölme)", "NaN değerlerin işlenmesi"],
        ["Diğer", "random_state = 42, n_jobs = −1", "tree_method = hist (varsayılan), random_state = 42", "Tekrarlanabilirlik, hız"],
    ],
    [2.7, 4.6, 4.6, 4.5],
    font=8.5,
    center_cols=set(),
)
para(
    "İki model arasındaki önemli bir fark sınıf ağırlıklandırmasıdır: Random Forest class_weight=balanced ile 122 örnekli Banking "
    "sınıfının hatalarını daha ağır cezalandırırken, XGBoost tüm örneklere eşit ağırlık vermektedir. XGBoost'un özellikle Banking "
    "sınıfında geride kalması (Bölüm 7.2) kısmen bu farka bağlanabilir. Değerlendirmede doğruluk, sınıf bazlı ve makro ortalamalı "
    "precision, recall, F1 ve karışıklık matrisi raporlanmıştır (madde 14). Ek olarak Benign örneklerin zararlı olarak işaretlenme "
    "oranı (yanlış alarm) ayrıca izlenmiştir. Ablation için aynı bölme üzerinde yedi öznitelik alt kümesi eğitilmiş; açıklanabilirlik "
    "için en iyi modele SHAP TreeExplainer uygulanmıştır. Tek test katının yarattığı belirsizliği ölçmek için alt kümeler ayrıca "
    "aynı gruplarla 5 katlı çapraz doğrulamayla da değerlendirilmiştir (10_dynamic_diagnostics.py)."
)

# ---------------------------------------------------------------------------
doc.add_heading("7. Sonuçlar", level=1)
doc.add_heading("7.1 Dinamik koşum istatistikleri", level=2)
para(
    "Tam koşum altı paralel slot ile yaklaşık 10 saatte tamamlanmış, 1.153 APK çalıştırılmıştır (sınıf hedefi dolduğunda kalan "
    "adaylar atlandığından 1.246 örneğin tamamı denenmemiştir). Koşumların %80,3'ü SUCCESS, %13,4'ü PARTIAL, %6,3'ü FAILED ile "
    "sonuçlanmıştır (Şekil 2). Aynı boru hattının önceki pilot sürümünde (168 koşum) bu oran %66 idi; artışta ARM çeviri katmanlı "
    "imaj ile başlatma ve monkey zaman aşımı mantığındaki iyileştirmelerin birlikte etkili olduğu değerlendirilmektedir."
)
figure("fig_kosum_durumu.png", "Sınıf bazında dinamik koşum sonuçları. Banking dışındaki sınıflar 200 SUCCESS hedefine ulaşmıştır.", 14.5)
table(
    "Başarısız ve eksik koşumların nedenleri.",
    ["Durum", "Neden", "Sayı"],
    [
        ["PARTIAL", "Uygulama çalıştı, hiç monkey olayı enjekte edilemedi", "114"],
        ["PARTIAL", "logcat veya strace akışı boş", "28"],
        ["PARTIAL", "İlk 10 saniyede ölümcül istisna", "12"],
        ["FAILED", "Başlatma sırasında çökme", "26"],
        ["FAILED", "Kurulum başarısız", "23"],
        ["FAILED", "Başlatılabilir activity yok", "17"],
        ["FAILED", "Çalıştırıcı hatası / PID oluşmadı", "7"],
    ],
    [2.4, 11.0, 2.0],
    align_right_from=2,
)
para(
    "Dikkat çekici bulgu, Banking sınıfındadır: 246 Banking koşumunun 95'inde uygulama başarıyla başlatılmış, ancak 180 saniye "
    "boyunca tek bir monkey olayı dahi enjekte edilememiştir. Diğer sınıflarda bu durum seyrektir (toplam 19). Bankacılık "
    "trojanlarının bilinen davranışları (ekranı kaplayan overlay pencereleri, cihaz yöneticisi veya erişilebilirlik izni isteyen "
    "kalıcı diyaloglar) monkey'in etkileşim kurmasını engelleyebilir. Bu koşumlar eğitim kümesine alınmamış, ancak kaçınma/etkileşim "
    "engelleme davranışının bir göstergesi olarak ayrıca raporlanmıştır. Sonuç olarak Banking sınıfı 122 temiz örnekle diğer "
    "sınıfların (200–202) gerisinde kalmıştır."
)
para(
    "Kaynak kullanımı (öneri 4): SUCCESS koşumlarda Android açılışı ortalama 11,6 saniye, APK başına toplam süre ortalama 195 saniye "
    "sürmüştür. Container başına ortalama CPU kullanımı %25,9, ortalama tepe bellek 904 MB, gözlenen en yüksek bellek ise 1.576 MB'tır. "
    "Altı paralel container 10 GB'lık VM'de yaklaşık 4–5 GB boş bellek bırakarak çalışmış; saatte yaklaşık 110 APK işlenmiştir."
)

doc.add_heading("7.2 Sınıflandırma performansı", level=2)
table(
    "Tam hibrit öznitelik kümesiyle model karşılaştırması (test kümesi, n=185).",
    ["Model", "Doğruluk", "Makro Prec.", "Makro Rec.", "Makro F1", "Benign yanlış alarm"],
    [
        ["Random Forest", "0,908", "0,905", "0,897", "0,899", "%7,5"],
        ["XGBoost", "0,876", "0,872", "0,855", "0,858", "%12,5"],
    ],
    [3.4, 2.2, 2.4, 2.4, 2.2, 3.4],
    bold_rows=(0,),
)
para(
    "En iyi model Random Forest olmuştur (Tablo 4). İki model arasındaki farkın büyük bölümü Banking sınıfından gelmektedir: "
    "Banking recall değeri Random Forest'ta 0,760, sınıf ağırlıklandırması kullanılmayan XGBoost'ta ise 0,600'dür (F1 0,792'ye "
    "karşı 0,698). Sınıf bazında en yüksek F1 SMS (0,961), Benign (0,925) ve Adware (0,921) "
    "sınıflarında elde edilmiş; Riskware 0,895'te kalmıştır. En zayıf sınıf, hem en az eğitim örneğine sahip hem de davranışsal "
    "olarak en heterojen sınıf olan Banking'dir (F1 0,792; precision 0,826, recall 0,760). Karışıklık matrisi (Şekil 3), Banking "
    "örneklerinin 25'ten 5'inin Adware olarak sınıflandırıldığını göstermektedir; iki sınıf da yoğun reklam/izin kullanan paketleme "
    "yapıları paylaşabilmektedir. 40 Benign örneğin 3'ü zararlı (1 Adware, 2 Riskware) olarak işaretlenmiş, 145 zararlı örnekten ise "
    "yalnızca 3'ü (tamamı Riskware) Benign olarak kaçırılmıştır (%2,1)."
)
figure("fig_karisiklik.png", "Tam hibrit Random Forest modelinin karışıklık matrisi (test kümesi, n=185).", 9.5)

doc.add_heading("7.3 Ablation çalışması", level=2)
para(
    "Yedi öznitelik alt kümesi aynı bölme üzerinde eğitilmiştir (Şekil 4, öneri 2). Yalnız statik öznitelikler 0,894 Macro-F1 ile "
    "tam hibrit modele (0,899) çok yakın bir sonuç verirken, yalnız dinamik öznitelikler 0,684'te kalmıştır. Dinamik görünüm içinde "
    "logcat (0,617) ve strace (0,601) birbirine yakın, birleşimleri ise belirgin biçimde daha iyidir. En yüksek değer statik + logcat "
    "kümesinde (0,906) görülmüştür; ancak alt kümeler arasındaki 0,01 düzeyindeki farklar tek bir 185 örneklik test katında istatistiksel "
    "olarak ayırt edilebilir değildir. Nitekim 5 katlı çapraz doğrulamada yalnız statik ve tam hibrit modellerin ortalaması aynıdır "
    "(0,883; Bölüm 7.7). Bu nedenle sonuç, \"dinamik öznitelikler statik görünüme ölçülebilir bir ek katkı sağlamamaktadır\" "
    "biçiminde yorumlanmalıdır."
)
figure("fig_ablation.png", "Öznitelik alt kümelerine göre Macro-F1 (Random Forest).", 14.5)

doc.add_heading("7.4 Açıklanabilirlik (SHAP)", level=2)
para(
    "Ortalama mutlak SHAP değerine göre en etkili 15 özniteliğin tamamı statiktir (Şekil 5, öneri 1). Kod hacmini gösteren DEX metot ve "
    "sınıf sayıları ilk sıralardadır; bunu reklam SDK API'leri (Adware), SEND_SMS / RECEIVE_SMS izinleri ve telefon API'leri (SMS), "
    "reflection, uzun Base64 dizgeleri ve su/root göstergeleri (gizleme ve yetki yükseltme) izlemektedir. Manifestten okunan "
    "minSdkVersion (4. sıra) ve targetSdkVersion (7. sıra) özniteliklerinin bu kadar yukarıda olması ayrıca incelenmiştir "
    "(Bölüm 7.5). En etkili dinamik öznitelikler (hassas dosya açma sayısı, recvfrom, write, clone sistem çağrıları ve saniye "
    "başına çağrı) sıralamada ancak 41. sıradan itibaren yer almaktadır. Öznitelik gruplarına göre toplam SHAP payı statik "
    "için %87,8, strace için %7,8, logcat için %3,6 ve çalışma zamanı ölçümleri için %0,9'dur."
)
para(
    "SHAP değeri, bir özniteliğin belirli bir örnekte modelin tahminini ortalama tahminden ne kadar uzaklaştırdığını oyun "
    "teorisindeki Shapley değerleriyle hesaplar [8]. Dolayısıyla SHAP, \"bu öznitelik zararlılığın nedenidir\" demez; "
    "\"model kararını verirken bu özniteliğe bakmıştır\" der. Bir özniteliğin SHAP'te üst sıralarda yer alması, onun veri "
    "setinde sınıfları ayırdığını gösterir; bu ayrımın güvenlik açısından anlamlı mı yoksa veri setine özgü bir yan etki mi "
    "olduğu ayrıca incelenmelidir. Aşağıda SDK öznitelikleri için bu inceleme yapılmıştır."
)
figure("fig_shap.png", "Tam hibrit Random Forest modelinde en etkili 15 öznitelik (ortalama |SHAP|).", 13.5)

doc.add_heading("7.5 SDK sürüm öznitelikleri: minSdk, targetSdk ve maxSdk", level=2)
para(
    "Android manifestindeki <uses-sdk> etiketi, bir uygulamanın hangi Android sürümleriyle çalışacağını üç öznitelikle bildirir. "
    "Değerler API seviyesi olarak verilir (ör. API 9 = Android 2.3, API 23 = Android 6.0, API 30 = Android 11):"
)
bullets(
    [
        ("minSdkVersion: ", "Uygulamanın kurulabileceği en düşük API seviyesidir. Sistem, API seviyesi bundan düşük bir cihaza "
         "kurulumu reddeder. Küçük bir değer, uygulamanın çok eski cihazları da desteklemek istediğini, dolayısıyla genellikle eski "
         "bir geliştirme araç setiyle derlendiğini gösterir."),
        ("targetSdkVersion: ", "Uygulamanın geliştirildiği ve test edildiği hedef API seviyesidir. Android, yeni sürümlerde gelen "
         "güvenlik kısıtlarını yalnızca bu değeri yeterince yüksek olan uygulamalara uygular; düşük hedefli uygulamalar için eski "
         "davranışı uyumluluk modunda sürdürür. Tanımlanmamışsa minSdkVersion değerine eşit kabul edilir. Güvenlik açısından en kritik "
         "eşik API 23'tür: targetSdk < 23 olan uygulamaların tehlikeli izinleri (SEND_SMS, READ_CONTACTS vb.) kurulum anında tek "
         "seferde verilir; ≥ 23 olanlar ise bu izinleri çalışma anında kullanıcıdan tek tek istemek zorundadır."),
        ("maxSdkVersion: ", "Uygulamanın kurulabileceği en yüksek API seviyesidir. Android 2.0.1'den sonra kurulumda denetlenmemekte, "
         "Google tarafından da kullanılması önerilmemektedir; pratikte neredeyse hiçbir uygulama tanımlamaz."),
    ]
)
para(
    "Üç değer 09_sdk_analysis.py ile 1.246 geçerli APK'nın manifestinden çıkarılmıştır (Tablo 5, Şekil 6). Modelde minSdk ve "
    "targetSdk birer sayısal öznitelik olarak kullanılmış; targetSdk tanımlanmamışsa değer NaN bırakılmış ve eksiklik göstergesi "
    "(missingindicator_static_target_sdk) ayrı bir öznitelik olarak modele girmiştir."
)
table(
    "Sınıf bazında SDK sürüm değerleri (1.246 APK).",
    ["Sınıf", "minSdk medyan", "minSdk ≤ 9", "targetSdk tanımsız", "targetSdk medyan*", "targetSdk ≥ 23*", "maxSdk tanımlı"],
    [
        ["Benign", "14", "%24,0", "%1,6", "23", "%50,4", "%1,2 (3)"],
        ["Adware", "7", "%95,6", "%71,2", "15", "%0", "%0"],
        ["Banking", "8", "%79,3", "%29,7", "17", "%3,5", "%1,6 (4)"],
        ["SMS", "5", "%96,4", "%32,0", "7", "%0", "%0"],
        ["Riskware", "8", "%73,2", "%20,4", "21", "%4,5", "%0,4 (1)"],
    ],
    [2.2, 2.1, 2.0, 2.5, 2.4, 2.4, 2.4],
)
para("* targetSdk'yı tanımlayan APK'lar üzerinden hesaplanmıştır.", size=8.5, italic=True)
figure("fig_sdk.png", "Sınıf bazında targetSdkVersion kategorileri ve minSdkVersion dağılımı.", 16)
para(
    "targetSdk'nın SHAP'te neden öne çıktığı tabloda açıkça görülmektedir. Benign uygulamaların yarısı API 23 ve üzerini hedeflerken "
    "dört zararlı sınıfın hiçbirinde bu oran %5'i geçmemektedir. Aynı şekilde minSdk medyanı Benign'de 14 (Android 4.0), zararlı "
    "sınıflarda ise 5–8'dir (Android 2.0–2.2). Ayrıca targetSdk'yı hiç tanımlamayan APK oranı Adware'de %71, Benign'de yalnızca %1,6'dır; "
    "bu nedenle eksiklik göstergesi de SHAP sıralamasında 38. sıraya yükselmiştir. Bu ayrımın iki açıklaması vardır ve ikisi birlikte "
    "geçerlidir:"
)
bullets(
    [
        ("Güvenlik açısından anlamlı sinyal: ", "Düşük targetSdk, Android 6.0 ile gelen çalışma zamanı izin modelinden kaçınmanın en "
         "basit yoludur. targetSdk < 23 olan bir SMS trojanı SEND_SMS iznini kurulumda, kullanıcıya ayrıca sormadan alır. Zararlıların "
         "tamamına yakınının bu eşiğin altında kalması bu nedenle tesadüf değildir. Benzer şekilde targetSdk'nın hiç tanımlanmaması, "
         "otomatik araçlarla yeniden paketlenmiş (repackaged) veya özensiz üretilmiş manifestlerin tipik bir izidir."),
        ("Veri setine özgü dönemsel fark: ", "CICMalDroid 2020'deki zararlı örneklerin çoğu eski Android sürümleri döneminde "
         "geliştirilmiştir; Benign örnekler ise daha güncel mağaza uygulamalarıdır. Bu durumda model kısmen \"uygulamanın yaşını\" "
         "öğrenmektedir. Bu ipucu güncel zararlılara (bugün mağazaların zorunlu kıldığı yüksek targetSdk değerleriyle gelen) "
         "genellenmeyebilir."),
    ]
)
para(
    "Modelin bu ipucuna ne kadar bağımlı olduğunu ölçmek için minSdk ve targetSdk modelden çıkarılarak 5 katlı gruplu çapraz doğrulama "
    "tekrarlanmıştır. Macro-F1 yalnız statik modelde 0,883'ten 0,875'e, tam hibrit modelde 0,883'ten 0,881'e düşmüştür (Şekil 8). Kayıp, "
    "katlar arası standart sapmanın (0,015–0,022) altındadır. Yani SDK öznitelikleri SHAP'te üst sıralarda olsa da taşıdıkları bilgi "
    "büyük ölçüde diğer statik özniteliklerde (eski API kullanımı, izin profili, DEX boyutu) de mevcuttur ve model yalnızca SDK sürümüne "
    "dayanarak karar vermemektedir. maxSdkVersion ise 1.246 APK'nın yalnızca 8'inde (Benign 3, Banking 4, Riskware 1; değerler 12–23) "
    "tanımlı olduğundan ayırt edici bilgi taşımamakta ve öznitelik kümesine alınmamıştır."
)

doc.add_heading("7.6 Analiz süresi karşılaştırması (60 / 180 / 300 sn)", level=2)
para(
    "Öneri 3 kapsamında her sınıftan örneklerle 63 APK izole ortamda tek seferde 300 saniye çalıştırılmış, SUCCESS olan 49 koşumun "
    "logları zaman damgasına göre ilk 60, 180 ve 300 saniyelik kesitlerde ayrıştırılmıştır. Böylece üç süre aynı koşumdan "
    "karşılaştırılmış, çalıştırmalar arası rastgelelik ortadan kaldırılmıştır (Şekil 7, Tablo 6)."
)
figure("fig_sure.png", "Gözlem süresine göre yakalanan davranış göstergeleri (49 SUCCESS koşum).", 15)
table(
    "Süre kesitlerine göre ortalama iz miktarı.",
    ["Metrik", "60 sn", "180 sn", "300 sn"],
    [
        ["Sistem çağrısı kapsamı (300 sn'ye göre)", "%53,6", "%78,8", "%100"],
        ["Ortalama sistem çağrısı sayısı", "4.939", "10.971", "16.120"],
        ["Ortalama logcat satırı", "418", "618", "797"],
        ["Ağ bağlantısı deneyen APK", "%22,9", "%25,0", "%27,1"],
        ["Kabuk komutu / emülatör kontrolü / hassas dosya", "değişmez", "değişmez", "değişmez"],
    ],
    [8.2, 2.4, 2.4, 2.4],
)
para(
    "Kabuk komutu çalıştırma, emülatör/analiz yoklaması, hassas dosya erişimi ve reklam SDK etkinliği gibi ikili göstergeler ilk 60 "
    "saniyede tamamen yakalanmış, daha uzun gözlem bunları değiştirmemiştir. Süre uzadıkça artan şey, esas olarak iz hacmidir: 180 saniye "
    "300 saniyelik sistem çağrısı izinin %78,8'ini %40 daha kısa sürede yakalamaktadır. Ağ bağlantısı denemelerinde ise geç başlayan "
    "etkinlik nedeniyle küçük ama sürekli bir artış vardır. Bu sonuçlar, hocanın belirlediği 180 saniyelik sürenin maliyet ve kapsam "
    "arasında makul bir denge olduğunu desteklemektedir."
)

doc.add_heading("7.7 Dinamik analiz neden sınırlı katkı sağladı?", level=2)
para(
    "Dinamik özniteliklerin hibrit modele katkısının neden sınırlı kaldığı 10_dynamic_diagnostics.py ile üç açıdan incelenmiştir: "
    "tek test katından kaynaklanan belirsizlik, dinamik görünümün sınıf bazında ayırt ediciliği ve sandbox içinde davranışın gerçekten "
    "ortaya çıkıp çıkmadığı."
)
figure("fig_cv.png", "5 katlı gruplu çapraz doğrulamada Macro-F1 (Random Forest; noktalar tek tek katları gösterir).", 14)
para(
    "Çapraz doğrulama (Şekil 8): Yalnız statik ve tam hibrit modeller 5 katta aynı ortalamaya (0,883) ulaşmıştır. Tek test katında "
    "görülen 0,894 / 0,899 farkı bu nedenle gerçek bir iyileşme değil, bölmeye bağlı bir dalgalanmadır. Yalnız dinamik model 0,692 ± 0,052 "
    "ile anlamlı ama hem daha zayıf hem de katlar arasında çok daha kararsız bir sinyal taşımaktadır."
)
table(
    "Çapraz doğrulama tahminlerinden (out-of-fold) sınıf bazında F1.",
    ["Sınıf", "Yalnız statik", "Yalnız dinamik", "Fark"],
    [
        ["Benign", "0,932", "0,753", "−0,179"],
        ["Adware", "0,931", "0,693", "−0,238"],
        ["Banking", "0,720", "0,460", "−0,260"],
        ["SMS", "0,951", "0,786", "−0,165"],
        ["Riskware", "0,887", "0,800", "−0,087"],
    ],
    [3.0, 3.0, 3.0, 2.6],
)
table(
    "Sınıf bazında SUCCESS koşumlarda davranışın görülme oranı (%).",
    ["Davranış (180 sn)", "Benign", "Adware", "Banking", "SMS", "Riskware"],
    [
        ["Ağ soketi açtı", "47,8", "31,8", "29,5", "3,5", "53,0"],
        ["Dış IP'ye bağlantı denedi", "44,3", "30,8", "23,0", "3,5", "53,0"],
        ["Kabuk komutu çalıştırdı", "1,0", "1,5", "9,8", "0,0", "8,5"],
        ["SMS / telefon ile ilgili log", "7,5", "1,5", "13,1", "24,8", "38,0"],
        ["Overlay / erişilebilirlik logu", "8,0", "6,0", "6,6", "5,9", "5,0"],
        ["Ölümcül istisna (uygulama çöktü)", "12,4", "8,5", "21,3", "45,0", "35,0"],
        ["SecurityException", "0,5", "5,0", "0,8", "1,0", "21,0"],
    ],
    [5.6, 2.0, 2.0, 2.0, 2.0, 2.2],
)
para("Tablo 7 ve Tablo 8'deki ölçümler ile koşum istatistikleri birlikte değerlendirildiğinde, dinamik katkıyı sınırlayan nedenler şunlardır:")
bullets(
    [
        ("1. Zararlı davranış tetiklenmeden uygulama çöküyor: ", "SUCCESS sayılan koşumlarda bile SMS örneklerinin %45'i, Riskware "
         "örneklerinin %35'i gözlem süresi içinde ölümcül bir istisnayla sonlanmıştır (Benign'de %12). Tablo 5'te görüldüğü gibi bu "
         "örneklerin çoğu Android 2.x için yazılmıştır ve Android 11'in kısıtları (arka plan hizmeti sınırları, kaldırılmış API'ler, "
         "izin modeli) altında asıl yük çalışmadan çökmektedir. Bu durumda log ve sistem çağrısı izi zararlının davranışını değil, "
         "çökme anını yansıtır."),
        ("2. Ortamda SIM kart ve telefon altyapısı yok: ", "SMS trojanlarının temel davranışı ücretli numaralara SMS göndermektir. "
         "Redroid container'ında modem ve SIM bulunmadığından bu çağrılar başarısız olmakta, SMS örneklerinin yalnızca %24,8'inde "
         "SMS/telefon ile ilgili bir log satırı oluşmaktadır. SMS sınıfı statik olarak en kolay ayrılan sınıf olduğu halde (F1 0,951) "
         "dinamikte bu ayrımı koruyamamaktadır."),
        ("3. Ağ bilinçli olarak kapalı: ", "Güvenlik gereği VM'nin internet erişimi yoktur (Bölüm 4.1). Komuta-kontrol sunucusuna "
         "ulaşamayan zararlılar ek yük indirememekte ve talimat alamamaktadır. Ağ bağlantısı deneyen APK oranı en yüksek Riskware ve "
         "Benign'dedir (%53 ve %44); yani ağ etkinliği zararlılığı değil, uygulamanın genel olarak ağ kullanan bir uygulama olmasını "
         "yansıtmaktadır. SMS örneklerinin neredeyse hiçbiri (%3,5) ağ kullanmamaktadır."),
        ("4. Rastgele etkileşim derin akışlara ulaşamıyor: ", "Monkey rastgele dokunma üretir; giriş ekranı, hesap oluşturma veya "
         "belirli bir hedef uygulamanın açılmasını bekleyen bankacılık trojanları (overlay saldırısı) bu şekilde tetiklenemez. "
         "Overlay/erişilebilirlik logları tüm sınıflarda benzer düzeydedir (%5–8) ve ayırt edici değildir. Ayrıca monkey'i tamamen "
         "engelleyen 95 Banking koşumu PARTIAL sayılarak eğitimden çıkarıldığından, eğitimde kalan Banking örnekleri davranışı en az "
         "belirgin olanlardır; Banking dinamik F1 değerinin 0,460'ta kalması bununla uyumludur."),
        ("5. Süreyi uzatmak çözüm değil: ", "Bölüm 7.6, ikili davranış göstergelerinin ilk 60 saniyede doyduğunu göstermiştir. "
         "Daha uzun gözlem iz hacmini artırmakta ama yeni davranış türü ortaya çıkarmamaktadır."),
        ("6. Öznitelik tasarımı ve tekrar eden bilgi: ", "Dinamik öznitelikler büyük ölçüde sayımlardan (toplam sistem çağrısı, log "
         "satırı) oluşur. Bu sayımlar uygulamanın boyutu ve arayüz yoğunluğuna bağlıdır ve sınıf içi varyansları yüksektir. Ayrıca "
         "dinamikte görülen davranışların çoğu (ağ kullanımı, SMS, reflection) statik görünümde izin ve API çağrısı olarak zaten "
         "mevcuttur. Statik model bu bilgiyi her örnekte, uygulama çökmüş olsa bile eksiksiz gördüğünden, dinamik görünüm ona yeni "
         "bilgi eklememektedir. Çağrı sıraları (n-gram), çağrılan API'lerin argümanları gibi daha zengin temsiller bu sorunu "
         "azaltabilir."),
    ]
)
para(
    "Özetle, dinamik görünümün zayıflığı yöntemin kendisinden çok, güvenlik gereği kısıtlanmış (ağsız, SIM'siz) ve modern bir Android "
    "sürümünde eski zararlıların çalıştırıldığı ortamdan kaynaklanmaktadır. Sahte DNS/HTTP servisi (ör. INetSim) ile kontrollü ağ "
    "simülasyonu, SMS/telefon olaylarını taklit eden bir modem katmanı, eski örnekler için daha eski bir Android imajı ve hedefli "
    "arayüz otomasyonu dinamik katkıyı artırması beklenen iyileştirmelerdir. Buna karşın dinamik analiz, sınıflandırma "
    "başarısından bağımsız olarak, her APK için analiste somut kanıt (bağlanılan IP'ler, çalıştırılan komutlar, çökme ve "
    "etkileşim engelleme davranışı) sunmaya devam etmektedir."
)

# ---------------------------------------------------------------------------
doc.add_heading("8. Tartışma ve Sınırlılıklar", level=1)
bullets(
    [
        ("Statik baskınlık: ", "Ablation, SHAP ve çapraz doğrulama sonuçları sınıflandırmada belirleyici sinyalin statik görünümden "
         "geldiğini göstermektedir. Bölüm 7.7'de ölçülen başlıca nedenler; eski örneklerin Android 11'de asıl yükü çalıştırmadan çökmesi, "
         "SIM/modem olmaması, ağın güvenlik gereği kapalı olması ve monkey'in rastgele etkileşiminin derin uygulama akışlarına "
         "ulaşamamasıdır."),
        ("Dinamik görünümün değeri: ", "Dinamik öznitelikler tek başına 0,684 Macro-F1 ile şans düzeyinin (0,20) çok üzerindedir ve statik "
         "analizden bağımsız bir kanıt sunar. Gizlenmiş veya dinamik kod yükleyen örneklerde statik görünümün zayıfladığı senaryolarda "
         "tamamlayıcı rol oynaması beklenir; ayrıca APK bazında üretilen davranış raporu (bağlanılan IP'ler, çalıştırılan komutlar) analist "
         "için doğrudan yorumlanabilir kanıt sağlar."),
        ("Banking sınıfı: ", "Etkileşim engelleme nedeniyle temiz örnek sayısı 122'de kalmış ve bu sınıfın F1 değeri en düşük olmuştur. "
         "PARTIAL koşumların başlatma anındaki kayıtlarıyla eğitime dahil edilmesi veya overlay'leri kapatan hedefli etkileşim betikleri "
         "gelecek çalışma olarak değerlendirilebilir."),
        ("Değerlendirme kapsamı: ", "Ana sonuçlar tek bir grup-güvenli test katından (185 örnek) raporlanmıştır. 5 katlı çapraz "
         "doğrulamada Macro-F1 standart sapması 0,015–0,022 olduğundan bu büyüklükteki farklar anlamlı kabul edilmemelidir. "
         "Hiperparametre araması yapılmamıştır; ayarlanmış modellerle sonuçlar bir miktar değişebilir."),
        ("Ortam gerçekçiliği: ", "Süre çalışmasındaki örneklerin %16,7'si emülatör/analiz ortamı yoklaması yapmıştır. Redroid'in container tabanlı yapısı, "
         "Android 11 ile eski hedef SDK'lı uygulamalar arasındaki uyumsuzluklar ve ARM çeviri katmanı bazı örneklerin davranışını "
         "değiştirmiş olabilir."),
        ("Veri seti yanlılığı: ", "Zararlı örneklerin çok eski API seviyelerini hedeflemesi (Bölüm 7.5), modelin kısmen uygulamanın "
         "dönemini öğrenmesine yol açmaktadır. SDK öznitelikleri çıkarıldığında kayıp küçük olsa da (0,008), aynı dönemsel fark başka "
         "statik özniteliklere de yansımış olabilir; güncel zararlılarla ayrıca doğrulama gereklidir."),
    ]
)

# ---------------------------------------------------------------------------
doc.add_heading("9. Sonuç", level=1)
para(
    "Bu çalışmada, Android uygulamalarını CICMalDroid 2020'nin beş sınıfına ayıran, izole Redroid ortamında statik ve dinamik analizi "
    "birleştiren uçtan uca bir sistem geliştirilmiştir. Altı paralel container ile 1.153 APK güvenli biçimde analiz edilmiş, ölçülemeyen "
    "değerler NaN olarak korunmuş ve grup-güvenli bölmeyle sızıntısız bir değerlendirme yapılmıştır. Tam hibrit Random Forest modeli 0,899 "
    "Macro-F1 ve %90,8 doğruluk elde etmiştir. Deneyler; statik özniteliklerin ana ayırt edici sinyali taşıdığını, dinamik özniteliklerin "
    "bağımsız ancak sınırlı ek katkı sağladığını, davranış göstergelerinin büyük ölçüde ilk 60 saniyede ortaya çıktığını ve bankacılık "
    "zararlılarının önemli bir kısmının otomatik etkileşimi engellediğini göstermiştir. Geliştirilen Streamlit paneli, yeni bir APK'yı aynı "
    "boru hattından geçirerek tahmini, analiz durumunu ve SHAP açıklamasını birlikte sunmaktadır."
)

# ---------------------------------------------------------------------------
doc.add_heading("Kaynaklar", level=1)
refs = [
    "D. Arp, M. Spreitzenbarth, M. Hübner, H. Gascon ve K. Rieck, \"Drebin: Effective and Explainable Detection of Android Malware in Your Pocket,\" NDSS, 2014.",
    "E. Mariconti, L. Onwuzurike, P. Andriotis, E. De Cristofaro, G. Ross ve G. Stringhini, \"MaMaDroid: Detecting Android Malware by Building Markov Chains of Behavioral Models,\" NDSS, 2017.",
    "W. Enck vd., \"TaintDroid: An Information-Flow Tracking System for Realtime Privacy Monitoring on Smartphones,\" USENIX OSDI, 2010.",
    "K. Tam, S. J. Khan, A. Fattori ve L. Cavallaro, \"CopperDroid: Automatic Reconstruction of Android Malware Behaviors,\" NDSS, 2015.",
    "T. Vidas ve N. Christin, \"Evading Android Runtime Analysis via Sandbox Detection,\" ACM ASIACCS, 2014.",
    "T. Petsas, G. Voyatzis, E. Athanasopoulos, M. Polychronakis ve S. Ioannidis, \"Rage Against the Virtual Machine: Hindering Dynamic Analysis of Android Malware,\" EuroSec, 2014.",
    "S. Mahdavifar, A. F. Abdul Kadir, R. Fatemi, D. Alhadidi ve A. A. Ghorbani, \"Dynamic Android Malware Category Classification using Semi-Supervised Deep Learning,\" IEEE DASC, 2020.",
    "S. M. Lundberg ve S.-I. Lee, \"A Unified Approach to Interpreting Model Predictions,\" NeurIPS, 2017.",
    "L. Breiman, \"Random Forests,\" Machine Learning, c. 45, s. 5–32, 2001.",
    "T. Chen ve C. Guestrin, \"XGBoost: A Scalable Tree Boosting System,\" ACM KDD, 2016.",
]
for i, ref in enumerate(refs, 1):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.8)
    p.paragraph_format.first_line_indent = Cm(-0.8)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(f"[{i}]  {ref}")
    r.font.size = Pt(9.5)

# ---------------------------------------------------------------------------
doc.add_heading("Ek A. Ders gereksinimlerinin karşılanması", level=1)
table(
    "Hocanın 15 zorunlu maddesi ve projedeki karşılıkları.",
    ["No", "Gereksinim", "Karşılık"],
    [
        ["1", "ABI uyumluluğu", "01 envanterinde ABI çıkarımı; ARM örnekler için çeviri katmanlı imaj"],
        ["2", "Uygulamaya ait log ayrıştırma", "strace ve logcat yalnızca hedef PID'e filtreli"],
        ["3", "Başlatma ve monkey doğrulaması", "PID yoklaması, enjekte edilen olay sayısı kaydı"],
        ["4", "Ortak öznitelik şeması", "models/feature_schema.json (129 öznitelik)"],
        ["5", "Orijinal etiketler", "Yalnızca Benign, Adware, Banking, SMS, Riskware"],
        ["6", "Model kaydı ve aynı süreç", "model.joblib + şema; Streamlit aynı boru hattını çalıştırır"],
        ["7", "Durum gösterimi", "Başarılı / Eksik / Başarısız rozeti ve nedeni"],
        ["8", "180 sn dinamik analiz", "Varsayılan süre 180 sn"],
        ["9", "Temiz başlangıç", "Her APK için docker rm -f + yeni container + logcat -c"],
        ["10", "İzole VM ve kontrollü ağ", "KVM VM, forward'sız malware-isolated ağ, internet yok"],
        ["11", "SHA-256 eşleştirme", "Tüm tablolar ve loglar <sha256> anahtarlı"],
        ["12", "Başarısız/eksik ayrımı, NaN", "failed_or_partial.csv; ölçülemeyen = NaN"],
        ["13", "Sızıntısız bölme", "Sertifika/paket gruplu StratifiedGroupKFold"],
        ["14", "Metrikler", "Accuracy, precision, recall, F1, karışıklık matrisi"],
        ["15", "Teslim", "Kaynak kod, analiz çıktıları, deney sonuçları, Streamlit uygulaması"],
    ],
    [1.0, 5.2, 10.2],
    center_cols={0},
    font=9,
)

zoom = doc.settings.element.find(qn("w:zoom"))
if zoom is not None and zoom.get(qn("w:percent")) is None:
    zoom.set(qn("w:percent"), "100")
doc.save(OUT)
print("OK ->", OUT)
