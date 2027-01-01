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
verirse (`--yeniden`, istem düzeltildi) yeniden üret: blog/gece-lambasi-olarak-isikli-teraryum, kullanim/ahsap-dekoratif-abajur,
kullanim/isikli-bitki-saksisi-sukulent ve galeri'de eski adı sahne-{balkon-bitkili,mutfak-tezgahi,restoran-masasi,toplanti-odasi,bahce-masasi} olanlar (yeni adları .htaccess'te).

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
Hosting güncel (2026-12-30 21:08): demo ile aynı, commit 85a17b3 (canlıda birebir doğrulandı; tanıtım dili + çerez izni dahil); sonraki yüklemede fark tabanı bu commit (ig/, _seo/, _kaynak/, *.md yüklenmez). Önce assets, sonra sayfalar, en son .htaccess.
Zip'te .htaccess varsa onu en son aç. Google bildirimleri Hakan Aydemir'in Chrome profilinden yapılır (kullanıcı kararı); günde ~10 dizine ekleme isteği kotası var.
Dizine ekleme istendi (2026-12-29): akvaryum-dekorasyonu, akvaryum-olustur, blog/eryaman-, sincan-, yenimahalle-, batikent-akvaryum. blog/3-renk-abajur zaten dizinde. Bekleyen yok. blog/yilbasi-kosesi-salon-susleme da istendi (2026-12-29, sitemap yeniden gönderildi).
Görsel adları anahtar kelimeli (Google Görseller): yeni görsele de böyle ad ver, ad değiştirirsen .htaccess'e 301 ekle. sitemap.xml görselleri de listeler (seo.py sayfa_gorselleri).
Hız (2026-12-26): seo.py `hizlandir` Poppins'i assets/font'tan yükler, kapak görseline öncelik ve srcset verir. 800px'ten geniş her yeni görselin yanına <ad>-640.webp koy. Görseller tarayıcıda 30 gün saklanır: canlıdaki görseli değiştirirken yeni ad ver + 301.
Bitki/balık fotoğrafları .webp.
Blog SEO: yazıya "guncel" + "ilgili" alanı eklenirse seo.py içindekiler, h3 sorular, FAQPage şeması ve kendi og:image'ını üretir; govde başına <div class="ozet"> kısa cevap koy.
Google Tag Manager GTM-PR932KHM yalnız çerez izni verilince ve yalnız tankled.com.tr'de yüklenir (bkz. 10; GA4 etiketi GTM içinden yönetilir).
Kullanıcı kararı: bu semtlerde yerinde kurulum yapılıyor (sitede "teslimat" yazma, bkz. 10).

### 5. Özel Betta Serisi stok kartı (2026-11-05)
Ana sayfada "Özel Betta Serisi" kartı; tıklayınca stok penceresi (index.html içinde `const OZEL = [...]`).
Stokta 13 model: BT-NN = ~/Desktop/b1/btN (N=1..13). Stok penceresinde YALNIZ gerçek fotoğraflar (kullanıcı kararı). Satılan model silinmez: index.html OZEL listesinde koda "satildi": true eklenir, "SAHİBİNİ BULDU" mührü (MUHUR svg) çıkar (kullanıcı kararı 2026-12-30; önceki: SOLD OUT). BT-01 satıldı. BT-03 satıldı (2026-12-29).
Betta Serisi (çam) kalmadı (2026-12-25): kartta "SAHİBİNİ BULDU" mührü + "talebe göre, adetli üretim" notu; betta-akvaryumu sayfasında da yazar. Asgari adet belirtilmedi, uydurma.
assets/ozel/btN/ozel-ahsap-betta-akvaryumu-btN-XX.webp (büyük) ve assets/ozel/btN/k/ (küçük, aynı ad). Kart slaytında 5 Gemini sahnesi (assets/ozel/ahsap-betta-akvaryumu-*.webp).
Fotoğraflar eğimi düzeltilmiş; yedek: ../yedekler/ozel-betta-bt1-bt13-2026-11-05.zip.

Ana sayfa "En sevilenler" kartları: kartta yalnız fotoğraf + başlık + "Detaylar" butonu görünür; tanıtım, stok notu, özellikler ve WhatsApp bağlantısı <details class="detay"> içinde (kullanıcı isteği 2026-12-29). Özel Betta kartında ayrıca "Model seçin" butonu stok penceresini açar.

