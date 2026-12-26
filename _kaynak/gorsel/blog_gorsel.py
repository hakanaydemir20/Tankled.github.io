"""Blog yazilari ve ana sayfadaki "Kullanim alanlari" kartlari icin Gemini ile gorsel uretir.

Cikti: assets/blog/<slug>.webp ve assets/kullanim/<ad>.webp (1200x900, 4:3 WebP).
Gorsel varsa site uretici (_seo/seo.py) onu otomatik kullanir; yoksa mevcut fotograf kalir.

Calistirma (anahtar GEMINI_API_KEY ortam degiskeninden ya da ../tankled-otomasyon/.env'den okunur):
    python3 _kaynak/gorsel/blog_gorsel.py              # eksik gorselleri uret
    python3 _kaynak/gorsel/blog_gorsel.py teraryum-nasil-yapilir --yeniden
    python3 -B _seo/seo.py                             # sayfalari yeni gorsellerle yeniden uret

Urunun gorundugu sahnelerde gercek urun fotografi referans olarak gonderilir; boylece Gemini
Tankled tasarimini (ahsap gövde, cam hazne, ust LED) degistirmeden yeni bir ortama yerlestirir.
"""
import base64, io, json, os, pathlib, sys, urllib.request, concurrent.futures as cf
from PIL import Image, ImageOps

SITE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SITE / "_seo"))
import blog  # noqa: E402

MODEL = "gemini-3.1-flash-image"
# Urunu her acidan dogru cizsin diye birden fazla gercek urun fotografi gonderilir
REFERANSLAR = [SITE / "assets/galeri" / ad for ad in (
    "ahsap-betta-akvaryumu-onden.jpg", "mobilyali-akvaryum-sol-capraz.jpg", "ahsap-akvaryum-3000k-sicak-isik.jpg")]
URUN = ("Keep the product from the reference photo exactly as it is: a small handmade square glass tank "
        "with a natural solid wood base and a wooden top cap with an integrated LED light. Do not change its "
        "shape, proportions or materials and do not add any logo or text to it. ")


def anahtar() -> str:
    if os.environ.get("GEMINI_API_KEY"):
        return os.environ["GEMINI_API_KEY"].strip()
    env = SITE.parent / "tankled-otomasyon" / ".env"
    for satir in env.read_text(encoding="utf-8").splitlines() if env.exists() else []:
        if satir.startswith("GEMINI_API_KEY="):
            return satir.split("=", 1)[1].strip()
    sys.exit("GEMINI_API_KEY bulunamadi (ortam degiskeni ya da ../tankled-otomasyon/.env).")


OLCEK = ("It is a SMALL object, about 14 x 14 x 20 cm, roughly twice the height of a single coffee mug, "
         "so show it at true scale next to a few everyday objects (never stacked cups). ")

