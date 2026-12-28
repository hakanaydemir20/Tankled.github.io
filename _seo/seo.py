"""Tankled sitesinin SEO etiketlerini, site haritasini ve robots.txt'yi uretir.

Alan adi alindiginda yalnizca SITE degerini degistirip calistirin:
    python3 _seo/seo.py

Her sayfanin <head> bolumundeki <!-- SEO --> ... <!-- /SEO --> blogu yeniden yazilir;
baslik ve aciklama da buradaki degerlerle guncellenir. (_seo klasoru GitHub Pages'te
yayinlanmaz.)
"""

import json
import os
import re
from datetime import date
from pathlib import Path

import blog
import dekorasyon
import sayfalar

# ----------------------------------------------------------------- ayarlar
SITE = "https://tankled.com.tr"  # sonda / yok
MARKA = "Tankled"
INSTAGRAM = "https://www.instagram.com/tankled.akvaryum/"
EPOSTA = "tankledaquarium@gmail.com"
TELEFON = "+90 531 217 2006"
KAPAK = "assets/og-kapak.jpg"
GTM_ID = "GTM-PR932KHM"  # Google Tag Manager (Analytics etiketi GTM icinden yonetilir)

KOK = Path(__file__).resolve().parent.parent

SAYFALAR = [
    {
        "dosya": "index.html", "yol": "", "oncelik": "1.0", "siklik": "weekly",
        "baslik": "Akvaryum Ankara | Mobilyalı ve El Yapımı Akvaryum | Tankled",
        "aciklama": "Tankled akvaryum: Ankara Ostim'de doğal ahşaptan mobilyalı akvaryum, bitkili akvaryum ve "
                    "balık akvaryumu. Betta, nano akvaryum, teraryum; ölçüye özel üretim.",
        "kirinti": [],
    },
    {
        "dosya": "galeri/index.html", "yol": "galeri/", "oncelik": "0.7", "siklik": "monthly",
        "baslik": "Akvaryum Galerisi: El Yapımı Akvaryum Fotoğrafları | Tankled",
        "aciklama": "Tankled Betta Serisi ve el yapımı akvaryum, teraryum ve paludaryum kurulumlarından "
                    "fotoğraflar: farklı açılar, üç ışık tonu ve yaşam alanları.",
        "kirinti": [("Galeri", "galeri/")],
    },
    {
        "dosya": "bitkiler/index.html", "yol": "bitkiler/", "oncelik": "0.8", "siklik": "monthly",
        "baslik": "Akvaryum Bitkileri ve Su Bitkileri Rehberi | Tankled",
        "aciklama": "Bitkili akvaryum için akvaryum bitkisi ve su bitkisi rehberi: anubias, java yosunu, halı "
                    "bitkileri. Işık, sıcaklık, pH ve bakım bilgileriyle doğru seçim.",
        "kirinti": [("Akvaryum Bitkileri", "bitkiler/")],
    },
    {
        "dosya": "baliklar/index.html", "yol": "baliklar/", "oncelik": "0.8", "siklik": "monthly",
        "baslik": "Akvaryum Balıkları Rehberi: Betta, Nano, Karides | Tankled",
        "aciklama": "Betta, neon tetra, rasbora, corydoras, karides ve salyangoz: akvaryum balıkları "
                    "rehberi. Boyut, sıcaklık, pH, akvaryum hacmi ve beslenme bilgileri.",
        "kirinti": [("Balıklar", "baliklar/")],
    },
    {
        "dosya": "malzemeler/index.html", "yol": "malzemeler/", "oncelik": "0.8", "siklik": "monthly",
        "baslik": "Akvaryum Malzemeleri: Filtre, Pompa, Kum, Isıtıcı | Tankled",
        "aciklama": "Akvaryum filtresi, akvaryum pompası, akvaryum kumu, ısıtıcı ve su şartlandırıcı ne işe yarar? "
                    "Adım adım akvaryum kurulum ve malzeme rehberi.",
        "kirinti": [("Akvaryum Malzemeleri", "malzemeler/")],
    },
    {
        "dosya": "akvaryum-olustur/index.html", "yol": "akvaryum-olustur/", "oncelik": "0.7", "siklik": "monthly",
        "baslik": "3D Akvaryum Tasarla ve Litre Hesapla | Tankled",
        "aciklama": "Akvaryumunuzu 3 boyutlu tasarlayın: model ve ölçüleri seçin, litre ve ışık ihtiyacını hesaplayın, "
                    "zemin ve bitkileri yerleştirip sonucu anında görün.",
        "kirinti": [("3D Akvaryum Tasarımı", "akvaryum-olustur/")],
    },
]

SAYFALAR.append({
    "dosya": f"{dekorasyon.YOL}index.html", "yol": dekorasyon.YOL, "oncelik": "0.9", "siklik": "weekly",
    "baslik": dekorasyon.BASLIK, "aciklama": dekorasyon.ACIKLAMA, "tur": "dekorasyon",
    "kapak": tuple(dekorasyon.URUNLER[0][k] for k in ("gorsel", "gorsel_g", "gorsel_y")),
    "kirinti": [(dekorasyon.KISA, dekorasyon.YOL)],
})
for _s in sayfalar.SAYFALAR:
    SAYFALAR.append({
        "dosya": f"{_s['yol']}index.html", "yol": _s["yol"],
        "oncelik": "0.9" if _s["tur"] == "hizmet" else "0.6", "siklik": "monthly",
        "baslik": _s["baslik"], "aciklama": _s["aciklama"], "tur": _s["tur"], "sayfa": _s,
        "kirinti": [(_s["kisa"], _s["yol"])],
    })
