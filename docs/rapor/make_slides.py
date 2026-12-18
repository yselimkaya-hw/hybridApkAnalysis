#!/usr/bin/env python3
"""Proje sunumunu (Türkçe, .pptx) üretir: docs/rapor/Sunum_Redroid_Hibrit_Analiz.pptx"""
from __future__ import annotations

import csv
from pathlib import Path

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FIGS = HERE / "figs"
OUT = HERE / "Sunum_Redroid_Hibrit_Analiz.pptx"

NAVY = RGBColor(0x12, 0x20, 0x36)
NAVY2 = RGBColor(0x1E, 0x33, 0x52)
BLUE = RGBColor(0x25, 0x7D, 0xE0)
BLUE_L = RGBColor(0xA9, 0xCD, 0xF5)
BLUE_D = RGBColor(0x1B, 0x5F, 0xAE)
CARD = RGBColor(0xF1, 0xF5, 0xFA)
GRAY = RGBColor(0xB5, 0xB5, 0xB5)
TEXT = RGBColor(0x19, 0x19, 0x19)
TEXT2 = RGBColor(0x5F, 0x66, 0x70)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
ICE = RGBColor(0xC9, 0xDB, 0xF2)
FONT = "Calibri"
HFONT = "Cambria"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
SW, SH = 13.333, 7.5
slide_no = [0]


def bg(slide, color):
    f = slide.background.fill
    f.solid()
    f.fore_color.rgb = color


def text(slide, x, y, w, h, runs, size=16, color=TEXT, bold=False, align=PP_ALIGN.LEFT, font=FONT,
         anchor=MSO_ANCHOR.TOP, name=None, spacing=None):
    """runs: str | list of paragraphs; paragraph = str | list[(text, {opts})]"""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if spacing:
            p.space_after = Pt(spacing)
        segs = para if isinstance(para, list) else [(para, {})]
        for seg, o in segs:
            r = p.add_run()
            r.text = seg
            r.font.name = o.get("font", font)
            r.font.size = Pt(o.get("size", size))
            r.font.bold = o.get("bold", bold)
            r.font.italic = o.get("italic", False)
            r.font.color.rgb = o.get("color", color)
    return tb


def bullets(slide, x, y, w, h, items, size=16, color=TEXT, gap=8):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    from pptx.oxml.ns import qn
    from lxml import etree

    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(gap)
        pPr = p._p.get_or_add_pPr()
        pPr.set("marL", str(Emu(Inches(0.28))))
        pPr.set("indent", str(-Emu(Inches(0.28))))
        bu = etree.SubElement(pPr, qn("a:buChar"))
        bu.set("char", "•")
        segs = it if isinstance(it, list) else [(it, {})]
        for seg, o in segs:
            r = p.add_run()
            r.text = seg
            r.font.name = FONT
            r.font.size = Pt(o.get("size", size))
            r.font.bold = o.get("bold", False)
            r.font.color.rgb = o.get("color", color)
    return tb


def rect(slide, x, y, w, h, fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, line=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line:
        s.line.color.rgb = line
        s.line.width = Pt(1)
    else:
        s.line.fill.background()
    s.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    return s


def circle_num(slide, x, y, d, label, fill=BLUE, color=WHITE, size=16):
    c = rect(slide, x, y, d, d, fill, shape=MSO_SHAPE.OVAL)
    tf = c.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label
    r.font.size = Pt(size)
    r.font.bold = True
    r.font.name = FONT
    r.font.color.rgb = color
    return c


def new_slide(title=None, dark=False, kicker=None):
    s = prs.slides.add_slide(BLANK)
    slide_no[0] += 1
    bg(s, NAVY if dark else WHITE)
    if title:
        if kicker:
            text(s, 0.6, 0.42, 10, 0.3, kicker, size=12, color=BLUE if not dark else BLUE_L, bold=True)
        text(s, 0.6, 0.7, 12.1, 0.8, title, size=32, bold=True, color=WHITE if dark else NAVY, font=HFONT,
             name="Title")
    if not dark:
        text(s, 12.2, 7.0, 0.6, 0.25, str(slide_no[0]), size=10, color=TEXT2, align=PP_ALIGN.RIGHT)
    return s


def stat(slide, x, y, w, value, label, vcolor=BLUE, lcolor=TEXT2, vsize=40, lsize=13, card=True, h=1.55):
    if card:
        rect(slide, x, y, w, h, CARD)
    text(slide, x + 0.25, y + 0.18, w - 0.5, 0.75, value, size=vsize, bold=True, color=vcolor)
    text(slide, x + 0.25, y + 0.95, w - 0.5, h - 1.0, label, size=lsize, color=lcolor)


def style_chart(chart, legend=False, size=12):
    chart.font.size = Pt(size)
    chart.font.name = FONT
    chart.font.color.rgb = TEXT2
    chart.has_legend = legend
    if legend:
        chart.legend.position = XL_LEGEND_POSITION.TOP
        chart.legend.include_in_layout = False
        chart.legend.font.size = Pt(size)
    va = chart.value_axis
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE6, 0xE6, 0xE6)
    va.format.line.fill.background()
    va.tick_labels.font.size = Pt(size - 1)
    ca = chart.category_axis
    ca.format.line.color.rgb = RGBColor(0xD0, 0xD0, 0xD0)
    ca.tick_labels.font.size = Pt(size)
    ca.tick_labels.font.color.rgb = TEXT


def notes(slide, txt):
    slide.notes_slide.notes_text_frame.text = txt


# ===========================================================================
# 1. Kapak
s = new_slide(dark=True)
text(s, 0.8, 1.2, 11, 0.4, "MOBİL GÜVENLİK · DÖNEM PROJESİ", size=14, bold=True, color=BLUE_L)
text(s, 0.8, 1.8, 11.5, 2.2,
     ["Redroid Tabanlı Hibrit Analiz ile", "Android Zararlı Yazılım Sınıflandırması"],
     size=42, bold=True, color=WHITE, font=HFONT)
text(s, 0.8, 4.2, 11, 0.5, "İzole sanal makinede statik + dinamik analiz · 5 sınıf · açıklanabilir model",
     size=18, color=ICE)
text(s, 0.8, 5.6, 8, 0.9, [[("Eren Kaptan · Yavuz Selim Kaya", {"bold": True, "color": WHITE})],
                            [("Ders Sorumlusu: Dr. Ömer Kiraz · Aralık 2026", {"color": ICE, "size": 14})]], size=17)
