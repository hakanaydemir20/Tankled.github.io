"""Gorselleri arama uyumlu adlara tasir, tum baglantilari gunceller, .htaccess'e 301 yazar (2026-12-26, bir kez calistirildi)."""
import re, subprocess
from pathlib import Path
KOK = Path(__file__).resolve().parents[2]
AD = {
 "about.webp": "kirmizi-betta-akvaryumu-salon-sehpasi.webp",
 "abyss.webp": "ahsap-nano-akvaryum-ve-teraryum-ikili.webp",
 "atlantis.webp": "kirmizi-betta-akvaryumu-kok-dekorlu.webp",
 "g-betta-bos.webp": "ahsap-betta-akvaryumu-bos.webp",
 "g-betta-bright.webp": "bitkili-betta-akvaryumu-aydinlik-salon.webp",
 "g-betta-cozy.webp": "betta-akvaryumu-oturma-odasi.webp",
 "g-betta-moss.webp": "yosunlu-betta-akvaryumu.webp",
 "g-betta-studio.webp": "bitkili-akvaryum-mavi-betta-baligi.webp",
 "g-crab.webp": "vampir-yengec-paludaryumu.webp",
 "g-gecko.webp": "orman-temali-nano-teraryum.webp",
 "g-lineup.webp": "el-yapimi-akvaryum-koleksiyonu.webp",
 "g-paludarium-open.webp": "on-acilir-camli-paludaryum.webp",
 "g-paludarium-stand.webp": "metal-ayakli-paludaryum.webp",
 "hero.webp": "el-yapimi-ahsap-akvaryum.webp",
 "lagoon.webp": "aquascape-koklu-nano-akvaryum.webp",
 "paludarium.webp": "ahsap-paludaryum-kaya-ve-kok-dekorlu.webp",
 "planted.webp": "bitkili-nano-akvaryum.webp",
 "lamba/bitkili-akvaryum.webp": "lamba/akvaryum-led-aydinlatma-bitkili-akvaryum.webp",
 "lamba/calisma-odasi.webp": "lamba/akvaryum-led-aydinlatma-nano-akvaryum.webp",
 "lamba/yakin-cekim.webp": "lamba/akvaryum-aydinlatma-bari-yakin-cekim.webp",
 "avize/salon-iskandinav.webp": "avize/ahsap-avize-iskandinav-salon.webp",
 "avize/salon-modern.webp": "avize/ahsap-led-avize-modern-salon.webp",
 "avize/yemek-alani.webp": "avize/ahsap-avize-yemek-masasi.webp",
 "ozel/bt1.webp": "ozel/ahsap-betta-akvaryumu-calisma-masasi.webp",
 "ozel/bt3.webp": "ozel/ahsap-betta-akvaryumu-okuma-kosesi.webp",
 "ozel/bt5.webp": "ozel/ahsap-betta-akvaryumu-salon-konsolu.webp",
 "ozel/bt7.webp": "ozel/ahsap-betta-akvaryumu-yatak-odasi.webp",
 "ozel/bt9.webp": "ozel/ahsap-betta-akvaryumu-mutfak.webp",
 "kullanim/abajur.webp": "kullanim/ahsap-dekoratif-abajur.webp",
 "kullanim/akvaryum.webp": "kullanim/ahsap-akvaryum-betta-baligi.webp",
 "kullanim/bitki-saksisi.webp": "kullanim/isikli-bitki-saksisi-sukulent.webp",
 "kullanim/teraryum.webp": "kullanim/isikli-ahsap-teraryum.webp",
}
G = {
 "sahne-ahsap-masa-teraryum": "yosunlu-teraryum-ahsap-masa", "sahne-atolye-el-yapimi": "el-yapimi-akvaryum-atolyesi",
 "sahne-aydinlik-salon-betta": "kirmizi-betta-akvaryumu-aydinlik-salon", "sahne-bahce-masasi": "ahsap-teraryum-bahce-masasi",
 "sahne-balkon-bitkili": "bitkili-akvaryum-balkon", "sahne-banyo-aksesuar-kutusu": "isikli-aksesuar-kutusu-banyo",
 "sahne-calisma-masasi-betta": "bitkili-betta-akvaryumu-calisma-masasi", "sahne-gekko-yuvasi": "gekko-teraryumu",
 "sahne-kafe-abajur": "dekoratif-ahsap-abajur-kafe", "sahne-kitaplik-bitkili-akvaryum": "bitkili-ahsap-akvaryum-kitaplik",
 "sahne-kitaplik-sukulent": "sukulent-teraryumu-kitaplik", "sahne-magaza-vitrini": "isikli-sukulent-saksisi-vitrin",
 "sahne-mutfak-tezgahi": "isikli-bitki-saksisi-mutfak", "sahne-ofis-bitki-saksisi": "isikli-bitki-saksisi-ofis-masasi",
 "sahne-otel-resepsiyonu": "bitkili-akvaryum-otel-resepsiyonu", "sahne-restoran-masasi": "dekoratif-ahsap-abajur-restoran",
 "sahne-salon-kirmizi-betta": "bitkili-akvaryum-kirmizi-betta-salon", "sahne-salon-konsolu-betta": "ahsap-akvaryum-salon-konsolu",
 "sahne-toplanti-odasi": "bitkili-akvaryum-toplanti-odasi",
}
J = {
 "urun-bicim-01-tam-onden": "ahsap-betta-akvaryumu-onden", "urun-bicim-02-sol-45": "mobilyali-akvaryum-sol-capraz",
 "urun-bicim-03-sag-45": "mobilyali-akvaryum-sag-capraz", "urun-bicim-04-tam-sag-yan": "bitkili-ahsap-akvaryum-yandan",
 "urun-bicim-05-tam-sol-yan": "tas-dekorlu-ahsap-akvaryum-yandan", "urun-bicim-06-tam-arka": "ahsap-akvaryum-arka-panel",
 "urun-bicim-07-yuksekten-45": "tas-dekorlu-ahsap-akvaryum-yukaridan", "urun-bicim-09-ust-kapak-tepeden": "ahsap-akvaryum-kapagi",
 "urun-bicim-10-uzaktan-tam-govde": "ozel-olcu-ahsap-akvaryum", "urun-detay-11-ahsap-damari-arka": "ahsap-akvaryum-dogal-agac-damari",
 "urun-isik-3000k-45-derece": "ahsap-akvaryum-3000k-sicak-isik", "urun-isik-4500k-onden": "ahsap-akvaryum-4500k-notr-isik",
 "urun-isik-6500k-onden": "ahsap-akvaryum-6500k-gun-isigi",
}
AD.update({f"galeri/{a}.webp": f"galeri/{b}.webp" for a, b in G.items()})
AD.update({f"galeri/{a}.jpg": f"galeri/{b}.jpg" for a, b in J.items()})
ON = "ozel-ahsap-betta-akvaryumu-"