SAYFALAR.append({
    "dosya": "blog/index.html", "yol": "blog/", "oncelik": "0.8", "siklik": "weekly",
    "baslik": blog.BLOG_BASLIK, "aciklama": blog.BLOG_ACIKLAMA, "tur": "blog",
    "kirinti": [("Blog", "blog/")],
})
for _y in blog.YAZILAR:
    SAYFALAR.append({
        "dosya": f"blog/{_y['slug']}/index.html", "yol": f"blog/{_y['slug']}/", "oncelik": "0.7",
        "siklik": "monthly", "baslik": _y["baslik"], "aciklama": _y["aciklama"], "tur": "yazi", "yazi": _y,
        "kirinti": [("Blog", "blog/"), (_y["h1"], f"blog/{_y['slug']}/")],
    })

# Yalnizca yonlendirme yapan sayfa: dizine eklenmesin, asil sayfayi gostersin.
YONLENDIRMELER = [("akvaryum-hesaplama/index.html", "akvaryum-olustur/")]

SSS = [
    ("Ankara dışına ve yurt dışına kargo yapıyor musunuz?",
     "Evet. Tüm modellerimizi Türkiye'nin 81 iline kargoyla gönderiyoruz; yurt dışına da kargo yapılabilir. "
     "Ayrıntılar için telefon ya da WhatsApp üzerinden bize ulaşabilirsiniz."),
    ("Tankled akvaryum fiyatları ne kadar?",
     "Güncel fiyat bilgisi ve sipariş için WhatsApp'tan (+90 531 217 2006) bize ulaşın. Fiyat; seri, ahşap türü, "
     "ölçü ve hazır kurulum isteyip istemediğinize göre belirlenir."),
    ("Ankara'da akvaryum nereden alabilirim?",
     "Tankled'in atölyesi Ankara Ostim'dedir. El yapımı ve mobilyalı akvaryumlarımızı atölyede görebilir, "
     "telefon ya da WhatsApp üzerinden bilgi alabilirsiniz. Tüm modellerimizi Türkiye'nin 81 iline kargoyla gönderiyoruz."),
    ("Mobilyalı akvaryum nedir?",
     "Mobilyalı akvaryum, cam haznenin dolap, sehpa, konsol ya da ahşap bir gövdeyle birlikte tasarlandığı "
     "akvaryumdur. Ağırlığı güvenle taşır, kablo ve ekipmanı gizler ve evin dekorasyonuyla bütünleşir."),
    ("Tankled akvaryumları nerede üretiliyor?",
     "Tankled akvaryumları Ankara Ostim'deki atölyemizde, elde ve tek tek üretilir. Her parçanın ahşap "
     "damarı farklı olduğu için her ürün kendine özgüdür."),
    ("Betta Serisi'nin ölçüleri ve malzemeleri nelerdir?",
     "Betta Serisi 14 × 14 × 20 cm ölçülerindedir. Standart seride gövde eşsiz doğal çam ahşaptan, "
     "Özel Betta Serisi'nde Endonezya'dan ithal, doğal desenli ağaçtan üretilir; "
     "sürgülü buhar kapaklı cam hazne ve 3000K, 4500K ve 6500K olmak üzere üç ışık tonlu LED aydınlatma bulunur."),
    ("Tankled ürünleri yalnızca akvaryum olarak mı kullanılır?",
     "Hayır. Aynı ürün betta akvaryumu, bitkili akvaryum, teraryum, egzotik hayvan yuvası, sukulent saksısı, "
     "aksesuar kutusu ya da abajur olarak kullanılabilir."),
    ("Akvaryumun bakımı zor mu?",
     "Betta Serisi low-tech bir sistemdir; sürekli bakım ve teknik bilgi gerektirmez. Talep üzerine hazır "
     "kurulum seti de sunuyoruz."),
    ("Özel ölçü ya da tasarım yaptırabilir miyim?",
     "Evet. İletişim formundan ya da telefonla bize ulaşarak hayalinizdeki akvaryumu birlikte tasarlayabiliriz."),
    ("Evde balık beslemek zor mu? Nereden başlamalıyım?",
     "Hayır, doğru kurulumla zor değildir. Önce bir balık akvaryumu kurup suyu 2–4 hafta olgunlaştırın, sonra az sayıda "
     "dayanıklı balıkla başlayın; günde bir kez az yem verin ve haftada bir %20–30 su değiştirin. Ayrıntılar için "
     "evde balık beslemek rehberimize bakın."),
    ("Akvaryum camı kaç mm olmalı?",
     "Cam kalınlığını en çok akvaryumun yüksekliği belirler. Genel bir kural olarak 30 cm'ye kadar yükseklikte 4–5 mm, "
     "30–45 cm'de 6–8 mm, 45–60 cm'de 8–10 mm cam kullanılır; uzun ve büyük akvaryum tanklarında daha kalın cam ve "
     "destek çıtası gerekir. Özel ölçü akvaryumlarda cam kalınlığını ölçüye göre biz belirleriz."),
    ("Betta (beta) akvaryumunda filtre, motor ve ısıtıcı gerekli mi? Beta akvaryumu kaç litre olmalı?",
     "Betta 24–28 °C suyu sever; oda sıcaklığı bunun altına düşüyorsa küçük bir akvaryum ısıtıcısı gerekir. Betta güçlü "
     "akıntıyı sevmediği için filtre ya da akvaryum motoru kullanılacaksa akışı yumuşak olmalıdır. Bol bitkili, "
     "low-tech bir nano akvaryumda düzenli su değişimiyle su kalitesi korunur. Tek bir beta balığı için 5–10 litrelik "
     "bir beta akvaryumu yeterlidir."),
    ("Ahşap (tahta) akvaryum suya dayanıklı mı?",
     "Tankled ahşap akvaryumlarda su, silikonla birleştirilmiş cam haznenin içindedir; ahşap gövde suyla doğrudan temas "
     "etmez. Gövde doğal ahşaptan üretilir ve yüzeyi yağla korunur; sıçrayan suyu kuru bir bezle silmek yeterlidir."),
    ("Akvaryum aydınlatması günde kaç saat açık kalmalı?",
     "Bitkili akvaryumda akvaryum aydınlatması günde 6–8 saat açık kalmalıdır; daha uzun süre yosun yapar. Bitkiler için "
     "6500K gün ışığı tonu idealdir; akşamları 3000K sıcak ışık akvaryumu dekoratif bir abajur gibi gösterir. Tankled "
     "akvaryumlarda üç ışık tonu (3000K, 4500K, 6500K) bulunur, ayrıca ince alüminyum LED aydınlatma barımız da var."),
    ("Karides akvaryumu nasıl kurulur?",
     "Karides akvaryumu için en az 10 litrelik, bol bitkili ve olgunlaşmış bir akvaryum, yumuşak akışlı süngerli filtre "
     "ve 20–26 °C su yeterlidir. Neocaridina (red cherry) karides yeni başlayanlar için en kolay türdür; bakır içeren "
     "ilaçlardan ve ani su değişimlerinden kaçının. Ayrıntılar karides akvaryumu rehberimizde."),
    ("Akvaryuma hangi bitki ve balıkları koyabilirim?",
     "Bitkiler, Balıklar ve Malzemeler rehberlerimizde akvaryumunuza uygun canlıları, bakım koşullarını ve "
     "adım adım kurulumu bulabilirsiniz."),
]