for i, (v, l) in enumerate([("1.153", "dinamik koşum"), ("0,899", "Macro-F1")]):
    text(s, 9.0 + i * 2.1, 5.55, 2, 0.6, v, size=30, bold=True, color=WHITE)
    text(s, 9.0 + i * 2.1, 6.2, 2, 0.4, l, size=13, color=ICE)
notes(s, "Projemiz, Android uygulamalarını CICMalDroid 2020'nin beş sınıfına ayıran, statik ve dinamik analizi izole bir "
         "ortamda birleştiren uçtan uca bir sistem. Sağ altta iki ana sonuç: 1.153 APK'yı gerçekten çalıştırdık ve en iyi "
         "modelimiz 0,899 Macro-F1 aldı.")

# 2. Problem ve hedef
s = new_slide("Neden hibrit analiz?", kicker="PROBLEM VE HEDEF")
cols = [
    ("Statik analiz", "Hızlı, uygulamayı çalıştırmaz. İzinler, API çağrıları, DEX yapısı.",
     "Gizleme ve dinamik kod yüklemeye karşı kör kalabilir."),
    ("Dinamik analiz", "Çalışma anındaki gerçek davranış: sistem çağrıları, ağ, loglar.",
     "Pahalı, izolasyon ister, emülatör tespitine açık."),
    ("Hibrit", "İki görünümü SHA-256 ile tek bir öznitelik şemasında birleştirir.",
     "Her birinin zayıflığını diğeriyle dengelemeyi hedefler."),
]
for i, (h, a, b) in enumerate(cols):
    x = 0.6 + i * 4.1
    rect(s, x, 1.9, 3.8, 3.3, CARD if i < 2 else NAVY)
    dark = i == 2
    circle_num(s, x + 0.3, 2.2, 0.6, str(i + 1), fill=BLUE)
    text(s, x + 0.3, 3.0, 3.2, 0.5, h, size=22, bold=True, color=WHITE if dark else NAVY)
    text(s, x + 0.3, 3.6, 3.2, 0.8, a, size=15, color=WHITE if dark else TEXT)
    text(s, x + 0.3, 4.45, 3.2, 0.7, b, size=13, color=ICE if dark else TEXT2)
text(s, 0.6, 5.65, 12.1, 1.0,
     [[("Hedef: ", {"bold": True, "color": NAVY}),
       ("yeni bir APK'yı izole Redroid ortamında analiz edip Benign, Adware, Banking, SMS veya Riskware olarak sınıflandıran, "
        "kararını açıklayan uçtan uca bir sistem.", {})]], size=17)
notes(s, "Statik analiz hızlı ama gizlemeye karşı kör; dinamik analiz gerçek davranışı görür ama pahalı ve güvenli bir ortam "
         "ister. Biz ikisini birleştirdik. Hedef sadece zararlı/zararsız demek değil, beş kategoriden hangisi olduğunu bulmak.")

# 3. Veri seti
s = new_slide("Veri seti: CICMalDroid 2020", kicker="VERİ")
stat(s, 0.6, 1.9, 2.85, "1.250", "aday APK\n(sınıf başına 250)")
stat(s, 3.65, 1.9, 2.85, "1.246", "geçerli APK\n(4 bozuk elendi)")
stat(s, 6.7, 1.9, 2.85, "418", "ARM yerel kütüphaneli\nAPK (%34)")
stat(s, 9.75, 1.9, 2.95, "0", "kopya veya etiket\nçakışması")
text(s, 0.6, 3.85, 5.8, 0.4, "Orijinal 5 sınıf korundu", size=20, bold=True, color=NAVY)
for i, c in enumerate(["Benign", "Adware", "Banking", "SMS", "Riskware"]):
    p = rect(s, 0.6 + i * 1.16, 4.45, 1.06, 0.55, BLUE if i == 0 else NAVY2, radius=0.3)
    tf = p.text_frame
    tf.margin_left = tf.margin_right = 0
    pp = tf.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    r = pp.add_run()
    r.text = c
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = WHITE
    r.font.name = FONT
text(s, 0.6, 5.25, 5.8, 1.4, "Spyware gibi ek sınıf eklenmedi (madde 5). Envanterde her APK için SHA-256, paket adı, "
     "sertifika, SDK sürümleri ve ABI çıkarıldı.", size=15, color=TEXT2)
text(s, 7.0, 3.85, 5.7, 0.4, "ABI sorununu nasıl çözdük?", size=20, bold=True, color=NAVY)
bullets(s, 7.0, 4.45, 5.7, 2.3, [
    "Redroid x86_64 çalışır; ARM kütüphaneli APK'lar normalde açılmaz",
    "Uyumsuzları atmak yerine imaja libndk_translation (ARM → x86) çeviri katmanı ekledik",
    "Sonuç: ARM örnekler de analize dahil, veri kaybı yok",
], size=15)
notes(s, "Her sınıftan 250 APK aldık. Dört tanesi bozuktu. APK'ların üçte biri ARM yerel kod içeriyor; Redroid x86 olduğu "
         "için bunlar normalde açılmaz. Hocanın birinci maddesindeki ABI uyumluluğunu, bu örnekleri elemek yerine ARM çeviri "
         "katmanı ekleyerek çözdük.")

# 4. Mimari
s = new_slide("Sistem mimarisi", kicker="MİMARİ")
s.shapes.add_picture(str(FIGS / "fig_mimari.png"), Inches(0.6), Inches(1.75), width=Inches(12.1))
text(s, 0.6, 6.55, 12.1, 0.5, "Zararlı kod yalnızca izole VM içindeki tek kullanımlık container'larda çalışır; statik analiz, "
     "eğitim ve panel host'ta.", size=14, color=TEXT2)
notes(s, "Soldan sağa: envanter ve statik analiz host'ta. Dinamik analiz izole Ubuntu VM'deki altı paralel Redroid "
         "container'ında. Loglar ayrıştırılıp statik özniteliklerle SHA-256 üzerinden birleşiyor, model eğitiliyor ve Streamlit "
         "paneli aynı boru hattını yeni APK'lar için çalıştırıyor.")

