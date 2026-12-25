# Tankled sitesi: Claude için notlar

Statik site (GitHub Pages, `main` dalı). SEO etiketleri, blog, hizmet sayfaları ve site haritası
`_seo/seo.py` ile üretilir; içerik `_seo/blog.py` (blog) ve `_seo/sayfalar.py` (hizmet/hakkımızda/iletişim,
işletme bilgileri) içindedir. Üretilen HTML'i elle düzenleme; kaynağı düzenleyip `python3 -B _seo/seo.py` çalıştır.
Ayrıntılar: `_seo/SEO-REHBERI.md`, `_kaynak/gorsel/BENIOKU.md`.

## YAPILACAKLAR (Mac'te proje çekildiğinde sırayla yap)

Kullanıcı "projeyi çek" dediğinde önce `git pull`, sonra aşağıdaki açık maddeleri kullanıcıya hatırlat
ve onayını alarak yap. Biten maddeyi bu listeden sil ve commit et.

### 1. Gemini görselleri — TAMAMLANDI (2026-10-28)
Tüm blog kapakları, kullanım kartları ve galeri sahneleri üretildi (son 16'sı 1K, 1024×768).
Kullanıcı kararları: "yapay zekâ ile üretilmiştir" notu EKLENMEZ; maliyet için 1K yeterli; üretmeden önce
adet/konu tablosu sunup onay al. Açık karar: şu 8 görselde istem hatasıyla üst üste fincan var, kullanıcı onay
verirse (`--yeniden`, istem düzeltildi) yeniden üret: blog/gece-lambasi-olarak-isikli-teraryum, kullanim/abajur,
kullanim/bitki-saksisi, galeri/sahne-{balkon-bitkili,mutfak-tezgahi,restoran-masasi,toplanti-odasi,bahce-masasi}.

### 2. Kullanıcıdan gelecek gerçek fotoğrafları yerleştir
Hakkımızda ve Betta sayfalarında "Fotoğraf eklenecek" kutuları var (`_seo/sayfalar.py` → `foto_yer`).
Kutulardaki HTML yorumunda önerilen dosya adı yazıyor (ör. `assets/hakkimizda/tankled-atolye-ostim-ankara.webp`).
Fotoğraflar gelince WebP'ye çevir, bu adlarla kaydet ve kutuların yerine gerçek görselleri koy.

### 3. Kullanıcıdan beklenen bilgiler (gelince `_seo/sayfalar.py` → `ISLETME` / `YORUMLAR`)
- Gerçek müşteri yorumları (izinli; uydurma yorum ekleme)
- Endonezya'dan gelen özel seri ağacının adı (tik mi?) ve "tik yağı ile korumalı" bilgisinin doğruluğu

### 4. Hosting (tankled.com.tr) — YAYINDA (2026-10-29)
Güzel Hosting DirectAdmin; Let's Encrypt SSL otomatik (wildcard, kendini yeniler). Kural: geliştirmeler önce
GitHub demo sitesine; kullanıcı söyleyince hosting'e yüklenir: dosya yöneticisinde public_html'e <10 MB zip
parçaları yükle, "Merge and overwrite" ile aç, zip'leri sil. DirectAdmin'e müşteri panelinden "Tek Tıkla Giriş"
(guzel.net.tr clientarea productdetails id=389417); oturum düşerse kullanıcı müşteri paneline kendisi girer.
Google Search Console: alan adı mülkü sc-domain:tankled.com.tr doğrulandı (DNS TXT google-site-verification,
DirectAdmin DNS'te; SİLME), sitemap.xml gönderildi, ana sayfa için dizine ekleme istendi (2026-10-29).
Hosting güncel (2026-10-29, SEO anahtar kelime güncellemesi dahil).
Hosting güncel (2026-11-21): son yükleme GTM-PR932KHM dahil.
Hosting güncel (2026-12-25): demo ile aynı, commit f46dc47; sonraki yüklemede fark tabanı bu commit.
Blog SEO: yazıya "guncel" + "ilgili" alanı eklenirse seo.py içindekiler, h3 sorular, FAQPage şeması ve kendi og:image'ını üretir; govde başına <div class="ozet"> kısa cevap koy.
Google Tag Manager GTM-PR932KHM tüm sayfalarda (_seo/seo.py gtm_isle ekler; GA4 etiketi GTM içinden yönetilir).
Kullanıcı kararı: bu semtlere eve teslimat + yerinde kurulum yapılıyor.

### 5. Özel Betta Serisi stok kartı (2026-11-05)
Ana sayfada "Özel Betta Serisi" kartı; tıklayınca stok penceresi (index.html içinde `const OZEL = [...]`).
Stokta 13 model: BT-NN = ~/Desktop/b1/btN (N=1..13). Stok penceresinde YALNIZ gerçek fotoğraflar (kullanıcı kararı). Satılan model silinmez: index.html OZEL listesinde koda "satildi": true eklenir, "SOLD OUT" mührü (MUHUR svg) çıkar (kullanıcı kararı 2026-12-24). BT-01 satıldı.
Betta Serisi (çam) stokta tükendi (2026-12-25): kartta SOLD OUT mührü + "özel siparişle, adetli üretim" notu; betta-akvaryumu sayfasında da yazar. Asgari adet belirtilmedi, uydurma.
assets/ozel/btN/*.webp (büyük) ve assets/ozel/btN/k/ (küçük). Kart slaytında 5 Gemini sahnesi (assets/ozel/bt1,3,5,7,9.webp).
Fotoğraflar eğimi düzeltilmiş; yedek: ../yedekler/ozel-betta-bt1-bt13-2026-11-05.zip.

## Bilinen işletme bilgileri (değiştirme, her yerde birebir aynı olmalı)
- Atölye: Ostim OSB, 100. Yıl Blv., 06374 Yenimahalle/Ankara (Google profiliyle aynı) · Pzt–Cmt 10:00–16:00, Pazar kapalı · Tel: +90 531 217 2006 · tankledaquarium@gmail.com
- Betta Serisi (doğal çam ahşap), Özel Betta Serisi (Endonezya ithal ağaç), Nano Serisi. SİTEDE FİYAT YAZILMAZ (kullanıcı kararı 2026-10-28): "Sipariş için WhatsApp'tan ulaşın" denir; yapısal veride de fiyat yok
- Türkiye'nin 81 iline ve yurt dışına kargo
- Ürünler akvaryum, teraryum, abajur ve bitki saksısı olarak kullanılabilir
