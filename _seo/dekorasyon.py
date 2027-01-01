"""Dekorasyon urun sayfasi: mini urun kartlari. Yeni urun icin URUNLER listesine bir kayit ekleyip
`python3 -B _seo/seo.py` calistirin.

Gorsel: assets/dekorasyon/<anahtar-kelimeli-ad>.webp ve yanina <ad>-640.webp (640px'ten genisse).
Ek fotograflar "fotolar" alanina yazilir; ayrinti penceresinde kucuk resim olarak cikar.
"isim": iki kelimelik, dogadan gelen marka ismi (kullanici istegi 2026-12-29); "ad": ne oldugu (arama kelimesi).
Fiyat yazilmaz (kullanici karari): 'bilgi alin' denir, siparis/satis kelimesi kullanilmaz. Sahibini bulan urun silinmez: "satildi": True.
"""

from urllib.parse import quote

import blog

YOL = "akvaryum-dekorasyonu/"
BASLIK = "Akvaryum ve Teraryum Dekorasyonu, Dekor Ürünleri | Tankled"
ACIKLAMA = ("Akvaryum ve teraryum dekoru: doğal görünümlü plastik kök, kütük ve kayalık, "
            "4 mm camlı teraryum, mini sera ve saksılar. "
            "Bilgi için WhatsApp'tan yazın.")
KISA = "Dekorasyon"