# 5. İzolasyon
s = new_slide("İzolasyon: zararlı kod host'a dokunmaz", kicker="GÜVENLİK")
layers = [
    ("Host", "Arch Linux · KVM/libvirt · statik analiz, model, panel", RGBColor(0xE9, 0xEF, 0xF7), NAVY),
    ("İzole VM", "Ubuntu Server 24.04 · 6 vCPU · 10 GB · forward'sız ağ", BLUE_L, NAVY),
    ("Redroid", "Android 11 · ARM köprüsü · strace 6.8 · her APK'da sıfırdan", BLUE, WHITE),
]
for i, (h, d, fc, tc) in enumerate(layers):
    ix, iy = i * 0.35, i * 0.95
    rect(s, 0.6 + ix, 1.9 + iy, 6.4 - 2 * ix, 4.75 - iy - i * 0.3, fc, radius=0.05)
    text(s, 0.85 + ix, 2.02 + iy, 5.9 - 2 * ix, 0.35, h, size=16, bold=True, color=tc)
    text(s, 0.85 + ix, 2.38 + iy, 5.9 - 2 * ix, 0.35, d, size=12, color=tc)
text(s, 2.15, 4.75, 3.3, 0.8, "APK", size=30, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
bullets(s, 7.5, 1.95, 5.2, 4.6, [
    [("Ayrı libvirt ağı: ", {"bold": True}), ("malware-isolated (192.168.120.0/24), yönlendirme yok", {})],
    [("Doğrulandı: ", {"bold": True}), ("VM'den HTTPS ve ping başarısız; yalnızca host ile SSH", {})],
    [("Temiz başlangıç: ", {"bold": True}), ("her APK öncesi docker rm -f + yeni container + logcat -c (madde 9)", {})],
    [("Yorum: ", {"bold": True}), ("loglardaki bağlantılar gerçek iletişim değil, bağlantı girişimleri", {})],
], size=15, gap=12)
notes(s, "Hocanın onuncu maddesi gereği üç katmanlı izolasyon kurduk. Redroid host'ta değil, VM içinde çalışıyor. VM'in ağı "
         "dışarıya yönlendirme yapmayan ayrı bir libvirt ağında; analizden önce internete çıkamadığını doğruladık. Her APK "
         "için container sıfırdan başlatılıyor.")

# 6. Koşum protokolü
s = new_slide("Her APK için dinamik koşum", kicker="PROTOKOL")
steps = [
    ("Temiz\ncontainer", "boot ≈ 11,6 sn"),
    ("Kurulum\n(adb install)", "başarısızsa FAILED"),
    ("Başlatma\n+ PID", "monkey / am start"),
    ("180 sn\nmonkey", "60 sn'lik turlar"),
    ("PID filtreli\nkayıt", "strace -f · logcat --pid"),
    ("Durum\nataması", "SUCCESS / PARTIAL / FAILED"),
]
w = 1.9
for i, (h, d) in enumerate(steps):
    x = 0.6 + i * 2.06
    circle_num(s, x + w / 2 - 0.35, 1.95, 0.7, str(i + 1), size=18)
    rect(s, x, 2.9, w, 1.55, CARD)
    text(s, x + 0.12, 3.05, w - 0.24, 0.8, h, size=15, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
    text(s, x + 0.12, 3.85, w - 0.24, 0.5, d, size=11.5, color=TEXT2, align=PP_ALIGN.CENTER)
text(s, 0.6, 4.95, 12.1, 0.4, "Ölçüm disiplini (madde 2, 3, 12)", size=20, bold=True, color=NAVY)
bullets(s, 0.6, 5.5, 12.1, 1.6, [
    "Kayıtlar yalnızca hedef uygulamanın PID'ine filtrelenir; sistem gürültüsü dışarıda kalır",
    "Uygulama açıldı ama hiç monkey olayı enjekte edilemediyse PARTIAL; ölçülemeyen öznitelikler 0 değil NaN",
    "6 paralel slot, SQLite ile kaldığı yerden devam; sınıf başına 200 SUCCESS'te durur",
], size=15, gap=6)
notes(s, "Her APK için altı adım. Önemli nokta: logcat ve strace sadece uygulamanın kendi sürecine bağlanıyor, böylece "
         "Android'in kendi gürültüsü özniteliklere karışmıyor. Bir şey ölçülemediyse sıfır yazmıyoruz, NaN bırakıyoruz; "
         "çünkü sıfır 'hiç yapmadı' demek, NaN ise 'bilmiyoruz' demek.")

# 7. Öznitelikler
s = new_slide("129 öznitelikli ortak şema", kicker="ÖZNİTELİKLER")
groups = [
    ("76", "Statik", "32 izin · 13 API grubu · DEX metot/sınıf/string · su/root, Base64, banka dizgeleri"),
    ("19", "Logcat", "Seviye sayıları · ölümcül/güvenlik istisnası · ANR · 7 anahtar kelime ailesi"),
    ("30", "Strace", "18 sistem çağrısı · connect/IP/port · kabuk · emülatör yoklaması · hassas dosya"),
    ("4", "Çalışma zamanı", "Monkey olayı · süre · ortalama CPU · tepe bellek"),
]
for i, (n, h, d) in enumerate(groups):
    x = 0.6 + (i % 2) * 6.15
    y = 1.9 + (i // 2) * 2.15
    rect(s, x, y, 5.95, 1.9, CARD)
    text(s, x + 0.3, y + 0.25, 1.4, 1.2, n, size=48, bold=True, color=BLUE if i == 0 else BLUE_D)
    text(s, x + 1.85, y + 0.3, 3.9, 0.45, h, size=20, bold=True, color=NAVY)
    text(s, x + 1.85, y + 0.8, 3.9, 1.0, d, size=13.5, color=TEXT2)
text(s, 0.6, 6.35, 12.1, 0.6, "Sütun sırası models/feature_schema.json'da sabit (madde 4); Streamlit yeni APK'yı bu şemaya "
     "hizalar. Eksik değerler medyanla doldurulur ve ayrı eksiklik göstergesi sütunu eklenir.", size=13.5, color=TEXT2)
notes(s, "Toplam 129 öznitelik. 76'sı statik, 53'ü dinamik. Hepsi SHA-256 ile birleşiyor ve şema dosyada sabit; canlı panel "
         "aynı şemayı kullanıyor.")

# 8. Koşum sonuçları
s = new_slide("1.153 koşum, %80 temiz sonuç", kicker="DİNAMİK KOŞUM")
counts = {c: {"SUCCESS": 0, "PARTIAL": 0, "FAILED": 0} for c in ["Benign", "Adware", "Banking", "SMS", "Riskware"]}
with open(ROOT / "data/dynamic_run_manifest.csv", newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        counts[r["label"]][r["status"]] += 1
order = ["Riskware", "SMS", "Banking", "Adware", "Benign"]
cd = CategoryChartData()
cd.categories = order
for k, lab in (("SUCCESS", "Başarılı"), ("PARTIAL", "Eksik"), ("FAILED", "Başarısız")):
    cd.add_series(lab, [counts[c][k] for c in order])
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_STACKED, Inches(0.6), Inches(1.75), Inches(7.6), Inches(5.0), cd)
ch = gf.chart
style_chart(ch, legend=True)
ch.plots[0].gap_width = 45
ch.plots[0].overlap = 100
for ser, col in zip(ch.series, (BLUE, BLUE_L, GRAY)):
    ser.format.fill.solid()
    ser.format.fill.fore_color.rgb = col
    ser.format.line.color.rgb = WHITE
ser0 = ch.series[0]
ser0.data_labels.show_value = True
ser0.data_labels.position = XL_LABEL_POSITION.CENTER
ser0.data_labels.font.color.rgb = WHITE
ser0.data_labels.font.size = Pt(12)
ser0.data_labels.font.bold = True
stat(s, 8.6, 1.85, 4.1, "926", "SUCCESS koşum (%80,3)\npilotta bu oran %66 idi", h=1.5)
stat(s, 8.6, 3.5, 4.1, "≈ 10 saat", "6 paralel container\nsaatte ≈ 110 APK", vsize=34, h=1.5)
stat(s, 8.6, 5.15, 4.1, "154 / 73", "PARTIAL / FAILED\nayrı tabloda (madde 12)", vsize=34, h=1.5)
notes(s, "Tam koşum yaklaşık 10 saat sürdü. 926 koşum temiz; Eren'in pilotunda bu oran yüzde 66 idi, ARM katmanlı imaj ve "
         "başlatma iyileştirmeleriyle yüzde 80'e çıktı. Banking dışındaki tüm sınıflar 200 hedefine ulaştı.")

# 9. Banking bulgusu
s = new_slide("Banking zararlıları etkileşimi engelliyor", kicker="BULGU")
text(s, 0.6, 1.9, 5.2, 1.6, "95 / 246", size=72, bold=True, color=BLUE)
text(s, 0.6, 3.35, 5.2, 0.9, "Banking koşumunda uygulama açıldı ama 180 sn boyunca tek bir monkey olayı enjekte edilemedi",
     size=16, color=TEXT)
text(s, 0.6, 4.55, 5.2, 0.9, "Diğer dört sınıfın toplamında: 19", size=16, bold=True, color=NAVY)
rect(s, 6.4, 1.9, 6.3, 4.75, CARD)
text(s, 6.75, 2.15, 5.7, 0.45, "Olası mekanizma", size=19, bold=True, color=NAVY)
bullets(s, 6.75, 2.75, 5.7, 2.2, [
    "Ekranı kaplayan overlay pencereleri",
    "Cihaz yöneticisi / erişilebilirlik izni isteyen kapanmayan diyaloglar",
    "Sonuç: otomatik etkileşim aracı uygulamaya ulaşamıyor",
], size=15)
text(s, 6.75, 4.85, 5.7, 0.45, "Etkisi", size=19, bold=True, color=NAVY)
text(s, 6.75, 5.35, 5.7, 1.2, "Banking 122 temiz örnekte kaldı (diğerleri 200+) ve en düşük F1 bu sınıfta. Bu koşumları "
     "eğitime almadık; kaçınma davranışı olarak ayrıca raporladık.", size=14.5, color=TEXT2)
notes(s, "Projenin en ilginç bulgularından biri. Bankacılık trojanlarının yaklaşık yüzde 39'unda uygulama çalışıyor ama "
         "monkey hiçbir dokunma olayı gönderemiyor. Bu, overlay ve izin diyaloglarıyla kullanıcıyı kilitleyen bankacılık "
         "zararlılarının bilinen davranışıyla uyumlu.")

# 10. Model performansı
s = new_slide("Model performansı", kicker="SONUÇLAR")
stat(s, 0.6, 1.85, 3.0, "0,899", "Macro-F1\n(Random Forest)", vsize=44)
stat(s, 0.6, 3.55, 3.0, "%90,8", "doğruluk\n(n = 185 test)", vsize=44)
stat(s, 0.6, 5.25, 3.0, "%2,1", "zararlının Benign\nsanılma oranı", vsize=44)
s.shapes.add_picture(str(FIGS / "fig_karisiklik.png"), Inches(3.85), Inches(1.85), height=Inches(4.8))
rect(s, 9.55, 1.85, 3.15, 4.95, CARD)
text(s, 9.8, 2.05, 2.7, 0.4, "Sınıf bazında F1", size=16, bold=True, color=NAVY)
f1 = [("SMS", "0,961"), ("Benign", "0,925"), ("Adware", "0,921"), ("Riskware", "0,895"), ("Banking", "0,792")]
for i, (c, v) in enumerate(f1):
    y = 2.6 + i * 0.62
    text(s, 9.8, y, 1.6, 0.4, c, size=15, color=TEXT)
    text(s, 11.3, y, 1.2, 0.4, v, size=15, bold=True, color=BLUE if c != "Banking" else TEXT2, align=PP_ALIGN.RIGHT)
text(s, 9.8, 5.75, 2.7, 0.9, "XGBoost: 0,858 Macro-F1\nGrup-güvenli bölme: 745 grup", size=12, color=TEXT2)
notes(s, "Test kümesi eğitimde hiç görülmemiş geliştirici/paket gruplarından oluşuyor; yani aynı uygulamanın sürümleri iki "
         "tarafa dağılmıyor. Random Forest 0,899 Macro-F1 aldı. Zararlıların sadece yüzde 2'si Benign sanıldı. En zor sınıf "
         "Banking; 25 örneğin 5'i Adware ile karıştı.")

# 10b. Hiperparametreler
s = new_slide("Model hiperparametreleri", kicker="SONUÇLAR · MODELLER")
hp = [
    ("Parametre", "Random Forest", "XGBoost"),
    ("Ağaç sayısı", "n_estimators = 400", "n_estimators = 400"),
    ("Ağaç derinliği", "sınırsız (varsayılan)", "max_depth = 6"),
    ("Öğrenme oranı", "—", "learning_rate = 0,05"),
    ("Satır örnekleme", "bootstrap (varsayılan)", "subsample = 0,85"),
    ("Öznitelik örnekleme", "max_features = sqrt (≈11 / bölme)", "colsample_bytree = 0,85"),
    ("Kayıp / ölçüt", "gini (varsayılan)", "multi:softprob · mlogloss"),
    ("Sınıf dengesi", "class_weight = balanced", "yok (eşit ağırlık)"),
    ("Eksik değer", "medyan + eksiklik göstergesi", "yerel (sparsity-aware)"),
    ("Tekrarlanabilirlik", "random_state = 42", "random_state = 42 · hist"),
]
tbl = s.shapes.add_table(len(hp), 3, Inches(0.6), Inches(1.8), Inches(8.3), Inches(4.9)).table
for j, w in enumerate((2.3, 3.0, 3.0)):
    tbl.columns[j].width = Inches(w)
for i, row in enumerate(hp):
    for j, val in enumerate(row):
        c = tbl.cell(i, j)
        c.fill.solid()
        c.fill.fore_color.rgb = NAVY if i == 0 else (CARD if i % 2 else WHITE)
        tf = c.text_frame
        tf.margin_left = tf.margin_right = Inches(0.12)
        p = tf.paragraphs[0]
        r = p.add_run()
        r.text = val
        r.font.size = Pt(14)
        r.font.name = FONT
        r.font.bold = i == 0 or (j == 0) or (i == 7)
        r.font.color.rgb = WHITE if i == 0 else (NAVY if j == 0 else TEXT)
stat(s, 9.3, 1.85, 3.4, "0,760 / 0,600", "Banking recall\nRF / XGBoost", vsize=30, h=1.55)
text(s, 9.3, 3.65, 3.4, 3.0, [
    "Fark büyük ölçüde sınıf ağırlığından: RF az örnekli Banking'e ek ağırlık veriyor, XGBoost vermiyor.",
    "Değerler önceden sabitlendi; test kümesi üzerinde hiperparametre araması yapılmadı.",
], size=14, color=TEXT2, spacing=10)
notes(s, "Random Forest 400 bağımsız ağacın oylaması: her ağaç bootstrap örneklemle ve her bölmede rastgele yaklaşık 11 "
         "öznitelikle büyüyor, derinlik sınırsız. XGBoost ise 400 ağacı sırayla ekliyor, her ağaç öncekilerin hatasını düzeltiyor; "
         "derinlik 6, öğrenme oranı 0,05, satır ve sütunların yüzde 85'i. En önemli fark sınıf ağırlığı: RF balanced kullanıyor, "
         "XGBoost kullanmıyor. Bu yüzden XGBoost Banking'de geride kalıyor; recall 0,76'ya karşı 0,60. Hiperparametre araması "
         "yapmadık, değerleri önceden sabitledik.")

# 11. Ablation
s = new_slide("Ablation: sinyal çoğunlukla statik", kicker="ÖNERİ 2 · ABLATION")
rows = [r for r in csv.DictReader(open(ROOT / "results/ablation_results.csv", encoding="utf-8")) if r["model"] == "RandomForest"]
tr = {"Static_Only": "Yalnız statik", "Logcat_Only": "Yalnız logcat", "Strace_Only": "Yalnız strace",
      "Dynamic_Only": "Yalnız dinamik", "Static_Plus_Logcat": "Statik + logcat", "Static_Plus_Strace": "Statik + strace",
      "Full_Hybrid": "Tam hibrit"}
rows.sort(key=lambda r: float(r["macro_f1"]))
cd = CategoryChartData()
cd.categories = [tr[r["subset"]] for r in rows]
cd.add_series("Macro-F1", [round(float(r["macro_f1"]), 3) for r in rows])
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.6), Inches(1.75), Inches(7.6), Inches(5.0), cd)
ch = gf.chart
style_chart(ch)
ch.value_axis.minimum_scale = 0
ch.value_axis.maximum_scale = 1
ch.plots[0].gap_width = 55
ser = ch.series[0]
ser.data_labels.show_value = True
ser.data_labels.number_format = "0.000"
ser.data_labels.number_format_is_linked = False
ser.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
ser.data_labels.font.size = Pt(12)
ser.data_labels.font.color.rgb = TEXT
for i, r in enumerate(rows):
    pt = ser.points[i]
    pt.format.fill.solid()
    pt.format.fill.fore_color.rgb = GRAY if "Only" in r["subset"] and r["subset"] != "Static_Only" else BLUE
stat(s, 8.6, 1.85, 4.1, "+0,005", "tam hibrit − yalnız statik\n(tek test katında)", vsize=36, h=1.55)
stat(s, 8.6, 3.55, 4.1, "0,883 = 0,883", "5 katlı CV: statik = hibrit\n(std 0,015–0,022)", vsize=32, h=1.55)
text(s, 8.6, 5.35, 4.1, 1.4, "Gri: yalnız dinamik kümeler (CV'de 0,692 ± 0,052). Nedenleri birkaç slayt sonra.",
     size=13.5, color=TEXT2)
notes(s, "Aynı bölme üzerinde yedi alt küme. Statik tek başına 0,894; tam hibrit 0,899. Fark çok küçük ve 185 örnekte "
         "anlamlı değil. Dinamik tek başına 0,684 ile anlamlı bir sinyal taşıyor ama statik görünüme ek katkısı sınırlı. "
         "Bunu dürüstçe raporluyoruz.")

# 12. SHAP
s = new_slide("SHAP: model neye bakıyor?", kicker="ÖNERİ 1 · AÇIKLANABİLİRLİK")
shap_rows = list(csv.DictReader(open(ROOT / "results/shap_top_features.csv", encoding="utf-8")))[:10]
names = {
    "static_dex_num_methods": "DEX metot sayısı", "static_dex_num_classes": "DEX sınıf sayısı",
    "static_api_ad_sdk": "Reklam SDK API'leri", "static_min_sdk": "minSdkVersion", "static_api_network": "Ağ API'leri",
    "static_dex_num_strings": "DEX string sayısı", "static_target_sdk": "targetSdkVersion",
    "static_perm_SEND_SMS": "İzin: SEND_SMS", "static_api_package_manager": "PackageManager API",
    "static_api_reflection": "Reflection API",
}
shap_rows.reverse()
cd = CategoryChartData()
cd.categories = [names.get(r["feature"], r["feature"]) for r in shap_rows]
cd.add_series("Ortalama |SHAP|", [round(float(r["mean_abs_shap"]), 4) for r in shap_rows])
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.6), Inches(1.75), Inches(7.6), Inches(5.0), cd)
ch = gf.chart
style_chart(ch)
ch.plots[0].gap_width = 50
ch.value_axis.tick_labels.number_format = "0.000"
ch.value_axis.tick_labels.number_format_is_linked = False
ch.series[0].format.fill.solid()
ch.series[0].format.fill.fore_color.rgb = BLUE
bullets(s, 8.6, 1.95, 4.1, 3.5, [
    [("Adware: ", {"bold": True}), ("reklam SDK API'leri", {})],
    [("SMS: ", {"bold": True}), ("SEND_SMS / RECEIVE_SMS izinleri", {})],
    [("Gizleme: ", {"bold": True}), ("reflection, uzun Base64, su/root dizgeleri", {})],
    [("minSdk (4.) / targetSdk (7.): ", {"bold": True}), ("sonraki slayt", {})],
], size=15, gap=10)
text(s, 8.6, 5.3, 4.1, 1.45, "SHAP = modelin kararda neye baktığı, nedensellik değil. Grup payı: statik %87,8 · strace %7,8 · "
     "logcat %3,6. İlk dinamik öznitelik 41. sırada.", size=13.5, color=TEXT2)