# (hedef dosya, urun gorunsun mu, sahne)
SAHNE = {
    # blog yazilari
    "teraryum-nasil-yapilir": (True, "used as a closed terrarium with layered drainage pebbles, soil, moss, a small fern and fittonia, on a wooden workbench with terrarium tools"),
    "teraryum-bitkileri-ve-bakimi": (False, "close-up of terrarium plants: pink and green fittonia, selaginella, small ferns and cushion moss inside a glass terrarium, droplets on the glass"),
    # Kullanici geri bildirimi (2026-10-28): karanlik/kasvetli, isik etkisi yok, ic karisik -> yeniden yazildi
    "dekoratif-abajur-fikirleri": (True, OLCEK + "used as a decorative table lamp in the evening: the room's main lights are off, "
        "the product's warm 3000K LED is the hero light, casting a soft warm pool of light on a walnut side table and a gentle glow "
        "on the wall behind. Inside the glass only a few smooth river stones and a small tuft of moss, very minimal and tidy. "
        "A ceramic mug and a hardcover book beside it, a linen armchair softly blurred. Cozy, elegant, magazine-quality interior photo"),
    "gece-lambasi-olarak-isikli-teraryum": (True, OLCEK + "used as a night light on a bedside table at night: the bedroom is dark and "
        "calm, the product glows with a soft warm amber light that softly illuminates the nightstand, a folded book and the edge of "
        "crisp white bed linen. Inside the glass a neat little moss landscape with one small fern. Peaceful, inviting, high-end "
        "lifestyle photo with deep shadows but a clearly visible, beautiful glow"),
    "isikli-bitki-saksisi": (True, OLCEK + "used as a bright illuminated planter on a light oak desk in a sunny Scandinavian room: "
        "inside the glass a tidy, healthy arrangement of three echeveria succulents and one small cactus on white pebbles, LED on. "
        "Bright natural daylight, clean white wall, a small notebook and a pencil next to it. Fresh, airy, premium product photo"),
    "masa-ustu-bitki-saksisi-ofis": (True, "used as a desktop planter with a small pothos and peperomia on a modern office desk next to a laptop and a coffee mug, LED on"),
    "bitkili-akvaryum-kurulumu": (False, "a lush low-tech planted freshwater aquarium with anubias, java fern, cryptocoryne and stem plants, driftwood and stones, natural light"),
    "akvaryum-filtresi-ve-pompasi": (False, "a clean small planted aquarium with a sponge filter producing gentle bubbles, crystal clear water, close-up"),
    "akvaryum-kumu-ve-zemin": (False, "macro view of aquarium substrate layers seen through glass: nutrient aqua soil, fine sand and smooth pebbles with small carpeting plants"),
    "akvaryum-fiyatlari": (True, "as a handmade aquarium product shot on a wooden table in a bright minimalist living room, planted with a red betta fish"),
    "ankara-akvaryum-bakim-hizmeti": (False, "hands cleaning the inside glass of a small planted aquarium with a magnetic algae scraper, siphon hose and a water test kit next to it"),
    "akvaryum-sehpasi-olculeri": (False, "a medium planted aquarium standing on a solid wooden cabinet stand in a modern living room, measuring tape on the cabinet"),
    "ankara-akvaryum-rehberi": (True, "several of these handmade aquariums of different sizes displayed in a warm craftsman workshop with wooden workbenches"),
    "mobilyali-akvaryum-nedir": (True, "integrated into a wooden living room console as a furniture piece, planted aquarium with a betta fish, warm interior design"),
    "betta-akvaryumu-kurulumu": (True, "as a planted betta aquarium with a vivid blue and red halfmoon betta fish, driftwood, anubias and floating plants, on a study desk"),
    "ahsap-akvaryum-fikirleri": (True, "on a wooden bookshelf among books and ceramics as a decorative planted aquarium, Scandinavian interior"),
    "nano-akvaryum-bakimi": (True, "as a nano aquarium with shrimp and moss on a kitchen counter, a small water jug and fish food beside it"),
    # galeri sahneleri (assets/galeri/<ad>.webp) -> uretildikten sonra galeri/index.html'e kart olarak eklenir
    "galeri/bitkili-akvaryum-balkon": (True, OLCEK + "as a planted aquarium on a small teak side table on a sunny city balcony with potted herbs, golden hour light"),
    "galeri/isikli-bitki-saksisi-mutfak": (True, OLCEK + "as an illuminated herb and moss planter on a white marble kitchen counter beside a cutting board and a bowl of lemons, morning light"),
    "galeri/bitkili-akvaryum-otel-resepsiyonu": (True, OLCEK + "as a decorative planted aquarium on a boutique hotel reception desk with brass details, warm elegant lighting"),
    "galeri/isikli-sukulent-saksisi-vitrin": (True, OLCEK + "as a display piece with a single succulent on a minimalist boutique shop shelf next to ceramics, soft spotlight"),
    "galeri/dekoratif-ahsap-abajur-restoran": (True, OLCEK + "as a glowing table lamp with smooth stones inside on a restaurant table set for dinner, candle-like warm ambience"),
    "galeri/bitkili-akvaryum-toplanti-odasi": (True, OLCEK + "as a planted betta aquarium on a long oak meeting table in a bright modern office meeting room, notebooks and glasses of water"),
    "galeri/ahsap-teraryum-bahce-masasi": (True, OLCEK + "as a moss terrarium on a weathered wooden garden table outdoors, lush greenery softly blurred, soft overcast light"),
    "eryaman-akvaryum-kurulumu": (True, OLCEK + "being set up at home in a bright modern apartment living room: a technician's hands are placing a small green aquatic plant into the tank with long aquascaping tweezers; the tank is half filled with clear water over dark aquasoil with a piece of driftwood; on the light wood console next to it there is a small bag of aquarium substrate, a glass of water, a water conditioner bottle and a few potted plants; natural daylight, realistic installation moment"),
    "filtresiz-akvaryum-walstad": (False, "a filterless Walstad-method low-tech planted aquarium on a light oak sideboard: a simple rectangular glass tank seen straight from the front, slightly low angle, "
        "with two clearly visible thin substrate layers through the front glass, a dark brown organic soil layer at the bottom and an even fine light sand cap on top; densely planted from day one with stem plants, vallisneria and cryptocoryne, "
        "a few small floating plants on the surface, one piece of driftwood, three tiny cherry shrimp; perfectly clear still water, and absolutely no filter, no pump, no tubes, no cables and no other equipment in or on the tank. Calm bright room softly blurred behind"),
    "paludaryum-nasil-kurulur": (False, "a paludarium being set up on a wooden workbench: a tall clear glass tank with a natural solid dark wood base and wooden top cap with LED light, front glass door open; "
        "the lower third is clear water with anubias, pebbles and sand, the upper two thirds is a land area built from stacked dark rocks and driftwood with moss, small ferns and fittonia; "
        "two hands reach in through the open front placing a small clump of green moss on the driftwood; on the bench beside it a bowl of round clay drainage pebbles, a small pile of moss and long tweezers. The straight waterline between water and land is clearly visible"),
    "yilbasi-hediyesi-onerisi": (True, OLCEK + "used as a planted aquarium and warm light on a long natural oak console, in a WIDE establishing shot of a whole living room decorated for New Year's Eve at dusk: "
        "camera about four metres back, 24mm wide-angle, the full console, a natural fir tree with small warm white fairy lights and a few cream and burgundy ornaments on one side, a linen sofa with a knitted throw on the other, a window with a blue snowy evening outside; "
        "on the console next to the product a few gifts wrapped in kraft paper with green ribbon and fir sprigs, pine cones and two candles kept well apart from it. Exactly one product in the scene, its LED glowing warm and clearly visible as the focal point near the centre, "
        "natural, elegant, uncluttered, warm wood and green palette"),
    "yilbasi-dekorasyonu-fikirleri": (True, OLCEK + "used as a planted aquarium standing on a low walnut sideboard, in a WIDE establishing shot of a whole dining room decorated for New Year's Eve in the evening: "
        "camera about four metres back, 24mm wide-angle; in the foreground right a long wooden dining table set for six with a cream linen runner, a low strip of fir branches and pine cones, white plates, burgundy napkins tied with twine and a few candles inside deep glass holders; "
        "behind it the sideboard with exactly one product glowing warm as the clear focal point left of centre, beside it a large heavy ceramic vase with tall bare and fir branches carrying a few small ornaments instead of a Christmas tree; "
        "simple kraft paper stars hanging in a window with a blue snowy evening outside. No fir tree. Candles far from the product. Natural, elegant, uncluttered, plenty of empty space, warm wood, deep green and burgundy palette"),
    "akvaryum-nasil-kurulur": (True, OLCEK + "being set up as a first aquarium, half filled with clear water, with dark aqua soil sloping up to the back, a few stones, a small piece of driftwood and freshly planted green plants, no fish yet, LED on. WIDE establishing shot, camera about three metres back, 24mm wide-angle: "
        "a long light oak table in a bright calm living room in daylight, the product as the clear focal point near the centre; laid out neatly around it with plenty of space: a glass jug of water, a bowl of rinsed pebbles, a bowl of dark soil, small potted aquarium plants in a tray, long tweezers, a small sponge filter, a glass thermometer and a folded towel. "
        "A person seen only from the shoulders down, face out of frame, pours water slowly from a second jug onto a small plate inside the tank. Exactly one aquarium in the scene"),
    "3-renk-abajur": (True, OLCEK + "shown as a decorative table lamp THREE times: exactly three identical copies stand in a row, evenly spaced, on one long walnut console in a WIDE straight-on interior shot of a calm living room in the evening, 28mm lens, camera about two and a half metres back. "
        "Inside each only a few smooth stones and a small tuft of moss, no water, no fish. The ONLY difference between them is the colour of their LED light, clearly visible on the wall behind each one: the LEFT lamp glows warm amber-white like candlelight (3000K), the MIDDLE lamp glows neutral soft white (4500K), the RIGHT lamp glows cool bluish daylight white (6500K). "
        "Each lamp casts its own pool of light on the plain light plaster wall, the rest of the room is dim. No other lamps, no candles, no windows. Exactly three products, tidy, elegant, uncluttered"),
    "galeri/gekko-teraryumu": (True, OLCEK + "as a small dry habitat with bark, moss and a tiny leopard gecko inside, on a wooden shelf in a calm room"),
    # ana sayfa kullanim kartlari
    "kullanim/ahsap-akvaryum-betta-baligi": (True, "as a planted aquarium with a red betta fish, warm cozy living room background"),
    "kullanim/isikli-ahsap-teraryum": (True, "as a closed forest terrarium with moss, ferns and a small piece of wood, condensation on the glass"),
    "kullanim/ahsap-dekoratif-abajur": (True, OLCEK + "as a glowing decorative table lamp in the evening: warm 3000K light pools on a walnut side table "
        "and the wall, only a few smooth stones and a tuft of moss inside, tidy and elegant, cozy living room softly blurred"),
    "kullanim/isikli-bitki-saksisi-sukulent": (True, OLCEK + "as a bright illuminated planter with three echeveria succulents on white pebbles, LED on, "
        "on a light oak desk in bright daylight, clean minimal styling"),
}