URUNLER = [
    {
        "slug": "dogal-gorunumlu-plastik-kutuk",
        "isim": "Orman Sığınağı",
        "ad": "Doğal Görünümlü Plastik Kütük",
        "ozet": "Akvaryum ve teraryum için oyuklu kök dekoru",
        "gorsel": "assets/dekorasyon/dogal-gorunumlu-plastik-kutuk-akvaryum-dekoru.webp",
        "gorsel_g": 1226, "gorsel_y": 774,
        "gorsel_alt": "Doğal görünümlü plastik kütük: oyuklu, ağaç kökü dokulu akvaryum ve teraryum dekoru",
        "malzeme": "Plastik",
        "etiket": "Yeni",
        "aciklama": "Ağaç kökünün damarını, budağını ve kıvrımını taşıyan dekoratif kütük. İçinden geçilen oyukları "
                    "balıklar, karidesler ve teraryum canlıları için doğal görünümlü bir saklanma köşesi oluşturur.",
        "ozellikler": [
            ("Kullanım", "akvaryum, teraryum ve paludaryum"),
            ("Malzeme", "plastik; ağaç gibi suda çürümez"),
            ("Ölçü", "isteğe göre farklı ölçülerde üretilir"),
            ("Görünüm", "kahverengi ağaç tonu, kabartmalı kök dokusu"),
        ],
    },
    {
        "slug": "dogal-gorunumlu-plastik-kayalik",
        "isim": "Gizli Mağara",
        "ad": "Doğal Görünümlü Plastik Kayalık",
        "ozet": "Akvaryum ve teraryum için mağaralı kaya dekoru",
        "gorsel": "assets/dekorasyon/dogal-gorunumlu-plastik-kayalik-akvaryum-dekoru.webp",
        "gorsel_g": 1304, "gorsel_y": 792,
        "gorsel_alt": "Doğal görünümlü plastik kayalık: katmanlı, mağaralı akvaryum ve teraryum dekoru",
        "malzeme": "Plastik",
        "etiket": "Yeni",
        "aciklama": "Üst üste oturan yassı taşları andıran dekoratif kayalık. Altındaki geniş mağara ve yan açıklıklar saklanma "
                    "alanı, düz üst yüzeyler ise teraryum canlıları için dinlenme basamağı olur.",
        "ozellikler": [
            ("Kullanım", "akvaryum, teraryum ve paludaryum"),
            ("Malzeme", "plastik"),
            ("Ölçü", "isteğe göre farklı ölçülerde üretilir"),
            ("Görünüm", "koyu gri taş tonu, katmanlı kaya dokusu"),
        ],
    },
    {
        "slug": "dogal-gorunumlu-plastik-kok",
        "isim": "Orman Geçidi",
        "ad": "Doğal Görünümlü Plastik Kök",
        "ozet": "Akvaryum ve teraryum için kemerli kök dekoru",
        "gorsel": "assets/dekorasyon/dogal-gorunumlu-plastik-kok-akvaryum-dekoru.webp",
        "gorsel_g": 1304, "gorsel_y": 784,
        "gorsel_alt": "Doğal görünümlü plastik kök: kemer biçimli, dallı akvaryum ve teraryum dekoru",
        "malzeme": "Plastik",
        "etiket": "Yeni",
        "aciklama": "İki yana yayılan kökleri ve yukarı uzanan dallarıyla kemer biçiminde bir kök dekoru. Ortasındaki geniş geçit "
                    "akvaryuma derinlik katar, balıklara içinden yüzecekleri doğal görünümlü bir alan açar.",
        "ozellikler": [
            ("Kullanım", "akvaryum, teraryum ve paludaryum"),
            ("Malzeme", "plastik; ağaç gibi suda çürümez"),
            ("Ölçü", "isteğe göre farklı ölçülerde üretilir"),
            ("Görünüm", "kahverengi ağaç tonu, dallı kök dokusu"),
            ("Not", "görseldeki bitki, kum ve taşlar ürüne dahil değildir"),
        ],
    },
    {
        "slug": "plastik-cerceveli-teraryum",
        "isim": "Cam Vadi",
        "ad": "Plastik Çerçeveli Teraryum",
        "ozet": "4 mm camlı, siyah çerçeveli kapaklı teraryum",
        "gorsel": "assets/dekorasyon/plastik-cerceveli-teraryum-4mm-cam.webp",
        "gorsel_g": 1304, "gorsel_y": 794,
        "gorsel_alt": "Plastik çerçeveli teraryum: 4 mm camlı, siyah çerçeveli iki boy teraryum bitkilerle",
        "fotolar": [
            ("assets/dekorasyon/plastik-cerceveli-teraryum-onden.webp", 1318, 816, "Siyah plastik çerçeveli cam teraryum, önden görünüm"),
            ("assets/dekorasyon/plastik-cerceveli-teraryum-capraz.webp", 1318, 1008, "Plastik çerçeveli cam teraryum, çapraz açı ve cam kapak"),
            ("assets/dekorasyon/plastik-cerceveli-teraryum-kapakli.webp", 612, 986, "Kapaklı cam teraryum, rafta iki farklı boy"),
        ],
        "malzeme": "4 mm cam, plastik çerçeve",
        "kategori": "Teraryum",
        "etiket": "Yeni",
        "aciklama": "İnce siyah çerçevesi ve cam gövdesiyle bitkileri öne çıkaran sade bir teraryum. Kapağı nemi içeride "
                    "tutar, derin tabanı toprak ve drenaj katmanına yer bırakır.",
        "ozellikler": [
            ("Cam", "4 mm"),
            ("Çerçeve", "siyah plastik"),
            ("Kullanım", "bitkili teraryum"),
            ("Ölçü", "farklı boylarda; ölçü bilgisi için WhatsApp'tan yazın"),
            ("Not", "görseldeki bitki, toprak ve taşlar ürüne dahil değildir"),
        ],
    },
    {
        "slug": "minyatur-ic-mekan-serasi",
        "isim": "Kış Bahçesi",
        "ad": "Minyatür İç Mekân Serası",
        "ozet": "Küçük bitkiler ve çelikler için masaüstü mini sera",
        "gorsel": "assets/dekorasyon/minyatur-ic-mekan-serasi-mini-sera.webp",
        "gorsel_g": 1318, "gorsel_y": 1008,
        "gorsel_alt": "Minyatür iç mekân serası: pleksiglas panelli, açılır çatı pencereli masaüstü mini sera",
        "fotolar": [
            ("assets/dekorasyon/minyatur-sera-bitkili.webp", 1318, 1008, "İçinde saksı bitkileri ve çelikler olan mini sera, pencere kenarında"),
            ("assets/dekorasyon/minyatur-sera-acilir-cati-penceresi.webp", 758, 978, "Mini seranın destek çubuklu açılır çatı penceresi"),
            ("assets/dekorasyon/minyatur-sera-ahsap-gorunumlu-taban.webp", 758, 978, "Mini seranın ahşap görünümlü tabanı, yakın plan"),
        ],
        "malzeme": "Pleksiglas, ahşap görünümlü taban",
        "kategori": "Mini sera",
        "etiket": "Yeni",
        "sabit_olcu": True,
        "aciklama": "Pencerenizin önünde küçük bir kış bahçesi. Pleksiglas panelleri gün ışığını içeri alır, çatıdaki küçük pencere "
                    "aralandığında bitkileriniz nefes alır. Yeni köklenen çelikler ve minik saksılar, ahşap görünümlü tabanın "
                    "üzerinde kendi köşesini bulur.",
        "ozellikler": [
            ("Ölçü", "uzunluk 30 cm, yükseklik 25 cm"),
            ("Paneller", "pleksiglas"),
            ("Taban", "ahşap görünümlü"),
            ("Havalandırma", "destek çubuklu, açılır çatı penceresi"),
            ("Kullanım", "küçük iç mekân bitkileri ve köklenen çelikler"),
            ("Not", "görseldeki bitkiler ve saksılar ürüne dahil değildir"),
        ],
    },
    {
        "slug": "dogal-gorunumlu-kok-totem",
        "isim": "Kadim Totem",
        "ad": "Doğal Görünümlü Kök Totem",
        "ozet": "Teraryum ve aquascape için oyuklu, dikey kök dekoru",
        "gorsel": "assets/dekorasyon/dogal-gorunumlu-kok-totem-teraryum-dekoru.webp",
        "gorsel_g": 1322, "gorsel_y": 1008,
        "gorsel_alt": "Doğal görünümlü kök totem: oyuklu, dikey driftwood tarzı teraryum ve aquascape dekoru",
        "fotolar": [
            ("assets/dekorasyon/oyuklu-kok-totem-yakin-plan.webp", 1322, 1008, "Oyuklu kök totem, yakın plan: kıvrımlı kök dokusu ve boşluklar"),
        ],
        "malzeme": "Plastik",
        "etiket": "Yeni",
        "aciklama": "Suyun yıllarca yonttuğu bir kökü andıran, yukarı doğru incelen heykelsi bir dekor. Yumuşak kıvrımların "
                    "arasındaki boşluklar ışığı ve gölgeyi içinden geçirir; küçük bir kuruluma bile masalsı bir orman havası verir.",
        "ozellikler": [
            ("Kullanım", "teraryum, aquascape ve diorama"),
            ("Malzeme", "plastik"),
            ("Biçim", "dikey, içi boşluklu kök formu"),
            ("Görünüm", "kahverengi ağaç tonu, aşınmış kök dokusu"),
            ("Ölçü", "ölçü bilgisi için WhatsApp'tan yazın"),
            ("Not", "görseldeki bitki, kök, kum ve taşlar ürüne dahil değildir"),
        ],
    },
    {
        "slug": "dogal-gorunumlu-plastik-agac",
        "isim": "Bilge Ağaç",
        "ad": "Doğal Görünümlü Plastik Ağaç",
        "ozet": "Teraryum ve diorama için bonsai formlu ağaç dekoru",
        "gorsel": "assets/dekorasyon/dogal-gorunumlu-plastik-agac-teraryum-dekoru.webp",
        "gorsel_g": 1312, "gorsel_y": 912,
        "gorsel_alt": "Doğal görünümlü plastik ağaç: bonsai formlu, kıvrımlı dallı teraryum ve diorama dekoru",
        "malzeme": "Plastik",
        "etiket": "Yeni",
        "aciklama": "Yapraklarını dökmüş yaşlı bir ağacın sessiz duruşu. Geniş kökleri zemine yayılır, kıvrımlı dalları göğe uzanır. "
                    "Dallarına biraz yosun sardığınızda teraryumunuzun ortasında minik bir bonsai belirir.",
        "ozellikler": [
            ("Kullanım", "teraryum, diorama ve ev dekoru"),
            ("Malzeme", "plastik"),
            ("Biçim", "geniş köklü, kıvrımlı dallı bonsai formu"),
            ("Görünüm", "koyu kahverengi ağaç tonu, kabuk dokusu"),
            ("Ölçü", "ölçü bilgisi için WhatsApp'tan yazın"),
        ],
    },
    {
        "slug": "dogal-gorunumlu-plastik-kayalar",
        "isim": "Sisli Doruklar",
        "ad": "Doğal Görünümlü Plastik Kayalar",
        "ozet": "Farklı ölçü ve kombinasyonlarda sivri kaya dekorları",
        "gorsel": "assets/dekorasyon/dogal-gorunumlu-plastik-kayalar-teraryum-dekoru.webp",
        "gorsel_g": 882, "gorsel_y": 551,
        "gorsel_alt": "Doğal görünümlü plastik kayalar: farklı boylarda sivri kaya dekorları, teraryum ve diorama için",
        "fotolar": [
            ("assets/dekorasyon/plastik-kaya-dekoru-farkli-boylar.webp", 560, 720, "Farklı boylarda plastik kaya dekorları yan yana"),
            ("assets/dekorasyon/plastik-kaya-dekoru-kombinasyon.webp", 464, 483, "Sekiz parçalık boyasız plastik kaya kombinasyonu ahşap masada"),
        ],
        "malzeme": "Plastik",
        "etiket": "Yeni",
        "aciklama": "Rüzgârın sivrilttiği bir dağ silsilesinin küçük hâli. Uzun ve kısa kayaları yan yana getirdikçe derinlik oluşur; "
                    "her dizilim başka bir manzara kurar. Kaç parça ve hangi boylarda istediğinizi söyleyin, takımınızı birlikte belirleyelim.",
        "ozellikler": [
            ("Ölçü", "farklı ölçülerde üretilir"),
            ("Takım", "farklı parça sayısı ve kombinasyonlarda hazırlanır"),
            ("Malzeme", "plastik"),
            ("Görünüm", "gri taş tonu, keskin hatlı kaya dokusu"),
            ("Kullanım", "teraryum, diorama ve ev dekoru"),
            ("Not", "fotoğraflardaki dizilimler örnektir"),
        ],
    },
    {
        "slug": "oluklu-uclu-saksi-seti",
        "isim": "Minik Vaha",
        "ad": "Oluklu Üçlü Saksı Seti",
        "ozet": "Sukulent ve küçük bitkiler için tepsili üç saksı",
        "gorsel": "assets/dekorasyon/oluklu-uclu-saksi-seti-sukulent-saksisi.webp",
        "gorsel_g": 1072, "gorsel_y": 858,
        "gorsel_alt": "Oluklu üçlü saksı seti: siyah tepside kum beji, beyaz ve gri sukulent saksıları",
        "kategori": "Saksı seti",
        "etiket": "Yeni",
        "sabit_olcu": True,
        "aciklama": "Üç küçük saksı, tek bir tepsi: masanızda minik bir vaha. Dikey oluklar ışığı ve gölgeyi yüzeyde gezdirir; "
                    "kum beji, beyaz ve gri tonlar yan yana sakin bir bütün oluşturur. Dağınık duran sukulentlerinizi "
                    "aynı köşede buluşturur.",
        "ozellikler": [
            ("Set", "3 saksı ve 1 tepsi"),
            ("Renk", "kum beji, beyaz ve gri saksılar, siyah tepsi"),
            ("Görünüm", "dikey oluklu, yuvarlak hatlı gövde"),
            ("Kullanım", "sukulent ve küçük masaüstü bitkileri"),
            ("Ölçü", "ölçü bilgisi için WhatsApp'tan yazın"),
            ("Not", "görseldeki bitkiler örnektir; set içeriği için WhatsApp'tan yazın"),
        ],
    },
    {
        "slug": "iki-renkli-oluklu-saksi",
        "isim": "Yeşil Kuytu",
        "ad": "İki Renkli Oluklu Saksı",
        "ozet": "Salon bitkileri için zıt renk tabanlı saksı",
        "gorsel": "assets/dekorasyon/iki-renkli-oluklu-saksi-salon-bitkisi.webp",
        "gorsel_g": 1352, "gorsel_y": 998,
        "gorsel_alt": "İki renkli oluklu saksı: kahverengi, koyu yeşil ve adaçayı yeşili gövdeli salon bitkisi saksıları",
        "kategori": "Saksı",
        "odak": "50% 88%",
        "etiket": "Yeni",
        "aciklama": "Ormanın gölgeli bir köşesinden ödünç alınmış renkler: toprak kahvesi, koyu yeşil ve adaçayı. Gövdeyi saran dikey "
                    "oluklar saksıya derinlik verir, zıt renkli taban altta ince bir çizgi gibi durur. Geniş yapraklı "
                    "bitkileriniz bu sakin fonda daha canlı görünür.",
        "ozellikler": [
            ("Renk", "kahverengi gövde ve hardal taban; koyu yeşil gövde ve koyu kahve taban; adaçayı yeşili gövde ve açık ahşap tonu taban"),
            ("Görünüm", "dikey oluklu, silindir gövde"),
            ("Kullanım", "iç mekân ve salon bitkileri"),
            ("Ölçü", "ölçü bilgisi için WhatsApp'tan yazın"),
            ("Not", "görseldeki bitkiler örnektir"),
        ],
    },
]