notes(s, "SHAP, her özniteliğin bir tahmini ortalamadan ne kadar uzaklaştırdığını Shapley değerleriyle ölçüyor. Yani 'model "
         "karar verirken buna baktı' diyor, 'zararlılığın nedeni bu' demiyor. Sonuçlar alan bilgisiyle tutarlı: Adware için reklam "
         "SDK'ları, SMS zararlıları için SMS izinleri, gizleme için reflection ve Base64. minSdk ve targetSdk'nın neden bu kadar "
         "yukarıda olduğunu bir sonraki slaytta açıklıyorum.")

# 12b. SDK sürümleri
s = new_slide("SHAP neden targetSdk / minSdk'ya bakıyor?", kicker="ÖNERİ 1 · SDK SÜRÜMLERİ")
sdk_rows = list(csv.DictReader(open(ROOT / "results/sdk_versions.csv", encoding="utf-8")))
CL = ["Benign", "Adware", "Banking", "SMS", "Riskware"]
cnt = {c: [0, 0, 0] for c in CL}
for r in sdk_rows:
    t = r["target_sdk"]
    k = 0 if t in ("", "nan") else (1 if float(t) < 23 else 2)
    cnt[r["label"]][k] += 1
cd = CategoryChartData()
cd.categories = CL
for k, lab in enumerate(("tanımsız", "< 23 (izin kurulumda)", "≥ 23 (çalışma zamanı izni)")):
    cd.add_series(lab, [round(100 * cnt[c][k] / sum(cnt[c]), 1) for c in CL])
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_STACKED_100, Inches(0.6), Inches(1.75), Inches(6.6), Inches(3.6), cd)
ch = gf.chart
style_chart(ch, legend=True, size=12)
ch.category_axis.reverse_order = True
ch.plots[0].gap_width = 45
for ser, col in zip(ch.series, (GRAY, BLUE_L, BLUE_D)):
    ser.format.fill.solid()
    ser.format.fill.fore_color.rgb = col