### 6. Günlük Instagram blog gönderisi (2026-12-26)
../tankled-otomasyon botu her gün 18:00-20:50 arası rastgele saatte bir blog görselini tankled.akvaryum'da paylaşır (görsel üretmez).
Metinler: ../tankled-otomasyon/icerik/blog_gonderileri.yaml; görseller: ig/blog/<slug>.jpg (araclar/blog_gorselleri.py yapar, SİLME).
Hikaye: gönderiden 3–8 dk sonra gönderi hikayede kart olarak görünür (profil adı + fotoğraf); yazı olarak YALNIZ "Gönderinin tamamı profilimizde" yazar, alıntı/not ekleme (kullanıcı kararı 2026-12-29). Görseller ig/hikaye/<slug>.jpg (araclar/hikaye_gorselleri.py yapar, SİLME). Instagram API'si dokunulabilir gönderi çıkartması eklemez; o yalnız uygulamadan elle yapılır. Kapatma: HIKAYE_GUNLUK=0.
Belli saatte tek seferlik gönderi: yaml kaydına zaman: "YYYY-AA-GG SS:DD" yaz (günlük gönderiden ayrı, en çok 5 saat gecikir). Görseli düzeltilen gönderiyi yeniden paylaşmak için aynı kayda surum: 2 (sonra 3…) ekleyip zamanı değiştir. İsteğe bağlı alanlar: gorsel (kapak yerine başka görsel), not.
Yeni blog yazınca listeye ekle, iki betiği sırayla çalıştır (blog_gorselleri, hikaye_gorselleri), ig/'i push et, `./yerel/kur.sh`. Yeni görsel yalnız kullanıcı isteyince üretilir; ücretsiz sahne: `_kaynak/blender/yilbasi-salonu/` (gerçek BT-07 dokulu 3D salon, geniş ve dikey kamera).

### 7. Dekorasyon ürün sayfası (2026-12-28)
akvaryum-dekorasyonu/ : mini ürün kartları. Kaynak `_seo/dekorasyon.py` → URUNLER; yeni ürün = listeye kayıt + assets/dekorasyon/<ad>.webp ve <ad>-640.webp (ilk fotoğrafa ayrıca <ad>-320.webp, ana sayfa mini kartı için), sonra seo.py.
Ana sayfada "En sevilenler" altındaki mini dekorasyon kartlarını (<!-- DEKOR --> bloğu) seo.py üretir; satılan ürün orada çıkmaz, kart dekorasyon sayfasında ürün penceresini açar (kullanıcı isteği 2026-12-29).
Kullanıcı kararları (plastik kütük için): akvaryum + teraryumda kullanılır, isteğe göre farklı ölçüde üretilir, fiyat yok (WhatsApp), önce demo. Kayalık ve kök için aynı bilgiler varsayıldı; kullanıcı onayı bekleniyor. Plastik çerçeveli teraryum: 4 mm cam (kullanıcı bilgisi), ölçüleri bilinmiyor. Minyatür sera: 30 cm uzunluk, 25 cm yükseklik, pleksiglas (kullanıcı metni; hazır bir model açıklamasından, tasarım lisansı soruldu). Kök totem: ölçü bilinmiyor, "plastik" fotoğraftan varsayıldı. Plastik ağaç: malzeme, kullanım ve ölçü kullanıcıdan teyit bekliyor (akvaryum yazılmadı). Plastik kayalar: farklı ölçü ve kombinasyonlarda (kullanıcı bilgisi); akvaryumda kullanım teyit bekliyor; asker figürlü kare bilerek kırpıldı.
Minik Vaha / oluklu üçlü saksı seti (2027-01-01): malzeme, ölçü ve bitkilerin sete dahil olup olmadığı kullanıcıdan bekleniyor; "malzeme" alanı bilerek boş. Demo'da, canlıya alınmadı.
Yeşil Kuytu / iki renkli oluklu saksı (2027-01-01): malzeme, ölçü, tek mi takım mı olduğu kullanıcıdan bekleniyor. Demo'da, canlıya alınmadı.
Başlıklar: her ürünün iki kelimelik marka ismi ("isim": Orman Sığınağı, Cam Vadi…) + altında ne olduğu ("ad"); yeni üründe de böyle (kullanıcı isteği 2026-12-29).
Canlıda (2026-12-29); site haritası Google'a yeniden gönderildi.