SSS = [
    ("Plastik kök, kütük ve kayalık akvaryumda kullanılır mı?",
     "Evet. Doğal görünümlü plastik kök, kütük ve kayalık; akvaryum, teraryum ve paludaryum için uygundur."),
    ("Dekorun ölçüsünü seçebilir miyim?",
     "Evet, kök, kütük, kayalık ve kayalar istediğiniz ölçüde üretilir. Akvaryumunuzun en, boy ve yüksekliğini WhatsApp'tan yazmanız yeterlidir."),
    ("Doğal kök mü, plastik kök mü?",
     "Doğal kök zamanla yumuşar ve suya çay rengi veren tanen salar. Plastik kök çürümez, tanen salmaz ve biçimi değişmez. "
     "Doğal kökün her parçası ise kendine özgüdür; seçim tamamen zevkinize kalmış."),
    ("Plastik çerçeveli teraryumun camı kaç mm?",
     "Cam kalınlığı 4 mm'dir. Çerçevesi siyah plastiktir ve üstü kapaklıdır."),
    ("Mini sera ne işe yarar?",
     "Mini sera, küçük iç mekân bitkilerini ve köklenmekte olan çelikleri ışık alan, daha nemli ve korunaklı bir ortamda bir arada tutar. "
     "İçeride nem fazla biriktiğinde çatı penceresini aralamanız yeterlidir."),
    ("Dekoru akvaryuma koymadan önce ne yapmalıyım?",
     "Yeni bir dekoru akvaryuma koymadan önce deterjan kullanmadan ılık suyla durulayın."),
]