# ----------------------------------------------------------------- yardimcilar
def url(yol: str) -> str:
    return f"{SITE}/{yol}"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def isletme() -> dict:
    bilgi = sayfalar.ISLETME
    veri = {
        "@type": "Store",
        "@id": url("#isletme"),
        "name": MARKA,
        "alternateName": ["Tankled Aquarium", "Tankled Akvaryum"],
        "description": "Ankara Ostim'de doğal masif ahşaptan mobilyalı akvaryum, el yapımı dekoratif akvaryum, "
                       "teraryum ve paludaryum üreten atölye.",
        "url": url(""),
        "logo": url("assets/icon-512.png"),
        "image": [url(KAPAK), url("assets/el-yapimi-ahsap-akvaryum.webp")],
        "email": EPOSTA,
        "telephone": TELEFON,
        "address": {
            "@type": "PostalAddress",
            "streetAddress": ", ".join(p for p in [bilgi["sokak"], "Ostim"] if p),
            "addressLocality": "Yenimahalle",
            "addressRegion": "Ankara",
            "addressCountry": "TR",
        },
        "areaServed": [{"@type": "City", "name": "Ankara"}, {"@type": "Place", "name": "Ostim, Ankara"}, {"@type": "Place", "name": "Yenimahalle, Ankara"}, {"@type": "Place", "name": "Batıkent, Ankara"}, {"@type": "Place", "name": "Eryaman, Ankara"}, {"@type": "Place", "name": "Etimesgut, Ankara"}, {"@type": "Place", "name": "Sincan, Ankara"}, {"@type": "Country", "name": "Türkiye"}],
        "sameAs": [INSTAGRAM],
        "knowsAbout": ["akvaryum", "dekoratif abajur", "bitki saksısı", "bitkili akvaryum", "akvaryum bitkileri", "akvaryum filtresi", "akvaryum kumu", "mobilyalı akvaryum", "el yapımı akvaryum", "ahşap akvaryum", "betta akvaryumu", "nano akvaryum", "teraryum", "paludaryum", "aquascape", "akvaryum camı", "cam akvaryum", "akvaryum tankı", "balık akvaryumu", "akvaryum balıkları", "akvaryum bitkisi", "evde balık beslemek", "akvaryum kasası", "akvaryum ısıtıcı", "akvaryum motoru", "karides akvaryumu", "neocaridina karides", "beta akvaryumu", "beta balığı", "betta balığı", "ahşap akvaryum", "tahta akvaryum", "terraryum", "akvaryum aydınlatması", "akvaryum led", "ostim akvaryum", "yenimahalle akvaryum", "batıkent akvaryum", "eryaman akvaryum", "sincan akvaryum", "lepistes", "java yosunu", "akvaryum yosunu", "japon balığı", "plati balığı"],
    }
    if bilgi["posta_kodu"]:
        veri["address"]["postalCode"] = bilgi["posta_kodu"]
    if bilgi["saatler"]:
        gunler = {"Mo": "Monday", "Tu": "Tuesday", "We": "Wednesday", "Th": "Thursday", "Fr": "Friday",
                  "Sa": "Saturday", "Su": "Sunday"}
        sira = list(gunler)

        def gun_listesi(kod: str) -> list[str]:
            bas, _, son = kod.partition("-")
            return [gunler[g] for g in sira[sira.index(bas):sira.index(son or bas) + 1]]
        veri["openingHoursSpecification"] = [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": gun_listesi(kod), "opens": a, "closes": k}
            for _, kod, a, k in bilgi["saatler"]]
    if bilgi["fiyat_baslangic"]:
        veri["priceRange"] = f"{bilgi['fiyat_baslangic']} TL+"
    if bilgi["kurulus_yili"]:
        veri["foundingDate"] = bilgi["kurulus_yili"]
    return veri


