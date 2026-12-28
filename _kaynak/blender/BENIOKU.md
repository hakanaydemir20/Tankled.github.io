# 3D modeller (Blender 5.x)

"Akvaryumunuzu Oluşturun" sayfasındaki balık, dekor, taş ve kökler `dekor/` içindeki betiklerle üretilir.
Çıktılar `assets/modeller/sahne/` klasörüne konur; sahneyi `assets/akvaryum-3d.js` kurar.

| Betik | Ürettiği |
|---|---|
| `dekor/baliklar.py` | 9 balık: beta, neon, lepistes, koridoras, japon, melek, kilic, prenses, vatoz |
| `dekor/dekorlar.py` | 6 Tankled dekor ürünü: kutuk, kayalik, kok, totem, agac, kayalar |
| `dekor/dogal.py` | 7 taş, 6 kök |

```bash
cd _kaynak/blender/dekor
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python baliklar.py -- japon,melek <çıktı klasörü> <geçici klasör>
```
İlk değişken üretilecek adlar (virgülle) ya da `hepsi`. Ortak araçlar: `tk_sekil.py` (gürültü, biçim), `tk_uret.py` (ağ, doku, .glb yazma).

**Yeni balık:** `baliklar.py` içine tür işlevi + `TUR` kaydı; `assets/akvaryum-3d.js` içinde `BALIK_MODEL` (yüzme davranışı) ve `BALIKLAR` (bakım bilgisi);
`akvaryum-olustur/index.html` içinde `BALIK_RENK` ve gerekiyorsa `UYUMSUZ`.
**Yeni dekor:** `dekorlar.py` + `HARDSCAPE` kaydı (`tur: 'dekor'`) + sayfadaki `DEKOR_FOTO`.
**Yayındaki bir model değişirse** `akvaryum-3d.js` içindeki `modeller/sahne/….glb?v=1` sayısını artırın (tarayıcı önbelleği).

Eski: `betta_gercekci.py`, `betta_web_disa_aktar.py` → `assets/modeller/betta.glb` (artık sayfada kullanılmıyor).