CSS = """
  .dekor{display:grid;grid-template-columns:repeat(auto-fit,250px);justify-content:center;gap:16px;margin:34px 0 0}
  .mini{background:#fff;border-radius:var(--radius-sm);overflow:hidden;box-shadow:0 14px 30px -26px rgba(51,73,47,.6);
    display:flex;flex-direction:column;transition:transform .4s var(--ease)}
  .mini:hover{transform:translateY(-4px)}
  .mini .foto{position:relative;display:block;width:100%;padding:0;border:0;background:#e6e1da;cursor:zoom-in}
  .mini .foto img{width:100%;aspect-ratio:8/5;object-fit:cover}
  .mini .rozet{position:absolute;top:10px;left:10px;padding:3px 11px;border-radius:100px;background:var(--sand);
    color:var(--green-dark);font:600 11px/1.6 'Poppins',sans-serif}
  .mini.satildi img{filter:grayscale(.6);opacity:.75}
  .mini .ic{padding:14px 15px 16px;display:flex;flex-direction:column;gap:6px;flex:1}
  .mini h2{font-size:18px;line-height:1.25}
  h2 small{display:block;margin-top:4px;font-size:12.5px;font-weight:600;line-height:1.4;letter-spacing:0;color:var(--sand-deep)}
  .mini p{color:var(--muted);font-size:12.5px;line-height:1.55}
  .mini .alt{margin-top:auto;padding-top:8px;display:flex;flex-direction:column;gap:7px}
  .mini .detay{border:0;background:none;padding:6px 0;font:500 13px 'Poppins',sans-serif;color:var(--green-deep);cursor:pointer;
    text-decoration:underline;text-underline-offset:3px}
  .wa{display:flex;align-items:center;justify-content:center;min-height:42px;padding:9px 12px;border-radius:100px;
    background:var(--green);color:var(--on-green);font-weight:600;font-size:13px;text-align:center;line-height:1.3;transition:background .3s}
  .wa:hover{background:var(--green-deep)}
  .foto:focus-visible,.detay:focus-visible,.wa:focus-visible,.kapat:focus-visible{outline:2px solid var(--green-deep);outline-offset:3px}
  dialog{margin:auto;border:0;padding:0;width:min(860px,calc(100vw - 28px));max-height:calc(100dvh - 28px);border-radius:var(--radius-sm);
    background:#fff;color:var(--ink);overflow:auto}
  dialog::backdrop{background:rgba(30,44,28,.62)}
  dialog img{width:100%;max-height:52vh;object-fit:cover}
  dialog .ic{padding:22px 24px 26px}
  dialog h2{font-size:26px;margin-bottom:10px}
  dialog h2 small{font-size:14px}
  dialog ul{list-style:none;margin:16px 0 20px;display:grid;gap:7px;font-size:15px}
  dialog li b{font-weight:600;color:var(--green-dark)}
  dialog .wa{max-width:340px;font-size:14px;min-height:46px}
  .kapat{position:absolute;top:12px;right:12px;width:40px;height:40px;border:0;border-radius:50%;background:rgba(255,255,255,.92);
    color:var(--green-dark);font-size:22px;line-height:1;cursor:pointer}
  .coklu .buyuk{object-fit:contain;height:52vh;background:#ece8df}
  .kucukler{display:flex;gap:8px;padding:12px 24px 0}
  .kucukler button{flex:0 1 84px;padding:0;border:2px solid transparent;border-radius:10px;overflow:hidden;background:none;cursor:pointer}
  .kucukler button[aria-pressed=true]{border-color:var(--green)}
  .kucukler button:focus-visible{outline:2px solid var(--green-deep);outline-offset:2px}
  .kucukler img{aspect-ratio:1;object-fit:cover;max-height:none}
  .bilgi{max-width:760px;margin:52px auto 0}
  @media(max-width:560px){.dekor{grid-template-columns:repeat(2,1fr);gap:12px} .mini .ic{padding:12px 11px 13px} .mini h2{font-size:16px} .mini h2 small{font-size:11.5px}
    .mini .wa{font-size:12px;padding:9px 6px} dialog .ic{padding:18px 18px 22px} dialog img{max-height:38vh}
    .coklu .buyuk{height:38vh} .kucukler{padding:10px 18px 0}}
"""