def yapisal_veri(sayfa: dict) -> list[dict]:
    if sayfa["yol"] == "":
        return [{
            "@context": "https://schema.org",
            "@graph": [
                isletme(),
                {"@type": "WebSite", "@id": url("#site"), "url": url(""), "name": MARKA,
                 "inLanguage": "tr-TR", "publisher": {"@id": url("#isletme")}},
                {"@type": "Product", "name": "Tankled Betta Serisi",
                 "description": "Doğal masif ahşap gövdeli, sürgülü buhar kapaklı, üç ışık tonlu LED aydınlatmalı "
                                "14 × 14 × 20 cm el yapımı akvaryum. Teraryum, dekoratif abajur ve bitki saksısı "
                                "olarak da kullanılabilir.",
                 "brand": {"@type": "Brand", "name": MARKA},
                 "manufacturer": {"@id": url("#isletme")},
                 "material": "Doğal çam ahşap / Endonezya ithal doğal desenli ağaç, cam",
                 "image": [url("assets/galeri/ahsap-betta-akvaryumu-onden.jpg"), url("assets/galeri/mobilyali-akvaryum-sol-capraz.jpg")],
                 "additionalProperty": [
                     {"@type": "PropertyValue", "name": "Ölçü", "value": "14 × 14 × 20 cm"},
                     {"@type": "PropertyValue", "name": "Aydınlatma", "value": "3000K / 4500K / 6500K LED"},
                     {"@type": "PropertyValue", "name": "Elektrik", "value": "220V"}]},
                {"@type": "Product", "name": "Tankled Nano Serisi",
                 "description": "Doğal masif ahşap gövdeli, menteşeli üst kapaklı, sürgülü buhar camlı, üç ışık tonlu "
                                "LED aydınlatmalı 25 × 25 × 30 cm el yapımı nano akvaryum.",
                 "brand": {"@type": "Brand", "name": MARKA},
                 "manufacturer": {"@id": url("#isletme")},
                 "image": [url("assets/aquascape-koklu-nano-akvaryum.webp")],
                 "additionalProperty": [
                     {"@type": "PropertyValue", "name": "Ölçü", "value": "25 × 25 × 30 cm"},
                     {"@type": "PropertyValue", "name": "Aydınlatma", "value": "3000K / 4500K / 6500K LED"},
                     {"@type": "PropertyValue", "name": "Elektrik", "value": "220V"}]},
                {"@type": "FAQPage", "mainEntity": [
                    {"@type": "Question", "name": s, "acceptedAnswer": {"@type": "Answer", "text": c}}
                    for s, c in SSS]},
            ],
        }]
    if sayfa.get("tur") == "blog":
        ekstra = {"@context": "https://schema.org", "@type": "Blog", "@id": url("blog/#blog"), "url": url("blog/"),
                  "name": "Tankled Blog", "description": sayfa["aciklama"], "inLanguage": "tr-TR",
                  "publisher": {"@id": url("#isletme")},
                  "blogPost": [{"@type": "BlogPosting", "headline": y["h1"], "url": url(f"blog/{y['slug']}/"),
                                "datePublished": y["tarih"]} for y in blog.sirali()]}
    elif sayfa.get("tur") == "yazi":
        y = sayfa["yazi"]
        ekstra = {"@context": "https://schema.org", "@type": "BlogPosting",
                  "mainEntityOfPage": {"@type": "WebPage", "@id": url(sayfa["yol"])},
                  "headline": y["h1"], "description": y["aciklama"], "image": [url(y["gorsel"])],
                  "datePublished": y["tarih"], "dateModified": y.get("guncel", y["tarih"]), "inLanguage": "tr-TR",
                  "keywords": ", ".join(y["etiketler"]),
                  "author": {"@type": "Organization", "name": MARKA, "url": url("")},
                  "publisher": {"@type": "Organization", "name": MARKA,
                                "logo": {"@type": "ImageObject", "url": url("assets/icon-512.png")}},
                  "isPartOf": {"@id": url("blog/#blog")}}
        if blog.sss(y):
            ekstra = {"@context": "https://schema.org", "@graph": [
                {k: v for k, v in ekstra.items() if k != "@context"},
                {"@type": "FAQPage", "@id": url(sayfa["yol"] + "#sss"), "mainEntity": [
                    {"@type": "Question", "name": s, "acceptedAnswer": {"@type": "Answer", "text": c}}
                    for s, c in blog.sss(y)]}]}
    elif sayfa.get("tur") == "dekorasyon":
        ekstra = dekorasyon.yapisal(url, MARKA)
    elif sayfa.get("tur") == "hizmet":
        ekstra = {"@context": "https://schema.org", "@type": "Service", "name": sayfa["sayfa"]["hizmet"],
                  "serviceType": sayfa["sayfa"]["hizmet"], "description": sayfa["aciklama"], "url": url(sayfa["yol"]),
                  "image": url(sayfa["sayfa"]["gorsel"]), "provider": isletme(),
                  "areaServed": [{"@type": "City", "name": "Ankara"}, {"@type": "Country", "name": "Türkiye"}]}
    elif sayfa.get("tur") in ("hakkimizda", "iletisim"):
        ekstra = {"@context": "https://schema.org",
                  "@type": "AboutPage" if sayfa["tur"] == "hakkimizda" else "ContactPage",
                  "name": sayfa["baslik"], "description": sayfa["aciklama"], "url": url(sayfa["yol"]),
                  "inLanguage": "tr-TR", "about": isletme()}
    else:
        ekstra = None
    ogeler = [{"@type": "ListItem", "position": 1, "name": "Ana sayfa", "item": url("")}]
    for i, (ad, yol) in enumerate(sayfa["kirinti"], start=2):
        ogeler.append({"@type": "ListItem", "position": i, "name": ad, "item": url(yol)})
    kirinti = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": ogeler}
    return [ekstra, kirinti] if ekstra else [kirinti]