text(s, 0.6, 5.4, 6.6, 0.35, "targetSdkVersion dağılımı (% APK, 1.246 APK)", size=12, color=TEXT2, align=PP_ALIGN.CENTER)
defs = [
    ("minSdkVersion", "kurulabilecek en düşük API. Benign medyan 14 (Android 4.0), zararlılar 5–8 (Android 2.x)"),
    ("targetSdkVersion", "hedeflenen API; Android güvenlik kısıtlarını buna göre uygular. < 23 → tehlikeli izinler kurulumda sorulmadan verilir"),
    ("maxSdkVersion", "kurulabilecek en yüksek API; Android 2.0.1'den beri denetlenmiyor. 1.246 APK'nın yalnız 8'inde var → kullanılmadı"),
]
for i, (h, d) in enumerate(defs):
    y = 1.8 + i * 1.12
    rect(s, 7.55, y, 5.15, 1.0, CARD)
    text(s, 7.75, y + 0.1, 4.8, 0.35, h, size=15, bold=True, color=NAVY)
    text(s, 7.75, y + 0.43, 4.8, 0.55, d, size=12, color=TEXT2)
stat(s, 7.55, 5.2, 2.5, "%0–4,5", "zararlılarda\ntargetSdk ≥ 23", vsize=28, h=1.5)
stat(s, 10.2, 5.2, 2.5, "0,883→0,875", "SDK çıkarılınca\nCV Macro-F1", vsize=24, h=1.5)
text(s, 0.6, 5.95, 6.6, 0.9, [[("İki neden birlikte: ", {"bold": True, "color": NAVY}),
     ("(1) düşük targetSdk Android 6.0'ın çalışma zamanı izin modelinden kaçmanın yolu; (2) zararlılar eski dönemden, "
      "Benign daha güncel → model kısmen 'uygulamanın yaşını' öğreniyor.", {})]], size=13, color=TEXT)