JS = """<script>
document.querySelectorAll('[data-ac]').forEach(d=>d.addEventListener('click',()=>document.getElementById(d.dataset.ac).showModal()));
document.querySelectorAll('dialog').forEach(d=>d.addEventListener('click',e=>{if(e.target===d||e.target.closest('.kapat'))d.close()}));
document.querySelectorAll('.kucukler button').forEach(b=>b.addEventListener('click',()=>{
  const k=b.querySelector('img'),g=b.closest('dialog').querySelector('.buyuk');g.removeAttribute('srcset');g.src=k.getAttribute('src');g.alt=k.alt;
  b.parentNode.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b))}));
const ac=()=>{const d=location.hash&&document.getElementById('d-'+location.hash.slice(1));if(d&&!d.open)d.showModal()};
addEventListener('hashchange',ac);ac();
</script>"""


def _wa(u: dict) -> str:
    olcu = "" if u.get("sabit_olcu") else " İstediğim ölçü: "
    return "https://wa.me/905312172006?text=" + quote(f"Merhaba Tankled, {u['isim']} ({u['ad']}) hakkında bilgi almak istiyorum.{olcu}", safe="")


def _baslik(u: dict) -> str:
    """Marka ismi + ne oldugu (arama motorlari ve musteri icin ayni baslikta)."""
    return f"{u['isim']} <small>{u['ad']}</small>"