def blok(sayfa: dict, onek: str) -> str:
    adres = url(sayfa["yol"])
    kapak, kapak_g, kapak_y = KAPAK, 1200, 630
    if sayfa.get("tur") == "yazi" and "guncel" in sayfa["yazi"]:
        kapak, kapak_g, kapak_y = (sayfa["yazi"][k] for k in ("gorsel", "gorsel_g", "gorsel_y"))
    if "kapak" in sayfa:
        kapak, kapak_g, kapak_y = sayfa["kapak"]
    satirlar = [
        "<!-- SEO -->",
        f'<link rel="canonical" href="{adres}" />',
        '<meta name="robots" content="index, follow, max-image-preview:large" />',
        '<meta name="theme-color" content="#52704f" />',
        '<meta name="geo.region" content="TR-06" />',
        '<meta name="geo.placename" content="Ankara" />',
        f'<link rel="icon" type="image/png" sizes="32x32" href="{onek}assets/favicon-32.png" />',
        f'<link rel="apple-touch-icon" href="{onek}assets/apple-touch-icon.png" />',
        f'<meta property="og:type" content="{"article" if sayfa.get("tur") == "yazi" else "website"}" />',
        f'<meta property="og:site_name" content="{MARKA}" />',
        '<meta property="og:locale" content="tr_TR" />',
        f'<meta property="og:title" content="{esc(sayfa["baslik"])}" />',
        f'<meta property="og:description" content="{esc(sayfa["aciklama"])}" />',
        f'<meta property="og:url" content="{adres}" />',
        f'<meta property="og:image" content="{url(kapak)}" />',
        f'<meta property="og:image:width" content="{kapak_g}" />',
        f'<meta property="og:image:height" content="{kapak_y}" />',
        '<meta name="twitter:card" content="summary_large_image" />',
    ]
    if sayfa.get("tur") == "yazi":
        satirlar.append(f'<meta property="article:published_time" content="{sayfa["yazi"]["tarih"]}" />')
        satirlar.append(f'<meta property="article:modified_time" content="{sayfa["yazi"].get("guncel", sayfa["yazi"]["tarih"])}" />')
    for veri in yapisal_veri(sayfa):
        satirlar.append('<script type="application/ld+json">'
                        + json.dumps(veri, ensure_ascii=False, separators=(",", ":")) + "</script>")
    satirlar.append("<!-- /SEO -->")
    return "\n".join(satirlar)


def sayfa_isle(sayfa: dict) -> None:
    yol = KOK / sayfa["dosya"]
    s = yol.read_text(encoding="utf-8")
    onek = "../" * sayfa["dosya"].count("/")
    s = re.sub(r"<title>.*?</title>", f"<title>{sayfa['baslik']}</title>", s, count=1, flags=re.S)
    aciklama = f'<meta name="description" content="{esc(sayfa["aciklama"])}" />'
    if re.search(r'<meta name="description"[^>]*>', s):
        s = re.sub(r'<meta name="description"[^>]*>', aciklama, s, count=1)
    else:
        s = s.replace("</title>", "</title>\n" + aciklama, 1)
    s = re.sub(r"\n?<!-- SEO -->.*?<!-- /SEO -->", "", s, flags=re.S)
    s = s.replace(aciklama, aciklama + "\n" + blok(sayfa, onek), 1)
    yol.write_text(s, encoding="utf-8")


def yonlendirme_isle(dosya: str, hedef: str) -> None:
    yol = KOK / dosya
    s = yol.read_text(encoding="utf-8")
    s = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="{url(hedef)}" />', s)
    if 'name="robots"' not in s:
        s = s.replace("<title>", '<meta name="robots" content="noindex, follow" />\n<title>', 1)
    yol.write_text(s, encoding="utf-8")


