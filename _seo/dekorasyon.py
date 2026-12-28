"""Dekorasyon satis sayfasi: mini urun kartlari. Yeni urun icin URUNLER listesine bir kayit ekleyip
`python3 -B _seo/seo.py` calistirin.

Gorsel: assets/dekorasyon/<anahtar-kelimeli-ad>.webp ve yanina <ad>-640.webp.
Fiyat yazilmaz (kullanici karari): siparis WhatsApp'tan alinir. Satilan urun silinmez: "satildi": True.
"""

from urllib.parse import quote

import blog

YOL = "akvaryum-dekorasyonu/"
BASLIK = "Akvaryum Dekorasyonu: Kök, Kütük ve Kayalık | Tankled"
ACIKLAMA = ("Akvaryum ve teraryum dekorasyon ürünleri: doğal görünümlü plastik kök, kütük ve kayalık, "
            "istediğiniz ölçüde. "
            "Türkiye'nin 81 iline kargo.")
KISA = "Dekorasyon"

URUNLER = [
    {
        "slug": "dogal-gorunumlu-plastik-kutuk",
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
]

SSS = [
    ("Plastik kök, kütük ve kayalık akvaryumda kullanılır mı?",
     "Evet. Doğal görünümlü plastik kök, kütük ve kayalık; akvaryum, teraryum ve paludaryum için uygundur."),
    ("Dekorun ölçüsünü seçebilir miyim?",
     "Evet, kök, kütük ve kayalık istediğiniz ölçüde üretilir. Akvaryumunuzun en, boy ve yüksekliğini WhatsApp'tan yazmanız yeterlidir."),
    ("Doğal kök mü, plastik kök mü?",
     "Doğal kök zamanla yumuşar ve suya çay rengi veren tanen salar. Plastik kök çürümez, tanen salmaz ve biçimi değişmez. "
     "Doğal kökün her parçası ise kendine özgüdür; seçim tamamen zevkinize kalmış."),
    ("Akvaryuma koymadan önce ne yapmalıyım?",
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
  .mini h2{font-size:15.5px;line-height:1.3}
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
  dialog h2{font-size:22px;margin-bottom:8px}
  dialog ul{list-style:none;margin:16px 0 20px;display:grid;gap:7px;font-size:15px}
  dialog li b{font-weight:600;color:var(--green-dark)}
  dialog .wa{max-width:340px;font-size:14px;min-height:46px}
  .kapat{position:absolute;top:12px;right:12px;width:40px;height:40px;border:0;border-radius:50%;background:rgba(255,255,255,.92);
    color:var(--green-dark);font-size:22px;line-height:1;cursor:pointer}
  .bilgi{max-width:760px;margin:52px auto 0}
  @media(max-width:560px){.dekor{grid-template-columns:repeat(2,1fr);gap:12px} .mini .ic{padding:12px 11px 13px} .mini h2{font-size:14px}
    .mini .wa{font-size:12px;padding:9px 6px} dialog .ic{padding:18px 18px 22px} dialog img{max-height:38vh}}
"""

JS = """<script>
document.querySelectorAll('[data-ac]').forEach(d=>d.addEventListener('click',()=>document.getElementById(d.dataset.ac).showModal()));
document.querySelectorAll('dialog').forEach(d=>d.addEventListener('click',e=>{if(e.target===d||e.target.closest('.kapat'))d.close()}));
</script>"""


def _wa(ad: str) -> str:
    return "https://wa.me/905312172006?text=" + quote(f"Merhaba Tankled, {ad} sipariş vermek istiyorum. İstediğim ölçü: ", safe="")


def _img(u: dict, tembel: bool) -> str:
    return (f'<img src="../{u["gorsel"]}" alt="{u["gorsel_alt"]}" width="{u["gorsel_g"]}" height="{u["gorsel_y"]}"'
            + (' loading="lazy"' if tembel else "") + " />")


def _kart(u: dict, sira: int) -> str:
    rozet = "Satıldı" if u.get("satildi") else u.get("etiket", "")
    rozet = f'<span class="rozet">{rozet}</span>' if rozet else ""
    return f"""      <div class="mini{' satildi' if u.get('satildi') else ''}" id="{u['slug']}">
        <button class="foto" type="button" data-ac="d-{u['slug']}" aria-label="{u['ad']}: büyük fotoğraf ve ayrıntılar">{_img(u, sira > 3)}{rozet}</button>
        <div class="ic">
          <h2>{u['ad']}</h2>
          <p>{u['ozet']}</p>
          <div class="alt">
            <button class="detay" type="button" data-ac="d-{u['slug']}">Ayrıntılar</button>
            <a class="wa" href="{_wa(u['ad'])}" target="_blank" rel="noopener">WhatsApp'tan sipariş</a>
          </div>
        </div>
      </div>"""


def _pencere(u: dict) -> str:
    ozellik = "".join(f"<li><b>{a}:</b> {b}</li>" for a, b in u["ozellikler"])
    return f"""    <dialog id="d-{u['slug']}" aria-labelledby="b-{u['slug']}">
      <button class="kapat" type="button" aria-label="Kapat">×</button>
      {_img(u, True)}
      <div class="ic">
        <h2 id="b-{u['slug']}">{u['ad']}</h2>
        <p>{u['aciklama']}</p>
        <ul>{ozellik}</ul>
        <a class="wa" href="{_wa(u['ad'])}" target="_blank" rel="noopener">Sipariş için WhatsApp'tan ulaşın</a>
      </div>
    </dialog>"""


def yapisal(url, marka: str) -> dict:
    """CollectionPage + urun listesi + sik sorulanlar (seo.py yapisal_veri kullanir)."""
    urunler = [{"@type": "ListItem", "position": i, "item": {
        "@type": "Product", "@id": url(f"{YOL}#{u['slug']}"), "url": url(f"{YOL}#{u['slug']}"), "name": u["ad"],
        "description": u["aciklama"], "image": [url(u["gorsel"])], "material": u["malzeme"],
        "category": "Akvaryum dekoru", "brand": {"@type": "Brand", "name": marka},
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
      <p>Akvaryumunuza ve teraryumunuza doğal bir görünüm katan dekor ürünleri. Beğendiğiniz ürünün ölçüsünü yazın, siparişinizi WhatsApp'tan alalım.</p>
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
