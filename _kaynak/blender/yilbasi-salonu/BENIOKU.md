# Yılbaşı salonu sahnesi (ücretsiz, Blender Cycles)
Geniş açı yılbaşı görseli: `assets/blog/yilbasi-kosesi-isikli-betta-akvaryumu.webp` ve dikey `_kaynak/gorsel/yilbasi-kosesi-dikey.jpg`.
Ürün (Özel Betta, BT-07) ölçüsüyle modellendi; ahşap dokusu ve Tankled plakası `~/Desktop/b1/bt7` fotoğraflarından alınır.
Sıra: bir çalışma klasöründe `doku/` aç → `doku.py`, `kolon.py`, `pencere.py` (Pillow + numpy: Blender'ın python'u + botun site-packages'ı) → `ciz.sh <çıktı.png> <en> <boy> <örnek> genis|dikey|yakin` → `kapak.py <genis.png> <dikey.png>`.
Kozalak yok: yapay durduğu için kullanıcı isteğiyle çıkarıldı (2026-12-29), geri ekleme.
Betikler çalışma klasörünü ilk değişken olarak alır. 1920×1080, 110 örnek: M1'de yaklaşık 4 dakika. Ürün `urun` boş nesnesine bağlı; sahne değişince yeniden kullanılabilir.
Bitkiler camdan taşamaz: `sigdir` taşan yaprağı döndürür/kısaltır, çizimden önce haznedeki her nesne denetlenir ("KONTROL … ICERIDE"), taşan varsa çizim durur. Hazne camından görünen çam dalları da silinir; bitki dışarı çıkmış gibi duruyordu (kullanıcı uyarısı 2026-12-30).
Fon perde: `perde.py <çalışma klasörü>` (numpy) → `perde.npz`, sahneden önce çalıştır. Az sayıda, derin, birbirine benzemeyen pile + keten dokusu; eski düzenli kıvrımlı perde yapay durduğu için değişti (kullanıcı uyarısı 2026-12-30). Kumaş benzetimi denendi, buruşuyor. Duvar konsoldan 15 cm geride (DY), pervaz perdenin arkasında kalır.