def ana_sayfa_bloklari() -> None:
    """Ana sayfadaki son blog yazisi kartlarini ve (varsa) musteri yorumlarini uretir."""
    yol = KOK / "index.html"
    s = yol.read_text(encoding="utf-8")
    kartlar = "\n".join(
        f'      <a class="blog-kart reveal" href="blog/{y["slug"]}/"><img src="{y["gorsel"]}" alt="{esc(y["gorsel_alt"])}" '
        f'width="{y["gorsel_g"]}" height="{y["gorsel_y"]}" loading="lazy"/><div><h3>{y["h1"]}</h3><p>{y["aciklama"]}</p></div></a>'
        for y in blog.sirali()[:3])
    s = re.sub(r'(<!-- BLOG -->.*?<div class="blog-liste">\n).*?(\n    </div>)', lambda m: m.group(1) + kartlar + m.group(2), s, count=1, flags=re.S)
    # Kullanim alanlari kartlari: _kaynak/gorsel/blog_gorsel.py ile uretilen gorsel varsa onu kullan
    for href, ad in [("betta-akvaryumu/", "ahsap-akvaryum-betta-baligi"), ("teraryum/", "isikli-ahsap-teraryum"),
                     ("blog/dekoratif-abajur-fikirleri/", "ahsap-dekoratif-abajur"), ("blog/isikli-bitki-saksisi/", "isikli-bitki-saksisi-sukulent")]:
        if (KOK / "assets" / "kullanim" / f"{ad}.webp").exists():
            s = re.sub(rf'(<!-- KULLANIM -->.*?href="{re.escape(href)}"><img src=")[^"]*(" alt="[^"]*" width=")\d+(" height=")\d+',
                       rf'\g<1>assets/kullanim/{ad}.webp\g<2>1200\g<3>900', s, count=1, flags=re.S)
    s = re.sub(r"<!-- DEKOR -->.*?<!-- /DEKOR -->", lambda _: dekorasyon.ana_sayfa_kartlari(), s, count=1, flags=re.S)
    if sayfalar.YORUMLAR:
        ogeler = "\n".join(
            f'      <figure class="yorum reveal"><blockquote>“{esc(y["metin"])}”</blockquote>'
            f'<figcaption>{esc(y["ad"])} · {esc(y.get("kaynak", "Google"))}</figcaption></figure>'
            for y in sayfalar.YORUMLAR)
        bolum = ('<section class="section" id="yorumlar">\n  <div class="wrap">\n    <div class="sec-head reveal">\n'
                 '      <span class="eyebrow">Müşteri Yorumları</span>\n      <h2>Müşterilerimiz ne diyor?</h2>\n    </div>\n'
                 f'    <div class="blog-liste">\n{ogeler}\n    </div>\n  </div>\n</section>')
    else:
        bolum = ""
    s = re.sub(r"<!-- YORUMLAR -->.*?<!-- /YORUMLAR -->", lambda _: f"<!-- YORUMLAR -->{bolum}<!-- /YORUMLAR -->", s, count=1, flags=re.S)
    yol.write_text(s, encoding="utf-8")


def sss_bolumu() -> None:
    """Ana sayfadaki gorunur SSS bolumunu yapisal veriyle ayni metinden uretir."""
    yol = KOK / "index.html"
    s = yol.read_text(encoding="utf-8")
    sorular = "\n".join(
        f"      <details><summary>{esc(soru)}</summary><p>{esc(cevap)}</p></details>" for soru, cevap in SSS)
    bolum = (
        '<!-- SSS -->\n<section class="section" id="sss">\n  <div class="wrap">\n'
        '    <div class="sec-head reveal">\n      <span class="eyebrow">Sıkça Sorulan Sorular</span>\n'
        "      <h2>Akvaryum hakkında merak edilenler</h2>\n    </div>\n"
        f'    <div class="faq reveal">\n{sorular}\n    </div>\n  </div>\n</section>\n<!-- /SSS -->')
    s = re.sub(r"<!-- SSS -->.*?<!-- /SSS -->", lambda _: bolum, s, count=1, flags=re.S)
    yol.write_text(s, encoding="utf-8")


ALT_BAGLANTILAR = [("Ana sayfa", ""), ("Mobilyalı Akvaryum", "mobilyali-akvaryum/"), ("Dekorasyon", dekorasyon.YOL), ("Hakkımızda", "hakkimizda/"), ("İletişim", "iletisim/"), ("Galeri", "galeri/"), ("Bitkiler", "bitkiler/"), ("Balıklar", "baliklar/"),
                   ("Malzemeler", "malzemeler/"), ("3D Tasarım", "akvaryum-olustur/"), ("Blog", "blog/"), ("Instagram", INSTAGRAM)]


def alt_bilgi(sayfa: dict) -> None:
    """Alt sayfalarin alt bilgisine rehberler arasi baglantilar ekler (ic baglanti)."""
    if sayfa["yol"] == "":
        return
    yol = KOK / sayfa["dosya"]
    s = yol.read_text(encoding="utf-8")
    onek = "../" * sayfa["dosya"].count("/")
    baglantilar = " · ".join(
        f'<a href="{h if h.startswith("http") else onek + h}"'
        + (' target="_blank" rel="noopener"' if h.startswith("http") else "") + f">{ad}</a>"
        for ad, h in ALT_BAGLANTILAR if h != sayfa["yol"])
    yeni = (f'<footer><nav class="alt-nav" style="margin-bottom:6px">{baglantilar}</nav>'
            f'© <span id="year"></span> Tankled · El yapımı akvaryum, Ankara'
            f'<div style="font-size:12px;margin-top:6px">Bu web sitesinin tüm tasarımı Hakan Aydemir tarafından yapılmıştır.</div></footer>')
    s, n = re.subn(r"<footer>.*?</footer>", lambda _: yeni, s, count=1, flags=re.S)
    if n:
        yol.write_text(s, encoding="utf-8")