if __name__ == "__main__":
    A = KOK / "assets"
    assert len(set(AD.values())) == len(AD)
    for a, b in AD.items():
        assert (A / a).exists(), a
        assert not (A / b).exists(), b
        subprocess.run(["git", "mv", f"assets/{a}", f"assets/{b}"], cwd=KOK, check=True)
    n = 0
    for f in sorted((A / "ozel").glob("bt*/**/bt*.webp")):
        subprocess.run(["git", "mv", str(f), str(f.with_name(ON + f.name))], cwd=KOK, check=True); n += 1
    print(len(AD), "+", n, "gorsel tasindi")
    for f in KOK.rglob("*"):
        if f.suffix not in {".html", ".js", ".py", ".md", ".css"} or ".git" in f.parts or "vendor" in f.parts or f.name == Path(__file__).name:
            continue
        s = e = f.read_text(encoding="utf-8")
        for a, b in AD.items():
            s = re.sub(r"(?<=assets/)" + re.escape(a) + r"\b", b, s)
            if "_kaynak" in f.parts and "/" in a:      # uretim betiklerindeki anahtarlar
                s = s.replace(f'"{a.rsplit(".", 1)[0]}"', f'"{b.rsplit(".", 1)[0]}"').replace(f'"{a.split("/")[1]}"', f'"{b.split("/")[1]}"')
        if f == KOK / "index.html":
            s = re.sub(r'"(bt\d+-\d+\.webp)"', rf'"{ON}\1"', s)
        if s != e:
            f.write_text(s, encoding="utf-8"); print(" ", f.relative_to(KOK))
    h = KOK / ".htaccess"
    kural = "\n  # Eski gorsel adlari -> arama uyumlu yeni adlar (2026-12-26)\n" + "".join(
        f"  RewriteRule ^assets/{re.escape(a)}$ /assets/{b} [L,R=301]\n" for a, b in AD.items()) + (
        f"  RewriteRule ^assets/ozel/(bt[0-9]+)/(k/)?(bt[0-9]+-[0-9]+\\.webp)$ /assets/ozel/$1/$2{ON}$3 [L,R=301]\n")
    s = h.read_text(encoding="utf-8")
    isaret = "[L,R=301]\n</IfModule>"
    assert s.count(isaret) == 1
    h.write_text(s.replace(isaret, "[L,R=301]\n" + kural + "</IfModule>"), encoding="utf-8")