### 8. Lighthouse (2026-12-29)
50 sayfanın hepsi tarandı ve düzeltildi. Bozmamak için: küçük yazı kontrastı en az 4,5:1 olsun (--green #52704f, --muted #5f6a58, --sand-deep #7a683b; yeşil üstünde --sand-pale / --on-green-muted), WhatsApp yeşili üstünde koyu yazı; her sayfada tek <main>, başlıklar sırayla (h2→h3), metin içi bağlantı altı çizili.
3D sayfası: yeni .glb eklenince seo.py çalıştır (YUKLU_MODELLER listesini doldurur). 3D sahne hazirla() bitene kadar çizilmez; compileAsync KULLANMA (sahne yenilenirse hata verir).
Yazı tipi: 'Poppins Yedek' (Arial ölçekli) kaymayı önler; seo.py ekler. .htaccess güvenlik başlıkları yalnız canlı hosting'de çalışır; yükledikten sonra kontrol et.

### 9. 3D "Akvaryumunuzu Oluşturun" (2026-12-29)
Balık, dekor, taş ve kökler Blender betikleriyle üretilir (`_kaynak/blender/BENIOKU.md`: yeni tür/ürün ekleme adımları orada); modeller `assets/modeller/sahne/`, sahne `assets/akvaryum-3d.js`.
9 balık: beta, neon, lepistes, koridoras + Japon, melek, kılıçkuyruk, sarı prenses, vatoz (kullanıcı isteği). Bakım değerleri `BALIKLAR`, birlikte olmayacaklar sayfadaki `UYUMSUZ`.
4. adımda "Tankled dekor ürünleri" grubu var (6 ürün; teraryum ve sera kap olduğu için yok). Suda kullanımı onaysız ürünler için "ürün sayfasına bakın ya da bize yazın" notu durur; akvaryum vaadi ekleme.
Yayındaki model değişirse `?v=1` sayısını artır. Cam özel gölgelendirici, ton eşleme Neutral; MeshPhysical cam ve compileAsync KULLANMA (yavaş/hatalı).

### 10. Tanıtım dili ve çerez izni (2026-12-30, kullanıcı kararları)
Site satış sitesi gibi görünmeyecek: sipariş, satış/satın al, satıldı, SOLD OUT, stok, kargo, teslimat, müşteri, sepet, ödeme sözcüklerini KULLANMA. Yerine: "bilgi almak için WhatsApp'tan yazın", "atölyemizde", "sahibini buldu", "talebe göre üretim". "Akvaryum fiyatları" blog yazısı genel rehber olarak kalır. Şemada Store/Offer yok (LocalBusiness). Instagram ve dekorasyon metinleri de bu dilde.
Çerez: `assets/cerez.js` (izin kartı + ölçüm; değişince seo.py CEREZ_SURUM artır), sayfa `cerezler/` (`_seo/cerez.py`). "Kabul et" denmeden Google hiç yüklenmez; reklam izinleri hep kapalı; alt bilgideki "Çerez tercihleri" (data-cerez) kartı yeniden açar. Kabul/Reddet düğmeleri eşit görünmeli (KVKK).
Ölçülen tıklamalar (GA4 → Etkinlikler, content_id = ürün/konu): whatsapp_tikla, urun_incele, telefon_tikla, eposta_tikla, instagram_tikla. GTM'de ek etiket gerekmez.
GA4: Hakan'ın Chrome'unda, hesap 417004525 / mülk "tankled" 565378020 (G-65M13J9LPY). Aynı adlı 417120583 hesabı BOŞ, ona bakma.

## Bilinen işletme bilgileri (değiştirme, her yerde birebir aynı olmalı)
- Atölye: Ostim OSB, 100. Yıl Blv., 06374 Yenimahalle/Ankara (Google profiliyle aynı) · Pzt–Cmt 10:00–16:00, Pazar kapalı · Tel: +90 531 217 2006 · tankledaquarium@gmail.com
- Betta Serisi (doğal çam ahşap), Özel Betta Serisi (Endonezya ithal ağaç), Nano Serisi. SİTEDE FİYAT YAZILMAZ (kullanıcı kararı 2026-10-28): "Bilgi almak için WhatsApp'tan yazın" denir; yapısal veride de fiyat yok
- Türkiye'nin 81 iline ve yurt dışına gönderim yapılır; sitede kargo/teslimat diye YAZILMAZ ("Türkiye'nin her yerinden bilgi alabilirsiniz")
- Ürünler akvaryum, teraryum, abajur ve bitki saksısı olarak kullanılabilir