def son_degisim(s: dict) -> str:
    y = s["yazi"] if s.get("tur") == "yazi" else None
    return y.get("guncel", y["tarih"]) if y else date.today().isoformat()


def sayfa_gorselleri(s: dict) -> list:
    """Sayfadaki gorseller (Google Gorseller icin site haritasina yazilir). JS ile cizilen listeler veri dosyasindan okunur."""
    dosya = KOK / s["dosya"]
    html = dosya.read_text(encoding="utf-8")
    ad = [os.path.relpath((dosya.parent / g).resolve(), KOK.resolve())
          for g in re.findall(r'<img[^>]*?\ssrc="([^"$:]+\.(?:webp|jpe?g|png))"', html)]
    if s["yol"] == "":
        ad += [f"assets/ozel/{k}/{f}" for liste, k in re.findall(r'"foto": \[([^\]]+)\], "k": "(bt\d+)"', html)
               for f in re.findall(r'"([^"]+)"', liste)]
    for sayfa in ("bitkiler", "baliklar"):
        if s["yol"] == f"{sayfa}/":
            veri = (KOK / f"assets/{sayfa}-data.js").read_text(encoding="utf-8")
            ad += [f"assets/{sayfa}/{f}.webp" for f in re.findall(r"foto: '([^']+)'", veri)]
    return [a for a in dict.fromkeys(ad) if "logo" not in a and "/" in a and (KOK / a).exists()]


def site_haritasi() -> None:
    ogeler = "".join(
        f"  <url><loc>{url(s['yol'])}</loc><lastmod>{son_degisim(s)}</lastmod>"
        f"<changefreq>{s['siklik']}</changefreq><priority>{s['oncelik']}</priority>"
        + "".join(f"<image:image><image:loc>{url(g)}</image:loc></image:image>" for g in sayfa_gorselleri(s)) + "</url>\n"
        for s in SAYFALAR)
    (KOK / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + ogeler + "</urlset>\n",
        encoding="utf-8")
    (KOK / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nDisallow: /ig/\n\n" f"Sitemap: {url('sitemap.xml')}\n", encoding="utf-8")


def gtm_isle(yol: Path) -> None:
    """Google Tag Manager kodunu <head> basina ve <body> hemen sonrasina ekler (tekrar calistirilinca yeniler)."""
    s = yol.read_text(encoding="utf-8")
    s = re.sub(r"\n?<!-- GTM -->.*?<!-- /GTM -->", "", s, flags=re.S)
    bas = ("<!-- GTM -->\n<script>window.dataLayer=window.dataLayer||[];addEventListener('load',function(){(window.requestIdleCallback||setTimeout)(function(){(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':\n"
           "new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],\n"
           "j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=\n"
           "'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);\n"
           f"}})(window,document,'script','dataLayer','{GTM_ID}')}},{{timeout:2000}})}});</script>\n<!-- /GTM -->")
    govde = (f'<!-- GTM --><noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" '
             'height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript><!-- /GTM -->')
    s = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + "\n" + bas, s, count=1)
    s = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + govde, s, count=1)
    yol.write_text(s, encoding="utf-8")


def sabit_header_isle(yol: Path) -> None:
    """Alt sayfalarda header'i kaydirirken ustte sabit tutar (ana sayfa kendi fixed header'ini kullanir)."""
    s = yol.read_text(encoding="utf-8")
    s = re.sub(r"\n?<!-- SABIT-HEADER -->.*?<!-- /SABIT-HEADER -->", "", s, flags=re.S)
    if "<header" not in s or yol == KOK / "index.html":
        yol.write_text(s, encoding="utf-8"); return
    css = "header{position:sticky;top:0;z-index:60;background:var(--cream,#f4f1e9)}"
    if "akvaryum-olustur" in yol.parts:
        css += ".view{top:var(--header) !important;max-height:calc(100vh - var(--header)) !important}"
    s = s.replace("</head>", f"<!-- SABIT-HEADER --><style>{css}</style><!-- /SABIT-HEADER -->\n</head>", 1)
    yol.write_text(s, encoding="utf-8")


FONT_ARALIK = {
    "latin-ext": "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF",
    "latin": "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD",
}


# Poppins inene kadar gorunen yedek yazi: Arial, Poppins'in genislik/yuksekligine olceklenir (sayfa kaymaz).
def _yedek(agirlik: str, oran: float, yerel: str) -> str:
    o = oran / 100
    return (f"@font-face{{font-family:'Poppins Yedek';font-weight:{agirlik};src:{yerel};size-adjust:{oran}%;"
            f"ascent-override:{105 / o:.1f}%;descent-override:{35 / o:.1f}%;line-gap-override:{10 / o:.1f}%}}")