GERCEKCI = (
    "Ultra-realistic photograph, indistinguishable from a real camera photo: shot on a full-frame camera "
    "with a 35mm or 50mm lens at f/2.8, natural window light with soft shadows, true-to-life textures "
    "(real wood grain, glass reflections, water clarity, leaf veins), subtle real-world imperfections, "
    "accurate scale and perspective, natural white balance and restrained colors. "
    "Not CGI, not 3D render, not illustration, no plastic look, no oversaturation, no HDR halo. "
)


def istem(urun: bool, sahne: str) -> str:
    on = (URUN + "The reference photos show the same real product from several angles. Place this product "
          "in a new scene: the product is " + sahne) if urun else ("Show " + sahne)
    return (on + ". " + GERCEKCI + "Horizontal 4:3 framing. No text, no labels, no watermark, no people's faces.")


def uret(ad: str, ist_anahtar: str) -> str:
    urun, sahne = SAHNE[ad]
    hedef = (SITE / "assets" / (ad if "/" in ad else f"blog/{ad}")).with_suffix(".webp")
    if hedef.exists() and "--yeniden" not in sys.argv:
        return "var"
    parcalar = [{"text": istem(urun, sahne)}]
    if urun:
        for ref in REFERANSLAR:
            parcalar.append({"inline_data": {"mime_type": "image/jpeg",
                                             "data": base64.b64encode(ref.read_bytes()).decode()}})
    govde = json.dumps({"contents": [{"parts": parcalar}],
                        "generationConfig": {"responseModalities": ["IMAGE"],
                                             "imageConfig": {"aspectRatio": "4:3", "imageSize": "1K"}}}).encode()
    istek = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=govde, headers={"Content-Type": "application/json", "x-goog-api-key": ist_anahtar})
    try:
        with urllib.request.urlopen(istek, timeout=300) as y:
            cevap = json.load(y)
        veri = next(p["inlineData"]["data"] for p in cevap["candidates"][0]["content"]["parts"] if "inlineData" in p)
        im = ImageOps.fit(Image.open(io.BytesIO(base64.b64decode(veri))).convert("RGB"), (1024, 768), Image.LANCZOS)
        hedef.parent.mkdir(parents=True, exist_ok=True)
        im.save(hedef, "WEBP", quality=84, method=6)
        return "ok"
    except Exception as e:  # noqa: BLE001
        return f"HATA {e}"[:160]


if __name__ == "__main__":
    eksik = set(y["slug"] for y in blog.YAZILAR) - set(SAHNE)
    if eksik:
        print("Uyari: sahnesi tanimli olmayan yazilar:", ", ".join(sorted(eksik)))
    secili = [a for a in sys.argv[1:] if not a.startswith("--")] or list(SAHNE)
    k = anahtar()
    with cf.ThreadPoolExecutor(4) as ex:
        for ad, durum in zip(secili, ex.map(lambda a: uret(a, k), secili)):
            print(f"{ad}: {durum}", flush=True)