def ana_sayfa_kartlari() -> str:
    """Ana sayfada En sevilenler'in altindaki mini kartlar; tiklayinca urunun ayrinti penceresi acilir."""
    ogeler = "\n".join(
        f'        <li><a href="{YOL}#{u["slug"]}"><img class="mini-foto" src="{u["gorsel"]}" alt="{u["gorsel_alt"]}" '
        f'width="{u["gorsel_g"]}" height="{u["gorsel_y"]}" loading="lazy"/><span>{u["isim"]}</span></a></li>'
        for u in URUNLER if not u.get("satildi"))
    return f"""<!-- DEKOR -->
    <div class="dekor-mini reveal">
      <div class="dm-bas"><h3>Yeni dekorasyon ürünleri</h3><a href="{YOL}">Tümünü gör →</a></div>
      <ul>
{ogeler}
      </ul>
    </div>
    <!-- /DEKOR -->"""


def _fotolar(u: dict) -> list:
    return [(u["gorsel"], u["gorsel_g"], u["gorsel_y"], u["gorsel_alt"])] + u.get("fotolar", [])


def _img(foto: tuple, tembel: bool, sinif: str = "") -> str:
    yol, g, y, alt = foto
    return (f'<img{sinif and f" class={chr(34)}{sinif}{chr(34)}"} src="../{yol}" alt="{alt}" width="{g}" height="{y}"'
            + (' loading="lazy"' if tembel else "") + " />")