notes(s, "Hocamızın sorusu: targetSdk neden SHAP'te çıkıyor? minSdk, uygulamanın kurulabileceği en düşük Android sürümü. "
         "targetSdk, uygulamanın hedeflediği sürüm; Android yeni güvenlik kısıtlarını yalnız bu değeri yüksek olanlara uyguluyor. "
         "Kritik eşik API 23, yani Android 6.0: bunun altını hedefleyen uygulama SEND_SMS gibi tehlikeli izinleri kurulumda, "
         "kullanıcıya tek tek sormadan alıyor. Benign uygulamaların yarısı 23 ve üstünü hedeflerken zararlıların yüzde 5'ten azı "
         "hedefliyor; Adware'in yüzde 71'i targetSdk'yı hiç yazmamış. Yani bu kısmen gerçek bir güvenlik sinyali, kısmen de "
         "zararlıların eski dönemden olmasından gelen veri seti farkı. Modelden iki SDK özniteliğini çıkardığımızda çapraz "
         "doğrulamada F1 yalnızca 0,883'ten 0,875'e düştü; yani model yalnız SDK'ya dayanmıyor. maxSdk ise sadece 8 APK'da "
         "tanımlı, Android de artık denetlemiyor; bu yüzden kullanmadık.")

# 12c. Dinamik neden sınırlı
s = new_slide("Dinamik analiz neden katkı sağlamadı?", kicker="ANALİZ")
why = [
    ("%45", "SMS örneklerinde çökme", "Android 2.x için yazılmış zararlılar Android 11'de yük çalışmadan çöküyor (Riskware %35, Benign %12)"),
    ("%3,5", "ağ kullanan SMS örneği", "SIM/modem yok, ağ kapalı → SMS gönderimi ve C2 iletişimi gerçekleşemiyor"),
    ("0,460", "Banking dinamik F1", "monkey overlay/giriş ekranlarını aşamıyor; engelleyen 95 koşum eğitimden çıktı"),
    ("%5–8", "overlay logu, her sınıfta", "aranan davranış tüm sınıflarda aynı düzeyde → ayırt edici değil"),
    ("60 sn", "ikili göstergeler doyuyor", "süreyi uzatmak yeni davranış türü getirmiyor, yalnızca iz hacmini artırıyor"),
    ("tekrar", "aynı bilgi statikte de var", "ağ/SMS/reflection zaten izin ve API olarak görülüyor; statik çökme olsa da eksiksiz"),
]
for i, (v, l, d) in enumerate(why):
    x = 0.6 + (i % 3) * 4.1
    y = 1.8 + (i // 3) * 2.45
    rect(s, x, y, 3.85, 2.25, CARD)
    text(s, x + 0.25, y + 0.15, 3.4, 0.6, v, size=30, bold=True, color=BLUE)
    text(s, x + 0.25, y + 0.78, 3.4, 0.35, l, size=13.5, bold=True, color=NAVY)
    text(s, x + 0.25, y + 1.17, 3.4, 1.0, d, size=12, color=TEXT2)
text(s, 0.6, 6.75, 12.1, 0.4, "Gelecek: sahte DNS/HTTP (INetSim), modem/SMS taklidi, eski örnekler için eski Android imajı, hedefli UI otomasyonu, syscall n-gram.",
     size=12.5, color=TEXT2)
notes(s, "Dinamiğin katkı vermemesinin nedenlerini ölçtük. Bir: SMS zararlılarının yüzde 45'i, Riskware'in yüzde 35'i çalışma "
         "sırasında çöküyor; bunlar Android 2 dönemi uygulamalar, Android 11'de yükü çalıştırmadan düşüyorlar. İki: konteynerde SIM "
         "ve modem yok, ağ da güvenlik için kapalı; SMS örneklerinin sadece yüzde 3,5'i ağa çıkıyor. Üç: monkey rastgele tıklıyor, "
         "bankacılık trojanlarının giriş ve overlay akışlarına ulaşamıyor; dinamik Banking F1 0,46. Dört: aradığımız overlay "
         "davranışı her sınıfta aynı oranda. Beş: süreyi uzatmak işe yaramıyor, göstergeler ilk dakikada doyuyor. Altı: dinamikte "
         "gördüğümüz davranışların çoğu statikte izin ve API olarak zaten var. Yani sorun yöntemden çok, güvenlik için kısıtladığımız "
         "ortamdan kaynaklanıyor.")

# 13. Süre karşılaştırması
s = new_slide("60 / 180 / 300 sn: ne kadar gözlem yeterli?", kicker="ÖNERİ 3 · SÜRE")
drows = [r for r in csv.DictReader(open(ROOT / "results/duration_comparison.csv", encoding="utf-8")) if r["kapsam"] == "Tümü"]
pick = [("Syscall kapsama (300 sn'ye göre) %", "Sistem çağrısı kapsamı"), ("Ağ bağlantısı yapan APK %", "Ağ bağlantısı deneyen"),
        ("SMS/telefon logu üreten APK %", "SMS/telefon logu"), ("Emülatör/analiz kontrolü yapan APK %", "Emülatör kontrolü"),
        ("Hassas dosyaya erişen APK %", "Hassas dosya erişimi")]
dmap = {r["metrik"]: r for r in drows}
cd = CategoryChartData()
cd.categories = [lab for _, lab in pick]
for key, lab in (("60s", "60 sn"), ("180s", "180 sn"), ("300s", "300 sn")):
    cd.add_series(lab, [float(dmap[m][key]) for m, _ in pick])
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.75), Inches(8.2), Inches(5.0), cd)
ch = gf.chart
style_chart(ch, legend=True, size=12)
ch.value_axis.maximum_scale = 100
ch.plots[0].gap_width = 60
ch.plots[0].overlap = -5
for ser, col in zip(ch.series, (BLUE_L, BLUE, BLUE_D)):
    ser.format.fill.solid()
    ser.format.fill.fore_color.rgb = col