_INCE = "local('Arial'),local('ArialMT'),local('Roboto')"
_KALIN = "local('Arial Bold'),local('Arial-BoldMT'),local('Roboto Bold'),local('Roboto-Bold')"
YEDEK_YAZI = _yedek("100 500", 111.5, _INCE) + _yedek("600", 106.6, _KALIN) + _yedek("700", 108.4, _KALIN) + _yedek("800", 111.2, _KALIN)


def hizlandir(yol: Path) -> None:
    """Sayfa hizi: Poppins kendi sunucumuzdan, telefona 640px gorsel (srcset), hafif logo, kapak gorseline oncelik."""
    if yol.name == "404.html":
        return
    s = yol.read_text(encoding="utf-8")
    onek = "../" * (len(yol.relative_to(KOK).parts) - 1)
    font = "<!-- FONT -->" + "".join(
        f'<link rel="preload" href="{onek}assets/font/poppins-{w}-{a}.woff2" as="font" type="font/woff2" crossorigin />'
        for w in ((300, 800) if yol == KOK / "index.html" else (300, 700)) for a in ("latin", "latin-ext")) + "<style>" + YEDEK_YAZI + "".join(
        f"@font-face{{font-family:Poppins;font-weight:{w};font-display:swap;src:url({onek}assets/font/poppins-{w}-{a}.woff2) format('woff2');unicode-range:{r}}}"
        for w in (300, 400, 500, 600, 700, 800) for a, r in FONT_ARALIK.items()) + "</style><!-- /FONT -->"
    s = re.sub(r"<!-- FONT -->.*?<!-- /FONT -->\n?", "", s, flags=re.S)
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.(?:googleapis|gstatic)\.com"[^>]*>\n?', "", s)
    s = re.sub(r'<link href="https://fonts\.googleapis\.com[^>]*>\n?', "", s)
    s = re.sub(r"'Poppins'(?:,'Poppins Yedek')?,\s*sans-serif", "'Poppins','Poppins Yedek',sans-serif", s)
    s = re.sub(r"font-family:'Poppins'(?=[;}])", "font-family:'Poppins','Poppins Yedek',sans-serif", s)
    if "Poppins" in s:
        s = s.replace("<style>", font + "\n<style>", 1) if "<style>" in s else s.replace("</head>", font + "\n</head>", 1)

    def gorsel(m):
        e = re.sub(r'\s(?:srcset|sizes)="[^"]*"', "", m.group(0))
        e = re.sub(r'(\ssrc="[^"]*assets/logo)\.png"', r'\1.webp"', e)
        if "assets/logo.webp" in e and "width=" not in e:
            e = e.replace("<img", '<img width="164" height="64"', 1)
        k = re.search(r'\ssrc="([^"$]+)\.webp"', e)
        g = re.search(r'\swidth="(\d+)"', e)
        kapak = 'class="kapak"' in e
        if kapak and "fetchpriority" not in e:
            e = e.replace("<img", '<img fetchpriority="high"', 1)
        if k and 'class="mini-foto"' in e and (yol.parent / f"{k.group(1)}-320.webp").exists():
            return e.replace(k.group(0), f'{k.group(0)} srcset="{k.group(1)}-320.webp 320w, {k.group(1)}-640.webp 640w" '
                                         'sizes="(max-width:560px) 30vw, 140px"', 1)
        if k and g and (yol.parent / f"{k.group(1)}-640.webp").exists():
            olcu = ("min(860px, 95vw)" if 'class="buyuk"' in e else  # dekorasyon ayrinti penceresi
                    "(max-width:700px) 60vw, " + ("760px" if kapak else "400px"))
            e = e.replace(k.group(0), f'{k.group(0)} srcset="{k.group(1)}-640.webp 640w, {k.group(1)}.webp {g.group(1)}w" '
                                      f'sizes="{olcu}"', 1)
        return e
    s = re.sub(r"<img\b[^>]*>", gorsel, s)
    yol.write_text(s, encoding="utf-8")


def modelleri_yaz() -> None:
    """3D tasarim sayfasina yuklu .glb dosyalarini bildirir (tarayici olmayan dosyayi sorup hata uretmesin)."""
    yol = KOK / "akvaryum-olustur" / "index.html"
    liste = json.dumps(sorted(p.name for p in (KOK / "assets" / "modeller").glob("*.glb")))
    s = yol.read_text(encoding="utf-8")
    s, n = re.subn(r"const YUKLU_MODELLER = \[.*?\];", lambda _: f"const YUKLU_MODELLER = {liste};", s, count=1)
    assert n == 1, "akvaryum-olustur: YUKLU_MODELLER bulunamadi"
    yol.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    blog.uret()
    sayfalar.uret()
    dekorasyon.uret()
    for s in SAYFALAR:
        sayfa_isle(s)
        alt_bilgi(s)
    sss_bolumu()
    ana_sayfa_bloklari()
    for d, h in YONLENDIRMELER:
        yonlendirme_isle(d, h)
    site_haritasi()
    modelleri_yaz()
    for html in KOK.rglob("*.html"):
        if not any(p.startswith((".", "_")) or p == "ig" for p in html.relative_to(KOK).parts[:-1]):
            gtm_isle(html)
            sabit_header_isle(html)
            hizlandir(html)
    print(f"{len(SAYFALAR)} sayfa, sitemap.xml ve robots.txt guncellendi -> {SITE}")