def _kart(u: dict, sira: int) -> str:
    rozet = "Sahibini buldu" if u.get("satildi") else u.get("etiket", "")
    rozet = f'<span class="rozet">{rozet}</span>' if rozet else ""
    return f"""      <div class="mini{' satildi' if u.get('satildi') else ''}" id="{u['slug']}">
        <button class="foto" type="button" data-ac="d-{u['slug']}" aria-label="{(u.get('etiket') or '') + ': ' if u.get('etiket') and not u.get('satildi') else 'Sahibini buldu: ' if u.get('satildi') else ''}{u['isim']}, {u['ad']}: büyük fotoğraf ve ayrıntılar">{_img(_fotolar(u)[0], sira > 3)}{rozet}</button>
        <div class="ic">
          <h2>{_baslik(u)}</h2>
          <p>{u['ozet']}</p>
          <div class="alt">
            <button class="detay" type="button" data-ac="d-{u['slug']}">Ayrıntılar</button>
            <a class="wa" href="{_wa(u)}" target="_blank" rel="noopener">WhatsApp'tan bilgi al</a>
          </div>
        </div>
      </div>"""


def _pencere(u: dict) -> str:
    ozellik = "".join(f"<li><b>{a}:</b> {b}</li>" for a, b in u["ozellikler"])
    fotolar = _fotolar(u)
    kucukler = "" if len(fotolar) == 1 else '\n      <div class="kucukler">' + "".join(
        f'<button type="button" aria-label="Fotoğraf {i}" aria-pressed="{"true" if i == 1 else "false"}">{_img(f, True)}</button>'
        for i, f in enumerate(fotolar, 1)) + "</div>"
    buyuk = _img(fotolar[0], True, "buyuk")
    if u.get("odak"):  # pencere fotografi kirparken korunacak bolge (object-position)
        buyuk = buyuk.replace("<img ", f'<img style="object-position:{u["odak"]}" ', 1)
    return f"""    <dialog id="d-{u['slug']}"{' class="coklu"' if kucukler else ''} aria-labelledby="b-{u['slug']}">
      <button class="kapat" type="button" aria-label="Kapat">×</button>
      {buyuk}{kucukler}
      <div class="ic">
        <h2 id="b-{u['slug']}">{_baslik(u)}</h2>
        <p>{u['aciklama']}</p>
        <ul>{ozellik}</ul>
        <a class="wa" href="{_wa(u)}" target="_blank" rel="noopener">Bilgi almak için WhatsApp'tan yazın</a>
      </div>
    </dialog>"""