stat(s, 9.2, 1.85, 3.5, "%78,8", "180 sn, 300 sn'lik sistem\nçağrısı izini yakalıyor", vsize=40, h=1.55)
bullets(s, 9.2, 3.65, 3.5, 2.4, [
    "Kabuk, emülatör kontrolü, hassas dosya: ilk 60 sn'de tamamen yakalanıyor",
    "Süreyle artan şey iz hacmi",
    "180 sn, kapsam/maliyet dengesi",
], size=14, gap=8)
text(s, 9.2, 6.2, 3.5, 0.5, "49 SUCCESS koşum, aynı koşumun kesitleri", size=12, color=TEXT2)
notes(s, "63 APK'yı tek seferde 300 saniye çalıştırdık ve aynı logları 60, 180 ve 300 saniyede kestik; böylece çalıştırmalar "
         "arası rastgelelik yok. İkili göstergeler ilk dakikada ortaya çıkıyor; süre uzadıkça artan şey iz miktarı. 180 saniye "
         "300'ün izinin yüzde 79'unu yüzde 40 daha kısa sürede yakalıyor.")

# 14. Kaynak kullanımı
s = new_slide("Kaynak kullanımı", kicker="ÖNERİ 4 · MALİYET")
vals = [("11,6 sn", "ortalama Android açılışı"), ("195 sn", "APK başına toplam süre"), ("%25,9", "container başına ort. CPU"),
        ("904 MB", "ortalama tepe bellek"), ("1.576 MB", "gözlenen en yüksek bellek"), ("6 × paralel", "10 GB VM'de ≈ 4,5 GB boş")]
