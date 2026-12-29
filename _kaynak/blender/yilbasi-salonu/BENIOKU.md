# Yılbaşı salonu sahnesi (ücretsiz, Blender Cycles)
Geniş açı yılbaşı görseli: `assets/blog/yilbasi-kosesi-salon-susleme.webp` ve dikey `_kaynak/gorsel/yilbasi-kosesi-dikey.jpg`.
Ürün (Özel Betta, BT-07) ölçüsüyle modellendi; ahşap dokusu ve Tankled plakası `~/Desktop/b1/bt7` fotoğraflarından alınır.
Sıra: bir çalışma klasöründe `doku/` aç → `doku.py`, `kolon.py`, `pencere.py` (Pillow + numpy: Blender'ın python'u + botun site-packages'ı) → `ciz.sh <çıktı.png> <en> <boy> <örnek> genis|dikey|yakin` → `kapak.py <genis.png> <dikey.png>`.
Betikler çalışma klasörünü ilk değişken olarak alır. 1920×1080, 110 örnek: M1'de yaklaşık 4 dakika. Ürün `urun` boş nesnesine bağlı; sahne değişince yeniden kullanılabilir.