def yapisal(url, marka: str) -> dict:
    """CollectionPage + urun listesi + sik sorulanlar (seo.py yapisal_veri kullanir)."""
    urunler = [{"@type": "ListItem", "position": i, "item": {
        "@type": "Product", "@id": url(f"{YOL}#{u['slug']}"), "url": url(f"{YOL}#{u['slug']}"), "name": f"{u['isim']} – {u['ad']}",
        "description": u["aciklama"], "image": [url(f[0]) for f in _fotolar(u)], **({"material": u["malzeme"]} if u.get("malzeme") else {}),
        "category": u.get("kategori", "Akvaryum dekoru"), "brand": {"@type": "Brand", "name": marka},
        "additionalProperty": [{"@type": "PropertyValue", "name": a, "value": b} for a, b in u["ozellikler"]]}}
        for i, u in enumerate(URUNLER, 1)]
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url(YOL), "url": url(YOL), "name": BASLIK, "description": ACIKLAMA,
         "inLanguage": "tr-TR", "isPartOf": {"@id": url("#site")}, "publisher": {"@id": url("#isletme")},
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(urunler), "itemListElement": urunler}},
        {"@type": "FAQPage", "@id": url(f"{YOL}#sss"), "mainEntity": [
            {"@type": "Question", "name": s, "acceptedAnswer": {"@type": "Answer", "text": c}} for s, c in SSS]}]}


def uret() -> None:
    kartlar = "\n".join(_kart(u, i) for i, u in enumerate(URUNLER))
    pencereler = "\n".join(_pencere(u) for u in URUNLER)
    sorular = "\n".join(f"      <h3>{s}</h3>\n      <p>{c}</p>" for s, c in SSS)
    govde = f"""    <nav class="kirinti" aria-label="Sayfa yolu"><a href="../">Ana sayfa</a> › {KISA}</nav>
    <div class="intro">
      <span class="eyebrow">Dekorasyon</span>
      <h1>Akvaryum ve teraryum dekorasyonu</h1>
      <p>Akvaryumunuza, teraryumunuza ve bitkilerinize doğal bir köşe açan ürünler. Beğendiğiniz ürün hakkında WhatsApp'tan bilgi alabilirsiniz.</p>
    </div>
    <div class="dekor">
{kartlar}
    </div>
{pencereler}
    <article class="bilgi">
      <h2>Sık sorulanlar</h2>
{sorular}
      <h2>Kurulumunuzu tamamlayın</h2>
      <p>Dekoru koyacağınız akvaryumu henüz seçmediyseniz <a href="../betta-akvaryumu/">betta akvaryumu</a>, <a href="../teraryum/">teraryum</a> ve <a href="../paludaryum/">paludaryum</a> sayfalarımıza bakın. Dekorun çevresini yeşillendirmek için <a href="../bitkiler/">akvaryum bitkileri</a>, zemin ve ekipman için <a href="../malzemeler/">akvaryum malzemeleri</a> rehberimiz yardımcı olur.</p>
    </article>"""
    hedef = blog.KOK / YOL / "index.html"
    hedef.parent.mkdir(exist_ok=True)
    s = blog.iskelet(BASLIK, ACIKLAMA, "../", govde)
    hedef.write_text(s.replace("</style>", CSS + "</style>", 1).replace("</body>", JS + "\n</body>", 1), encoding="utf-8")