for i, (v, l) in enumerate(vals):
    x = 0.6 + (i % 3) * 4.1
    y = 1.9 + (i // 3) * 2.0
    stat(s, x, y, 3.8, v, l, vsize=36, h=1.65)
text(s, 0.6, 6.15, 12.1, 0.7, "Container tabanlı Redroid, tam bir emülatöre göre hafif: 6 eşzamanlı Android tek bir 10 GB VM'de "
     "rahat çalıştı; darboğaz CPU değil, uygulama başına sabit 180 sn gözlem süresi.", size=14, color=TEXT2)
notes(s, "docker stats ile her koşumda CPU ve bellek ölçtük. Ortalama bir Android container'ı yaklaşık 900 MB bellek ve tek "
         "çekirdeğin dörtte biri kadar CPU kullandı. Altı paralel koşum 10 GB'lık VM'de rahat çalıştı.")

# 15. Streamlit
s = new_slide("Canlı tarama paneli (Streamlit)", kicker="DEMO")
flow = ["APK yükle", "Envanter + statik", "İzole VM'de 180 sn", "Şema hizalama", "Tahmin + SHAP"]
for i, f_ in enumerate(flow):
    x = 0.6 + i * 2.48
    rect(s, x, 1.95, 2.2, 0.95, NAVY if i in (0, 4) else CARD)
    text(s, x + 0.1, 1.95, 2.0, 0.95, f_, size=14.5, bold=True, color=WHITE if i in (0, 4) else NAVY,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    if i < 4:
        a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + 2.24), Inches(2.3), Inches(0.2), Inches(0.25))
        a.fill.solid()
        a.fill.fore_color.rgb = GRAY
        a.line.fill.background()
text(s, 0.6, 3.3, 6.0, 0.4, "Panelde gösterilenler", size=19, bold=True, color=NAVY)
bullets(s, 0.6, 3.85, 6.0, 3.0, [
    "Sınıf tahmini ve 5 sınıfın olasılıkları",
    "Durum rozeti: Başarılı / Eksik / Başarısız + nedeni (madde 7)",
    "Tahmin edilen sınıf için en etkili öznitelikler (yerel SHAP)",
    "Statik bayraklar, dinamik koşum ayrıntıları, JSON çıktısı",
], size=15, gap=8)
rect(s, 7.0, 3.3, 5.7, 3.4, CARD)
text(s, 7.3, 3.5, 5.2, 0.4, "Uçtan uca test (gerçek VM)", size=17, bold=True, color=NAVY)
text(s, 7.3, 4.05, 5.2, 0.9, "Banking", size=44, bold=True, color=BLUE)
text(s, 7.3, 4.95, 5.2, 0.4, "olasılık 0,775 · gerçek etiket: Banking", size=15, color=TEXT)
text(s, 7.3, 5.5, 5.2, 1.0, "Statik + dinamik SUCCESS · ≈ 200 sn · eksik öznitelik %0", size=14, color=TEXT2)
notes(s, "Panel, eğitimdekiyle birebir aynı boru hattını kullanıyor; bu hocanın altıncı maddesi. Burada canlı demo "
         "yapılabilir: bir APK yükleyip yaklaşık 3,5 dakikada sonucu, durumu ve SHAP açıklamasını gösteriyoruz.")

# 16. Sınırlılıklar
s = new_slide("Sınırlılıklar ve gelecek çalışma", kicker="TARTIŞMA")
lim = [
    ("Değerlendirme", "tek test katı + 5 katlı CV (std ≈ 0,02); hiperparametre araması yok → iç içe CV ile ayar"),
    ("İzole ağ", "C2 sunucusuna ulaşamayan örnekler yüklerini çalıştırmıyor olabilir → kontrollü sahte ağ servisleri"),
    ("Rastgele etkileşim", "monkey derin akışlara ulaşamıyor, overlay'lerde takılıyor → hedefli UI betikleri"),
    ("Banking dengesizliği", "122 örnek → PARTIAL koşumların başlatma kayıtlarıyla eğitime katılması"),
    ("Ortam gerçekçiliği", "%16,7 emülatör yoklaması · Android 11 / eski SDK uyumsuzluğu"),
    ("Dönem yanlılığı", "SDK sürümü öznitelikleri etkili → farklı yıllardan örneklerle doğrulama"),
]
for i, (h, d) in enumerate(lim):
    x = 0.6 + (i % 2) * 6.15
    y = 1.85 + (i // 2) * 1.6
    rect(s, x, y, 5.95, 1.4, CARD)
    text(s, x + 0.3, y + 0.2, 5.4, 0.4, h, size=17, bold=True, color=NAVY)
    text(s, x + 0.3, y + 0.65, 5.4, 0.7, d, size=13.5, color=TEXT2)
notes(s, "Sonuçlarımızın sınırlarını açıkça söylemek istiyoruz. En önemlileri: hiperparametre araması yapılmaması, ağın kapalı olması nedeniyle "
         "bazı zararlıların asıl davranışını göstermemesi ve monkey'in rastgele doğası. Her biri için olası bir sonraki adımı "
         "yanına yazdık.")

# 17. Sonuç
s = new_slide(dark=True)
text(s, 0.8, 0.9, 11, 0.4, "SONUÇ", size=14, bold=True, color=BLUE_L)
text(s, 0.8, 1.35, 11.5, 0.9, "Uçtan uca, izole ve açıklanabilir bir sistem", size=36, bold=True, color=WHITE, font=HFONT)
items = [
    ("1.153", "APK izole Redroid'de güvenle çalıştırıldı; 926 temiz koşum"),
    ("0,899", "Macro-F1 ile 5 sınıf, sızıntısız grup bölmesiyle"),
    ("Statik", "ana sinyal; dinamik bağımsız ama sınırlı ek katkı"),
    ("60 sn", "davranış göstergelerinin büyük kısmı ilk dakikada; 180 sn dengeli"),
    ("%39", "Banking örneği otomatik etkileşimi engelledi"),
]
for i, (v, d) in enumerate(items):
    y = 2.55 + i * 0.82
    text(s, 0.8, y, 2.3, 0.7, v, size=28, bold=True, color=BLUE_L)
    text(s, 3.2, y + 0.1, 9.3, 0.7, d, size=18, color=WHITE)
text(s, 0.8, 6.75, 11.5, 0.4, "Teşekkürler · Sorular?", size=18, bold=True, color=ICE)
notes(s, "Özetle: güvenli, tekrarlanabilir bir dinamik analiz altyapısı kurduk, 1.153 APK'yı çalıştırdık, beş sınıfta 0,899 "
         "Macro-F1 elde ettik ve sonuçları dürüstçe yorumladık. Teşekkürler, sorularınızı alabiliriz.")

prs.save(OUT)
print("OK ->", OUT, "slides:", slide_no[0])
