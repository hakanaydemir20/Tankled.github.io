"""Tankled blog yazilari: icerik burada, sayfalar blog/ altina uretilir.

Yeni yazi eklemek icin YAZILAR listesine bir sozluk ekleyip calistirin:
    python3 _seo/seo.py
(seo.py once bu dosyayla blog sayfalarini uretir, sonra SEO etiketlerini ve site haritasini yazar.)
"""

import re
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

BLOG_BASLIK = "Akvaryum Blogu: Ankara'dan Rehberler ve Fikirler | Tankled"
BLOG_ACIKLAMA = ("Mobilyalı akvaryum, betta ve nano akvaryum kurulumu, bakım ipuçları ve Ankara'da akvaryum "
                 "seçimi üzerine Tankled atölyesinden rehber yazıları.")

YAZILAR = [
    {
        "slug": "teraryum-nasil-yapilir",
        "baslik": "Teraryum Nasıl Yapılır? Adım Adım Kapalı Teraryum | Tankled",
        "h1": "Teraryum nasıl yapılır? Adım adım kapalı teraryum rehberi",
        "aciklama": "Kapalı teraryum nasıl yapılır? Drenaj katmanı, aktif karbon, toprak, bitki seçimi ve nem "
                    "dengesiyle evde kendi kendine yaşayan bir teraryum kurun.",
        "tarih": "2026-10-27",
        "gorsel": "assets/orman-temali-nano-teraryum.webp", "gorsel_g": 1195, "gorsel_y": 1600,
        "gorsel_alt": "Ahşap gövdeli kapalı teraryum, orman zemini ve yosunlar",
        "etiketler": ["teraryum nasıl yapılır", "kapalı teraryum", "teraryum yapımı"],
        "govde": """
<p><strong>Teraryum</strong>, camla çevrili küçük bir bahçedir. Kapalı bir teraryumda bitkilerin terlediği su camda yoğuşur ve yeniden toprağa döner; böylece neredeyse hiç sulama gerektirmeyen, kendi kendine yaşayan bir mini ekosistem oluşur. Bu rehberde <strong>teraryum nasıl yapılır</strong> sorusunu adım adım cevaplıyoruz.</p>

<h2>Gerekenler</h2>
<ul>
  <li>Kapaklı cam hazne (Tankled ürünlerinde sürgülü buhar kapağı bu iş için idealdir)</li>
  <li>Drenaj katmanı: kil topu, ponza ya da ince çakıl</li>
  <li>Aktif karbon (koku ve küf oluşumunu azaltır)</li>
  <li>Ayırıcı katman: tül, file ya da kuru yosun</li>
  <li>Teraryum toprağı: torf, hindistan cevizi lifi ve perlit karışımı</li>
  <li>Nem seven küçük bitkiler, yosun, taş ve kökler</li>
</ul>

<h2>1. Drenaj katmanını oluşturun</h2>
<p>Cam haznenin drenaj deliği olmadığı için fazla su dipte birikir. Tabana 2–3 cm kil topu ya da çakıl sererek bu suyun toprağa geri çıkmasını ve kökleri çürütmesini önleyin.</p>

<h2>2. Aktif karbon ve ayırıcı</h2>
<p>Drenajın üzerine ince bir kat aktif karbon serpin. Ardından toprağın drenaja karışmasını engellemek için bir tül ya da kuru yosun katmanı yerleştirin.</p>

<h2>3. Toprak ve yerleşim</h2>
<p>4–6 cm teraryum toprağını arkası yüksek, önü alçak olacak şekilde eğimli serin. Önce taş ve kökleri yerleştirip "manzarayı" kurun, ardından bitkileri büyükten küçüğe doğru dikin.</p>

<h2>4. Bitki seçimi</h2>
<p>Kapalı teraryum için yavaş büyüyen ve yüksek nemi seven bitkiler seçin: fittonia, peperomia prostrata, pilea, selaginella, küçük eğrelti türleri ve yosunlar. Ayrıntılar için <a href="../teraryum-bitkileri-ve-bakimi/">teraryum bitkileri ve bakımı</a> yazımıza ve <a href="../../bitkiler/">bitkiler rehberimize</a> bakın.</p>

<h2>5. İlk sulama ve nem dengesi</h2>
<p>Toprağı bir püskürtücüyle nemlendirin; su dibe göllenmemeli. Kapağı kapatın ve ilk günlerde camı gözlemleyin: Sabahları hafif buğu normaldir. Cam sürekli damlalarla kaplıysa kapağı birkaç saat aralayın; hiç buğu yoksa biraz su püskürtün.</p>

<h2>6. Işık</h2>
<p>Teraryumu doğrudan güneşe koymayın; cam, içeriyi hızla ısıtır. Dolaylı gün ışığı ya da günde 6–8 saat LED ışık yeterlidir. Tankled gövdelerindeki 6500K ışık tonu bitkiler için, 3000K tonu ise akşamları dekoratif bir <a href="../dekoratif-abajur-fikirleri/">abajur</a> etkisi için tasarlandı.</p>

<p>Hazır, ahşap gövdeli ve ışıklı bir teraryum arıyorsanız <a href="../../teraryum/">teraryum sayfamıza</a> göz atın. Tankled ürünleri akvaryum, teraryum, abajur ve <a href="../isikli-bitki-saksisi/">bitki saksısı</a> olarak kullanılabilir.</p>
<p>Yılbaşı için hediyelik bir teraryum yapmak isterseniz <a href="../yilbasi-hediyesi-onerisi/">yılbaşı hediyesi önerileri</a> yazımızda adımları bulabilirsiniz.</p>
""",
    },
    {
        "slug": "teraryum-bitkileri-ve-bakimi",
        "baslik": "Teraryum Bitkileri ve Teraryum Bakımı Rehberi | Tankled",
        "h1": "Teraryum bitkileri ve teraryum bakımı: en kolay türler",
        "aciklama": "Teraryum bitkileri hangileri? Kapalı ve açık teraryum için en uygun bitkiler, teraryum bakımı, "
                    "sulama, ışık, küf ve buğu sorunlarına çözümler.",
        "tarih": "2026-10-27",
        "gorsel": "assets/ahsap-paludaryum-kaya-ve-kok-dekorlu.webp", "gorsel_g": 1195, "gorsel_y": 1600,
        "gorsel_alt": "Yosun ve tropikal bitkilerle dolu teraryum",
        "etiketler": ["teraryum bitkileri", "teraryum bakımı", "sukulent teraryum"],
        "govde": """
<p>Bir teraryumun uzun ömürlü olması, büyük ölçüde doğru <strong>teraryum bitkileri</strong>ni seçmeye bağlıdır. Kapalı ve açık teraryumlar çok farklı ortamlardır; birinde mutlu olan bitki diğerinde çabucak çürüyebilir. İşte iki tür için de en kolay bitkiler ve pratik <strong>teraryum bakımı</strong> ipuçları.</p>

<h2>Kapalı (nemli) teraryum bitkileri</h2>
<ul>
  <li><strong>Fittonia (sinir otu):</strong> Renkli damarlı yapraklarıyla teraryumların yıldızı; nemi çok sever.</li>
  <li><strong>Selaginella:</strong> Yumuşak, eğrelti benzeri dokusuyla doğal bir orman zemini görüntüsü verir.</li>
  <li><strong>Peperomia prostrata ve pilea:</strong> Küçük yapraklı, yavaş büyüyen türlerdir.</li>
  <li><strong>Küçük eğreltiler (ör. pteris):</strong> Arka plana yükseklik katar.</li>
  <li><strong>Yosunlar:</strong> Zemini kaplar, nemi dengeler.</li>
</ul>

<h2>Açık (kuru) teraryum bitkileri</h2>
<ul>
  <li><strong>Sukulentler:</strong> Echeveria, haworthia, sedum gibi türler; düşük nem ve bol ışık ister.</li>
  <li><strong>Kaktüsler:</strong> Kumlu, hızlı süzülen toprak ve iyi havalandırma gerekir.</li>
  <li><strong>Tillandsia (hava bitkisi):</strong> Toprak istemez; haftada bir püskürtme ya da kısa süreli suya batırma yeterlidir.</li>
</ul>
<p>Sukulent ve kaktüsleri kapalı teraryuma koymayın: yüksek nem köklerini çürütür. Bunlar için kapağı açık tutun ya da ürünü <a href="../isikli-bitki-saksisi/">ışıklı bitki saksısı</a> olarak kullanın.</p>

<h2>Teraryum bakımı</h2>
<ul>
  <li><strong>Sulama:</strong> Kapalı teraryumda aylarca sulama gerekmeyebilir; toprak kuruyunca hafifçe püskürtün. Açık teraryumda sukulentleri toprak tamamen kuruyunca sulayın.</li>
  <li><strong>Buğu:</strong> Camın sürekli buğulu olması fazla nemin işaretidir; kapağı birkaç saat aralayın.</li>
  <li><strong>Küf:</strong> Beyaz pamuksu küf görürseniz o kısmı alın ve havalandırmayı artırın. Aktif karbon katmanı küf riskini azaltır.</li>
  <li><strong>Budama:</strong> Cama değen ya da hızla uzayan dalları kesin; çürüyen yaprakları hemen çıkarın.</li>
  <li><strong>Işık:</strong> Doğrudan güneş yerine dolaylı ışık ya da LED kullanın.</li>
</ul>

<p>Kendi teraryumunuzu kurmak için <a href="../teraryum-nasil-yapilir/">teraryum nasıl yapılır</a> rehberimizi okuyun; uygun bitkileri <a href="../../bitkiler/">bitkiler rehberimizde</a> "teraryum ve paludaryum" filtresiyle bulun. Ahşap gövdeli, ışıklı teraryumlarımızı <a href="../../teraryum/">teraryum sayfamızda</a> inceleyebilirsiniz.</p>
""",
    },
    {
        "slug": "dekoratif-abajur-fikirleri",
        "baslik": "Dekoratif Abajur Fikirleri: Ahşap ve Işıklı Abajur | Tankled",
        "h1": "Dekoratif abajur fikirleri: içinde yaşam olan ahşap abajur",
        "aciklama": "Salon ve yatak odası için dekoratif abajur fikirleri: ahşap abajur, sıcak ışık tonu seçimi ve "
                    "içinde bitki ya da akvaryum olan yaşayan abajur tasarımı.",
        "tarih": "2026-10-27",
        "gorsel": "assets/galeri/ahsap-akvaryum-3000k-sicak-isik.jpg", "gorsel_g": 750, "gorsel_y": 1000,
        "gorsel_alt": "3000K sıcak ışıkta ahşap gövdeli dekoratif abajur",
        "etiketler": ["dekoratif abajur", "ahşap abajur", "abajur modelleri"],
        "govde": """
<p>Bir <strong>abajur</strong>, odanın havasını tavan lambasından çok daha fazla belirler. Doğru yerde, doğru tonda bir abajur; salonu sıcak bir sohbet köşesine, yatak odasını dinlendirici bir sığınağa dönüştürür. Bu yazıda <strong>dekoratif abajur</strong> seçerken dikkat etmeniz gerekenleri ve sıradan bir lambadan çok daha fazlasını sunan "yaşayan abajur" fikrini anlatıyoruz.</p>

<h2>1. Işık tonu: Kelvin değerine bakın</h2>
<ul>
  <li><strong>2700–3000K (sıcak beyaz):</strong> Abajurlar için ideal; mum ışığına yakın, dinlendirici.</li>
  <li><strong>4000–4500K (nötr beyaz):</strong> Okuma ve çalışma köşeleri için.</li>
  <li><strong>6500K (gün ışığı):</strong> Bitkiler için faydalı, ancak akşam saatlerinde soğuk ve uyarıcıdır.</li>
</ul>
<p>Birden fazla ton sunan bir abajur, gün içinde farklı ihtiyaçlara uyum sağlar. Tonların farkını <a href="../3-renk-abajur/">3 renk abajur</a> yazımızda anlattık.</p>

<h2>2. Malzeme: ahşap abajurun sıcaklığı</h2>
<p><strong>Ahşap abajur</strong>, metal ya da plastiğe göre çok daha sıcak bir görünüm verir ve doğal tonlu mobilyalarla kolayca uyum sağlar. Her ahşabın damar deseni farklı olduğu için iki ahşap abajur birbirinin aynısı olmaz; bu da onu seri üretim bir lambadan ayırır.</p>

<h2>3. Yaşayan abajur: içinde doğa olan ışık</h2>
<p>Tankled ürünleri, ahşap gövde ve cam hazneyi üç ışık tonlu LED ile birleştirir. İçine bitki, yosun ya da bir betta balığı koyduğunuzda abajur, ışığıyla birlikte içindeki mini doğayı da sergiler. 3000K sıcak ışıkta akşamları dekoratif bir abajur, 6500K'de gündüz bitkiler için büyüme ışığı olarak çalışır. Aynı ürünü <a href="../../betta-akvaryumu/">akvaryum</a>, <a href="../../teraryum/">teraryum</a> ya da <a href="../isikli-bitki-saksisi/">bitki saksısı</a> olarak da kullanabilirsiniz.</p>

<h2>4. Abajur nereye konur?</h2>
<ul>
  <li><strong>Salon:</strong> Koltuk yanındaki sehpa ya da konsol; göz hizasının biraz altında.</li>
  <li><strong>Yatak odası:</strong> Komodin üzerinde, yatağa göre yumuşak ve dolaylı ışık.</li>
  <li><strong>Çalışma odası:</strong> Masanın köşesinde, ekrana yansımayacak açıda.</li>
  <li><strong>Antre:</strong> Eve girerken karşılayan sıcak bir ışık noktası.</li>
</ul>

<h2>5. Hediye olarak abajur</h2>
<p>El yapımı, ahşap ve içinde yaşam olan bir abajur; ev hediyesi, yeni iş yeri ya da doğum günü için akılda kalıcı bir seçimdir. Yatak odasında kullanımı için <a href="../gece-lambasi-olarak-isikli-teraryum/">gece lambası olarak ışıklı teraryum</a> yazımıza bakın.</p>
<p>Hediye arıyorsanız kime ne alınacağını <a href="../yilbasi-hediyesi-onerisi/">yılbaşı hediyesi önerileri</a> rehberimizde topladık. Evi süslüyorsanız <a href="../yilbasi-dekorasyonu-fikirleri/">yılbaşı dekorasyonu fikirleri</a> yazımızda ışığın nasıl kullanılacağını anlattık.</p>
""",
    },
    {
        "slug": "gece-lambasi-olarak-isikli-teraryum",
        "baslik": "Gece Lambası Fikirleri: Işıklı Teraryum Lamba | Tankled",
        "h1": "Gece lambası fikirleri: yatak odası için ışıklı teraryum lamba",
        "aciklama": "Yatak odası ve çocuk odası için dekoratif gece lambası fikirleri: sıcak ışıklı teraryum lamba, "
                    "ahşap gece lambası ve uykuya uygun ışık tonu seçimi.",
        "tarih": "2026-10-27",
        "gorsel": "assets/galeri/ahsap-akvaryum-3000k-sicak-isik.jpg", "gorsel_g": 750, "gorsel_y": 1000,
        "gorsel_alt": "Sıcak ışıklı teraryum lamba yatak odasında gece lambası olarak",
        "etiketler": ["gece lambası", "dekoratif gece lambası", "teraryum lamba"],
        "govde": """
<p>İyi bir <strong>gece lambası</strong>, karanlıkta yolunuzu bulmanızı sağlarken uykunuzu bölmeyecek kadar yumuşak olmalıdır. Sıradan bir priz lambası bu işi görür; ama yatak odasının dekorasyonuna hiçbir şey katmaz. İçinde bitkilerin ya da yosunların olduğu, ahşap gövdeli ışıklı bir <strong>teraryum lamba</strong> ise hem gece lambası hem de odanın en dikkat çeken objesi olabilir.</p>

<h2>Uyku için doğru ışık tonu</h2>
<p>Akşam saatlerinde mavi ağırlıklı soğuk ışık uyanıklığı artırabilir. Bu yüzden gece lambası olarak <strong>3000K ve altı sıcak beyaz</strong> tonları tercih edin ve ışığı doğrudan göze değil, çevreye yayılacak şekilde konumlandırın. Tankled ürünlerindeki 3000K ton, tam da bu kullanım için tasarlandı. Diğer tonlar için <a href="../3-renk-abajur/">3 renk lamba rehberimize</a> bakın.</p>

<h2>Neden ışıklı teraryum?</h2>
<ul>
  <li><strong>Yumuşak ve dolaylı ışık:</strong> Işık bitkilerin ve camın arasından süzülerek yayılır.</li>
  <li><strong>Yaşayan dekor:</strong> İçindeki yosun ve bitkiler her gün biraz değişir; odaya canlılık katar.</li>
  <li><strong>Sessiz:</strong> Filtre ya da motor yoktur; yatak odası için idealdir.</li>
  <li><strong>Az bakım:</strong> Kapalı teraryum aylarca sulama istemeyebilir. Kurulum için <a href="../teraryum-nasil-yapilir/">teraryum nasıl yapılır</a> rehberimize bakın.</li>
</ul>

<h2>Çocuk odasında gece lambası</h2>
<p>Çocuk odasında gece lambası olarak ışıklı teraryum kullanacaksanız ürünü çocuğun ulaşamayacağı bir rafa koyun ve kabloyu sabitleyin. İçine dikenli ya da zehirli olabilecek bitkiler yerine fittonia, pilea ve yosun gibi zararsız türleri seçin. Bitkilerin büyüdüğünü izlemek çocuklar için doğayı tanımanın keyifli bir yoludur.</p>

<h2>Gündüz bitki ışığı, gece abajur</h2>
<p>Üç ışık tonlu bir teraryum lamba gündüz 6500K ile bitkilerin büyümesini destekler, akşam 4500K ile okuma ışığı, gece 3000K ile gece lambası olur. Böylece tek bir ürün, gün boyu farklı görevler üstlenir. Diğer kullanım fikirleri için <a href="../dekoratif-abajur-fikirleri/">dekoratif abajur fikirleri</a> ve <a href="../isikli-bitki-saksisi/">ışıklı bitki saksısı</a> yazılarımıza göz atın.</p>

<p>Tankled'ın ahşap gövdeli, ışıklı ürünlerini <a href="../../teraryum/">teraryum</a> ve <a href="../../betta-akvaryumu/">Betta Serisi</a> sayfalarımızda inceleyebilirsiniz.</p>
""",
    },
    {
        "slug": "isikli-bitki-saksisi",
        "baslik": "Işıklı Bitki Saksısı: Sukulent ve Kaktüs Saksısı | Tankled",
        "h1": "Işıklı bitki saksısı: sukulent ve kaktüs için cam saksı",
        "aciklama": "Işıklı bitki saksısı ile ışık almayan köşelerde bile sukulent ve kaktüs yetiştirin. Cam saksıda "
                    "drenaj, toprak, sulama ve LED ışık süresi rehberi.",
        "tarih": "2026-10-27",
        "gorsel": "assets/ahsap-betta-akvaryumu-bos.webp", "gorsel_g": 1086, "gorsel_y": 1448,
        "gorsel_alt": "Ahşap gövdeli ışıklı cam bitki saksısı",
        "etiketler": ["bitki saksısı", "sukulent saksısı", "ışıklı saksı"],
        "govde": """
<p>Evde bitki yetiştirmenin en büyük engeli ışıktır. Kuzeye bakan odalar, ofis masaları ve kitaplık rafları çoğu bitki için fazla karanlıktır. <strong>Işıklı bitki saksısı</strong>, kendi LED aydınlatmasıyla bu sorunu çözer ve bitkinizi pencereden bağımsız hâle getirir. Bu yazıda cam gövdeli, ışıklı bir saksıda <strong>sukulent</strong> ve kaktüs yetiştirmenin püf noktalarını anlatıyoruz.</p>

<h2>1. Drenaj: cam saksının altın kuralı</h2>
<p>Cam saksılarda drenaj deliği yoktur; fazla su dipte birikir ve kökleri çürütür. Bu yüzden tabana 2–3 cm kil topu, ponza ya da çakıl serin. Üzerine ince bir kat aktif karbon eklemek koku ve küfü önler.</p>

<h2>2. Toprak</h2>
<p>Sukulent ve kaktüsler için hızlı süzülen bir karışım kullanın: kaktüs toprağı, perlit ve ince ponza. Normal saksı toprağı suyu fazla tutar.</p>

<h2>3. Sulama</h2>
<p>Drenajsız saksıda en sık yapılan hata fazla sulamadır. Toprak tamamen kuruduktan sonra, tabana göllenmeyecek kadar az su verin; kışın sulamayı seyrekleştirin. Şüphede kaldığınızda sulamayın: sukulentler kuraklığa, çürümeden çok daha iyi dayanır.</p>

<h2>4. Işık süresi ve tonu</h2>
<p>Sukulentler bol ışık ister. Penceresiz bir köşede 6500K gün ışığı tonunda günde 8–10 saat aydınlatma, renklerin canlı kalmasını ve bitkinin ışığa doğru uzayıp şeklini bozmamasını sağlar. Akşamları 3000K tona geçerek saksıyı aynı zamanda bir <a href="../dekoratif-abajur-fikirleri/">dekoratif abajur</a> olarak kullanabilirsiniz.</p>

<h2>5. Havalandırma</h2>
<p>Sukulentler kuru havayı sever; kapalı bir cam içinde nem birikir. Kapağı açık tutun ya da sürgülü kapağı aralık bırakın. Nem seven bitkiler için ise kapağı kapatarak saksıyı bir <a href="../teraryum-nasil-yapilir/">kapalı teraryuma</a> dönüştürebilirsiniz.</p>

<h2>Bu saksıda neler yetişir?</h2>
<ul>
  <li><strong>Sukulentler:</strong> Haworthia, echeveria, sedum, crassula</li>
  <li><strong>Küçük kaktüsler:</strong> Mammillaria, gymnocalycium</li>
  <li><strong>Hava bitkileri:</strong> Tillandsia (toprak gerektirmez)</li>
  <li><strong>Gölge seven yapraklılar:</strong> Pilea, peperomia, küçük pothos çelikleri</li>
</ul>

<p>Ofis ve çalışma masası için uygun bitkiler hakkında <a href="../masa-ustu-bitki-saksisi-ofis/">masaüstü bitki saksısı</a> yazımıza bakın. Tankled ürünleri aynı zamanda <a href="../../betta-akvaryumu/">akvaryum</a> ve <a href="../../teraryum/">teraryum</a> olarak da kullanılabilir.</p>
""",
    },
    {
        "slug": "masa-ustu-bitki-saksisi-ofis",
        "baslik": "Masaüstü Bitki Saksısı: Ofis Bitkileri Rehberi | Tankled",
        "h1": "Masaüstü bitki saksısı: ofis ve çalışma masası için bitkiler",
        "aciklama": "Ofis ve çalışma masası için masaüstü bitki saksısı fikirleri: az ışıkta yaşayan ofis bitkileri, "
                    "ışıklı saksı ile bakım ve kurumsal hediye önerileri.",
        "tarih": "2026-10-27",
        "gorsel": "assets/bitkili-akvaryum-mavi-betta-baligi.webp", "gorsel_g": 1195, "gorsel_y": 1600,
        "gorsel_alt": "Çalışma masasında ahşap gövdeli ışıklı bitki saksısı",
        "etiketler": ["masaüstü bitki saksısı", "ofis bitkileri", "masa bitkisi"],
        "govde": """
<p>Çalışma masasındaki küçük bir bitki, ekran başında geçen saatleri daha yeşil ve daha sakin kılar. Ancak ofisler çoğu zaman pencereden uzak, klimalı ve az ışıklı ortamlardır; bu da pek çok bitki için zorlu bir yaşam alanı demektir. Doğru bitki ve doğru <strong>masaüstü bitki saksısı</strong> ile bu sorun kolayca aşılır.</p>

<h2>Az ışıkta yaşayan ofis bitkileri</h2>
<ul>
  <li><strong>Pothos (salon sarmaşığı):</strong> Çok dayanıklıdır, az ışıkta bile büyür.</li>
  <li><strong>Peperomia:</strong> Küçük boyu ve etli yapraklarıyla masa için idealdir.</li>
  <li><strong>Pilea:</strong> Yuvarlak yapraklarıyla modern bir görünüm verir.</li>
  <li><strong>Fittonia:</strong> Renkli yapraklıdır; nemi sevdiği için kapalı bir cam içinde en iyi hâlini alır.</li>
  <li><strong>Java yosunu ve marimo:</strong> Su içinde yaşayan, neredeyse bakım istemeyen yeşillikler.</li>
</ul>
<p>Daha fazla bitkiyi ışık ve bakım ihtiyaçlarıyla <a href="../../bitkiler/">bitkiler rehberimizde</a> bulabilirsiniz.</p>

<h2>Neden ışıklı saksı?</h2>
<p>Ofiste en büyük sorun ışık eksikliğidir. Kendi LED aydınlatması olan bir saksı, bitkinin ihtiyaç duyduğu ışığı pencereye bağlı kalmadan sağlar. Mesai bitiminde ışığı kapatmanız ya da bir zamanlayıcıya bağlamanız yeterlidir. Cam gövde ise klimanın kurutucu etkisinden bitkiyi korur ve nemi dengeler.</p>

<h2>Masaüstü saksı seçerken</h2>
<ul>
  <li><strong>Boyut:</strong> Klavye ve ekranın yanına sığacak kompakt bir ölçü (ör. 14 × 14 cm taban).</li>
  <li><strong>Su taşmasına karşı güvenlik:</strong> Drenajlı düzen ve kapalı tabanlı cam, masaya su sızmasını önler.</li>
  <li><strong>Görünüm:</strong> Ahşap gövde, ofis mobilyalarıyla doğal bir uyum sağlar.</li>
  <li><strong>Çok amaçlılık:</strong> Aynı ürün akşamları <a href="../dekoratif-abajur-fikirleri/">abajur</a>, isterseniz <a href="../../betta-akvaryumu/">betta akvaryumu</a> olarak da kullanılabilir.</li>
</ul>

<h2>Kurumsal hediye olarak bitki saksısı</h2>
<p>El yapımı, ahşap gövdeli ve içinde canlı bir bitki olan ışıklı saksı; yeni ofis açılışları, çalışanlara ve iş ortaklarına verilecek hediyeler için akılda kalıcı ve uzun ömürlü bir seçimdir. Toplu siparişler için <a href="../../iletisim/">bizimle iletişime geçebilirsiniz</a>.</p>

<p>Sukulent ve kaktüs yetiştirmenin ayrıntıları için <a href="../isikli-bitki-saksisi/">ışıklı bitki saksısı</a> rehberimizi okuyun.</p>
""",
    },
    {
        "slug": "bitkili-akvaryum-kurulumu",
        "baslik": "Bitkili Akvaryum Nasıl Kurulur? Bitki Seçimi | Tankled",
        "h1": "Bitkili akvaryum nasıl kurulur? Akvaryum bitkisi seçimi ve bakım",
        "aciklama": "Bitkili akvaryum kurulumu: zemin, ışık, gübre ve CO₂; yeni başlayanlar için en kolay akvaryum "
                    "bitkileri ve su bitkileri, yerleşim ve bakım ipuçları.",
        "tarih": "2026-10-27",
        "gorsel": "assets/bitkili-nano-akvaryum.webp", "gorsel_g": 896, "gorsel_y": 1195,
        "gorsel_alt": "Canlı akvaryum bitkileriyle kurulmuş bitkili akvaryum",
        "etiketler": ["bitkili akvaryum", "akvaryum bitkisi", "su bitkisi"],
        "govde": """
<p><strong>Bitkili akvaryum</strong>, canlı akvaryum bitkilerinin balıklar kadar önemli olduğu, doğal bir su altı bahçesidir. Bitkiler yalnızca güzel görünmez: suyu temizler, oksijen üretir, yosunla besin için rekabet eder ve balıklara saklanma alanı sağlar. Bu rehberde bitkili akvaryumun nasıl kurulacağını ve hangi <strong>akvaryum bitkisi</strong>nin size uygun olduğunu adım adım anlatıyoruz. İlk akvaryumunuzsa önce <a href="../akvaryum-nasil-kurulur/">akvaryum nasıl kurulur</a> rehberini okuyun.</p>

<h2>Low-tech mi, high-tech mi?</h2>
<ul>
  <li><strong>Low-tech bitkili akvaryum:</strong> CO₂ tüpü kullanılmaz; düşük-orta ışık ve yavaş büyüyen bitkilerle kurulur. Bakımı kolaydır, yeni başlayanlar için idealdir.</li>
  <li><strong>High-tech bitkili akvaryum:</strong> Güçlü ışık, CO₂ ve düzenli gübreleme gerektirir. Halı bitkileri ve kırmızı bitkiler gibi zor türler hızla büyür, ancak dengeyi kurmak deneyim ister.</li>
</ul>

<h2>1. Zemin: bitkilerin besin deposu</h2>
<p>Köklerinden beslenen bitkiler (cryptocoryne, kılıç otu, halı bitkileri) için besinli akvaryum toprağı en iyi seçimdir. Köklerini taşa ve köke tutturan anubias, java eğreltisi ve bucephalandra gibi bitkiler için ise zemin önemli değildir. Zemin türlerini <a href="../akvaryum-kumu-ve-zemin/">akvaryum kumu ve zemin seçimi</a> yazımızda karşılaştırdık.</p>

<h2>2. Işık</h2>
<p>Bitkiler için 6500K civarı gün ışığı tonu idealdir. Günde 6–8 saat aydınlatma yeterlidir; daha uzun süre yosun sorununa yol açar. Bir zamanlayıcı kullanmak ışık süresini sabit tutar.</p>

<h2>3. Yeni başlayanlar için en kolay akvaryum bitkileri</h2>
<ul>
  <li><strong>Anubias nana:</strong> Çok az ışıkla yaşar, taşa bağlanır, neredeyse bakım istemez.</li>
  <li><strong>Java eğreltisi:</strong> Dayanıklı, köke bağlanan bir su bitkisi.</li>
  <li><strong>Java yosunu:</strong> Taş ve köklerin üzerinde doğal bir görünüm oluşturur; karidesler sever.</li>
  <li><strong>Cryptocoryne wendtii:</strong> Zemine dikilen, yavaş büyüyen ön-orta plan bitkisi.</li>
  <li><strong>Hygrophila polysperma ve limnophila:</strong> Hızlı büyüyen sap bitkileri; yosunla en iyi rekabet edenler.</li>
  <li><strong>Salvinia ve limnobium:</strong> Yüzey (yüzen) su bitkileri; fazla besini hızla tüketir.</li>
</ul>
<p>Tüm bitkileri ışık, sıcaklık, pH ve zorluk derecesiyle <a href="../../bitkiler/">akvaryum bitkileri rehberimizde</a> filtreleyebilirsiniz.</p>

<h2>4. Yerleşim: ön, orta ve arka plan</h2>
<p>Kısa bitkileri (halı bitkileri, cryptocoryne) öne, orta boyları (anubias, bucephalandra) taş ve köklerin çevresine, uzun sap bitkilerini (vallisneria, rotala, limnophila) arkaya yerleştirin. Bu düzen derinlik hissi verir ve tüm bitkilerin ışık almasını sağlar.</p>

<h2>5. Gübre ve CO₂</h2>
<p>Low-tech akvaryumda balık atıkları ve haftalık az miktarda sıvı gübre çoğu zaman yeterlidir. Kök bitkileri için zemine kök tableti eklenebilir. CO₂ yalnızca güçlü ışık kullanılan high-tech sistemlerde gerekir. Filtre de kullanmadan ilerlemek isterseniz <a href="../filtresiz-akvaryum-walstad/">Walstad yöntemi</a> yazımıza bakın.</p>

<h2>6. İlk haftalar ve bakım</h2>
<p>Bitkiler ilk haftalarda yeni ortama alışırken bazı yaprakların erimesi normaldir. Akvaryumu bol bitkiyle başlatmak, su döngüsü sırasında yosun riskini azaltır. Düzenli budama ve haftalık su değişimi için <a href="../nano-akvaryum-bakimi/">bakım rutinimize</a> bakın; doğru filtreyi seçmek için <a href="../akvaryum-filtresi-ve-pompasi/">akvaryum filtresi ve pompası rehberimizi</a> okuyun.</p>

<p>Tankled akvaryumları, üç ışık tonlu LED aydınlatmasıyla bitkili low-tech kurulumlar için tasarlanmıştır. Ankara'daki atölyemizden bitkileri yerleştirilmiş hazır kurulum için <a href="../../iletisim/">bize ulaşın</a>.</p>
""",
    },
    {
        "slug": "akvaryum-filtresi-ve-pompasi",
        "baslik": "Akvaryum Filtresi ve Pompası Nasıl Seçilir? | Tankled",
        "h1": "Akvaryum filtresi ve akvaryum pompası nasıl seçilir?",
        "aciklama": "Akvaryum filtresi türleri (sünger, iç, askı, dış filtre), akvaryum pompası ve hava motoru farkı, "
                    "doğru debi hesabı ve filtre bakımı rehberi.",
        "tarih": "2026-10-27",
        "gorsel": "assets/aquascape-koklu-nano-akvaryum.webp", "gorsel_g": 896, "gorsel_y": 1195,
        "gorsel_alt": "Temiz ve berrak sulu akvaryum",
        "etiketler": ["akvaryum filtresi", "akvaryum pompası", "akvaryum hava motoru"],
        "govde": """
<p>Berrak ve sağlıklı bir akvaryumun kalbi <strong>akvaryum filtresi</strong>dir. Filtre yalnızca suyu görünür kirden arındırmaz; asıl görevi, balık atıklarından oluşan zehirli amonyağı ve nitriti daha zararsız nitrata çeviren faydalı bakterilere yuva olmaktır. Bu yazıda filtre türlerini, <strong>akvaryum pompası</strong> ile hava motoru arasındaki farkı ve doğru seçimi anlatıyoruz.</p>

<h2>Filtrasyonun üç türü</h2>
<ul>
  <li><strong>Mekanik:</strong> Sünger ve elyaf, yüzen partikülleri tutar.</li>
  <li><strong>Biyolojik:</strong> Seramik halka ve gözenekli malzemeler, faydalı bakterilere yaşam alanı sağlar. En önemli filtrasyon türüdür.</li>
  <li><strong>Kimyasal:</strong> Aktif karbon gibi malzemeler, renk ve koku yapan maddeleri ya da ilaç kalıntılarını temizler; sürekli gerekmez.</li>
</ul>

<h2>Akvaryum filtresi türleri</h2>
<ul>
  <li><strong>Sünger filtre:</strong> Bir hava motoruyla çalışır; ucuz, güvenli ve akıntısı zayıftır. Betta, karides ve nano akvaryumlar için idealdir.</li>
  <li><strong>İç filtre:</strong> Akvaryumun içine vantuzla yapışır; küçük ve orta akvaryumlar için pratiktir.</li>
  <li><strong>Askı (şelale) filtre:</strong> Akvaryumun kenarına asılır; bakımı kolaydır ve içeride yer kaplamaz.</li>
  <li><strong>Dış (kanister) filtre:</strong> Dolabın içinde durur; yüksek kapasiteli ve sessizdir. Büyük ve bitkili akvaryumlar için en iyi seçenektir.</li>
</ul>

<h2>Akvaryum pompası ile hava motoru arasındaki fark</h2>
<p><strong>Akvaryum pompası</strong> (su pompası) suyu hareket ettirir: filtrelerin içinde bulunur ya da akıntı oluşturmak için ayrıca kullanılır. <strong>Hava motoru</strong> ise suya hava kabarcığı verir; sünger filtreleri çalıştırır ve yüzeyi hareketlendirerek oksijen alışverişini artırır. Bitkili ve az stoklu akvaryumlarda iyi çalışan bir filtre çoğu zaman yeterlidir; kalabalık akvaryumlarda ve sıcak yaz günlerinde ek havalandırma faydalıdır.</p>

<h2>Doğru debi (saatlik akış) nasıl hesaplanır?</h2>
<p>Genel bir kural olarak filtrenin saatlik debisi, akvaryum hacminin <strong>4–6 katı</strong> olmalıdır. Örneğin 60 litrelik bir akvaryum için 240–360 litre/saat debili bir filtre uygundur. Ancak betta gibi uzun yüzgeçli balıklar ve karidesler güçlü akıntıdan hoşlanmaz; bu durumda akış ayarlı ya da sünger filtre tercih edin. Akvaryumunuzun litresini <a href="../../akvaryum-olustur/">3D tasarım aracımızla</a> hesaplayabilirsiniz.</p>

<h2>Filtre bakımı: en sık yapılan hata</h2>
<p>Filtre süngerini musluk suyuyla yıkamak, içindeki faydalı bakterileri öldürür ve akvaryumda ani amonyak yükselmesine yol açabilir. Süngeri her zaman su değişimi sırasında çektiğiniz akvaryum suyunda hafifçe sıkın. Filtre malzemesinin tamamını aynı anda değiştirmeyin; biyolojik malzemeyi yıllarca kullanabilirsiniz.</p>

<h2>Sessizlik ve yerleşim</h2>
<p>Yatak odası ve çalışma odasındaki akvaryumlar için sessiz çalışan filtre seçin. Filtrenin giriş borusuna bir ön sünger takmak, karideslerin ve yavru balıkların emilmesini önler. Diğer ekipmanların ne işe yaradığını <a href="../../malzemeler/">akvaryum malzemeleri rehberimizde</a>, zemin seçimini <a href="../akvaryum-kumu-ve-zemin/">akvaryum kumu ve zemin</a> yazımızda bulabilirsiniz.</p>
""",
    },
    {
        "slug": "akvaryum-kumu-ve-zemin",
        "baslik": "Akvaryum Kumu ve Zemin Seçimi Rehberi | Tankled",
        "h1": "Akvaryum kumu ve zemin seçimi: hangi zemin hangi akvaryuma?",
        "aciklama": "Akvaryum kumu, çakıl ve besinli akvaryum toprağı karşılaştırması: bitkili akvaryum, betta ve "
                    "karides için doğru zemin, kalınlık ve yıkama ipuçları.",
        "tarih": "2026-10-27",
        "gorsel": "assets/ahsap-nano-akvaryum-ve-teraryum-ikili.webp", "gorsel_g": 896, "gorsel_y": 1190,
        "gorsel_alt": "Kum ve taş zeminli akvaryum düzeni",
        "etiketler": ["akvaryum kumu", "akvaryum zemini", "akvaryum toprağı"],
        "govde": """
<p>Zemin, akvaryumun hem görünümünü hem de biyolojik dengesini belirler. Yanlış seçilen zemin bitkilerin büyümesini engelleyebilir, su değerlerini değiştirebilir ya da dipte yaşayan balıklara zarar verebilir. Bu rehberde <strong>akvaryum kumu</strong>, çakıl ve akvaryum toprağını karşılaştırıyoruz.</p>

<h2>1. Akvaryum kumu</h2>
<p>İnce taneli akvaryum kumu doğal bir görünüm sağlar ve corydoras, kuhli gibi zemini eşeleyen balıklar için en güvenli seçenektir. Kum besin içermez; bu yüzden kök bitkileri için kök tableti eklenmelidir. Çok ince kum zamanla sıkışabilir; ince-orta tane boyu tercih edin. İnşaat kumu ya da deniz kumu kullanmayın: içerdiği kireç ve tuz su değerlerini değiştirir.</p>

<h2>2. Akvaryum çakılı</h2>
<p>Çakıl kolay temizlenir ve su akışına izin verir. Ancak aralarında yem artıkları birikebilir ve keskin kenarlı çakıl dip balıklarının bıyıklarına zarar verebilir. Yuvarlak kenarlı, nötr (kireç içermeyen) çakıl seçin.</p>

<h2>3. Besinli akvaryum toprağı</h2>
<p><a href="../bitkili-akvaryum-kurulumu/">Bitkili akvaryum</a> için en iyi seçenektir. Bitkilere besin sağlar ve suyu hafif yumuşatıp pH'ı düşürür; bu da karidesler ve pek çok tropikal balık için faydalıdır. İlk haftalarda bir miktar amonyak salabileceği için balık eklemeden önce su döngüsünün tamamlanması önemlidir.</p>

<h2>Hangi akvaryuma hangi zemin?</h2>
<ul>
  <li><strong>Bitkili akvaryum:</strong> Besinli akvaryum toprağı ya da altta besin katmanı, üstte kum.</li>
  <li><strong>Betta akvaryumu:</strong> Bitkili ise akvaryum toprağı, yalnızca epifit bitkiler (anubias, java eğreltisi) varsa ince kum.</li>
  <li><strong>Karides akvaryumu:</strong> pH'ı düşük tutan akvaryum toprağı.</li>
  <li><strong>Corydoras ve dip balıkları:</strong> İnce, yuvarlak taneli akvaryum kumu.</li>
  <li><strong>Paludaryum ve teraryum:</strong> Drenaj katmanı (kil topları) üzerinde toprak karışımı.</li>
</ul>

<h2>Zemin kalınlığı</h2>
<p>Bitkili akvaryumda zemin önde 3–4 cm, arkada 6–8 cm olacak şekilde eğimli yapılır; bu hem kök bitkilerine yer açar hem de derinlik hissi verir. Bitkisiz akvaryumlarda 2–3 cm yeterlidir.</p>

<h2>Yıkama ve yerleştirme</h2>
<p>Kum ve çakılı, su berraklaşana kadar bir kovada yıkayın. Akvaryum toprağı ise genellikle yıkanmaz; paketin üzerindeki talimata uyun. Suyu doldururken zemini dağıtmamak için suyu bir tabağın ya da poşetin üzerine yavaşça dökün.</p>

<p>Zemin, filtre ve diğer malzemelerin tam listesi için <a href="../../malzemeler/">akvaryum malzemeleri rehberimize</a>, zemine uygun bitkiler için <a href="../../bitkiler/">akvaryum bitkileri rehberimize</a> bakın. Doğru filtreyi seçmek için <a href="../akvaryum-filtresi-ve-pompasi/">akvaryum filtresi ve pompası</a> yazımızı okuyun.</p>
""",
    },
    {
        "slug": "akvaryum-fiyatlari",
        "baslik": "Akvaryum Fiyatları 2026: Fiyatı Ne Belirler? | Tankled",
        "h1": "Akvaryum fiyatları 2026: akvaryumun fiyatını neler belirler?",
        "aciklama": "Akvaryum fiyatları 2026: hazır ve el yapımı akvaryum, mobilyalı akvaryum ve kurulum maliyetini "
                    "belirleyen ölçü, cam, malzeme ve ekipman kalemleri.",
        "tarih": "2026-10-27",
        "gorsel": "assets/bitkili-betta-akvaryumu-aydinlik-salon.webp", "gorsel_g": 1195, "gorsel_y": 1600,
        "gorsel_alt": "Aydınlık bir salonda ahşap gövdeli akvaryum",
        "etiketler": ["akvaryum fiyatları", "mobilyalı akvaryum fiyatları", "akvaryum maliyeti"],
        "govde": """
<p>"Akvaryum fiyatları ne kadar?" sorusunun tek bir cevabı yoktur. Aynı litredeki iki akvaryum arasında, cam kalitesine, gövde malzemesine, ekipmana ve işçiliğe göre büyük fark olabilir. Bu yazıda 2026'da bir akvaryumun toplam maliyetini oluşturan kalemleri tek tek açıklıyoruz; böylece aldığınız teklifleri doğru karşılaştırabilirsiniz.</p>

<h2>1. Akvaryumun kendisi: ölçü ve cam</h2>
<p>Fiyatı belirleyen ilk etken hacimdir; ancak litre büyüdükçe yalnızca cam miktarı değil, gereken cam kalınlığı da artar. Kenarları rodajlı (zımparalı) cam, düzgün ve kabarcıksız silikon işçiliği ve ekstra şeffaf (beyaz) cam gibi tercihler fiyatı yükseltir ama akvaryumun ömrünü ve görünümünü doğrudan etkiler.</p>

<h2>2. Gövde: sehpa mı, mobilyalı akvaryum mu?</h2>
<p>Hazır bir akvaryuma ayrıca sehpa almak çoğu zaman ilk bakışta ucuz görünür. <a href="../../mobilyali-akvaryum/">Mobilyalı akvaryum</a>da ise gövde akvaryumla birlikte tasarlanır; MDF, kontrplak ya da masif ahşap seçimi fiyatı belirler. Masif tik gibi neme dayanıklı ağaçlar daha pahalıdır ancak nemli ortamda yıllarca şeklini korur.</p>

<h2>3. Ekipman</h2>
<ul>
  <li><strong>Filtre:</strong> Sünger, iç ya da dış filtre; akvaryum hacmine göre seçilir.</li>
  <li><strong>Isıtıcı:</strong> Tropikal balıklar (ör. betta) için şarttır.</li>
  <li><strong>Aydınlatma:</strong> Bitkili akvaryumda kaliteli LED, maliyetin önemli bir kısmıdır.</li>
  <li><strong>Test kiti ve su şartlandırıcı:</strong> Küçük ama vazgeçilmez kalemlerdir.</li>
</ul>
<p>Hangi ekipmanın gerçekten gerekli olduğunu <a href="../../malzemeler/">malzemeler rehberimizde</a> anlattık.</p>

<h2>4. Zemin, hardscape ve bitkiler</h2>
<p>Besinli akvaryum toprağı, doğal taş ve kökler, canlı bitkiler toplam maliyeti etkiler. Low-tech bir kurulum (CO₂ tüpü olmadan, yavaş büyüyen bitkilerle) hem kurulumda hem de bakımda daha ekonomiktir.</p>

<h2>5. Canlılar</h2>
<p>Balık ve karides fiyatları türe göre değişir; ancak toplam bütçede genellikle en küçük kalemdir. Önemli olan, akvaryum hacmine uygun tür ve sayı seçmektir; <a href="../../baliklar/">balıklar rehberimiz</a> bu konuda yol gösterir.</p>

<h2>6. Kurulum ve işçilik</h2>
<p>Hazır kurulum (zemin, bitki yerleşimi, ekipman montajı ve ilk su döngüsü desteği) isteyip istemediğiniz de fiyatı değiştirir. Özellikle ilk akvaryumunuzsa hazır kurulum, deneme-yanılma ile kaybedilecek bitki ve canlı maliyetini azaltır.</p>

<h2>Teklifleri karşılaştırırken sorun</h2>
<ul>
  <li>Cam kalınlığı ve silikon işçiliği nasıl?</li>
  <li>Gövde hangi malzemeden ve ağırlığı taşımak için tasarlanmış mı?</li>
  <li>Fiyata kapak, aydınlatma ve ekipman dahil mi?</li>
  <li>Kurulum ve sonrasında destek var mı?</li>
</ul>
<p>Ankara'da mobilyalı ya da <a href="../../ozel-olcu-akvaryum/">özel ölçü akvaryum</a> için net fiyat almak isterseniz alanınızın ölçüsünü bize gönderin; Ostim'deki atölyemizden size özel teklif hazırlayalım.</p>
""",
    },
    {
        "slug": "ankara-akvaryum-bakim-hizmeti",
        "baslik": "Ankara Akvaryum Bakım Hizmeti: Neler Yapılır? | Tankled",
        "h1": "Ankara'da akvaryum bakım hizmeti: neler yapılır, ne sıklıkla?",
        "aciklama": "Ankara'da akvaryum bakım hizmeti alırken nelere dikkat etmeli? Su değişimi, filtre ve cam "
                    "temizliği, bitki budama ve su testi: bakımın kapsamı ve sıklığı.",
        "tarih": "2026-10-26",
        "gorsel": "assets/bitkili-akvaryum-mavi-betta-baligi.webp", "gorsel_g": 1195, "gorsel_y": 1600,
        "gorsel_alt": "Bakımlı, bitkili ahşap gövdeli akvaryum",
        "etiketler": ["akvaryum bakım hizmeti", "akvaryum bakımı Ankara", "akvaryum temizliği"],
        "govde": """
<p>Bir akvaryumun uzun yıllar sağlıklı kalması, düzenli bakıma bağlıdır. Zamanı olmayanlar, ofis ve mağazalar ya da büyük akvaryum sahipleri için <strong>akvaryum bakım hizmeti</strong> iyi bir çözümdür. Bu yazıda Ankara'da akvaryum bakım hizmeti alırken bakımın neleri kapsaması gerektiğini ve ne sıklıkla yapılması gerektiğini anlatıyoruz.</p>

<h2>Profesyonel bakımın kapsamı</h2>
<ul>
  <li><strong>Kısmi su değişimi:</strong> Suyun %20–30'unun zemindeki artıklarla birlikte sifonlanması ve şartlandırılmış, aynı sıcaklıkta suyla yenilenmesi.</li>
  <li><strong>Cam temizliği:</strong> İç camlardaki yosunun, dış camdaki kireç lekelerinin temizlenmesi.</li>
  <li><strong>Filtre bakımı:</strong> Süngerin akvaryum suyunda çalkalanması; faydalı bakterileri öldürmemek için musluk suyu kullanılmaması.</li>
  <li><strong>Bitki bakımı:</strong> Budama, çürüyen yaprakların alınması, gerekiyorsa gübre takviyesi.</li>
  <li><strong>Su testi:</strong> Amonyak, nitrit, nitrat, pH ve KH ölçümü ve sonuca göre öneri.</li>
  <li><strong>Ekipman kontrolü:</strong> Isıtıcı, filtre ve aydınlatmanın düzgün çalıştığının kontrolü.</li>
  <li><strong>Canlı kontrolü:</strong> Hastalık belirtileri ve beslenme düzeninin gözden geçirilmesi.</li>
</ul>

<h2>Ne sıklıkla bakım gerekir?</h2>
<p>Ev akvaryumlarında haftalık kısa bakım ve aylık kapsamlı bakım genellikle yeterlidir. Küçük (nano) akvaryumlarda su değerleri daha hızlı değiştiği için düzenlilik daha da önemlidir. Kendiniz yapmak isterseniz <a href="../nano-akvaryum-bakimi/">nano akvaryum bakım rutinimiz</a> adım adım yol gösterir.</p>

<h2>Bakım ihtiyacını azaltmanın yolları</h2>
<ul>
  <li><strong>Low-tech kurulum:</strong> Yavaş büyüyen bitkiler ve düşük-orta ışık, budama ve gübre ihtiyacını azaltır.</li>
  <li><strong>Doğru stok:</strong> Akvaryuma hacminden fazla balık koymamak su kalitesini korur.</li>
  <li><strong>Kapak:</strong> Buhar kapağı buharlaşmayı azaltır, su eklemeyi seyrekleştirir.</li>
  <li><strong>Az yem:</strong> Artık yem, su kalitesini en hızlı bozan etkendir.</li>
</ul>

<h2>Bakım hizmeti seçerken</h2>
<p>Bakım yapacak kişinin su testi yapıp yapmadığını, kendi ekipmanını getirip getirmediğini, canlılara ve bitkilere dair bilgi verip vermediğini sorun. Sabit bir bakım takvimi ve her ziyaretten sonra kısa bir rapor, akvaryumunuzun durumunu takip etmenizi kolaylaştırır.</p>

<p>Tankled olarak Ankara Ostim'deki atölyemizde ürettiğimiz akvaryumları low-tech, az bakım isteyen sistemler olarak tasarlıyoruz. Akvaryumunuzun bakımıyla ilgili sorularınız için <a href="../../iletisim/">bize ulaşabilirsiniz</a>.</p>
""",
    },
    {
        "slug": "akvaryum-sehpasi-olculeri",
        "baslik": "Akvaryum Sehpası Ölçüleri ve Seçimi Rehberi | Tankled",
        "h1": "Akvaryum sehpası ölçüleri: doğru sehpa nasıl seçilir?",
        "aciklama": "Akvaryum sehpası ölçüleri nasıl belirlenir? Akvaryum ağırlığı, sehpa yüksekliği, taşıma "
                    "kapasitesi ve malzeme seçimi için pratik rehber.",
        "tarih": "2026-10-25",
        "gorsel": "assets/vampir-yengec-paludaryumu.webp", "gorsel_g": 1195, "gorsel_y": 1600,
        "gorsel_alt": "Ahşap gövde üzerinde paludaryum detayı",
        "etiketler": ["akvaryum sehpası", "akvaryum sehpası ölçüleri", "akvaryum dolabı"],
        "govde": """
<p>Akvaryum sehpası, akvaryumun en çok ihmal edilen ama en kritik parçasıdır. Su dolu bir akvaryum çok ağırdır ve yükü tüm tabanına eşit dağıtılmalıdır. Bu rehberde <strong>akvaryum sehpası ölçüleri</strong>ni nasıl belirleyeceğinizi ve doğru sehpayı nasıl seçeceğinizi anlatıyoruz.</p>

<h2>1. Önce ağırlığı hesaplayın</h2>
<p>Su, litre başına yaklaşık 1 kg gelir. Buna cam, zemin, taş ve kök ağırlığı eklenir. Pratik bir kural olarak dolu bir akvaryumun ağırlığını <strong>litre × 1,2–1,5 kg</strong> olarak düşünebilirsiniz. Örneğin 100 litrelik bir akvaryum 120–150 kg civarındadır. Akvaryumunuzun litresini <a href="../../akvaryum-olustur/">3D akvaryum tasarım aracımızla</a> hesaplayabilirsiniz.</p>

<h2>2. Sehpa üst yüzeyi akvaryum tabanından küçük olmamalı</h2>
<p>Sehpanın üst yüzeyi, akvaryumun taban ölçüsüne eşit ya da biraz büyük olmalıdır. Akvaryum tabanının sehpadan taşması, camda gerilmeye ve zamanla çatlamaya yol açabilir. Üst yüzey tamamen düz ve terazide olmalıdır; küçük bir eğim bile camın köşelerine yük bindirir.</p>

<h2>3. Yükseklik: izleme açısına göre</h2>
<p>Akvaryumun ortası, oturduğunuzda göz hizanıza yakın olmalıdır. Salonda koltuktan izlenecek akvaryumlar için sehpa yüksekliği genellikle 60–80 cm arasında tercih edilir; ayakta izlenecek ya da konsol üstündeki akvaryumlarda daha yüksek olabilir. Çok yüksek sehpalar ise bakım sırasında akvaryumun içine uzanmayı zorlaştırır.</p>

<h2>4. Malzeme ve dayanıklılık</h2>
<ul>
  <li><strong>Sıradan mobilya:</strong> Akvaryum yükü için tasarlanmamıştır; zamanla esneyebilir.</li>
  <li><strong>MDF/sunta:</strong> Ekonomiktir ancak su ve nemle şişebilir.</li>
  <li><strong>Metal:</strong> Çok sağlamdır; üst tablanın düzlüğüne dikkat edilmelidir.</li>
  <li><strong>Masif ahşap:</strong> Sağlam ve dekoratiftir; tik gibi neme dayanıklı ağaçlar uzun ömürlüdür.</li>
</ul>

<h2>5. Dolap ve kablo düzeni</h2>
<p>Kapaklı bir akvaryum dolabı; filtre, yem ve test kitini saklamanızı, kabloları gizlemenizi sağlar. Dolabın arkasında kablolar ve hortumlar için delik ya da boşluk bırakılmalıdır.</p>

<h2>En kolay çözüm: mobilyalı akvaryum</h2>
<p>Sehpa ile akvaryumu ayrı ayrı seçmek yerine ikisini birlikte tasarlamak, ölçü uyumsuzluğu ve taşıma kapasitesi sorunlarını baştan ortadan kaldırır. <a href="../../mobilyali-akvaryum/">Mobilyalı akvaryum</a> sayfamızda modellerimizi, <a href="../../ozel-olcu-akvaryum/">özel ölçü akvaryum</a> sayfamızda ölçünüze göre üretim sürecini inceleyebilirsiniz.</p>
""",
    },
    {
        "slug": "ankara-akvaryum-rehberi",
        "baslik": "Akvaryum Ankara: Doğru Akvaryumu Seçme Rehberi | Tankled",
        "h1": "Ankara'da akvaryum alırken bilmeniz gereken her şey",
        "aciklama": "Ankara'da akvaryum mu arıyorsunuz? Ölçü, cam, aydınlatma, mobilyalı akvaryum ve kurulum "
                    "seçeneklerini karşılaştırın; Ostim atölyemizden ipuçları.",
        "tarih": "2026-10-27",
        "gorsel": "assets/el-yapimi-akvaryum-koleksiyonu.webp", "gorsel_g": 1122, "gorsel_y": 1402,
        "gorsel_alt": "Ankara atölyesinde üretilen Tankled el yapımı akvaryum koleksiyonu",
        "etiketler": ["akvaryum Ankara", "Ankara akvaryumcu", "el yapımı akvaryum"],
        "govde": """
<p><strong>Akvaryum Ankara</strong> aramasıyla karşınıza çıkan seçenekler genellikle iki gruba ayrılır: hazır seri üretim cam tanklar satan mağazalar ve ölçüye göre üretim yapan atölyeler. Hangisinin size uygun olduğu; evinizdeki alana, ayırabileceğiniz bakım zamanına ve akvaryumun salonunuzda nasıl görünmesini istediğinize bağlıdır. Bu rehberde Ankara'da akvaryum alırken dikkat etmeniz gereken noktaları, Ostim'deki atölyemizde müşterilerimize en sık anlattığımız sırayla topladık.</p>

<h2>1. Önce yeri, sonra akvaryumu seçin</h2>
<p>Akvaryum, doğrudan güneş almayan, kalorifer peteğine ve kapıya yakın olmayan, sağlam bir zemine konmalıdır. Su dolu bir akvaryum litre başına yaklaşık bir kilogram ağırlık demektir; 60 litrelik bir kurulum zemin, taş ve camla birlikte 80 kilogramı rahatlıkla geçer. Bu yüzden akvaryumu koyacağınız mobilyanın bu yüke uygun olması şarttır. Akvaryumu ve gövdesini birlikte düşünen <a href="../mobilyali-akvaryum-nedir/">mobilyalı akvaryum</a> modelleri bu sorunu baştan çözer.</p>

<h2>2. Hacmi canlılara göre belirleyin</h2>
<p>"Hangi balığı istiyorum?" sorusu akvaryum hacmini belirler. Tek bir betta ya da bir grup karides için küçük, bitkili bir akvaryum yeterliyken sürü halinde yüzen tetra ve rasboralar daha uzun bir yüzme alanı ister. Karar vermeden önce <a href="../../baliklar/">balıklar rehberimizden</a> türlerin minimum hacim ihtiyaçlarına bakabilir, <a href="../../akvaryum-olustur/">3D akvaryum tasarım aracımızla</a> litre hesabını anında yapabilirsiniz.</p>

<h2>3. Cam, silikon ve işçilik kalitesine bakın</h2>
<p>Ankara'da akvaryum alırken çoğu kişi yalnızca fiyata ve ölçüye bakar; oysa uzun ömrü belirleyen camın kalınlığı, silikon işçiliği ve kenar bitişleridir. İyi bir akvaryumda silikon hatları düzgün ve kabarcıksızdır, cam kenarları rodajlıdır ve kapak buharı içeride tutar. El yapımı akvaryumlarda bu detayları üretim sırasında görebilir, ölçüyü evinize göre değiştirebilirsiniz.</p>

<h2>4. Aydınlatma: bitkiler ve atmosfer için</h2>
<p>Bitkili bir akvaryum için LED aydınlatma hem bitki büyümesini hem de odadaki atmosferi belirler. Tankled Betta Serisi'nde 3000K (sıcak), 4500K (nötr) ve 6500K (gün ışığı) olmak üzere üç ışık tonu bulunur; akşam sıcak ışıkla dekoratif bir abajur gibi, gündüz 6500K ile bitkiler için ideal bir ortam sağlar. Hangi bitkinin ne kadar ışık istediğini <a href="../../bitkiler/">bitkiler rehberimizde</a> bulabilirsiniz.</p>

<h2>5. Kurulum ve ilk haftalar</h2>
<p>Akvaryumu aldığınız gün balık eklemek en sık yapılan hatadır. Zemin, bitkiler ve filtre yerleştikten sonra suyun biyolojik olarak olgunlaşması (azot döngüsü) birkaç hafta sürer. Adım adım süreç için <a href="../betta-akvaryumu-kurulumu/">betta akvaryumu kurulum rehberimize</a> ve <a href="../../malzemeler/">malzemeler sayfamıza</a> göz atın.</p>

<h2>Ankara'da hazır mı, ölçüye göre mi?</h2>
<p>Hazır akvaryumlar hızlı ve ekonomiktir, ancak evinizdeki boşluğa ya da mobilyalarınıza uymayabilir. Ölçüye göre üretilen bir akvaryum ise duvar nişine, TV ünitesine ya da yatak odasındaki bir komodine tam oturacak şekilde tasarlanabilir. Tankled olarak Ankara Ostim'deki atölyemizde doğal masif ahşap gövdeli akvaryum, teraryum ve paludaryumları tek tek üretiyoruz; Ankara içinde atölyemize gelip ürünleri yerinde görebilir, Tüm modellerimizi Türkiye'nin 81 iline kargoyla gönderiyoruz; yurt dışına da kargo yapılabilir.</p>

<h2>Kısa kontrol listesi</h2>
<ul>
  <li>Akvaryumun duracağı yer ve taşıyacağı ağırlık belli mi?</li>
  <li>Bakacağınız canlılar ve ihtiyaç duydukları hacim belli mi?</li>
  <li>Cam ve silikon işçiliği, kapak ve aydınlatma kalitesi kontrol edildi mi?</li>
  <li>İlk haftalardaki su olgunlaşma süreci planlandı mı?</li>
</ul>
""",
    },
    {
        "slug": "mobilyali-akvaryum-nedir",
        "baslik": "Mobilyalı Akvaryum Nedir? Salon İçin Seçim Rehberi | Tankled",
        "h1": "Mobilyalı akvaryum nedir? Evinize uygun modeli seçme rehberi",
        "aciklama": "Mobilyalı akvaryum; akvaryum ile dolap, sehpa ya da konsolu tek parça birleştirir. Çeşitleri, "
                    "avantajları, ölçü ve malzeme seçimi bu rehberde.",
        "tarih": "2026-10-24",
        "gorsel": "assets/kirmizi-betta-akvaryumu-salon-sehpasi.webp", "gorsel_g": 893, "gorsel_y": 1600,
        "gorsel_alt": "Ahşap gövdeli mobilyalı akvaryum bir yaşam alanında",
        "etiketler": ["mobilyalı akvaryum", "akvaryum mobilyası", "dekoratif akvaryum"],
        "govde": """
<p><strong>Mobilyalı akvaryum</strong>, cam haznenin bir dolap, sehpa, konsol, TV ünitesi ya da ahşap bir gövdeyle birlikte tasarlandığı akvaryum türüdür. Klasik akvaryumda önce tank alınır, sonra ona uyan bir sehpa aranır; mobilyalı akvaryumda ise ikisi baştan tek bir parça olarak düşünülür. Sonuç, salonda "teknik bir cihaz" yerine bir tasarım objesi gibi duran, kabloları ve ekipmanı gizlenmiş bir yaşam alanıdır.</p>

<h2>Mobilyalı akvaryum çeşitleri</h2>
<ul>
  <li><strong>Dolaplı akvaryum:</strong> Alt kısımda filtre, ısıtıcı ve yem gibi malzemelerin saklandığı kapaklı bir dolap bulunur.</li>
  <li><strong>Sehpa akvaryum:</strong> Orta sehpanın ya da yan sehpanın içine yerleştirilen, üstten izlenen akvaryumlardır.</li>
  <li><strong>TV ünitesi ve konsol akvaryum:</strong> Salonun ana duvarında mobilya bütünlüğünü bozmadan yer alır.</li>
  <li><strong>Masaüstü ahşap gövdeli akvaryum:</strong> Çalışma masası, komodin ya da kitaplık için tasarlanan kompakt modellerdir. Tankled Betta Serisi bu gruba girer.</li>
</ul>

<h2>Neden mobilyalı akvaryum tercih edilir?</h2>
<p>En önemli neden <strong>güvenliktir</strong>: Su dolu bir akvaryum çok ağırdır ve sıradan bir sehpa bu yükü uzun süre taşımak için tasarlanmamıştır. Akvaryuma özel üretilen gövde, ağırlığı düzgün dağıtır ve zamanla esneme yapmaz. İkinci neden <strong>görünümdür</strong>: kablolar, hortumlar ve filtre gözden kaybolur; akvaryum evin geri kalan mobilyalarıyla aynı dili konuşur. Üçüncüsü ise <strong>kullanım kolaylığıdır</strong>: bakım malzemeleri akvaryumun hemen yanında, düzenli biçimde saklanır.</p>

<h2>Malzeme seçimi: neden masif ahşap?</h2>
<p>Mobilyalı akvaryumlarda en sık kullanılan malzemeler MDF, kontrplak ve masif ahşaptır. Akvaryum çevresi nemli bir ortam olduğu için suya ve buhara dayanıklılık belirleyicidir. Tik ağacı, doğal yağ oranı yüksek olduğu için tekne yapımında da kullanılan, neme karşı dirençli bir ağaçtır. Tankled akvaryumlarının gövdesi eşsiz doğal çam ahşaptan ya da Endonezya'dan ithal doğal desenli ağaçtan üretilir ve tik yağıyla korunur; her parçanın damar deseni farklı olduğu için iki ürün birbirinin aynısı olmaz. Ahşap gövdeli modeller hakkında daha fazla fikir için <a href="../ahsap-akvaryum-fikirleri/">ahşap akvaryum fikirleri</a> yazımıza bakabilirsiniz.</p>

<h2>Mobilyalı akvaryum alırken nelere dikkat edilmeli?</h2>
<ol>
  <li><strong>Ölçü:</strong> Akvaryumun konacağı alanı ölçün; bakım için üstte en az 15–20 cm boşluk bırakın.</li>
  <li><strong>Taşıma kapasitesi:</strong> Gövdenin dolu akvaryumun ağırlığını taşıyacak şekilde üretildiğinden emin olun.</li>
  <li><strong>Havalandırma ve kapak:</strong> Buhar kapağı suyun buharlaşmasını ve ahşabın nemlenmesini azaltır.</li>
  <li><strong>Ekipman yeri:</strong> Filtre, ısıtıcı ve aydınlatmanın kablolarının nereden geçeceğini önceden planlayın.</li>
  <li><strong>Işık:</strong> Bitkili bir kurulum düşünüyorsanız ayarlanabilir LED aydınlatma büyük avantajdır.</li>
</ol>

<h2>Ankara'da mobilyalı akvaryum yaptırmak</h2>
<p>Ankara'da mobilyalı akvaryum arayanlar için en büyük avantaj ürünü üretildiği atölyede görebilmektir. Tankled olarak Ankara Ostim'deki atölyemizde ölçüye göre özel tasarım yapıyoruz: evinizdeki nişe, TV ünitesine ya da çalışma masanıza uygun ölçüyü birlikte belirliyor, malzemeyi ve ışık tonunu sizinle seçiyoruz. Ankara'da akvaryum seçerken nelere dikkat etmeniz gerektiğini <a href="../ankara-akvaryum-rehberi/">Ankara akvaryum rehberimizde</a> ayrıntılı anlattık.</p>

<h2>Semtinize göre akvaryum rehberleri</h2>
<p>Atölyemize yakın semtler için hazırladığımız rehberler: <a href="../yenimahalle-akvaryum/">Yenimahalle akvaryum</a>, <a href="../batikent-akvaryum/">Batıkent akvaryum</a>, <a href="../eryaman-akvaryum/">Eryaman akvaryum</a> ve <a href="../sincan-akvaryum/">Sincan akvaryum</a>. Bu semtlere eve teslimat ve yerinde kurulum yapıyoruz.</p>
""",
    },
    {
        "slug": "betta-akvaryumu-kurulumu",
        "baslik": "Betta (Beta) Akvaryumu Nasıl Kurulur? Rehber | Tankled",
        "h1": "Betta akvaryumu nasıl kurulur? Adım adım rehber",
        "aciklama": "Betta (beta) balığı için akvaryum kurulumu: hacim, sıcaklık, filtre, bitki seçimi ve su döngüsü. "
                    "Yeni başlayanlar için adım adım beta akvaryumu rehberi.",
        "tarih": "2026-10-20",
        "gorsel": "assets/betta-akvaryumu-oturma-odasi.webp", "gorsel_g": 1195, "gorsel_y": 1600,
        "gorsel_alt": "Bitkili betta akvaryumu sıcak ışıklı bir oturma odasında",
        "etiketler": ["betta akvaryumu", "beta balığı bakımı", "akvaryum kurulumu"],
        "govde": """
<p>Betta (beta balığı ya da Siyam savaşçı balığı), renkleri ve uzun yüzgeçleriyle en sevilen akvaryum balıklarından biridir. Ancak "küçük bir kavanozda yaşar" efsanesi doğru değildir: sağlıklı bir betta için ısıtılmış, filtreli ve bitkili bir akvaryum gerekir. Bu rehberde bir <strong>betta akvaryumu</strong>nu baştan sona nasıl kuracağınızı adım adım anlatıyoruz. Genel kurulum adımları için <a href="../akvaryum-nasil-kurulur/">akvaryum nasıl kurulur</a> yazımıza bakın.</p>

<h2>Betta için temel su değerleri</h2>
<ul>
  <li><strong>Sıcaklık:</strong> 24–28 °C (tropikal bir balıktır, oda sıcaklığı çoğu zaman yetmez)</li>
  <li><strong>pH:</strong> 6,5–7,5</li>
  <li><strong>Akıntı:</strong> Zayıf; uzun yüzgeçli bettalar güçlü akıntıda yorulur</li>
  <li><strong>Arkadaş:</strong> Erkek bettalar birbirine karşı saldırgandır; aynı akvaryuma iki erkek konmaz</li>
</ul>
<p>Farklı betta türlerinin (halfmoon, crowntail, plakat) özelliklerini <a href="../../baliklar/">balıklar rehberimizde</a> karşılaştırabilirsiniz.</p>

<h2>Adım 1: Akvaryumu ve yerini seçin</h2>
<p>Betta için kapaklı bir akvaryum seçin; bettalar zıplayabilir ve yüzeyden hava soludukları için kapak altındaki sıcak, nemli hava onlara iyi gelir. Hacim büyüdükçe su değerleri daha kararlı olur ve bakım kolaylaşır; küçük hacimlerde ise su değişimlerini daha sık yapmanız gerekir. Akvaryumu doğrudan güneş almayan, sabit bir yere koyun.</p>

<h2>Adım 2: Zemin ve hardscape</h2>
<p>Bitki yetiştirecekseniz besinli bir akvaryum toprağı, yalnızca anubias ve java eğreltisi gibi köklerini taşa/köke tutturan bitkiler kullanacaksanız ince kum ya da çakıl yeterlidir. Kök ve taşların keskin kenarı olmamasına dikkat edin; betta yüzgeçleri kolay yırtılır.</p>

<h2>Adım 3: Bitkiler</h2>
<p>Canlı bitkiler suyu temizler, bettaya saklanma alanı sağlar ve yosunla rekabet eder. Yeni başlayanlar için önerilerimiz: anubias nana, java eğreltisi, java yosunu, cryptocoryne wendtii ve yüzey için salvinia ya da limnobium. Betta, yüzeye yakın geniş yapraklarda dinlenmeyi sever. Tüm bitkilerin ışık ve bakım ihtiyaçları için <a href="../../bitkiler/">bitkiler rehberine</a> bakın.</p>

<h2>Adım 4: Filtre, ısıtıcı ve ışık</h2>
<p>Akıntıyı düşük tutan bir sünger filtre ya da akış ayarlı bir iç filtre, bettalar için en uygun seçenektir. Ayarlanabilir bir ısıtıcıyla suyu 26 °C civarında sabitleyin. Bitkiler için günde 6–8 saat ışık yeterlidir; daha uzun süre yosun sorununa yol açar. Ekipmanların ne işe yaradığını <a href="../../malzemeler/">malzemeler ve kurulum rehberimizde</a> ayrıntılı anlattık.</p>

<h2>Adım 5: Su döngüsü (en önemli adım)</h2>
<p>Akvaryumu suyla doldurduktan sonra su şartlandırıcı ekleyin ve balık koymadan önce filtrenin olgunlaşmasını bekleyin. Bu süreçte faydalı bakteriler, balık atıklarından oluşan zehirli amonyağı ve nitriti daha zararsız nitrata çevirir. Döngü genellikle 3–6 hafta sürer; bir test kitiyle amonyak ve nitrit sıfıra indiğinde betta eklenebilir.</p>

<h2>Adım 6: Bettayı akvaryuma alıştırma</h2>
<p>Bettayı poşetiyle birlikte 15–20 dakika akvaryum suyunun üzerinde yüzdürün ki sıcaklıklar eşitlensin. Ardından poşete azar azar akvaryum suyu ekleyip balığı nazikçe akvaryuma alın; mağaza suyunu akvaryuma dökmeyin.</p>

<h2>Bakım rutini</h2>
<ul>
  <li>Günde 1–2 kez, birkaç dakikada bitireceği kadar betta yemi verin.</li>
  <li>Haftada bir suyun yaklaşık %20–30'unu şartlandırılmış, aynı sıcaklıkta suyla değiştirin.</li>
  <li>Filtre süngerini musluk suyuyla değil, akvaryumdan aldığınız suyla çalkalayın.</li>
</ul>
<p>Haftalık bakımın ayrıntıları için <a href="../nano-akvaryum-bakimi/">nano akvaryum bakımı</a> yazımıza da göz atın. Hazır bir betta akvaryumu arıyorsanız, Ankara'daki atölyemizde üretilen ahşap gövdeli, sürgülü buhar kapaklı ve üç ışık tonlu <a href="../../#products">Tankled Betta Serisi</a>'ni inceleyebilirsiniz.</p>
""",
    },
    {
        "slug": "ahsap-akvaryum-fikirleri",
        "baslik": "Ahşap (Tahta) Akvaryum Fikirleri ve Dekorasyon | Tankled",
        "h1": "Ahşap akvaryum fikirleri: tahta akvaryumu dekorasyonun parçası yapın",
        "aciklama": "Ahşap (tahta) akvaryum, akvaryum dolabı ve dekoratif akvaryum fikirleri: salon, çalışma odası "
                    "ve yatak odası için ilham veren yerleşim önerileri.",
        "tarih": "2026-10-16",
        "gorsel": "assets/metal-ayakli-paludaryum.webp", "gorsel_g": 1195, "gorsel_y": 1600,
        "gorsel_alt": "Ahşap ve metal ayaklı dekoratif paludaryum",
        "etiketler": ["ahşap akvaryum", "dekoratif akvaryum", "akvaryum dekorasyonu"],
        "govde": """
<p>Akvaryum yalnızca balıkların yaşadığı bir cam kutu değil, bir odanın atmosferini tek başına değiştirebilen bir dekorasyon öğesidir. Ahşap gövdeli bir akvaryum ise bu etkiyi iki katına çıkarır: doğal malzeme, suyun ve bitkilerin canlılığıyla birleşince ortaya mobilya ile doğa arasında bir parça çıkar. İşte evinizde <strong>dekoratif akvaryum</strong> kullanmak için ilham verecek fikirler.</p>

<h2>1. Salonda odak noktası: konsol ya da TV ünitesi akvaryumu</h2>
<p>Salonda akvaryumu duvara dayalı bir konsolun ya da TV ünitesinin parçası yapmak, onu odanın odak noktasına dönüştürür. Ahşap tonunu salondaki diğer mobilyalarla aynı seçerseniz akvaryum "sonradan eklenmiş" gibi durmaz. Bu tip <a href="../mobilyali-akvaryum-nedir/">mobilyalı akvaryum</a> çözümlerinde ekipmanlar gövdenin içinde saklanır.</p>

<h2>2. Çalışma masasında nano akvaryum</h2>
<p>Küçük, bitkili bir nano akvaryum ya da betta akvaryumu çalışma masasında hem göz dinlendirir hem de bitkilerin yeşiliyle ofis ortamını yumuşatır. Kompakt ahşap gövdeli modeller kitaplık rafına ya da masanın köşesine kolayca sığar. Bakımın nasıl yapıldığını <a href="../nano-akvaryum-bakimi/">nano akvaryum bakımı</a> yazımızda anlattık.</p>

<h2>3. Yatak odasında abajur yerine akvaryum</h2>
<p>Sıcak (3000K) ışıklı bir akvaryum, akşamları bir abajur kadar yumuşak bir ışık verir. Tankled Betta Serisi'nin üç ışık tonu bu yüzden tasarlandı: gündüz bitkiler için gün ışığı, akşam dinlendirici sıcak ışık. Sessiz çalışan bir filtre seçmek yatak odasında önemlidir.</p>

<h2>4. Akvaryum yerine paludaryum ya da teraryum</h2>
<p>Ahşap gövdeli bir hazne yalnızca akvaryum olarak kullanılmak zorunda değildir. Su ve kara bölümü bir arada olan bir paludaryum, yengeç ve küçük amfibiler için; tamamen kara olan bir teraryum ise sukulentler, eğreltiler ya da gecko gibi egzotik hayvanlar için harika bir yaşam alanı olur. Paludaryuma uygun bitkileri <a href="../../bitkiler/">bitkiler rehberimizde</a> filtreleyebilirsiniz.</p>

<h2>5. Doğal tema: taş, kök ve yosun</h2>
<p>Ahşap gövdenin sıcaklığını içeride de sürdürmek için doğal bir aquascape kurun: bir iki büyük taş, kıvrımlı bir kök ve üzerine bağlanmış java yosunu ya da anubias. Bu düzen az bakım ister ve gövdeyle uyum içinde durur.</p>

<h2>Ahşap akvaryumda dikkat edilmesi gerekenler</h2>
<ul>
  <li><strong>Neme dayanıklı ağaç seçin:</strong> Tik gibi doğal yağ içeren ağaçlar nemli ortamda daha uzun ömürlüdür.</li>
  <li><strong>Yüzey koruması:</strong> Ahşabın düzenli yağlanması rengini ve dayanıklılığını korur.</li>
  <li><strong>Buhar kapağı:</strong> Suyun buharlaşmasını ve ahşabın sürekli nem almasını önler.</li>
  <li><strong>Suyu dökmeden bakım:</strong> Su değişimini hortumla yapmak gövdeye su sıçramasını engeller.</li>
</ul>

<p>Kendi akvaryumunuzu tasarlamadan önce ölçüleri, ışığı ve bitkileri <a href="../../akvaryum-olustur/">3D akvaryum tasarım aracımızda</a> deneyebilir, gerçek kurulumlardan örnekleri <a href="../../galeri/">galeride</a> görebilirsiniz. Ankara'da ölçüye göre ahşap akvaryum yaptırmak için Ostim'deki atölyemizle iletişime geçebilirsiniz.</p>
""",
    },
    {
        "slug": "nano-akvaryum-bakimi",
        "baslik": "Nano Akvaryum Bakımı: Haftalık Bakım Rutini | Tankled",
        "h1": "Nano akvaryum bakımı: 15 dakikalık haftalık rutin",
        "aciklama": "Nano akvaryum bakımı nasıl yapılır? Su değişimi, filtre temizliği, bitki budama ve yosun "
                    "kontrolü için kolay haftalık ve aylık bakım rutini.",
        "tarih": "2026-10-12",
        "gorsel": "assets/yosunlu-betta-akvaryumu.webp", "gorsel_g": 1195, "gorsel_y": 1600,
        "gorsel_alt": "Yosun dekorlu bitkili nano akvaryum",
        "etiketler": ["nano akvaryum", "akvaryum bakımı", "low tech akvaryum"],
        "govde": """
<p>Nano akvaryumlar (genellikle 30 litrenin altındaki akvaryumlar) az yer kaplar ve evin her köşesine uyum sağlar. Ancak küçük su hacmi, değerlerin hızlı değişebileceği anlamına gelir; bu yüzden düzenli ve kısa bir bakım rutini, büyük ve seyrek bakımdan çok daha etkilidir. İyi haber şu: doğru kurulmuş, bitkili, low-tech bir <strong>nano akvaryum</strong>un bakımı haftada 15 dakikayı geçmez.</p>

<h2>Günlük: 1 dakika</h2>
<ul>
  <li>Canlıları kısaca gözden geçirin: yüzgeçler açık mı, iştah normal mi?</li>
  <li>Isıtıcının çalıştığını ve sıcaklığın sabit olduğunu kontrol edin.</li>
  <li>Az yem verin; nano akvaryumda artık yem, su kalitesini en hızlı bozan etkendir.</li>
</ul>

<h2>Haftalık: 15 dakika</h2>
<ol>
  <li><strong>Camı temizleyin:</strong> Bir yosun kazıyıcı ya da sünger ile ön camdaki ince yosun tabakasını alın.</li>
  <li><strong>Su değişimi:</strong> Suyun %20–30'unu bir hortumla zemine yakın yerden çekin; bu sırada zemindeki artıkları da toplamış olursunuz.</li>
  <li><strong>Yeni suyu hazırlayın:</strong> Musluk suyunu su şartlandırıcıyla klordan arındırın ve akvaryumla aynı sıcaklığa getirin.</li>
  <li><strong>Yavaşça doldurun:</strong> Zemini dağıtmamak için suyu bir tabağın ya da elinizin üzerine dökün.</li>
</ol>

<h2>Aylık: 30 dakika</h2>
<ul>
  <li><strong>Filtre bakımı:</strong> Süngeri, su değişiminde çektiğiniz akvaryum suyunda hafifçe sıkın. Musluk suyu, filtredeki faydalı bakterileri öldürür.</li>
  <li><strong>Bitki budama:</strong> Hızlı büyüyen bitkilerin uçlarını kesin, çürüyen yaprakları alın, yüzey bitkilerini seyreltin.</li>
  <li><strong>Su testi:</strong> Bir test kitiyle nitrat, pH ve KH değerlerine bakın; değerler değişiyorsa su değişimi oranını ayarlayın.</li>
</ul>

<h2>Yosun sorunu nasıl önlenir?</h2>
<p>Nano akvaryumlarda yosunun üç ana nedeni vardır: fazla ışık, fazla yem ve az bitki. Aydınlatmayı günde 6–8 saatle sınırlayın, yemi azaltın ve hızlı büyüyen bitki (ör. hygrophila, limnophila, salvinia) ekleyin. Amano karidesi, nerit salyangozu ve otocinclus gibi temizlikçi canlılar da yosun kontrolüne yardımcı olur; uygun türleri <a href="../../baliklar/">balıklar rehberimizde</a> bulabilirsiniz.</p>

<h2>Low-tech nano akvaryum neden kolaydır?</h2>
<p>Low-tech akvaryum; CO₂ tüpü ve yoğun gübreleme kullanmadan, düşük-orta ışıkta yavaş büyüyen bitkilerle kurulan sistemdir. Bitkiler yavaş büyüdüğü için budama ve gübre ihtiyacı azdır, sistem dengeye kendiliğinden yaklaşır. Low-tech için uygun bitkileri <a href="../../bitkiler/">bitkiler rehberinde</a> "low tech" filtresiyle görebilirsiniz.</p>

<h2>Yeni başlıyorsanız</h2>
<p>Henüz akvaryumunuzu kurmadıysanız önce <a href="../betta-akvaryumu-kurulumu/">betta akvaryumu kurulum rehberimizi</a> okuyun; aynı adımlar tüm nano akvaryumlar için geçerlidir. Tankled Betta Serisi gibi buhar kapaklı ve ayarlanabilir ışıklı bir nano akvaryum, buharlaşmayı azaltıp ışık süresini kontrol etmeyi kolaylaştırarak bakımı daha da basitleştirir. Ankara'da nano akvaryum ve kurulum seti için bizimle iletişime geçebilirsiniz.</p>
""",
    },
    {
        "slug": "evde-balik-beslemek",
        "baslik": "Evde Balık Beslemek: Başlangıç Rehberi 2026 | Tankled",
        "h1": "Evde balık beslemek: balık akvaryumu kurmaktan bakıma başlangıç rehberi",
        "aciklama": "Evde balık beslemek için balık akvaryumu seçimi, su olgunlaştırma, akvaryum balıkları, yem, "
                    "filtre, motor ve ısıtıcı: adım adım başlangıç rehberi.",
        "tarih": "2026-10-29",
        "gorsel": "assets/galeri/bitkili-akvaryum-kirmizi-betta-salon.webp", "gorsel_g": 1100, "gorsel_y": 825,
        "gorsel_alt": "Salonda ahşap gövdeli balık akvaryumunda kırmızı betta balığı",
        "etiketler": ["evde balık beslemek", "balık akvaryumu", "akvaryum balıkları"],
        "govde": """
<p>Evde balık beslemek; doğru kurulmuş bir akvaryumla sakin, keyifli ve çocuklar için de öğretici bir hobidir. Akvaryum balıkları köpek ya da kedi kadar zaman istemez, ama suyun dengesini korumayı öğrenmek gerekir. Bu rehberde ilk balık akvaryumunuzu kurmaktan günlük bakıma kadar bilmeniz gerekenleri sırayla anlatıyoruz.</p>

<h2>1. Doğru balık akvaryumunu seçin</h2>
<p>Akvaryum büyüdükçe su değerleri daha yavaş değişir; bu yüzden çok küçük fanuslar yerine filtresi ya da bol bitkisi olan bir akvaryum tercih edin. Tek bir betta (beta) balığı için 5–10 litrelik bir nano akvaryum yeterlidir; neon tetra ya da rasbora gibi sürü balıkları için en az 40–60 litre gerekir. Akvaryumu doğrudan güneş almayan, kaloriferden uzak ve sağlam bir zemine koyun; su dolu bir akvaryum litre başına yaklaşık 1 kg ağırlık demektir. Ağırlığı güvenle taşıyan bir zemin için <a href="../../mobilyali-akvaryum/">mobilyalı akvaryum</a> iyi bir seçenektir.</p>

<h2>2. Gerekli malzemeler</h2>
<ul>
  <li><strong>Zemin ve bitkiler:</strong> Kum ya da bitki toprağı ve kolay akvaryum bitkileri (anubias, java yosunu, kriptokorin).</li>
  <li><strong>Filtre ya da akvaryum motoru:</strong> Suyu dolaştırır ve faydalı bakterilere yaşam alanı sağlar. Betta gibi yavaş yüzen balıklarda akış yumuşak olmalıdır.</li>
  <li><strong>Akvaryum ısıtıcı:</strong> Tropikal balıkların çoğu 24–28 °C ister. Oda sıcaklığı bunun altına düşüyorsa termostatlı bir ısıtıcı kullanın.</li>
  <li><strong>Aydınlatma:</strong> Bitkiler için günde 6–8 saat ışık yeterlidir; fazlası yosun yapar.</li>
  <li><strong>Su şartlandırıcı ve test kiti:</strong> Musluk suyundaki kloru giderir, su değerlerini takip etmenizi sağlar.</li>
</ul>
<p>Malzemelerin ne işe yaradığını <a href="../../malzemeler/">akvaryum malzemeleri rehberimizde</a> ayrıntılı anlattık.</p>

<h2>3. Suyu olgunlaştırın (en önemli adım)</h2>
<p>Yeni kurulan bir akvaryumda, balık atığını zararsız hale getiren faydalı bakteriler henüz yoktur. Balık eklemeden önce akvaryumu bitkilerle 2–4 hafta çalıştırın; bu sürece azot döngüsü denir. Acele edip balığı ilk gün eklemek, yeni başlayanların en sık yaptığı hatadır. Bitkili bir akvaryum bu süreci hızlandırır ve dengeyi korur; adımlar için <a href="../bitkili-akvaryum-kurulumu/">bitkili akvaryum kurulumu</a> yazımıza bakın.</p>

<h2>4. Başlangıç için uygun akvaryum balıkları</h2>
<ul>
  <li><strong>Betta (beta) balığı:</strong> Renkli, zeki ve küçük akvaryumda tek başına yaşayabilen bir tür. Erkek bettaları birbirleriyle aynı akvaryuma koymayın.</li>
  <li><strong>Neon tetra ve rasbora:</strong> Sakin sürü balıklarıdır; en az 6–8 tane birlikte tutulmalıdır.</li>
  <li><strong>Corydoras:</strong> Zeminde yaşayan, artık yemleri temizleyen huzurlu bir tür.</li>
  <li><strong>Neocaridina karides ve nerit salyangozu:</strong> Yosun temizliğine yardımcı olur, nano akvaryumlar için idealdir.</li>
</ul>
<p>Her türün boyutunu, sıcaklık ve pH aralığını <a href="../../baliklar/">akvaryum balıkları rehberimizde</a> bulabilirsiniz.</p>

<h2>5. Günlük ve haftalık bakım</h2>
<ul>
  <li><strong>Yem:</strong> Günde bir ya da iki kez, 2–3 dakikada bitecek kadar verin. Fazla yem suyu bozar.</li>
  <li><strong>Su değişimi:</strong> Haftada bir suyun %20–30'unu şartlandırılmış, aynı sıcaklıktaki suyla değiştirin.</li>
  <li><strong>Gözlem:</strong> Balıkların iştahına, yüzgeçlerine ve davranışına bakın; ani değişiklikler su kalitesinin işaretidir.</li>
</ul>

<h2>Evde balık beslemeye hazır mısınız?</h2>
<p>Tankled akvaryumları Ankara Ostim'deki atölyemizde doğal ahşaptan elde üretilir; buhar kapağı ve üç ışık tonlu LED aydınlatmasıyla bakımı kolay bir balık akvaryumu sunar. İlk akvaryumunuz için <a href="../betta-akvaryumu-kurulumu/">betta akvaryumu kurulum rehberimizi</a> okuyabilir, hazır kurulum seti için WhatsApp'tan bize ulaşabilirsiniz.</p>
""",
    },
    {
        "slug": "akvaryum-cami-ve-akvaryum-tanki",
        "baslik": "Akvaryum Camı ve Akvaryum Tankı Seçimi | Tankled",
        "h1": "Akvaryum camı ve akvaryum tankı: cam akvaryum seçerken nelere dikkat edilir?",
        "aciklama": "Akvaryum camı kaç mm olmalı? Cam akvaryum, akvaryum tankı ve akvaryum kasası seçerken cam "
                    "kalınlığı, silikon işçiliği, ölçü ve taşıyıcı gövde rehberi.",
        "tarih": "2026-10-29",
        "gorsel": "assets/ahsap-betta-akvaryumu-bos.webp", "gorsel_g": 1086, "gorsel_y": 1448,
        "gorsel_alt": "Ahşap gövdeli boş cam akvaryum tankı",
        "etiketler": ["akvaryum camı", "akvaryum tankı", "cam akvaryum"],
        "govde": """
<p>Bir akvaryumun güvenliği ve ömrü büyük ölçüde camına bağlıdır. Akvaryum camı yanlış kalınlıkta seçilirse ya da silikon işçiliği zayıfsa, akvaryum tankı zamanla sızdırabilir veya çatlayabilir. Bu rehberde cam akvaryum alırken ya da özel ölçü akvaryum yaptırırken bakmanız gerekenleri anlatıyoruz.</p>

<h2>Akvaryum camı kaç mm olmalı?</h2>
<p>Camın taşıdığı basıncı en çok su yüksekliği belirler; uzunluk arttıkça da cam daha fazla esner. Aşağıdaki değerler genel bir başlangıç noktasıdır:</p>
<ul>
  <li><strong>30 cm'ye kadar yükseklik:</strong> 4–5 mm cam (nano ve masaüstü akvaryumlar)</li>
  <li><strong>30–45 cm yükseklik:</strong> 6–8 mm cam</li>
  <li><strong>45–60 cm yükseklik:</strong> 8–10 mm cam</li>
  <li><strong>60 cm üzeri ve 120 cm'den uzun tanklar:</strong> 10–12 mm ve üzeri cam, üstte destek çıtası</li>
</ul>
<p>Kesin kalınlık ölçüye, camın türüne ve kullanılacak destek çıtalarına göre hesaplanmalıdır. Özel ölçü akvaryumlarda cam kalınlığını üretici belirlemelidir.</p>

<h2>Cam türü: float cam ve ekstra şeffaf (optiwhite) cam</h2>
<p>Standart float cam kenardan bakıldığında hafif yeşil görünür. Ekstra şeffaf cam (optiwhite) ise demir oranı düşük olduğu için renkleri olduğu gibi gösterir; özellikle bitkili akvaryum ve aquascape'te fark edilir. Kenarları rodajlı (zımparalı) cam hem güvenli hem daha temiz görünür.</p>

<h2>Silikon işçiliği</h2>
<p>İyi bir akvaryum tankında silikon düzgün, kabarcıksız ve camın birleşim yüzeyine tamamen yayılmış olmalıdır. Akvaryuma özel, küf önleyici içermeyen silikon kullanılır. Yeni bir akvaryumu yerine koymadan önce birkaç gün su dolu bekletip sızıntı testi yapmak iyi bir alışkanlıktır.</p>

<h2>Akvaryum kasası ve taşıyıcı gövde</h2>
<p>Su dolu bir akvaryum litre başına yaklaşık 1 kg gelir; 100 litrelik bir akvaryum zemin ve taşlarla 130–150 kg'ı bulabilir. Akvaryum kasası (sehpa ya da dolap) bu ağırlığı tüm tabana eşit dağıtmalı ve tamamen düz olmalıdır. Akvaryumla birlikte tasarlanan <a href="../../mobilyali-akvaryum/">mobilyalı akvaryum</a> gövdeleri hem bu yükü güvenle taşır hem de kablo ve ekipmanı gizler; doğru ölçüler için <a href="../akvaryum-sehpasi-olculeri/">akvaryum sehpası ölçüleri</a> yazımıza bakın.</p>

<h2>Hazır cam akvaryum mı, özel ölçü mü?</h2>
<p>Hazır cam akvaryumlar standart ölçülerde ve hızlı bulunur. Evinizdeki bir nişe, TV ünitesine ya da duvar boşluğuna tam oturan bir akvaryum istiyorsanız <a href="../../ozel-olcu-akvaryum/">özel ölçü akvaryum</a> daha doğru bir seçimdir. Tankled olarak Ankara Ostim'deki atölyemizde cam hazneyi ve ahşap gövdeyi birlikte tasarlıyor, cam kalınlığını ölçüye göre belirliyoruz.</p>
""",
    },
    {
        "slug": "karides-akvaryumu",
        "baslik": "Karides Akvaryumu Kurulumu: Neocaridina Rehberi | Tankled",
        "h1": "Karides akvaryumu: neocaridina ve amano karides için kurulum ve bakım rehberi",
        "aciklama": "Karides akvaryumu nasıl kurulur? Neocaridina (red cherry) ve amano karides için akvaryum boyutu, "
                    "su değerleri, filtre, bitki, yem ve üreme: adım adım rehber.",
        "tarih": "2026-10-29",
        "gorsel": "assets/galeri/bitkili-ahsap-akvaryum-kitaplik.webp", "gorsel_g": 1100, "gorsel_y": 825,
        "gorsel_alt": "Kitaplık rafında bitkili nano karides akvaryumu",
        "etiketler": ["karides akvaryumu", "neocaridina karides", "nano akvaryum"],
        "govde": """
<p>Karides akvaryumu, nano akvaryum dünyasının en keyifli ve en kolay başlangıçlarından biridir. Neocaridina (red cherry) karidesleri küçük, renkli ve dayanıklıdır; gün boyu bitkilerin ve taşların üzerinde yosun ve artık yem toplayarak akvaryumu canlı tutarlar. Bu rehberde karides akvaryumu kurmak için gerekenleri sırayla anlatıyoruz.</p>

<h2>Hangi karides türüyle başlanır?</h2>
<ul>
  <li><strong>Neocaridina davidi (red cherry, blue dream, yellow):</strong> Yeni başlayanlar için en kolay tür. Geniş su değeri aralığına uyum sağlar ve akvaryumda kendiliğinden ürer.</li>
  <li><strong>Amano karidesi (Caridina multidentata):</strong> Daha büyük ve en iyi yosun temizleyicilerden biridir; tatlı suda üremez.</li>
  <li><strong>Caridina (crystal red, taiwan bee):</strong> Yumuşak ve asidik su ister; deneyim kazandıktan sonra tercih edilmelidir.</li>
</ul>
<p>Türlerin ayrıntılı bilgilerini <a href="../../baliklar/">akvaryum balıkları ve karides rehberimizde</a> bulabilirsiniz.</p>

<h2>Akvaryum boyutu ve su değerleri</h2>
<p>Küçük bir neocaridina kolonisi için en az 10 litrelik bir akvaryum önerilir; hacim arttıkça su değerleri daha dengeli kalır. Neocaridina için uygun aralık genellikle 20–26 °C sıcaklık, 6,5–8 pH ve orta sertlikte sudur. Karidesler ani değişimlere hassastır; su değişimlerini küçük (%10–20) ve aynı sıcaklıkta yapın.</p>

<h2>Filtre, zemin ve bitkiler</h2>
<ul>
  <li><strong>Süngerli filtre:</strong> Yavru karidesleri emmez ve üzerinde karideslerin beslendiği biyofilm oluşur. Akvaryum motoru ya da dış filtre kullanılıyorsa girişine sünger takın.</li>
  <li><strong>Zemin:</strong> Neocaridina için sıradan akvaryum kumu ya da bitki toprağı yeterlidir.</li>
  <li><strong>Bitkiler:</strong> Java yosunu, christmas yosunu, anubias ve yüzey bitkileri karideslere saklanma ve beslenme alanı sağlar. Yosunu nasıl bağlayacağınızı <a href="../java-yosunu-akvaryum-yosunu/">java yosunu rehberimizde</a> anlattık. Uygun türler <a href="../../bitkiler/">akvaryum bitkileri rehberimizde</a>.</li>
</ul>

<h2>Suyu olgunlaştırın</h2>
<p>Karidesler yeni kurulmuş bir akvaryumda zorlanır. Akvaryumu bitkilerle en az 3–4 hafta çalıştırıp azot döngüsünün tamamlanmasını bekleyin; yüzeylerde ince bir biyofilm oluşması karidesler için idealdir. Kurulum adımları için <a href="../bitkili-akvaryum-kurulumu/">bitkili akvaryum kurulumu</a> yazımıza bakın.</p>

<h2>Yem ve bakım</h2>
<ul>
  <li><strong>Az yem:</strong> Karidesler akvaryumda kendi besinini büyük ölçüde bulur; 2–3 günde bir, birkaç saatte bitecek kadar karides yemi ya da haşlanmış sebze yeterlidir.</li>
  <li><strong>Bakırdan kaçının:</strong> Bakır içeren balık ilaçları ve bazı gübreler karidesler için zehirlidir.</li>
  <li><strong>Uygun komşular:</strong> Karidesleri büyük ya da yırtıcı balıklarla tutmayın. Betta bazen karides avlayabilir; bol bitki ve saklanma alanı riski azaltır.</li>
</ul>

<h2>Karides akvaryumu için doğru akvaryum</h2>
<p>Buhar kapaklı ve ışığı ayarlanabilir bir nano akvaryum, karides akvaryumunda sıcaklığı ve buharlaşmayı dengede tutmayı kolaylaştırır. Tankled akvaryumları Ankara Ostim'deki atölyemizde doğal ahşaptan elde üretilir; üç ışık tonlu LED aydınlatmasıyla bitkili bir karides akvaryumu için uygundur. Daha büyük bir karides kolonisi için <a href="../../ozel-olcu-akvaryum/">özel ölçü akvaryum</a> yaptırabilir, bakım ipuçları için <a href="../nano-akvaryum-bakimi/">nano akvaryum bakımı</a> yazımızı okuyabilirsiniz.</p>
""",
    },
    {
        "slug": 'eryaman-akvaryum',
        "baslik": 'Eryaman Akvaryum: Ahşap ve Mobilyalı Akvaryum | Tankled',
        "h1": "Eryaman akvaryum: Eryaman'da ahşap ve mobilyalı akvaryum, teslimat ve kurulum",
        "aciklama": "Eryaman akvaryum arayanlara: el yapımı ahşap ve mobilyalı akvaryum, betta ve nano akvaryum. Eryaman ve Etimesgut'a eve teslimat ve yerinde kurulum.",
        "tarih": "2026-10-31",
        "gorsel": 'assets/galeri/ahsap-akvaryum-salon-konsolu.webp', "gorsel_g": 1100, "gorsel_y": 825,
        "gorsel_alt": "Eryaman'da bir salonda konsol üzerinde ahşap gövdeli akvaryum",
        "etiketler": ['eryaman akvaryum', 'etimesgut akvaryum', 'mobilyalı akvaryum'],
        "govde": """
<p><strong>Eryaman akvaryum</strong> arayışınızda hazır cam bir kutu yerine evinizin dekorasyonuna uyan bir parça istiyorsanız doğru yerdesiniz. Tankled, Ostim'deki atölyesinde doğal ahşaptan el yapımı akvaryumlar üretiyor; Eryaman ve Etimesgut'taki evlere eve teslimat ve yerinde kurulum yapıyoruz. Atölyemiz Eryaman'a yakın olduğu için ürünü görmek ya da özel ölçü konuşmak da kolay.</p>

<h2>Eryaman evlerine uygun akvaryum seçimi</h2>
<p>Eryaman'daki konutların çoğu geniş salonlu site daireleridir. Bu salonlarda akvaryum genellikle TV ünitesinin yanında, bir konsolun üzerinde ya da salonla mutfak arasındaki geçişte durur. Böyle alanlar için iki seçenek öne çıkar:</p>
<ul>
  <li><strong>Mobilyalı akvaryum:</strong> Cam hazne ile ahşap gövde birlikte tasarlanır; ağırlığı güvenle taşır, kablolar gövdede kaybolur. Konsol, sehpa ya da TV ünitesi ölçünüze göre <a href="../../mobilyali-akvaryum/">mobilyalı akvaryum</a> üretiyoruz.</li>
  <li><strong>Masaüstü akvaryum:</strong> Çalışma odası, çocuk odası ya da komodin için 14 × 14 × 20 cm'lik <a href="../../betta-akvaryumu/">Betta Serisi</a>; üç ışık tonuyla akşamları abajur gibi de kullanılır.</li>
</ul>
<p>Salonunuz güneyden güneş alıyorsa akvaryumu doğrudan güneş gören pencere önüne koymayın; fazla ışık yosun yapar. Kaloriferin hemen yanı da su sıcaklığını oynatır. Uygun yeri kurulum sırasında birlikte belirliyoruz.</p>

<h2>Eryaman'da yeni taşınanlar için akvaryum</h2>
<p>Eryaman, son yıllarda çok sayıda ailenin taşındığı bir semt. Yeni bir evde akvaryum, salonu ilk günden yaşayan bir köşeye dönüştürür. Taşınma döneminde mobilya yerleşimi henüz netleşmediyse önce küçük bir masaüstü akvaryumla başlayıp, salon düzeni oturunca ölçüye göre mobilyalı akvaryuma geçebilirsiniz. Ahşap gövdenin tonunu parke, kapı ya da mutfak dolaplarınızla uyumlu seçiyoruz; böylece akvaryum sonradan eklenmiş bir eşya gibi değil, evin bir parçası gibi durur.</p>

<h2>Eryaman'a teslimat ve yerinde kurulum</h2>
<p>Siparişinizi Eryaman'daki adresinize teslim ediyor, akvaryumu yerinde kuruyoruz: zemin ve bitkiler yerleştirilir, ekipman bağlanır, su doldurulur. Kurulum gününün adım adım nasıl ilerlediğini <a href="../eryaman-akvaryum-kurulumu/">Eryaman akvaryum kurulumu</a> yazımızda anlattık. İsterseniz hazır kurulum setiyle teslim ederiz; ilk haftalarda suyun olgunlaşması ve bakım konusunda destek veririz. Teslim günü ve ayrıntılar için WhatsApp'tan bize yazmanız yeterli.</p>

<h2>Eryaman'da hangi akvaryumu kurmalı?</h2>
<ul>
  <li><strong>İlk akvaryum:</strong> Tek bir betta balığı ve kolay bitkilerle küçük bir nano akvaryum; kurulumu <a href="../betta-akvaryumu-kurulumu/">betta akvaryumu kurulum rehberimizde</a>.</li>
  <li><strong>Çocuklu aileler:</strong> Buhar kapaklı, kapağı sürgülü bir akvaryum hem güvenli hem bakımı kolaydır; balık bakımını öğrenmek için <a href="../evde-balik-beslemek/">evde balık beslemek</a> yazımıza bakın.</li>
  <li><strong>Bitki sevenler:</strong> <a href="../../teraryum/">Teraryum</a> ya da bol bitkili bir akvaryum; balık bakımı istemeyenler için güzel bir alternatif.</li>
</ul>

<h2>Sık sorulanlar</h2>
<p><strong>Eryaman'a teslimat ve kurulum yapıyor musunuz?</strong> Evet. Eryaman ve Etimesgut'a eve teslimat ve yerinde kurulum yapıyoruz.</p>
<p><strong>Eryaman'dan atölyenizi ziyaret edebilir miyim?</strong> Evet; atölyemiz Ostim OSB'de, pazartesi–cumartesi 10:00–16:00 arası açık.</p>
<p><strong>Özel ölçü yaptırabilir miyim?</strong> Evet; nişinizin ya da ünitenizin ölçüsünü gönderin, size uygun <a href="../../ozel-olcu-akvaryum/">özel ölçü akvaryum</a> tasarlayalım.</p>

<h2>Eryaman'dan atölyemize</h2>
<p>Eryaman'dan Ostim'e geçip atölyemizde Betta ve Nano serilerini yerinde görebilirsiniz; adresimiz Ostim OSB, 100. Yıl Bulvarı. Pazartesi–cumartesi 10:00–16:00 arası açığız. Gelmeden önce WhatsApp'tan yazarsanız istediğiniz modeli ve ahşap desenlerini hazır ederiz.</p>
""",
    },
    {
        "slug": 'batikent-akvaryum',
        "baslik": 'Batıkent Akvaryum: El Yapımı Ahşap Akvaryum | Tankled',
        "h1": "Batıkent akvaryum: Batıkent'te el yapımı ahşap akvaryum, teslimat ve kurulum",
        "aciklama": "Batıkent akvaryum: Ostim'deki atölyemizde üretilen ahşap, mobilyalı ve betta akvaryumlar. Batıkent'e eve teslimat, yerinde kurulum ve bakım desteği.",
        "tarih": "2026-10-31",
        "gorsel": 'assets/galeri/kirmizi-betta-akvaryumu-aydinlik-salon.webp', "gorsel_g": 1100, "gorsel_y": 825,
        "gorsel_alt": "Batıkent'te aydınlık bir salonda ahşap gövdeli betta akvaryumu",
        "etiketler": ['batıkent akvaryum', 'batıkent akvaryumcu', 'ahşap akvaryum'],
        "govde": """
<p><strong>Batıkent akvaryum</strong> arayanlar için en büyük avantaj, Tankled atölyesinin hemen yanı başında olmasıdır: Ostim, Batıkent'in komşusu. Doğal ahşaptan el yapımı akvaryumlarımızı atölyede görebilir, Batıkent'teki evinize eve teslimat ve yerinde kurulum hizmetiyle alabilirsiniz.</p>

<h2>Batıkent'te akvaryum alırken nelere bakmalı?</h2>
<p>Batıkent'te kooperatif ve site daireleri yaygındır; salonlar genellikle balkonla birleşir ve gün boyu bol ışık alır. Bu yüzden akvaryumun yeri seçilirken üç noktaya dikkat edin:</p>
<ul>
  <li><strong>Işık:</strong> Akvaryumu balkon kapısının ya da pencerenin tam önüne koymayın. Doğal güneş yosunu hızlandırır; akvaryumun kendi LED ışığı yeterlidir.</li>
  <li><strong>Zemin:</strong> Su dolu bir akvaryum litre başına yaklaşık 1 kg gelir. Eski bir sehpa yerine akvaryumla birlikte tasarlanmış bir gövde kullanın; ayrıntılar <a href="../akvaryum-sehpasi-olculeri/">akvaryum sehpası ölçüleri</a> yazımızda.</li>
  <li><strong>Priz ve erişim:</strong> Akvaryumun üstünde bakım için 15–20 cm boşluk ve yakında bir priz olmalı.</li>
</ul>

<h2>Batıkent'e uygun Tankled modelleri</h2>
<ul>
  <li><strong>Betta Serisi (14 × 14 × 20 cm):</strong> Komodin, masa ya da kitaplık rafı için; üç ışık tonlu LED. <a href="../../betta-akvaryumu/">Betta akvaryumu</a> sayfasında ayrıntılar.</li>
  <li><strong>Nano Serisi:</strong> Biraz daha geniş bir bitkili akvaryum isteyenler için; bakım ipuçları <a href="../nano-akvaryum-bakimi/">nano akvaryum bakımı</a> yazımızda.</li>
  <li><strong>Mobilyalı ve özel ölçü:</strong> Salon nişine ya da TV ünitesine tam oturan <a href="../../mobilyali-akvaryum/">mobilyalı akvaryum</a>.</li>
  <li><strong>Aydınlatma:</strong> Mevcut akvaryumunuz için 30–40 cm ince alüminyum LED aydınlatma barı.</li>
</ul>

<h2>Batıkent'te balkon ve salon için fikirler</h2>
<p>Batıkent'te pek çok salon kapalı balkonla birleşiktir. Bu alanı doğrudan güneş almayan bir köşesinde ışıklı bir teraryum ya da bitkili nano akvaryumla değerlendirebilirsiniz. Akşamları 3000K sıcak ışıkta akvaryum, salonda dekoratif bir abajur gibi görünür; gündüz 6500K gün ışığıyla bitkiler büyür. Çocukların odasında ise bir betta balığı, sorumluluk duygusunu öğreten küçük ve sakin bir arkadaştır. Fikirler için <a href="../dekoratif-abajur-fikirleri/">dekoratif abajur fikirleri</a> yazımıza bakabilirsiniz.</p>

<h2>Batıkent'e teslimat ve yerinde kurulum</h2>
<p>Batıkent'teki adresinize teslim ediyor, akvaryumu yerinde kuruyoruz. Kurulumda zemini, bitkileri ve ekipmanı yerleştiriyor, suyu dolduruyoruz; isteyene hazır kurulum seti sunuyoruz. Atölyemiz çok yakın olduğu için kurulumdan sonra bakım sorularınızda da hızlıca destek olabiliyoruz.</p>

<h2>Sık sorulanlar</h2>
<p><strong>Batıkent'e teslimat ve kurulum yapıyor musunuz?</strong> Evet, Batıkent'e eve teslimat ve yerinde kurulum yapıyoruz.</p>
<p><strong>Batıkent'ten atölyeye nasıl gelirim?</strong> Atölyemiz Ostim OSB, 100. Yıl Bulvarı'nda; pazartesi–cumartesi 10:00–16:00 arası açığız.</p>
<p><strong>Bitkili akvaryum kurmak zor mu?</strong> Hayır; kolay bitkilerle başlamak için <a href="../bitkili-akvaryum-kurulumu/">bitkili akvaryum kurulumu</a> rehberimize bakın.</p>

<h2>Batıkent'e en yakın akvaryum atölyesi</h2>
<p>Batıkent'ten birkaç dakikalık yoldaki atölyemiz Ostim OSB, 100. Yıl Bulvarı'nda; pazartesi–cumartesi 10:00–16:00 arası ziyaret edebilirsiniz. Ölçü almak, ahşap tonu seçmek ya da sadece akvaryumları incelemek için uğrayın; sipariş için WhatsApp'tan da yazabilirsiniz.</p>
""",
    },
    {
        "slug": 'yenimahalle-akvaryum',
        "baslik": 'Yenimahalle Akvaryum: Ostim Atölyesinden | Tankled',
        "h1": 'Yenimahalle akvaryum: Ostim atölyemizden el yapımı akvaryum, teslimat ve kurulum',
        "aciklama": "Yenimahalle akvaryum: Ostim OSB'deki atölyemizde üretilen ahşap, mobilyalı ve betta akvaryumlar. Yenimahalle'ye eve teslimat ve yerinde kurulum.",
        "tarih": "2026-10-31",
        "gorsel": 'assets/galeri/el-yapimi-akvaryum-atolyesi.webp', "gorsel_g": 1100, "gorsel_y": 825,
        "gorsel_alt": "Ostim Yenimahalle'deki atölyede el yapımı Tankled akvaryumlar",
        "etiketler": ['yenimahalle akvaryum', 'ostim akvaryum', 'el yapımı akvaryum'],
        "govde": """
<p><strong>Yenimahalle akvaryum</strong> aramasının en yakın cevabı Tankled'in kendi atölyesidir: akvaryumlarımızı Yenimahalle sınırları içindeki Ostim OSB'de, doğal ahşaptan elde üretiyoruz. Yenimahalle'nin tüm mahallelerine (Demetevler, Karşıyaka, Ergazi, Batıkent ve çevresi) eve teslimat ve yerinde kurulum yapıyoruz.</p>

<h2>Akvaryumu üretildiği yerde görün</h2>
<p>Bir akvaryumu fotoğraftan seçmek zordur; ahşabın dokusunu, camın işçiliğini ve ışığın tonunu yerinde görmek gerekir. Yenimahalle'de oturuyorsanız atölyemize uğrayıp Betta Serisi'ni, Nano Serisi'ni ve aydınlatma ürünlerimizi inceleyebilir, ahşap desenini kendiniz seçebilirsiniz. Her gövde elde yapıldığı için deseni birbirinden farklıdır.</p>

<h2>Yenimahalle'de akvaryum için öneriler</h2>
<ul>
  <li><strong>Apartman daireleri:</strong> Kompakt ve buhar kapaklı bir <a href="../../betta-akvaryumu/">betta akvaryumu</a> az yer kaplar, buharlaşmayı ve bakımı azaltır.</li>
  <li><strong>Geniş salonlar:</strong> Konsol ya da TV ünitesiyle bütünleşen <a href="../../mobilyali-akvaryum/">mobilyalı akvaryum</a>.</li>
  <li><strong>Ofisler ve iş yerleri:</strong> Ostim ve İvedik'teki ofisler için masa üstü akvaryum ya da ışıklı bitki saksısı; fikirler <a href="../masa-ustu-bitki-saksisi-ofis/">ofis bitki saksısı</a> yazımızda.</li>
  <li><strong>Balık istemeyenler:</strong> Aynı ahşap gövdeyle <a href="../../teraryum/">teraryum</a> ya da <a href="../../paludaryum/">paludaryum</a>.</li>
</ul>

<h2>Yenimahalle'de iş yerleri için akvaryum</h2>
<p>Ostim, İvedik ve Yenimahalle'deki ofis, mağaza ve klinikler için akvaryum, bekleme alanını sakinleştiren ve müşteride iz bırakan bir detaydır. İş yerlerinde bakım kolaylığı önemli olduğu için low-tech, bol bitkili ve buhar kapaklı akvaryumlar öneriyoruz; haftada bir kısa su değişimi yeterli olur. Resepsiyon bankosu ya da toplantı odası için ölçüye göre <a href="../../ozel-olcu-akvaryum/">özel ölçü akvaryum</a> üretiyor, logonuza uygun ahşap tonu seçebiliyoruz. Balık bakımı istemeyen iş yerleri için ışıklı teraryum iyi bir alternatiftir.</p>

<h2>Yenimahalle'ye teslimat, kurulum ve bakım desteği</h2>
<p>Akvaryumunuzu Yenimahalle'deki adresinize teslim ediyor ve yerinde kuruyoruz. Kurulumdan sonra suyun olgunlaşması, bitki seçimi ve balık ekleme zamanı gibi konularda destek veriyoruz. Bakımın temellerini <a href="../ankara-akvaryum-bakim-hizmeti/">Ankara akvaryum bakım</a> yazımızda anlattık.</p>

<h2>Sık sorulanlar</h2>
<p><strong>Yenimahalle'ye teslimat ve kurulum yapıyor musunuz?</strong> Evet; Yenimahalle'nin tüm mahallelerine eve teslimat ve yerinde kurulum yapıyoruz.</p>
<p><strong>Ostim'deki atölye nerede?</strong> Ostim OSB, 100. Yıl Bulvarı, 06374 Yenimahalle/Ankara.</p>
<p><strong>Çalışma saatleriniz nedir?</strong> Pazartesi–cumartesi 10:00–16:00; pazar kapalıyız.</p>

<h2>Ostim'deki atölyemiz</h2>
<p>Yenimahalle'deki atölyemiz Ostim OSB, 100. Yıl Bulvarı, 06374 adresinde. Pazartesi–cumartesi 10:00–16:00 arası kapımız açık; pazar günleri kapalıyız. Siparişlerinizi WhatsApp'tan da alıyoruz; Ankara dışındaki müşterilerimize 81 ile kargo gönderiyoruz.</p>
""",
    },
    {
        "slug": 'sincan-akvaryum',
        "baslik": 'Sincan Akvaryum: Ahşap ve Betta Akvaryumu | Tankled',
        "h1": "Sincan akvaryum: Sincan'da ahşap akvaryum, teraryum, teslimat ve kurulum",
        "aciklama": "Sincan akvaryum arayanlara: el yapımı ahşap akvaryum, betta akvaryumu, teraryum ve paludaryum. Sincan'a eve teslimat ve yerinde kurulum.",
        "tarih": "2026-10-31",
        "gorsel": 'assets/galeri/yosunlu-teraryum-ahsap-masa.webp', "gorsel_g": 880, "gorsel_y": 1100,
        "gorsel_alt": "Sincan'da ahşap masa üzerinde bitkili Tankled teraryum",
        "etiketler": ['sincan akvaryum', 'sincan akvaryumcu', 'teraryum'],
        "govde": """
<p><strong>Sincan akvaryum</strong> arayanlar için Tankled; Ostim'deki atölyesinde doğal ahşaptan üretilen akvaryum, teraryum ve paludaryumlarıyla yakın bir adres. Sincan'daki evlere ve iş yerlerine eve teslimat ve yerinde kurulum yapıyoruz; ürünleri atölyede görmek isterseniz de bekleriz.</p>

<h2>Sincan'da akvaryum mu, teraryum mu?</h2>
<p>Sincan'da müstakil ve bahçeli evler de, yeni site daireleri de yaygındır. Akvaryum ya da teraryum seçerken evinizin düzenine ve ne kadar bakım ayırabileceğinize bakın:</p>
<ul>
  <li><strong>Balık akvaryumu:</strong> Canlı bir su dünyası isteyenlere; bir betta balığıyla küçük bir akvaryum en kolay başlangıçtır. Bkz. <a href="../../betta-akvaryumu/">Betta Serisi</a>.</li>
  <li><strong>Teraryum:</strong> Yosun ve tropik bitkilerle kapalı bir mini orman; su değişimi gerektirmez. <a href="../teraryum-nasil-yapilir/">Teraryum nasıl yapılır</a> yazımızda adımlar var.</li>
  <li><strong>Paludaryum:</strong> Su ve kara bölümü bir arada; yengeç ya da semender gibi canlılar ve bitkiler için. <a href="../../paludaryum/">Paludaryum</a> sayfamıza bakın.</li>
  <li><strong>Karides akvaryumu:</strong> Renkli neocaridina karidesleriyle bakımı kolay bir nano akvaryum; <a href="../karides-akvaryumu/">karides akvaryumu rehberi</a>.</li>
</ul>

<h2>Sincan'ın iklimine dikkat</h2>
<p>Ankara'nın batısında kışlar soğuk geçer; ısıtması zayıf odalarda tropik balıklar için küçük bir akvaryum ısıtıcısı gerekebilir. Akvaryumu dış kapıya ve soğuk pencereye yakın koymayın, kaloriferin hemen yanından da kaçının. Yazın doğrudan güneş alan yerler suyu ısıtır ve yosun yapar. Kurulum günü evinizde en uygun köşeyi beraber seçiyoruz.</p>

<h2>Sincan'da çocuklar için ilk akvaryum</h2>
<p>Bahçeli evlerde büyüyen çocuklar doğayı yakından tanır; evin içinde küçük bir akvaryum ya da teraryum bu merakı dört mevsim sürdürür. İlk akvaryum için küçük, kapaklı ve ışığı ayarlanabilir bir model seçin; bir betta balığı ya da birkaç karidesle başlayın. Yemleme ve haftalık su değişimini çocukla birlikte yapmak hem eğlenceli hem öğreticidir. Hangi canlıların uygun olduğunu <a href="../../baliklar/">akvaryum balıkları rehberimizde</a>, bitki seçeneklerini <a href="../../bitkiler/">bitkiler rehberimizde</a> bulabilirsiniz.</p>

<h2>Sincan'a teslimat ve yerinde kurulum</h2>
<p>Siparişinizi Sincan'daki adresinize teslim edip yerinde kuruyoruz: zemin, bitki ve ekipman yerleştirilir, su doldurulur. Hazır kurulum seti isteyebilir, ilk haftalarda bakım konusunda bize danışabilirsiniz. İlk kez akvaryum kuracaksanız <a href="../evde-balik-beslemek/">evde balık beslemek</a> rehberimiz iyi bir başlangıç.</p>

<h2>Sık sorulanlar</h2>
<p><strong>Sincan'a teslimat ve kurulum yapıyor musunuz?</strong> Evet; Sincan'a eve teslimat ve yerinde kurulum yapıyoruz.</p>
<p><strong>Akvaryum dışında ne üretiyorsunuz?</strong> Teraryum, paludaryum, ahşap LED avize ve akvaryum aydınlatma barı.</p>
<p><strong>Atölyenizi ziyaret edebilir miyim?</strong> Evet; Ostim OSB'deki atölyemiz pazartesi–cumartesi 10:00–16:00 arası açık.</p>

<h2>Sincan'dan sipariş ve ziyaret</h2>
<p>Sincan'dan siparişinizi WhatsApp'tan verebilir ya da Ostim OSB, 100. Yıl Bulvarı'ndaki atölyemize gelip ürünleri yerinde görebilirsiniz. Atölyemiz pazartesi–cumartesi 10:00–16:00 arası açık. Hazır kurulum seti, ahşap tonu ve ölçü seçimini ziyaretinizde birlikte yapabiliriz.</p>
""",
    },
    {
        "slug": 'lepistes-baligi-bakimi',
        "baslik": 'Lepistes (Guppy) Balığı Bakımı ve Akvaryumu | Tankled',
        "h1": 'Lepistes balığı bakımı: lepistes (guppy) akvaryumu, beslenme ve üreme rehberi',
        "aciklama": 'Lepistes balığı bakımı: lepistes akvaryumu kaç litre olmalı, su sıcaklığı, yem, erkek-dişi oranı, üreme ve yavru bakımı. Guppy için başlangıç rehberi.',
        "tarih": "2026-11-03",
        "gorsel": 'assets/baliklar/lepistes.webp', "gorsel_g": 800, "gorsel_y": 600,
        "gorsel_alt": 'Renkli kuyruklu lepistes (guppy) balığı',
        "etiketler": ['lepistes', 'lepistes balığı bakımı', 'guppy'],
        "govde": """
<p>Lepistes (guppy, <em>Poecilia reticulata</em>), son aylarda Türkiye'de en çok aranan akvaryum balıklarından biri. Renkli kuyrukları, sakin karakteri ve kolay bakımıyla yeni başlayanların ilk tercihi. Bu rehberde lepistes balığı bakımını; akvaryum boyutundan yeme, erkek–dişi oranından üremeye kadar adım adım anlatıyoruz.</p>

<h2>Lepistes balığını tanıyalım</h2>
<ul>
  <li><strong>Boyut:</strong> Erkekler 3–4 cm, dişiler 5–6 cm.</li>
  <li><strong>Su sıcaklığı:</strong> 22–28 °C; ideal aralık 24–26 °C.</li>
  <li><strong>pH:</strong> 7,0–8,0; hafif sert suyu sever.</li>
  <li><strong>Karakter:</strong> Barışçıl, sürü halinde yaşar; canlı doğuran (yumurta değil yavru doğuran) bir türdür.</li>
  <li><strong>Ömür:</strong> İyi koşullarda genellikle 2–3 yıl.</li>
</ul>

<h2>Lepistes akvaryumu kaç litre olmalı?</h2>
<p>Lepistesler küçük balıklardır ama hareketli ve kalabalık yaşarlar; hızla da çoğalırlar. Küçük bir grup için en az 30 litre önerilir; hacim büyüdükçe su değerleri daha dengeli kalır. 5–10 litrelik nano akvaryumlar lepistes için küçüktür; bu boyutta tek bir betta balığı ya da karides daha uygundur. Lepistes akvaryumunu bol bitkiyle kurun: java yosunu ve yüzey bitkileri hem suyu temizler hem de yavrulara saklanma alanı olur. Kurulum için <a href="../bitkili-akvaryum-kurulumu/">bitkili akvaryum kurulumu</a> ve <a href="../evde-balik-beslemek/">evde balık beslemek</a> yazılarımıza bakın.</p>

<h2>Erkek–dişi oranı neden önemli?</h2>
<p>Erkek lepistesler dişileri sürekli kovalar. Dişilerin yorulmaması için her erkeğe 2–3 dişi düşecek şekilde grup kurun. Üreme istemiyorsanız yalnızca erkeklerden oluşan bir grup tutabilirsiniz; erkekler zaten en renkli olanlardır.</p>

<h2>Lepistes ne yer? Beslenme</h2>
<ul>
  <li><strong>Pul ve granül yem:</strong> Temel besin; günde 1–2 kez, 2–3 dakikada bitecek kadar verin.</li>
  <li><strong>Canlı ve dondurulmuş yem:</strong> Artemia ve dafniya haftada birkaç kez renkleri canlandırır.</li>
  <li><strong>Sebze:</strong> Haşlanmış ıspanak ya da bezelye sindirime yardımcı olur.</li>
</ul>
<p>Fazla yem suyu bozar; akvaryumda kalan yemi birkaç dakika sonra alın.</p>

<h2>Lepistes üremesi ve yavru bakımı</h2>
<p>Lepistes dişisi yaklaşık 4 haftalık gebelikten sonra tek seferde 20–50 yavru doğurabilir. Yetişkinler yavruları yiyebildiği için yoğun yosun ve yüzey bitkileri yavruların hayatta kalmasını sağlar; isterseniz doğumdan önce dişiyi ayrı bir yavruluğa alabilirsiniz. Yavrular toz yem ya da ezilmiş pul yemle beslenir ve birkaç ayda yetişkin boyuna ulaşır. Akvaryumunuzun kısa sürede kalabalıklaşmaması için grup büyüklüğünü kontrol edin.</p>

<h2>Lepistes ve betta aynı akvaryumda olur mu?</h2>
<p>Önerilmez. Erkek betta, lepistesin uzun ve renkli kuyruğunu rakip sanıp saldırabilir; lepistesler de bettanın yüzgeçlerini çekiştirebilir. Lepistes için ayrı, daha geniş bir akvaryum kurmak en doğrusudur. Betta için uygun kurulumu <a href="../betta-akvaryumu-kurulumu/">betta akvaryumu kurulum</a> rehberimizde anlattık.</p>

<h2>Lepistesle uyumlu canlılar</h2>
<p>Neon tetra, rasbora, corydoras, otocinclus, nerit salyangozu, amano karidesi ve <a href="../plati-baligi-bakimi/">plati</a> lepistesle uyumludur. Tüm türlerin boyut, sıcaklık ve pH bilgilerini <a href="../../baliklar/">akvaryum balıkları rehberimizde</a> bulabilirsiniz.</p>

<h2>Lepistes akvaryumu için Tankled</h2>
<p>Tankled akvaryumları Ankara Ostim'deki atölyemizde doğal ahşaptan elde üretilir. Bir lepistes grubu için yeterli hacimde <a href="../../ozel-olcu-akvaryum/">özel ölçü akvaryum</a> ya da salonunuza uyan bir <a href="../../mobilyali-akvaryum/">mobilyalı akvaryum</a> tasarlayabiliriz. Sipariş ve bilgi için WhatsApp'tan bize yazabilirsiniz.</p>
""",
    },
    {
        "slug": 'java-yosunu-akvaryum-yosunu',
        "baslik": 'Java Yosunu (Moss) Bakımı: Akvaryum Yosunu Rehberi | Tankled',
        "h1": 'Java yosunu ve akvaryum yosunu (moss) bitkisi: ekme, bağlama ve bakım rehberi',
        "aciklama": 'Java yosunu (moss bitkisi) nasıl ekilir ve bakılır? Akvaryum yosunu türleri, odun ve taşa bağlama, ışık, sıcaklık ve yosun duvarı. Low-tech rehber.',
        "tarih": "2026-11-03",
        "gorsel": 'assets/yosunlu-betta-akvaryumu.webp', "gorsel_g": 1195, "gorsel_y": 1600,
        "gorsel_alt": 'Yosunlu ahşap gövdeli akvaryumda betta balığı',
        "etiketler": ['java yosunu', 'moss bitkisi', 'akvaryum yosunu'],
        "govde": """
<p>"Moss bitkisi" ve java yosunu aramaları son aylarda hızla artıyor. Akvaryum yosunları; CO₂ ve özel gübre istemeyen, düşük ışıkta büyüyen, odun ve taşları doğal bir yeşil örtüyle kaplayan su bitkileridir. Bu rehberde java yosunu başta olmak üzere akvaryum yosunlarını nasıl ekeceğinizi, bağlayacağınızı ve bakımını anlatıyoruz.</p>

<h2>Java yosunu nedir?</h2>
<p>Java yosunu (<em>Taxiphyllum barbieri</em>), Güneydoğu Asya kökenli, köksüz bir su yosunudur. Toprağa ekilmez; odun, taş ya da filelere tutunarak büyür. Yaklaşık 18–28 °C suda ve geniş bir pH aralığında yaşar, düşük-orta ışıkta yavaş ama kesintisiz büyür. Bu yüzden low-tech ve nano akvaryumların en kolay bitkilerinden biridir.</p>

<h2>Akvaryum yosunu türleri</h2>
<ul>
  <li><strong>Java yosunu:</strong> En dayanıklı ve en kolay tür; dağınık, doğal bir görünüm verir.</li>
  <li><strong>Christmas yosunu:</strong> Dalları çam ağacı gibi düzenli dizilir; aquascape'te sık kullanılır.</li>
  <li><strong>Flame yosunu:</strong> Yukarı doğru alev gibi kıvrılarak büyür.</li>
  <li><strong>Marimo:</strong> Gerçek bir yosun değil, top şeklinde bir yeşil alg; serin suyu sever ve çok yavaş büyür.</li>
</ul>
<p>Tüm yosun ve bitki türlerinin ışık ve sıcaklık ihtiyaçları <a href="../../bitkiler/">akvaryum bitkileri rehberimizde</a>.</p>

<h2>Java yosunu nasıl ekilir? Bağlama yöntemleri</h2>
<ol>
  <li><strong>Odun ya da taşa bağlama:</strong> İnce bir yosun tutamını oduna yayın ve misina ya da pamuk iple sarın. Pamuk ip birkaç haftada çürür; o zamana kadar yosun tutunmuş olur.</li>
  <li><strong>Akvaryuma uygun yapıştırıcı:</strong> Siyanoakrilat jel yapıştırıcıyla küçük parçaları taşa sabitleyebilirsiniz.</li>
  <li><strong>Yosun duvarı ve halı:</strong> Yosunu iki paslanmaz fileler arasına yayıp arka cama ya da zemine yerleştirin; birkaç ayda yeşil bir duvar ya da halı oluşur.</li>
</ol>

<h2>Java yosunu bakımı</h2>
<ul>
  <li><strong>Işık:</strong> Düşük-orta ışık yeterli; günde 6–8 saat. Çok güçlü ışık yosunun arasında ip yosunu (alg) büyütebilir.</li>
  <li><strong>Akış ve temizlik:</strong> Yosun artık yem ve tortu tutar; su değişiminde hortumla üzerinden hafifçe çekin.</li>
  <li><strong>Budama:</strong> Fazla uzayan kısımları makasla kesin; kesilen parçalar yeni bir yere bağlanabilir.</li>
  <li><strong>Gübre:</strong> Low-tech akvaryumda çoğu zaman gerekmez; çok yavaş büyüyorsa az miktarda sıvı gübre verilebilir.</li>
</ul>

<h2>Yosun hangi canlılar için faydalı?</h2>
<p>Akvaryum yosunu karidesler için hem besin (üzerinde biyofilm oluşur) hem saklanma alanıdır; <a href="../karides-akvaryumu/">karides akvaryumu</a> kuranlar için neredeyse zorunludur. Lepistes ve diğer canlı doğuran balıkların yavruları da yosunun içinde saklanarak hayatta kalır; ayrıntılar <a href="../lepistes-baligi-bakimi/">lepistes balığı bakımı</a> yazımızda. Betta balığı da dinlenmek için yoğun yosunlu köşeleri sever.</p>

<h2>Yosunlu bir nano akvaryum kurun</h2>
<p>Tankled Betta Serisi gibi buhar kapaklı ve ışığı ayarlanabilir bir nano akvaryum, java yosunu için idealdir: düşük ışık modunda yosun düzenli büyür, kapak buharlaşmayı azaltır. Doğal ahşap gövdeli akvaryumlarımızı Ankara Ostim'deki atölyemizde üretiyoruz; <a href="../../betta-akvaryumu/">Betta Serisi</a> ve <a href="../nano-akvaryum-bakimi/">nano akvaryum bakımı</a> sayfalarımızda ayrıntılar var.</p>
""",
    },
    {
        "slug": 'japon-baligi-bakimi',
        "baslik": 'Japon Balığı Bakımı: Akvaryum, Fanus ve Yem | Tankled',
        "h1": 'Japon balığı bakımı: japon balığı akvaryumu, su sıcaklığı, yem ve sık yapılan hatalar',
        "aciklama": 'Japon balığı bakımı: japon balığı fanusta yaşar mı, akvaryum kaç litre olmalı, su sıcaklığı, filtre, yem ve ömür. Yeni başlayanlar için rehber.',
        "tarih": "2026-11-05",
        "gorsel": 'assets/ahsap-nano-akvaryum-ve-teraryum-ikili.webp', "gorsel_g": 896, "gorsel_y": 1190,
        "gorsel_alt": 'Ahşap gövdeli cam akvaryumlar',
        "etiketler": ['japon balığı', 'japon balığı bakımı', 'akvaryum balıkları'],
        "govde": """
<p>Japon balığı (<em>Carassius auratus</em>) son haftalarda Türkiye'de en hızlı yükselen akvaryum balığı aramalarından biri. Çoğu evin ilk balığıdır; ama en çok yanlış bakılan balık da odur. Bu rehberde japon balığı bakımını; doğru akvaryumdan beslemeye, sıcaklıktan ömrüne kadar anlatıyoruz.</p>

<h2>Japon balığı fanusta yaşar mı?</h2>
<p>Kısa cevap: sağlıklı yaşamaz. Japon balığı sanıldığı gibi küçük kalmaz; iyi koşullarda 15–20 cm'ye kadar büyür ve 10 yılı aşkın yaşayabilir. Çok atık ürettiği için küçük, filtresiz bir fanusta su birkaç gün içinde amonyakla kirlenir. Fanus, japon balığının ömrünü kısaltan en yaygın hatadır.</p>

<h2>Japon balığı akvaryumu kaç litre olmalı?</h2>
<ul>
  <li><strong>Tek bir japon balığı için:</strong> en az 60–80 litre.</li>
  <li><strong>Her ek balık için:</strong> yaklaşık 30–40 litre daha.</li>
  <li><strong>Filtre:</strong> Akvaryum hacminin en az 3–4 katını saatte dolaştıran güçlü bir filtre gerekir.</li>
  <li><strong>Kapak:</strong> Japon balıkları zıplayabilir; kapaklı akvaryum tercih edin.</li>
</ul>
<p>Bu yüzden 5–20 litrelik nano akvaryumlar japon balığı için uygun değildir; bu boyutlar betta, karides ya da küçük sürü balıkları içindir. Japon balığı için ölçüye göre bir <a href="../../ozel-olcu-akvaryum/">özel ölçü akvaryum</a> ya da ağırlığı güvenle taşıyan bir <a href="../../mobilyali-akvaryum/">mobilyalı akvaryum</a> doğru seçimdir.</p>

<h2>Su sıcaklığı ve değerleri</h2>
<p>Japon balığı soğuk su balığıdır; 18–23 °C arasındaki oda sıcaklığı ona uygundur ve çoğu zaman ısıtıcı gerekmez. pH 7,0–8,0 aralığını sever. Tropik balıklarla (betta, neon tetra gibi) aynı akvaryumda tutulmamalıdır; sıcaklık ihtiyaçları farklıdır.</p>

<h2>Japon balığı ne yer? Beslenme</h2>
<ul>
  <li><strong>Japon balığı yemi:</strong> Batan granül yem, yüzen pul yeme göre daha iyidir; yüzeyden hava yutmayı ve şişkinliği azaltır.</li>
  <li><strong>Sebze:</strong> Haşlanmış bezelye (kabuğu soyulmuş) ve ıspanak sindirime yardımcı olur.</li>
  <li><strong>Miktar:</strong> Günde 1–2 kez, 1–2 dakikada bitecek kadar. Japon balığı sürekli yem ister gibi görünür; fazla yem en büyük su kirliliği nedenidir.</li>
</ul>

<h2>Bakım: su değişimi ve temizlik</h2>
<p>Haftada bir suyun %25–30'unu şartlandırılmış, aynı sıcaklıktaki suyla değiştirin ve dipteki artıkları sifonla çekin. Filtre süngerini musluk suyunda değil, akvaryumdan çektiğiniz suda çalkalayın; faydalı bakteriler korunur. Yeni akvaryumu balık eklemeden önce 2–4 hafta olgunlaştırın; ayrıntılar <a href="../evde-balik-beslemek/">evde balık beslemek</a> yazımızda.</p>

<h2>Japon balığı türleri</h2>
<p>Uzun gövdeli "komet" ve "şubunkin" türleri hızlı yüzer ve daha büyük akvaryum ister. Yuvarlak gövdeli "fantezi" türler (oranda, ryukin, teleskop göz) daha yavaş yüzer; sivri dekorlardan kolay yaralanabilecekleri için yumuşak bitkiler ve pürüzsüz taşlar kullanın. Hızlı ve yavaş türleri aynı akvaryuma koymamak yem rekabetini azaltır.</p>

<h2>Japon balığına uygun bitkiler</h2>
<p>Japon balıkları yumuşak yapraklı bitkileri yiyebilir. Anubias, java eğreltisi ve <a href="../java-yosunu-akvaryum-yosunu/">java yosunu</a> gibi sert yapraklı, oduna bağlanan bitkiler hem dayanır hem de suyu temizler. Diğer seçenekler için <a href="../../bitkiler/">akvaryum bitkileri rehberimize</a> bakın.</p>

<h2>Sık sorulanlar</h2>
<p><strong>Japon balığı kaç yıl yaşar?</strong> Doğru akvaryum ve bakımla 10–15 yıl, hatta daha fazla yaşayabilir.</p>
<p><strong>Japon balığı için ısıtıcı gerekir mi?</strong> Genellikle hayır; 18–23 °C oda sıcaklığı yeterlidir.</p>
<p><strong>Japon balığı ve betta birlikte yaşar mı?</strong> Hayır; sıcaklık ihtiyaçları ve karakterleri farklıdır. Betta için <a href="../betta-akvaryumu-kurulumu/">betta akvaryumu kurulum</a> rehberimize bakın.</p>
""",
    },
    {
        "slug": 'plati-baligi-bakimi',
        "baslik": 'Plati (Platy) Balığı Bakımı ve Üretimi | Tankled',
        "h1": 'Plati balığı bakımı: platy akvaryumu, beslenme, renkler ve üreme',
        "aciklama": 'Plati (platy) balığı bakımı: akvaryum kaç litre olmalı, su sıcaklığı, yem, uyumlu balıklar, renk çeşitleri, üreme ve yavru bakımı. Kolay başlangıç balığı.',
        "tarih": "2026-11-05",
        "gorsel": 'assets/bitkili-nano-akvaryum.webp', "gorsel_g": 896, "gorsel_y": 1195,
        "gorsel_alt": 'Bitkili ahşap gövdeli akvaryum',
        "etiketler": ['plati balığı', 'platy', 'canlı doğuran balıklar'],
        "govde": """
<p>Plati (platy, <em>Xiphophorus maculatus</em>) son dönemde aramaları hızla artan, yeni başlayanlar için en kolay akvaryum balıklarından biri. Kırmızı, turuncu, sarı, mavi ve "mickey mouse" desenli renk çeşitleri, sakin karakteri ve dayanıklılığıyla hem çocuklu evlerde hem de ilk akvaryumda çok sevilir. Bu rehberde plati balığı bakımını adım adım anlatıyoruz.</p>

<h2>Plati balığını tanıyalım</h2>
<ul>
  <li><strong>Boyut:</strong> 4–6 cm.</li>
  <li><strong>Su sıcaklığı:</strong> 20–26 °C.</li>
  <li><strong>pH:</strong> 7,0–8,0; orta sert suyu sever.</li>
  <li><strong>Karakter:</strong> Barışçıl, grup halinde yaşar.</li>
  <li><strong>Üreme:</strong> Canlı doğuran bir türdür; yumurta değil, yüzebilen yavru doğurur.</li>
  <li><strong>Ömür:</strong> Genellikle 2–4 yıl.</li>
</ul>

<h2>Plati akvaryumu kaç litre olmalı?</h2>
<p>Küçük bir plati grubu (3–5 balık) için en az 40 litre önerilir. Platiler hareketlidir ve hızla çoğalır; hacim büyüdükçe su değerleri daha dengeli kalır. Bol bitkili bir akvaryum yavrulara saklanma alanı sağlar, suyu temizler ve yosunu azaltır. Kurulum adımları için <a href="../bitkili-akvaryum-kurulumu/">bitkili akvaryum kurulumu</a> yazımıza bakın.</p>

<h2>Erkek ve dişi plati nasıl ayırt edilir?</h2>
<p>Erkeğin anal yüzgeci ince ve sivridir (gonopodyum); dişininki yelpaze gibi geniştir ve dişi genellikle daha iri ve dolgun gövdelidir. Dişilerin yorulmaması için her erkeğe 2–3 dişi düşecek şekilde grup kurun.</p>

<h2>Plati ne yer? Beslenme</h2>
<p>Platiler hepçildir. Pul ya da mikro granül yem temel besinleri olur; haftada birkaç kez artemia veya dafniya ile haşlanmış ıspanak, kabak gibi sebzeler verebilirsiniz. Akvaryumdaki yosunu da otlarlar. Günde 1–2 kez, birkaç dakikada bitecek kadar yem verin.</p>

<h2>Plati üremesi ve yavru bakımı</h2>
<p>Plati dişisi yaklaşık 4 haftalık gebeliğin ardından 20–80 yavru doğurabilir. Yetişkinler yavruları yiyebildiği için yoğun bitki, yosun ve yüzey bitkileri yavruların hayatta kalmasına yardım eder. Yavrular toz yemle beslenir ve birkaç ayda renklenir. Akvaryum çok kalabalıklaşmaya başlarsa yavruları tanıdık akvaryumculara verebilir ya da yalnızca tek cinsiyetten grup tutabilirsiniz.</p>

<h2>Platiyle uyumlu balıklar</h2>
<p>Lepistes, molly, corydoras, neon tetra, rasbora, otocinclus ve nerit salyangozu platiyle uyumludur. Lepistesle bakım koşulları çok benzer; ayrıntılar <a href="../lepistes-baligi-bakimi/">lepistes balığı bakımı</a> yazımızda. Japon balığı ise soğuk su balığıdır; platiyle aynı akvaryumda tutulmamalıdır (bkz. <a href="../japon-baligi-bakimi/">japon balığı bakımı</a>). Tüm türlerin bilgileri <a href="../../baliklar/">akvaryum balıkları rehberimizde</a>.</p>

<h2>Sık sorulanlar</h2>
<p><strong>Plati balığı için ısıtıcı gerekir mi?</strong> Oda sıcaklığı 20 °C'nin altına düşmüyorsa çoğu zaman gerekmez; kışın soğuk odalarda küçük bir ısıtıcı faydalıdır.</p>
<p><strong>Plati ve lepistes birlikte yaşar mı?</strong> Evet, su değerleri ve karakterleri uyumludur.</p>
<p><strong>Plati nano akvaryumda olur mu?</strong> 5–10 litrelik akvaryumlar plati için küçüktür; en az 40 litre önerilir. Size uygun ölçüde <a href="../../ozel-olcu-akvaryum/">özel ölçü akvaryum</a> üretebiliriz.</p>
""",
    },
    {
        "slug": 'eryaman-akvaryum-kurulumu', "guncel": "2026-12-25", "ilgili": ['eryaman-akvaryum', 'betta-akvaryumu-kurulumu', 'evde-balik-beslemek'],
        "baslik": 'Eryaman Akvaryum Kurulumu: Eve Teslim ve Kurulum | Tankled',
        "h1": "Eryaman akvaryum kurulumu: Eryaman'da eve teslim ve yerinde akvaryum kurulumu adım adım",
        "aciklama": "Eryaman akvaryum kurulumu: Eryaman'daki evinize eve teslim, yerinde kurulum, bitki ve zemin yerleşimi, su olgunlaştırma ve ilk haftalarda bakım desteği.",
        "tarih": "2026-11-21",
        "gorsel": 'assets/blog/eryaman-akvaryum-kurulumu.webp', "gorsel_g": 1024, "gorsel_y": 768,
        "gorsel_alt": "Eryaman'da bir evde ahşap gövdeli akvaryumun yerinde kurulumu, bitki yerleştirme",
        "etiketler": ['eryaman akvaryum', 'eryaman akvaryum kurulumu', 'etimesgut akvaryum'],
        "govde": """
<div class="ozet"><p><strong>Kısa cevap:</strong> Tankled, Ankara Ostim'deki atölyesinden Eryaman ve Etimesgut'a akvaryum teslim eder ve yerinde kurar. Zemin, bitki ve su şartlandırıcıyı biz getiririz; balıklar genellikle 2–4 hafta sonra, su olgunlaşınca eklenir.</p></div>
<p><strong>Eryaman akvaryum</strong> kurulumunu kendiniz yapmakla uğraşmak istemiyorsanız, Tankled olarak akvaryumunuzu Eryaman'daki evinize teslim edip yerinde kuruyoruz. Bu yazıda Eryaman'da bir akvaryum kurulumunun nasıl ilerlediğini, sizin neler hazırlamanız gerektiğini ve kurulumdan sonraki ilk haftaları adım adım anlatıyoruz. Eryaman'a uygun modeller ve evlere göre öneriler için <a href="../eryaman-akvaryum/">Eryaman akvaryum rehberimize</a> de bakabilirsiniz.</p>

<h2>Kurulumdan önce: yer seçimi</h2>
<p>Doğru yer, akvaryumun yıllarca sorunsuz yaşamasının ilk şartıdır. Eryaman'daki geniş salonlu site dairelerinde akvaryum genellikle TV ünitesi, salon konsolu ya da çalışma köşesine konur. Yer seçerken şunlara dikkat edin:</p>
<ul>
  <li><strong>Güneş:</strong> Doğrudan güneş alan pencere önü yosun yapar; yarı gölge bir köşe seçin.</li>
  <li><strong>Isı kaynağı:</strong> Kaloriferin ya da sobanın hemen yanı su sıcaklığını oynatır.</li>
  <li><strong>Zemin ve taşıyıcı:</strong> Su dolu akvaryum litre başına yaklaşık 1 kg gelir; düz ve sağlam bir yüzey gerekir. Büyük akvaryumlar için <a href="../../mobilyali-akvaryum/">mobilyalı akvaryum</a> gövdesi ağırlığı güvenle taşır.</li>
  <li><strong>Priz ve bakım payı:</strong> Yakında bir priz ve akvaryumun üstünde bakım için 15–20 cm boşluk bırakın.</li>
</ul>

<h2>Eryaman'da kurulum günü nasıl ilerler?</h2>
<ol>
  <li><strong>Teslim ve kontrol:</strong> Akvaryumu Eryaman'daki adresinize getirir, camı ve gövdeyi birlikte kontrol ederiz.</li>
  <li><strong>Yerleştirme ve terazi:</strong> Akvaryumu seçtiğiniz yere koyar, düz durduğundan emin oluruz.</li>
  <li><strong>Zemin:</strong> Bitki toprağı ya da akvaryum kumu serilir; arkadan öne doğru hafif eğim verilir.</li>
  <li><strong>Hardscape:</strong> Kök ve taşlar yerleştirilir; akvaryumun "iskeleti" oluşur.</li>
  <li><strong>Bitki yerleşimi:</strong> Anubias, java yosunu, kriptokorin gibi kolay bitkiler cımbızla dikilir ya da oduna bağlanır.</li>
  <li><strong>Su ve şartlandırıcı:</strong> Su, zemini dağıtmadan yavaşça doldurulur; klor su şartlandırıcıyla giderilir.</li>
  <li><strong>Işık ayarı:</strong> Tankled akvaryumlarda 3000K, 4500K ve 6500K ışık tonları gösterilir; bitkiler için günde 6–8 saatlik ışık düzeni kurulur.</li>
</ol>

<h2>Balıklar ne zaman eklenir?</h2>
<p>Yeni kurulan akvaryumda balık atığını zararsız hale getiren faydalı bakteriler henüz yoktur. Bu yüzden balıkları kurulum günü değil, suyun olgunlaşmasından sonra (genellikle 2–4 hafta) eklemenizi öneriyoruz. Bu sürede bitkiler kök salar, su dengelenir. Ayrıntılar <a href="../evde-balik-beslemek/">evde balık beslemek</a> rehberimizde. Tek bir betta balığı için kurulum adımlarını <a href="../betta-akvaryumu-kurulumu/">betta akvaryumu kurulumu</a> yazımızda anlattık; karides düşünüyorsanız <a href="../karides-akvaryumu/">karides akvaryumu</a> rehberine bakın.</p>

<h2>Kurulumdan sonra: ilk haftalar</h2>
<ul>
  <li><strong>1. hafta:</strong> Işığı kısa tutun, suyu bulanık görürseniz endişelenmeyin; zemin oturdukça berraklaşır.</li>
  <li><strong>2–4. hafta:</strong> Haftada bir %20–30 su değişimi yapın, ölü yaprakları alın.</li>
  <li><strong>Balık sonrası:</strong> Az yemle başlayın; yem 2–3 dakikada bitmeli.</li>
</ul>
<p>Bu dönemde aklınıza takılan her soru için WhatsApp'tan bize yazabilirsiniz; atölyemiz Eryaman'a yakın olduğu için gerekirse yerinde destek veriyoruz.</p>

<h2>Eryaman'a hangi akvaryumları kuruyoruz?</h2>
<ul>
  <li><strong><a href="../../betta-akvaryumu/">Betta Serisi</a>:</strong> 14 × 14 × 20 cm, çalışma masası ve komodin için; şu an özel siparişle, adetli olarak üretiyoruz.</li>
  <li><strong>Özel Betta Serisi:</strong> Endonezya ağacından, her biri farklı desenli; rengini ve desenini siz seçersiniz.</li>
  <li><strong>Nano ve mobilyalı akvaryumlar:</strong> Salon konsolu ve TV ünitesi için, ölçüye göre <a href="../../ozel-olcu-akvaryum/">özel ölçü akvaryum</a>.</li>
  <li><strong><a href="../../teraryum/">Teraryum</a> ve <a href="../../paludaryum/">paludaryum</a>:</strong> Balık istemeyenler için bitkili ve canlı alternatifler.</li>
</ul>

<h2>Sık sorulanlar</h2>
<p><strong>Eryaman'da akvaryum kurulumu yapıyor musunuz?</strong> Evet; Eryaman ve Etimesgut'a eve teslimat ve yerinde kurulum yapıyoruz.</p>
<p><strong>Kurulum ne kadar sürer?</strong> Nano ve masaüstü akvaryumlarda kurulum genellikle kısa sürer; büyük ve mobilyalı akvaryumlarda süre ölçüye göre değişir. Ayrıntılar için WhatsApp'tan bize yazın.</p>
<p><strong>Kurulum için evde ne hazırlamalıyım?</strong> Akvaryumun duracağı yeri boşaltmanız ve yakında bir priz olması yeterli; zemin, bitki ve su şartlandırıcıyı biz getiriyoruz.</p>

<h2>Atölyemizi de görebilirsiniz</h2>
<p>Kurulumdan önce modelleri yerinde görmek isterseniz Ostim OSB, 100. Yıl Bulvarı'ndaki atölyemize pazartesi–cumartesi 10:00–16:00 arası uğrayabilirsiniz.</p>
""",
    },
    {
        "slug": "yilbasi-kosesi-salon-susleme", "guncel": "2026-12-29", "ilgili": ['yilbasi-dekorasyonu-fikirleri', 'yilbasi-hediyesi-onerisi', 'betta-akvaryumu-kurulumu'],
        "baslik": "Yılbaşı Köşesi Nasıl Yapılır? Salon Süsleme 2027 | Tankled",
        "h1": "Yılbaşı köşesi nasıl yapılır? Salon süsleme, ışıklar ve betta akvaryumlu örnek",
        "aciklama": "Evde yılbaşı köşesi yapımı: yer seçimi, adım adım salon süsleme, yılbaşı konsepti ve ışıkları, kahve ve fotoğraf köşesi, betta akvaryumlu örnek düzen.",
        "tarih": "2026-12-29",
        "gorsel": "assets/blog/yilbasi-kosesi-isikli-betta-akvaryumu.webp", "gorsel_g": 1600, "gorsel_y": 900,
        "gorsel_alt": "Yılbaşı köşesi: süslü çam ağacı, konsolda ışığı yanan ahşap Tankled betta akvaryumu, çam dalları, hediye paketleri ve karlı pencere",
        "etiketler": ["yılbaşı köşesi", "yılbaşı salon süsleme", "yılbaşı ışıkları", "yılbaşı konsepti"],
        "govde": """
<div class="ozet"><p><strong>Kısa cevap:</strong> Yılbaşı köşesi için salonda tek bir yüzey seçin: konsol, sehpa ya da pencere önü. Ortaya ışığı olan bir parça koyun, bir yanına uzun, diğer yanına alçak süsler yerleştirin. Çam dalını arkadan şerit hâlinde geçirin, sıcak tonlu ip ışığı dalların arasına saklayın ve yüzeyin üçte birini boş bırakın. Malzeme hazırsa bir saat yeter.</p></div>
<p><strong>Yılbaşı köşesi</strong>, evin tamamını süslemeden yılbaşı havası kurmanın en kısa yoludur. Bu yazıda yer seçimini, sıralı yapımı, ışığı ve sık yapılan hataları anlattık. Örnek olarak da kendi işimizi kullandık: konsolda, ışığı yanan ahşap gövdeli bir betta akvaryumu. Sizde akvaryum yoksa aynı düzen bir abajurla ya da büyük bir bitkiyle de kurulur.</p>

<h2>Yılbaşı köşesi evin neresine kurulur?</h2>
<p>Üç şeye bakın: arkasında düz bir duvar olsun, yakınında priz bulunsun ve koltuktan görünsün. Geçiş yolunda kalan süsler birkaç günde dağılır.</p>
<div class="tablo"><table>
<thead><tr><th>Yer</th><th>Gereken en az genişlik</th><th>Ne iyi durur</th></tr></thead>
<tbody>
<tr><td>Konsol ya da büfe</td><td>80 cm</td><td>Işıklı parça, dal şeridi, üç paket</td></tr>
<tr><td>Pencere önü</td><td>60 cm</td><td>Asılı kâğıt yıldız, alçak yeşillik</td></tr>
<tr><td>Koltuk yanı sehpa</td><td>40 cm</td><td>Tek ışık, bir dal, bir kupa</td></tr>
<tr><td>Oda köşesi, zemin</td><td>1 metre</td><td>Ağaç, altında paketler</td></tr>
<tr><td>Kitaplık rafı</td><td>Bir raf boyu</td><td>İnce ip ışık, iki üç küre süs</td></tr>
</tbody></table></div>

<h2>Evde yılbaşı köşesi yapımı: 6 adım</h2>
<ol>
  <li><strong>Yüzeyi boşaltın.</strong> Çerçeve, kumanda, şarj aleti kalksın. Tozunu alın; ışık altında toz görünür.</li>
  <li><strong>Işıklı parçayı yerleştirin.</strong> Tam ortaya değil, biraz sağa ya da sola koyun. Göz ortadaki eşyayı hemen geçer, kaymış olanda durur.</li>
  <li><strong>Çam dallarını serin.</strong> Dalları arkaya, duvar dibine yatırın. Uçları iki yöne baksın ki şerit doğal dursun.</li>
  <li><strong>İp ışığı saklayın.</strong> Kabloyu dalların altından geçirin, ampuller üstte kalsın. Pil kutusunu paketin arkasına koyun.</li>
  <li><strong>Süsleri üçlü kümeleyin.</strong> Üç küre, iki kozalak gibi. Tek tek dağıtılan süsler masada unutulmuş gibi görünür.</li>
  <li><strong>Geri çekilip bakın.</strong> Kapıdan bir fotoğraf çekin. Fotoğrafta gözünüze batan şeyi kaldırın; çoğu zaman eklemek değil, eksiltmek gerekir.</li>
</ol>

<h2>Yılbaşı konsepti: dört hazır renk tarifi</h2>
<p>Alışverişe çıkmadan önce bir <strong>yılbaşı konsepti</strong> seçin. Yoksa evde birbirini tutmayan süsler birikir.</p>
<div class="tablo"><table>
<thead><tr><th>Konsept</th><th>Renkler</th><th>Malzeme</th></tr></thead>
<tbody>
<tr><td>Kış ormanı</td><td>Koyu yeşil, ceviz, bordo</td><td>Çam dalı, kozalak, kadife kurdele</td></tr>
<tr><td>İskandinav</td><td>Krem, açık ahşap, gri</td><td>Keten, kâğıt yıldız, kuru dal</td></tr>
<tr><td>Nostaljik</td><td>Kırmızı, yeşil, altın</td><td>Cam küre, ekose kumaş, eski kartpostallar</td></tr>
<tr><td>Altın ve krem</td><td>Krem, bal, mat altın</td><td>Cam, pirinç, beyaz seramik</td></tr>
</tbody></table></div>
<p>Kapaktaki sahnede kış ormanı tarifini kullandık: ceviz konsol, çam dalı, bordo kurdele ve az miktarda altın küre. Vurgu rengi bordo üç yerde geçiyor: ağaçta, çelenkte ve paketlerde.</p>

<h2>Yılbaşı salon süsleme: geniş açıdan bakınca ne görünmeli?</h2>
<p>Süslerken burnumuzun dibine bakarız, misafir ise köşeyi kapıdan görür. <strong>Yılbaşı salon süslemesi</strong> yaparken odaya geniş açıyla bakmak işi kolaylaştırır:</p>
<ul>
  <li><strong>Üçgen kurun:</strong> En yüksek parça bir uçta (ağaç ya da uzun dallar), orta boy parça ortada, en alçak parça diğer uçta olsun.</li>
  <li><strong>Duvarı kullanın:</strong> Konsolun üstüne tek bir çelenk yeter. Yanına bir şey daha asmayın.</li>
  <li><strong>Pencereyi katın:</strong> Akşam camın koyu mavisi sıcak ışığı öne çıkarır. Kâğıt yıldızı perdeye değil cama yakın asın.</li>
  <li><strong>Boşluğa dokunmayın:</strong> Konsolun bir bölümü boş kaldığında köşe derli toplu görünür.</li>
</ul>
<p>Masa, mutfak ve balkon için fikirler <a href="../yilbasi-dekorasyonu-fikirleri/">yılbaşı dekorasyonu fikirleri</a> yazımızda.</p>

<h2>Yılbaşı ışıkları köşede nasıl kullanılır?</h2>
<p>İyi bir köşede üç ayrı ışık bulunur: ana ışık, küçük noktalar ve uzaktan gelen hafif bir aydınlık. Tavan lambası bunların hiçbiri değildir, kapatın.</p>
<ul>
  <li><strong>Ana ışık:</strong> Abajur, ışıklı teraryum ya da akvaryum. Köşenin nereye baktığını bu belirler.</li>
  <li><strong>Küçük noktalar:</strong> Sıcak beyaz (2700–3000K) <strong>yılbaşı ışıkları</strong>. Küçük bir konsola 3–5 metrelik ip ışık yeter.</li>
  <li><strong>Uzak ışık:</strong> Odanın öbür ucunda kısık bir lamba. Köşe karanlıkta asılı kalmaz.</li>
</ul>
<p>Yanıp sönen modu kapatın, sabit ışık daha sakin durur. Hangi tonun nereye uyduğunu <a href="../3-renk-abajur/">3 renk abajur</a> rehberimizde anlattık.</p>

<h2>Betta akvaryumuyla yılbaşı köşesi</h2>
<p>Akvaryumun kendi ışığı, yeşili ve hareketi vardır; süse az iş kalır. 14 × 14 cm tabanlı küçük bir <a href="../../betta-akvaryumu/">betta akvaryumu</a> dar bir konsola da sığar. Düzeni kurarken şunlara dikkat edin:</p>
<ul>
  <li><strong>Süs dışarıda kalsın:</strong> Suya sim, boyalı kozalak, çam dalı ya da küre atmayın. Süsleri akvaryumun yanına dizin.</li>
  <li><strong>Üstünü kapatmayın:</strong> Kapağa dal, kurdele ve ip ışık koymayın. Bakım ve yemleme için elinizin girdiği taraf açık kalsın.</li>
  <li><strong>Elektriği ayırın:</strong> İp ışığın fişi ve pil kutusu suyun sıçrayabileceği yerde durmasın.</li>
  <li><strong>Işık tonu:</strong> Akşam 3000K sıcak ton ahşabı öne çıkarır, gündüz 6500K bitkilere yarar.</li>
</ul>
<h3>Yılbaşı gecesi beta için ne yapmalı?</h3>
<p>Balığı en çok titreşim ve ani ışık değişimi ürkütür. Hoparlörü akvaryumla aynı mobilyaya koymayın. Misafirlere cama vurmamalarını ve yem atmamalarını söyleyin. Gece ışığı kapatın, kapatırken odada kısık bir lamba açık olsun; ortalık bir anda kararmasın. Büyük su değişimini ve yeni balık almayı ocak ayına bırakın.</p>

<h2>Yılbaşı kahve köşesi ve fotoğraf köşesi</h2>
<h3>Yılbaşı temalı kahve köşesi</h3>
<p>Kahve makinesinin yanına bir tepsi koyun. İçine iki kupa, bir kavanoz tarçın çubuğu ve küçük bir çam dalı sığar. Kupaları tek renk seçerseniz tepsi süslü görünür, ayrıca süs gerekmez.</p>
<h3>Yılbaşı fotoğraf köşesi</h3>
<p>Kişiyi duvardan bir adım öne alın, ışığı yandan verin. Telefonu göğüs hizasında tutun ve flaşı kapatın. Arkadaki ip ışıklar böyle yumuşak noktalar hâlinde çıkar.</p>

<h2>Son gün için bir saatlik plan</h2>
<ul>
  <li><strong>İlk 10 dakika:</strong> Yüzeyi boşaltın, ışıklı parçayı seçin.</li>
  <li><strong>Sonraki 20 dakika:</strong> Çiçekçiden alınan üç dört dalı serin, ip ışığı geçirin.</li>
  <li><strong>Sonraki 20 dakika:</strong> Kraft kâğıdına iki üç boş kutu sarın, kurdele bağlayın.</li>
  <li><strong>Son 10 dakika:</strong> Tavan ışığını kapatın, kapıdan fotoğraf çekin, fazlayı kaldırın.</li>
</ul>
<p>Kutulardan birinin içi dolu olsun derseniz <a href="../yilbasi-hediyesi-onerisi/">yılbaşı hediyesi önerileri</a> yazımıza göz atın.</p>

<h2>En sık yapılan beş hata</h2>
<ul>
  <li>Soğuk beyaz ve sıcak beyaz ışığı aynı köşede kullanmak.</li>
  <li>Bütün süsleri aynı boyda seçmek.</li>
  <li>Kabloyu öne sarkıtmak.</li>
  <li>Yanan mumu dalın, perdenin ya da kurdelenin yanına koymak. Bu düzende mum yerine LED mum kullanın.</li>
  <li>Uyurken ya da evden çıkarken süs ışıklarını fişte bırakmak.</li>
</ul>

<h2>Sık sorulanlar</h2>
<p><strong>Evde yılbaşı köşesi nasıl yapılır?</strong> Priz yakınında bir yüzeyi boşaltın, ışıklı bir parça koyun, arkasına çam dalı şeridi serin, araya sıcak tonlu ip ışık geçirin ve süsleri üçlü kümeler hâlinde dizin.</p>
<p><strong>Yılbaşı salon süslemesi için ne gerekir?</strong> Üç dört çam dalı, bir ip ışık, bir düzine küre süs, birkaç kozalak, kraft kâğıdı ve kurdele. Ağaç isteğe bağlıdır.</p>
<p><strong>Yılbaşı ışıkları hangi renk olmalı?</strong> Salonda 2700–3000K sıcak beyaz en rahat görünendir. Renkli ışık kullanacaksanız tek bir yerde, tercihen ağaçta kullanın.</p>
<p><strong>Küçük salonda yılbaşı köşesi olur mu?</strong> Olur. 40 cm genişliğinde bir sehpa ya da tek bir kitaplık rafı yeter. Yerde yer kaplamayan asılı yıldız ve duvar çelengi seçin.</p>
<p><strong>Akvaryumun üstüne yılbaşı süsü konur mu?</strong> Koymayın. Süs suya düşebilir, boyası ve simi suya karışabilir. Süsleri yanına dizin, üstünü ve kapağını açık bırakın.</p>
<p><strong>Yılbaşı köşesi ne zaman kaldırılır?</strong> Çoğu ev ocağın ilk haftasında kaldırır. Çam dalları iğne dökmeye başladıysa beklemeyin, kuru dal kolay tutuşur.</p>

<h2>Süsler kalkınca köşede ne kalsın?</h2>
<p>Ocakta küreler kutuya girer, ışıklı parça yerinde kalır. <a href="../../betta-akvaryumu/">Tankled betta akvaryumları</a> doğal ahşaptan elde üretilir ve her birinin damarı farklıdır. Özel Betta Serisi'ndeki hazır modelleri ana sayfadaki <a href="../../#products">ürünler bölümünde</a> görebilirsiniz. Köşenizin fotoğrafını gönderin, uygun modeli birlikte seçelim: <a href="https://wa.me/905312172006?text=Merhaba%20Tankled%2C%20y%C4%B1lba%C5%9F%C4%B1%20k%C3%B6%C5%9Fem%20i%C3%A7in%20betta%20akvaryumu%20modellerini%20%C3%B6%C4%9Frenmek%20istiyorum." target="_blank" rel="noopener">WhatsApp'tan yazın</a>.</p>
""",
    },
    {
        "slug": "yilbasi-dekorasyonu-fikirleri", "guncel": "2026-12-26", "ilgili": ['yilbasi-hediyesi-onerisi', 'dekoratif-abajur-fikirleri', 'ahsap-akvaryum-fikirleri'],
        "baslik": "Yılbaşı Dekorasyonu Fikirleri 2027: Ev ve Masa | Tankled",
        "h1": "Yılbaşı dekorasyonu fikirleri 2027: salon, masa ve ağaçsız süsleme",
        "aciklama": "Yılbaşı dekorasyonu için 2027 fikirleri: salon, masa, mutfak ve balkon süsleme, ağaçsız yılbaşı köşesi, kendin yap süsler, ışık seçimi ve güvenlik.",
        "tarih": "2026-12-26",
        "gorsel": "assets/blog/yilbasi-dekorasyonu-fikirleri.webp", "gorsel_g": 1024, "gorsel_y": 768,
        "gorsel_alt": "Yılbaşı dekorasyonu yapılmış yemek odasında kurulu masa, çam dallı köşe ve ışığı yanan ahşap gövdeli Tankled akvaryum",
        "etiketler": ["yılbaşı dekorasyonu", "yılbaşı masası", "ağaçsız yılbaşı süsleme"],
        "govde": """
<div class="ozet"><p><strong>Kısa cevap:</strong> Yılbaşı dekorasyonu için tek bir odak noktası seçin, tavan ışığı yerine iki üç sıcak tonlu küçük ışık yakın ve çam dalı, kozalak, kuru portakal gibi doğal parçalar ekleyin. Renkleri üçle sınırlayın: yeşil, ahşap tonu ve bir vurgu rengi. Ağaç şart değildir; vazoda birkaç büyük dal aynı işi görür.</p></div>
<p><strong>Yılbaşı dekorasyonu</strong> için evi baştan sona süslemek gerekmez. Çoğu evde bir köşe, bir masa ve doğru ışık yeterlidir. Bu rehberde fikirleri oda oda ayırdık, evdeki malzemeyle yapılan süsleri ekledik ve hangisinin ne kadar sürdüğünü yazdık. Biz Ankara'da ahşap gövdeli akvaryum, teraryum ve aydınlatma üreten bir atölyeyiz; ışık ve ahşap kısmını kendi işimizden biliyoruz.</p>

<h2>Oda oda yılbaşı dekorasyonu: hızlı tablo</h2>
<div class="tablo"><table>
<thead><tr><th>Nereye</th><th>Ne yapılır</th><th>Yaklaşık süre</th></tr></thead>
<tbody>
<tr><td>Salon</td><td>Konsolda tek odak: ışıklı bir parça, çam dalı, iki üç paket</td><td>30 dakika</td></tr>
<tr><td>Yemek masası</td><td>Keten örtü, ortada alçak yeşillik, camda mumlar</td><td>20 dakika</td></tr>
<tr><td>Mutfak</td><td>Rafa kuru portakal dizisi, kavanozda tarçın ve kozalak</td><td>15 dakika</td></tr>
<tr><td>Antre ve kapı</td><td>Çam dalından kapı süsü, kurdele</td><td>30 dakika</td></tr>
<tr><td>Balkon</td><td>Dış mekâna uygun ip ışık, saksıda çam dalları</td><td>20 dakika</td></tr>
<tr><td>Yatak ve çocuk odası</td><td>Kısık sıcak ışık, kâğıt yıldızlar</td><td>20 dakika</td></tr>
<tr><td>Ofis</td><td>Masa bitkisine küçük bir kurdele, ortak alanda tek köşe</td><td>15 dakika</td></tr>
</tbody></table></div>

<h2>2027'ye girerken öne çıkan yılbaşı konsepti ve renkler</h2>
<p>Bu sezonun dekorasyon yazılarında üç şey sık geçiyor: iri kurdeleler, bordo ve orman yeşili gibi koyu tonlar, bir de doğal malzeme. Üçünü birden kullanmak zorunda değilsiniz. Evinizin rengine göre birini seçin:</p>
<ul>
  <li><strong>Doğal konsept:</strong> Ham ahşap, keten, çam dalı, krem mum. Açık renk mobilyalı evlere uyar.</li>
  <li><strong>Klasik konsept:</strong> Koyu yeşil, bordo, az miktarda altın. Koyu ahşap ve deri koltukla iyi durur.</li>
  <li><strong>Sade konsept:</strong> Beyaz, yeşil ve cam. Küçük evleri kalabalık göstermez.</li>
</ul>
<p>Rengi dağıtmanın kolay yolu, vurgu rengini odada üç kez tekrarlamaktır: masada peçete, dalda kurdele, koltukta yastık gibi.</p>

<h2>Yılbaşı salon dekorasyonu: tek odak noktası kurun</h2>
<p>Salona giren kişinin gözü önce tek bir yere gitsin. Konsol, kitaplık rafı ya da sehpa bunun için uygundur.</p>
<ol>
  <li><strong>Yüzeyi boşaltın:</strong> Günlük eşyayı kaldırın. Süs, dolu bir yüzeyde kaybolur.</li>
  <li><strong>Işıklı bir parça koyun:</strong> <a href="../dekoratif-abajur-fikirleri/">Dekoratif bir abajur</a>, ışıklı teraryum ya da <a href="../ahsap-akvaryum-fikirleri/">ahşap gövdeli bir akvaryum</a> olabilir.</li>
  <li><strong>Yüksekliği değiştirin:</strong> Bir yanına vazoda uzun dallar, diğer yanına alçak paketler yerleştirin.</li>
  <li><strong>Boşluk bırakın:</strong> Yüzeyin üçte biri boş kalsın. Düzenli görüntüyü bu boşluk sağlar.</li>
</ol>

<h2>Yılbaşı masası nasıl hazırlanır?</h2>
<p>Güzel bir <strong>yılbaşı masa dekorasyonu</strong> yemeğe ve sohbete engel olmaz. Ortadaki düzen göz hizasının altında kalmalı ki insanlar birbirini görebilsin.</p>
<ul>
  <li><strong>Zemin:</strong> Düz renk keten ya da pamuklu örtü. Örtü yoksa masanın ahşabını açıkta bırakın, ortaya bir yol serin.</li>
  <li><strong>Orta düzen:</strong> Çam ya da okaliptüs dallarını masa boyunca ince bir şerit hâlinde yatırın, aralara kozalak koyun.</li>
  <li><strong>Mum:</strong> Mumları derin cam bardaklara koyun ve dallardan ayrı tutun. Yoğun kokulu mum yemeğin tadını bastırır.</li>
  <li><strong>Kişiye özel dokunuş:</strong> Peçeteyi ince bir iple bağlayın, araya biberiye dalı ve isim kartı sıkıştırın.</li>
</ul>

<h2>Ağaçsız yılbaşı süsleme: çam ağacı almadan ne yapılır?</h2>
<p>Küçük evde, kedili evde ya da ağaç almak istemeyenler için bu seçenekler daha pratiktir:</p>
<ul>
  <li><strong>Vazoda dal:</strong> Üç dört büyük çam ya da kuru dalı ağır bir vazoya koyun, birkaç hafif süs asın.</li>
  <li><strong>Duvarda ağaç:</strong> Uzundan kısaya beş altı dalı iple alt alta bağlayıp duvara asın.</li>
  <li><strong>Kitap ağacı:</strong> Kitapları yukarı doğru küçülen halkalar hâlinde dizin.</li>
  <li><strong>Işıklı köşe:</strong> Bir teraryumun ya da akvaryumun ışığı odağı kurar, yanına konan dallar da mevsimi hatırlatır.</li>
</ul>
<p>Dalı parktan ya da ormandan kesmeyin; çiçekçiler aralıkta kesilmiş dal satar, budama artıkları da iş görür.</p>

<h2>Evde yılbaşı köşesi nasıl yapılır?</h2>
<p><strong>Yılbaşı köşesi</strong> için bir metrekare yeter. Pencere önü, koltuk yanı ya da mutfak tezgâhının ucu uygundur. Adım adım yapımı <a href="../yilbasi-kosesi-salon-susleme/">yılbaşı köşesi nasıl yapılır</a> yazımızda.</p>
<ul>
  <li><strong>Okuma köşesi:</strong> Koltuk, örgü battaniye, yanda sıcak ışıklı lamba.</li>
  <li><strong>Kahve köşesi:</strong> Tepside iki kupa, kavanozda tarçın çubuğu, küçük bir çam dalı.</li>
  <li><strong>Fotoğraf köşesi:</strong> Düz bir duvar, önünde iki dal ve yandan gelen yumuşak ışık. Arkadan vuran güçlü ışık yüzleri karartır.</li>
</ul>

<h2>Kendin yap: yılbaşı süsleri evde nasıl yapılır?</h2>
<h3>Kuru portakal süsü</h3>
<p>Portakalı yarım santim kalınlığında dilimleyin, kâğıt havluyla kurulayın. Yağlı kâğıt üzerinde 90–100 derece fırında yaklaşık 3 saat, ara sıra çevirerek kurutun. Soğuyunca ip geçirip mutfak rafına ya da dala asın.</p>
<h3>Çam dalından kapı süsü</h3>
<p>Üç dört dalı sapından üst üste bağlayın, bağın üzerine geniş bir kurdele sarın, araya kozalak sıkıştırın. Baş aşağı asın. Halka çelenkten daha kolaydır, tel iskelet istemez.</p>
<h3>Kâğıt yıldız</h3>
<p>Kraft kâğıdını akordeon gibi katlayın, ortasından bağlayıp iki yana açın ve uçları yapıştırın. Farklı boylarda üç tanesi pencerede yan yana güzel durur.</p>
<h3>Dekoratif hediye paketi</h3>
<p>Kraft kâğıdı, pamuk ip ve bir biberiye dalı yeterlidir. Paketler yılbaşı gecesine kadar dekorun parçası olur. İçine ne koyacağınıza karar veremediyseniz <a href="../yilbasi-hediyesi-onerisi/">yılbaşı hediyesi önerileri</a> rehberimize bakın.</p>

<h2>Yılbaşı ışıkları: hangi ton, nereye?</h2>
<p>Yılbaşı havasını süsten çok ışık verir. Kutunun üzerindeki Kelvin değerine bakın:</p>
<div class="tablo"><table>
<thead><tr><th>Işık tonu</th><th>Etkisi</th><th>Nerede</th></tr></thead>
<tbody>
<tr><td>2700–3000K sıcak beyaz</td><td>Mum ışığına yakın, dinlendirici</td><td>Salon, masa, yatak odası</td></tr>
<tr><td>4000–4500K nötr beyaz</td><td>Renkleri doğal gösterir</td><td>Mutfak, hazırlık alanı</td></tr>
<tr><td>6500K gün ışığı</td><td>Canlı ama akşam için soğuk</td><td>Bitki ve akvaryum, gündüz</td></tr>
</tbody></table></div>
<p>Aynı odada sıcak ve soğuk beyazı karıştırmayın; dekor dağınık görünür. Tankled ürünlerinde üç ton da bulunur: gündüz bitkiler için 6500K, akşam misafir varken 3000K kullanabilirsiniz. Oda oda ayrıntı: <a href="../3-renk-abajur/">3 renk abajur</a>.</p>

<h2>Akvaryum ve teraryum yılbaşı dekorunda nasıl kullanılır?</h2>
<p>Işığı ve yeşili zaten içinde olduğu için fazla süse gerek kalmaz. Çevresini süsleyin, içini değil:</p>
<ul>
  <li>Suya süs, sim, boyalı kozalak ya da çam dalı koymayın. Su değerlerini bozabilir, balığa zarar verebilir.</li>
  <li>Üzerine ip ışık sarmayın, fişi su sıçramayacak yerde tutun.</li>
  <li>Dalları ve paketleri yanına koyun, mumu uzağa alın.</li>
  <li>Gece ışığı saatlerce açık kalmasın; balıkların karanlığa ihtiyacı vardır. Yüksek müziği de akvaryumdan uzak tutun.</li>
</ul>
<p>Teraryumda küçük bir minyatür ev yeterlidir. Kurulum için <a href="../teraryum-nasil-yapilir/">teraryum nasıl yapılır</a> rehberimize bakın.</p>

<h2>Balkon ve ofis için yılbaşı süsleme</h2>
<p>Balkonda yalnızca dış mekâna uygun, IP44 ya da üstü korumalı ışık kullanın ve bağlantı yerini yağmurdan koruyun. Boş saksılara çam dalı saplamak, kış balkonunu canlandırmanın en ucuz yoludur.</p>
<p>Ofiste herkesin masasını süslemek yerine giriş ya da mutfak gibi ortak bir yüzey seçin. Masalar için küçük bir bitki kalıcı bir çözümdür; <a href="../masa-ustu-bitki-saksisi-ofis/">masa üstü bitki saksısı</a> yazımızda ofis ışığına dayanan türler var.</p>

<h2>Güvenlik: süslemeden önce beş kontrol</h2>
<ul>
  <li>Yanan mumu yalnız bırakmayın; daldan, perdeden ve kurdeleden uzak tutun.</li>
  <li>Kablosu ezilmiş ya da duyu kırık ip ışığı kullanmayın.</li>
  <li>Uzatma kablolarını birbirine eklemeyin, yatarken ışıkların fişini çekin.</li>
  <li>Kuruyan çam dalı kolay tutuşur; iğneleri dökülmeye başlayınca kaldırın.</li>
  <li>Kedi ve köpek varsa atatürk çiçeği, ökse otu ve ince metalik şeritleri ulaşamayacakları yere koyun.</li>
</ul>

<h2>Sık sorulanlar</h2>
<p><strong>Yılbaşı dekorasyonu ne zaman yapılır?</strong> Çoğu ev aralık ayının ilk yarısında süslenir ve süsler ocağın ilk haftasında kaldırılır. Son güne kaldıysanız ışık ve birkaç dalla bir saat içinde hazır olabilirsiniz.</p>
<p><strong>Evde yılbaşı süslemesi en ucuz nasıl yapılır?</strong> Yeni süs almadan başlayın: tavan ışığını kapatıp evdeki lambaları kullanın, portakal kurutun, kraft kâğıdından yıldız yapın. Yalnızca birkaç çam dalı ve ip almanız yeterlidir.</p>
<p><strong>Ağaçsız yılbaşı süslemesi nasıl olur?</strong> Ağır bir vazoya üç dört büyük dal koyup hafif süsler asın ya da dalları uzundan kısaya duvara dizin. Yanına sıcak tonlu bir lamba eklediğinizde köşe tamamlanır.</p>
<p><strong>Yılbaşı masası nasıl süslenir?</strong> Düz renk bir örtü serin, ortaya göz hizasını geçmeyen ince bir yeşillik şeridi yapın, cam içinde mum ekleyin. Peçetelere biberiye dalı ve isim kartı koyun.</p>
<p><strong>Yılbaşı dekorasyonunda hangi renkler kullanılır?</strong> Yeşil ve ahşap tonunun yanına tek bir vurgu rengi seçin. Bordo klasik ve sıcak, altın gösterişli, krem ise sade bir görünüm verir.</p>
<p><strong>Küçük ev yılbaşına nasıl hazırlanır?</strong> Yerde yer kaplamayan çözümler seçin: duvara asılan dallar, pencerede kâğıt yıldızlar ve tek bir ışıklı köşe. Her yüzeyi süslemek küçük evi daha dar gösterir.</p>

<h2>Yılbaşından sonra da kalan bir parça</h2>
<p>Süsler ocakta kutuya girer, iyi bir ışık bütün yıl kalır. Tankled'ın doğal ahşaptan el yapımı akvaryum, <a href="../../teraryum/">teraryum</a> ve aydınlatma ürünlerinin her biri farklı damar taşır. Nereye koyacağınızı yazın, uygun modeli birlikte seçelim. <a href="https://wa.me/905312172006?text=Merhaba%20Tankled%2C%20evim%20i%C3%A7in%20%C4%B1%C5%9F%C4%B1kl%C4%B1%20ah%C5%9Fap%20modelleri%20%C3%B6%C4%9Frenmek%20istiyorum." target="_blank" rel="noopener">WhatsApp'tan yazın</a>.</p>
""",
    },
    {
        "slug": "yilbasi-hediyesi-onerisi", "guncel": "2026-12-26", "ilgili": ['yilbasi-dekorasyonu-fikirleri', 'dekoratif-abajur-fikirleri', 'teraryum-nasil-yapilir'],
        "baslik": "Yılbaşı Hediyesi Önerisi 2027: Kime Ne Alınır? | Tankled",
        "h1": "Yılbaşı hediyesi önerisi: kime ne alınır? 2027 için anlamlı ve el yapımı fikirler",
        "aciklama": "Yılbaşı hediyesi önerisi arayanlara 2027 rehberi: sevgiliye, kadına, erkeğe, arkadaşa ve iş yerine ne alınır, el yapımı fikirler ve yılbaşı dekorasyonu.",
        "tarih": "2026-12-26",
        "gorsel": "assets/blog/yilbasi-hediyesi-onerisi.webp", "gorsel_g": 1024, "gorsel_y": 768,
        "gorsel_alt": "Yılbaşı süslemeli salonda konsolun üzerinde ışığı yanan ahşap gövdeli Tankled akvaryum ve hediye paketleri",
        "etiketler": ["yılbaşı hediyesi önerisi", "sevgiliye yılbaşı hediyesi", "el yapımı yılbaşı hediyesi"],
        "govde": """
<div class="ozet"><p><strong>Kısa cevap:</strong> İyi bir yılbaşı hediyesi, kişinin her gün göreceği ve kullanacağı bir şeydir. Sevgiliye el yapımı bir ışık ya da teraryum, ev sahibine dekoratif bir parça, iş arkadaşına küçük bir masa bitkisi, çekilişe ise herkese uyan mum, kupa ya da mini saksı iyi seçimdir. Kararsızsanız az ama kişiye özel olanı alın.</p></div>
<p><strong>Yılbaşı hediyesi önerisi</strong> arıyorsanız muhtemelen aynı yerde takıldınız: listeler uzun, önerilerin çoğu birbirine benziyor. Bu rehberde fikirleri kime alacağınıza göre ayırdık. Biz Ankara'da ahşap gövdeli akvaryum, teraryum ve aydınlatma üreten bir atölyeyiz; kendi ürünlerimizi de önerdik, ama her kişiye uyan hediye bizde değil. Onları da açıkça yazdık.</p>

<h2>Kime ne alınır? Hızlı tablo</h2>
<div class="tablo"><table>
<thead><tr><th>Kime</th><th>Hediye fikri</th><th>Neden işe yarar</th></tr></thead>
<tbody>
<tr><td>Sevgiliye, eşe</td><td>El yapımı ışıklı teraryum ya da ahşap masa lambası</td><td>Her akşam yanar, tek ve kişiseldir</td></tr>
<tr><td>Kadına</td><td>Teraryum, ipek ya da yün şal, fotoğraf albümü</td><td>Zevke göre kolayca kişiselleşir</td></tr>
<tr><td>Erkeğe</td><td>Masaüstü bitkili akvaryum, kaliteli bir el aleti, kahve ekipmanı</td><td>Uğraşacak bir şey sunar</td></tr>
<tr><td>Arkadaşa</td><td>Kendi yaptığınız mini teraryum, kitap, birlikte gidilecek bir etkinlik</td><td>Bütçeyi değil emeği gösterir</td></tr>
<tr><td>Anne ve babaya</td><td>Salona dekoratif ışık, çerçeveli aile fotoğrafı</td><td>Evin ortak alanında durur</td></tr>
<tr><td>İş arkadaşına</td><td>Küçük masa bitkisi, defter, termos</td><td>Kişisel sınırı aşmaz</td></tr>
<tr><td>Çekilişe</td><td>Mum, kupa, mini saksı, oyun kartı</td><td>Kime çıkarsa çıksın kullanılır</td></tr>
</tbody></table></div>

<h2>Sevgiliye yılbaşı hediyesi: anlamlı olanı nasıl seçilir?</h2>
<p>Anlamlı hediye pahalı olan değil, bir şeyi hatırlatan hediyedir. Üç soru yardımcı olur: Bunu her gün görecek mi? Bizimle ilgili bir ayrıntı taşıyor mu? Aynısından herkeste var mı?</p>
<ul>
  <li><strong>El yapımı ışık:</strong> Sıcak tonlu bir <a href="../dekoratif-abajur-fikirleri/">dekoratif abajur</a>, kış akşamlarında en çok kullanılan parçadır.</li>
  <li><strong>Işıklı teraryum:</strong> Canlı kalır ve az bakım ister. Yatak odası için <a href="../gece-lambasi-olarak-isikli-teraryum/">ışıklı teraryum gece lambası</a> yazımıza bakın.</li>
  <li><strong>Tek parça ahşap tasarım:</strong> <a href="../../#products">Özel Betta Serisi</a>'nde her gövdenin damarı farklıdır, aynısından ikincisi yoktur. Rengini ve desenini siz seçersiniz.</li>
</ul>
<p>Yanına kısa bir not ekleyin. Örnek: "Bu ışık her yandığında, bu yılı birlikte kapattığımızı hatırla."</p>

<h2>Arkadaşa ve iş arkadaşına yılbaşı hediyesi</h2>
<p>Burada ölçü önemlidir: karşı tarafı karşılık vermek zorunda bırakmayan, küçük ve kullanışlı bir şey seçin. Ofis masası için pothos ya da peperomia gibi dayanıklı bir bitki iyi durur; seçim için <a href="../masa-ustu-bitki-saksisi-ofis/">masa üstü bitki saksısı</a> yazımıza göz atın. Çekilişte bütçe sınırına uyun ve parfüm, giysi gibi zevke çok bağlı şeylerden kaçının.</p>

<h2>Kurumsal yılbaşı hediyesi</h2>
<p>Müşteriye ya da ekibe verilecek hediyede masada kalan ürünler, tüketilip biten ürünlerden daha uzun süre hatırlanır. Tankled Betta Serisi'ni özel siparişle, adetli olarak üretiyoruz. El yapımı üretim zaman ister; yılbaşına yetişmesi gereken siparişleri haftalar öncesinden planlayın.</p>

<h2>El yapımı yılbaşı hediyesi: yılbaşı teraryumu yapımı</h2>
<p>Bir akşamda bitirebileceğiniz, bütçe dostu bir hediyedir. Malzemeler: kapaklı cam kavanoz, küçük çakıl, aktif karbon, teraryum toprağı, canlı yosun, fittonia ya da minik bir eğrelti ve bir iki yılbaşı süsü.</p>
<ol>
  <li><strong>Drenaj:</strong> Kavanozun dibine 2 cm çakıl, üzerine ince bir kat aktif karbon koyun.</li>
  <li><strong>Toprak:</strong> 3–4 cm nemli teraryum toprağı ekleyin, arkaya doğru hafif yükseltin.</li>
  <li><strong>Bitki:</strong> Önce fittonia ya da eğreltiyi dikin, boşlukları yosunla kapatın.</li>
  <li><strong>Yılbaşı dokunuşu:</strong> Küçük bir kozalak, tarçın çubuğu ya da minyatür ev. Doğal parçalar nemde küflenebilir; yılbaşından sonra çıkarın.</li>
  <li><strong>Su ve ışık:</strong> Birkaç püskürtme yeterlidir. Doğrudan güneş almayan aydınlık bir yere koyun.</li>
</ol>
<p>Yapay kar ve sim kullanmayın; bitkiye yapışır ve temizlenmez. Ayrıntılı anlatım <a href="../teraryum-nasil-yapilir/">teraryum nasıl yapılır</a> rehberimizde.</p>

<h2>Hediyeyi evin yılbaşı dekoruna katın</h2>
<p>Işıklı bir hediye, verildiği gün dekorun parçası olur. Birkaç kısa ipucu aşağıda; oda oda anlatım için <a href="../yilbasi-dekorasyonu-fikirleri/">yılbaşı dekorasyonu fikirleri</a>, tek köşe kurmak için <a href="../yilbasi-kosesi-salon-susleme/">yılbaşı köşesi</a> yazımıza bakın.</p>
<ul>
  <li><strong>Işığı katmanlayın:</strong> Tavan ışığını kapatın; bir masa lambası, bir ip ışık ve birkaç mum kullanın. 3000K civarı sıcak ton yılbaşı havasını verir.</li>
  <li><strong>Gerçek yeşillik:</strong> Çam dalı, kozalak ve kuru portakal dilimi konsolda ya da masada yeter.</li>
  <li><strong>Tek odak noktası:</strong> Her köşeyi süslemek yerine bir yüzey seçin. Işıklı bir akvaryum ya da teraryum, etrafına koyacağınız birkaç dalla hazır bir odak olur.</li>
  <li><strong>Yılbaşı masası:</strong> Ortaya alçak bir düzen kurun; insanlar birbirini görebilsin. Keten örtü, yeşil dal ve alçak ışık yeterlidir.</li>
  <li><strong>Az renk:</strong> Yeşil, ahşap ve krem üzerine tek bir vurgu rengi seçin: bordo ya da altın.</li>
</ul>
<p>Mumları dalların ve kumaşın yanında yanar bırakmayın. Akvaryumun üzerine süs ya da ip ışık sarmayın; su ve elektrik yan yana gelmemeli.</p>

<h2>Akvaryum hediye edilir mi?</h2>
<p>Edilir, ama balığı sürpriz yapmayın. Balık bakım isteyen bir canlıdır ve yeni kurulan akvaryumun suyu genellikle 2–4 haftada olgunlaşır. Doğru yol şudur:</p>
<ul>
  <li>Akvaryumu balıksız verin; ilk günlerde ışığı ve bitkileriyle dekor olarak kullanılır.</li>
  <li>Karşı taraf bakım istemiyorsa aynı gövdeyi teraryum, abajur ya da saksı olarak hediye edin.</li>
  <li>Balığı, su hazır olduğunda birlikte seçin. Bu da ikinci bir hediye olur.</li>
</ul>

<h2>Hediye yılbaşına yetişmezse</h2>
<p>Kargo süreleri aralık sonunda uzar. Siparişten önce teslim tarihini mutlaka sorun. Yetişmeyecekse ürünün fotoğrafını bir karta basıp zarfa koyun ve gelişini yeni yılın ilk sürprizi yapın. Ankara'daysanız Ostim'deki atölyemizden elden alabilirsiniz; hazır modelleri öğrenmek için önce WhatsApp'tan yazın.</p>

<h2>Sık sorulanlar</h2>
<p><strong>Yılbaşı hediyesi olarak ne alınır?</strong> Kişinin her gün kullanacağı bir şey: dekoratif ışık, teraryum, masa bitkisi, kitap ya da kahve ekipmanı. Yakın olduğunuz kişiye kişisel, iş çevrenize nötr bir hediye seçin.</p>
<p><strong>Sevgiliye yılbaşı hediyesi ne alınır?</strong> Size ait bir ayrıntı taşıyan, tek ve kalıcı bir parça: el yapımı bir lamba, ışıklı teraryum ya da birlikte çektiğiniz fotoğraflardan bir albüm. Yanına el yazısıyla bir not ekleyin.</p>
<p><strong>Erkeğe yılbaşı hediyesi ne alınır?</strong> İlgilendiği uğraşı besleyen bir şey: masaüstü bitkili akvaryum, kahve ekipmanı, iyi bir el aleti ya da hobisine ait bir kitap.</p>
<p><strong>Yılbaşı çekiliş hediyesi ne alınır?</strong> Herkesin kullanabileceği nötr bir şey: mum, kupa, mini saksı, defter ya da kutu oyunu. Belirlenen bütçeyi aşmayın.</p>
<p><strong>Teraryum yılbaşı hediyesi olur mu?</strong> Evet. Az su ister, küçük yer kaplar ve kendiniz yapabilirsiniz. Kapalı teraryumu güneşe koymamayı hediye notuna yazmanız yeterlidir.</p>
<p><strong>Yılbaşında evi en kolay nasıl süslerim?</strong> Tavan ışığını kapatıp sıcak tonlu iki üç küçük ışık yakın, tek bir yüzeye çam dalı ve kozalak yerleştirin. Bu ikisi odanın havasını değiştirmeye yeter.</p>

<h2>Tankled'dan yılbaşı hediyesi</h2>
<p>Doğal ahşaptan el yapımı akvaryum, <a href="../../teraryum/">teraryum</a> ve aydınlatma ürünlerimizin her biri farklı damar taşır. Kime hediye alacağınızı ve nereye konacağını yazın, uygun ve hazır olan modeli birlikte seçelim. <a href="https://wa.me/905312172006?text=Merhaba%20Tankled%2C%20y%C4%B1lba%C5%9F%C4%B1%20hediyesi%20i%C3%A7in%20uygun%20modelleri%20%C3%B6%C4%9Frenmek%20istiyorum." target="_blank" rel="noopener">Yılbaşı hediyesi için WhatsApp'tan yazın</a>.</p>
""",
    },
    {
        "slug": "akvaryum-nasil-kurulur", "guncel": "2026-12-26", "ilgili": ['bitkili-akvaryum-kurulumu', 'akvaryum-filtresi-ve-pompasi', 'nano-akvaryum-bakimi'],
        "baslik": "Akvaryum Nasıl Kurulur? 10 Adımda Kurulum | Tankled",
        "h1": "Akvaryum nasıl kurulur? Yeni başlayanlar için 10 adımda akvaryum kurulumu",
        "aciklama": "Akvaryum nasıl kurulur? Gerekli malzemeler, yer seçimi, zemin, su hazırlama, azot döngüsü ve balık ekleme: yeni başlayanlar için adım adım kurulum.",
        "tarih": "2026-12-26",
        "gorsel": "assets/blog/akvaryum-nasil-kurulur.webp", "gorsel_g": 1024, "gorsel_y": 768,
        "gorsel_alt": "Masada akvaryum kurulumu: bitkili ahşap gövdeli akvaryuma sürahiyle su dolduruluyor, yanında çakıl, toprak, bitkiler ve sünger filtre",
        "etiketler": ["akvaryum nasıl kurulur", "akvaryum kurulumu", "akvaryum malzemeleri"],
        "govde": """
<div class="ozet"><p><strong>Kısa cevap:</strong> Akvaryum kurmak için akvaryumu düz ve güneş almayan bir yere koyun, yıkanmış zemini serin, taş, kök ve bitkileri yerleştirin, suyu yavaşça doldurup su şartlandırıcı ekleyin, filtre ile ısıtıcıyı çalıştırın. Balığı hemen koymayın: suyun olgunlaşması genellikle 3–6 hafta sürer. Amonyak ve nitrit sıfır çıkınca balıkları azar azar ekleyin.</p></div>
<p><strong>Akvaryum nasıl kurulur</strong> sorusunun zor kısmı kurulum değil, sabırdır. Akvaryumu bir öğleden sonrada kurarsınız; suyun balığa hazır olması ise haftalar alır. İlk akvaryumlarda yaşanan kayıpların çoğu bu bekleme atlandığı için olur. Bu rehber tatlı su akvaryumu içindir ve sıfırdan başlayanlara göre yazıldı.</p>

<h2>Akvaryum kurulumu için gerekli malzemeler</h2>
<div class="tablo"><table>
<thead><tr><th>Malzeme</th><th>Ne işe yarar</th><th>Şart mı?</th></tr></thead>
<tbody>
<tr><td>Akvaryum ve düz bir zemin</td><td>Su litre başına yaklaşık 1 kg gelir</td><td>Evet</td></tr>
<tr><td>Filtre</td><td>Suyu temizler, faydalı bakterilere yuva olur</td><td>Balık varsa evet</td></tr>
<tr><td>Isıtıcı ve termometre</td><td>Suyu sabit sıcaklıkta tutar</td><td>Tropikal balıkta evet</td></tr>
<tr><td>Kum, çakıl ya da bitki toprağı</td><td>Zemin ve bitki kökleri için</td><td>Evet</td></tr>
<tr><td>Işık</td><td>Bitkilerin büyümesi ve görünüm</td><td>Bitki varsa evet</td></tr>
<tr><td>Su şartlandırıcı</td><td>Musluk suyundaki kloru giderir</td><td>Evet</td></tr>
<tr><td>Test kiti</td><td>Amonyak, nitrit ve nitratı ölçer</td><td>Çok önerilir</td></tr>
<tr><td>Kova ve sifon hortumu</td><td>Su değişimi; yalnızca akvaryuma ayrılmalı</td><td>Evet</td></tr>
<tr><td>Taş, kök ve canlı bitki</td><td>Saklanma alanı ve su dengesi</td><td>Önerilir</td></tr>
</tbody></table></div>
<p>Her parçanın nasıl seçileceğini <a href="../../malzemeler/">akvaryum malzemeleri rehberimizde</a>, bütçeyi <a href="../akvaryum-fiyatlari/">akvaryum fiyatları</a> yazımızda anlattık.</p>

<h2>Kaç litrelik akvaryumla başlamalı?</h2>
<p>Büyük akvaryum daha zor değil, daha kolaydır: su çoğaldıkça sıcaklık ve değerler yavaş değişir, hata affeder.</p>
<ul>
  <li><strong>10 litreden küçük:</strong> Bitki, yosun ve karides için güzel bir masaüstü köşesidir. Balık konacaksa çok sık su değişimi ve yakın takip ister.</li>
  <li><strong>20–40 litre:</strong> Tek betta ya da birkaç küçük balık. Küçük evler için dengeli bir başlangıç.</li>
  <li><strong>60 litre ve üzeri:</strong> Küçük sürü balıkları için rahat ve en kararlı seçenek.</li>
</ul>
<p>Litreyi bulmak için en × boy × yüksekliği santimetre olarak çarpıp 1000'e bölün. Ağırlık ve cam kalınlığı için <a href="../../akvaryum-olustur/">3D akvaryum tasarım aracımızı</a> kullanabilirsiniz.</p>

<h2>10 adımda akvaryum kurulumu</h2>
<h3>1. Yeri seçin</h3>
<p>Akvaryum nereye konur? Doğrudan güneş almayan, kaloriferden uzak, prize yakın, düz ve sağlam bir yüzeye. Güneş yosun yapar, kalorifer sıcaklığı oynatır. Dolu akvaryum taşınmaz, bu yüzden yere baştan karar verin. Büyük boylar için <a href="../akvaryum-sehpasi-olculeri/">akvaryum sehpası ölçüleri</a> yazımıza bakın.</p>
<h3>2. Akvaryumu temizleyin ve sızdırmazlığı deneyin</h3>
<p>Camı yalnızca suyla ve temiz bir bezle silin; deterjan ve cam sil kullanmayın. Bir miktar su koyup birkaç saat bekleyin, köşelerde sızıntı olmadığından emin olun.</p>
<h3>3. Zemini yıkayıp serin</h3>
<p>Kum ve çakılı su berrak akana kadar durulayın. Bitki toprağı yıkanmaz. Önde 3–4 cm, arkada 5–6 cm olacak şekilde eğimli serin; bu eğim derinlik hissi verir. Seçim için <a href="../akvaryum-kumu-ve-zemin/">akvaryum kumu ve zemin</a> rehberimiz var.</p>
<h3>4. Taş ve kökleri yerleştirin</h3>
<p>Ağır taşları zemine gömerek oturtun ki devrilmesin. Kökler ilk günlerde yüzebilir ve suyu çay rengine boyayabilir; bu zararsızdır, su değişimiyle azalır.</p>
<h3>5. Bitkileri dikin</h3>
<p>Zemini nemlendirip bitkileri cımbızla dikin. Anubias, java eğreltisi ve java yosunu gibi kolay türlerle başlayın. Anubiasın kalın gövdesini toprağa gömmeyin, taşa ya da köke bağlayın. Ayrıntı: <a href="../bitkili-akvaryum-kurulumu/">bitkili akvaryum kurulumu</a>.</p>
<h3>6. Suyu yavaşça doldurun</h3>
<p>Zeminin üzerine bir tabak koyup suyu onun üzerine dökün; toprak dağılmaz, su daha az bulanır. Üstte birkaç santim boşluk bırakın.</p>
<h3>7. Su şartlandırıcı ekleyin</h3>
<p>Akvaryum suyu nasıl hazırlanır? Musluk suyuna, şişedeki ölçüye göre su şartlandırıcı ekleyerek. Suyu bir gün dinlendirmek klorun bir kısmını uçurur, ama şebekede kloramin varsa işe yaramaz. Şartlandırıcı ikisini de giderir.</p>
<h3>8. Filtre ve ısıtıcıyı takın</h3>
<p>Önce suya yerleştirin, sonra fişe takın. Isıtıcıyı su akışının olduğu yere koyun, çalıştırmadan önce 15–20 dakika suda bekletin. Çoğu tropikal balık için 24–26 °C uygundur. Filtre sürekli çalışır, gece kapatılmaz. Doğru modeli <a href="../akvaryum-filtresi-ve-pompasi/">akvaryum filtresi ve pompası</a> yazımızda bulabilirsiniz.</p>
<h3>9. Azot döngüsünü bekleyin</h3>
<p>Balık atığı amonyak üretir. Faydalı bakteriler amonyağı önce nitrite, sonra çok daha az zararlı nitrata çevirir. Bu bakterilerin çoğalması genellikle 3–6 hafta sürer; bol canlı bitki ve çalışan bir akvaryumdan alınan filtre malzemesi süreyi kısaltabilir. Hazır bakteri kültürü yardımcı olabilir, beklemenin yerini tutmaz. Bakterilerin beslenmesi için birkaç günde bir çok az yem atabilirsiniz.</p>
<h3>10. Balıkları azar azar ekleyin</h3>
<p>Amonyak ve nitrit üst üste birkaç ölçümde sıfırsa akvaryum hazırdır. Önce iki üç balık koyun, bir iki hafta sonra devam edin. Poşeti 15–20 dakika suda yüzdürün, içine azar azar akvaryum suyu ekleyin, balığı kepçeyle alın; poşetin suyunu akvaryuma dökmeyin.</p>

<h2>Yeni kurulan akvaryumda hafta hafta ne olur?</h2>
<div class="tablo"><table>
<thead><tr><th>Zaman</th><th>Ne görürsünüz</th><th>Ne yapmalı</th></tr></thead>
<tbody>
<tr><td>1–3. gün</td><td>Toz bulanıklığı, köklerde beyaz tabaka</td><td>Bekleyin, filtreyi kapatmayın</td></tr>
<tr><td>1. hafta</td><td>Sütümsü bulanıklık, bitkilerde yaprak dökümü</td><td>Işığı 6 saatte tutun, ölü yaprağı alın</td></tr>
<tr><td>2–4. hafta</td><td>Kahverengi yosun, nitrit yükselir</td><td>Haftada bir ölçün</td></tr>
<tr><td>3–6. hafta</td><td>Amonyak ve nitrit sıfıra iner</td><td>Su değişimi yapın, ilk balıkları ekleyin</td></tr>
</tbody></table></div>

<h2>Küçük akvaryum nasıl kurulur?</h2>
<p>Adımlar aynıdır, ölçü küçülür. Zemini ince tutun, küçük bir sünger filtre seçin, yavaş büyüyen bitkiler kullanın. Suyu daha sık ama az miktarda değiştirin, çünkü küçük hacimde değerler hızlı oynar. Bakım düzeni için <a href="../nano-akvaryum-bakimi/">nano akvaryum bakımı</a>, tek balık için <a href="../betta-akvaryumu-kurulumu/">betta akvaryumu kurulumu</a> yazımıza bakın. Filtresiz bir düzen istiyorsanız <a href="../filtresiz-akvaryum-walstad/">Walstad yöntemi</a> ayrı bir yaklaşımdır.</p>

<h2>Akvaryum kurarken en sık yapılan 7 hata</h2>
<ul>
  <li>Balığı kurulum günü koymak.</li>
  <li>Bir seferde çok balık almak.</li>
  <li>Filtre süngerini musluk suyuyla yıkamak. Klor bakterileri öldürür; akvaryumdan aldığınız suyla çalkalayın.</li>
  <li>Bulanık suyu görüp suyun tamamını değiştirmek.</li>
  <li>Işığı bütün gün açık bırakmak. Günde 6–8 saat yeter.</li>
  <li>Fazla yem vermek. Yem 2–3 dakikada bitmeli.</li>
  <li>Birbirine uymayan türleri aynı suya koymak. Eşleştirme için <a href="../../baliklar/">akvaryum balıkları rehberimize</a> bakın.</li>
</ul>

<h2>Sık sorulanlar</h2>
<p><strong>Yeni kurulan akvaryuma balık ne zaman konur?</strong> Genellikle 3–6 hafta sonra. Belirleyici olan takvim değil ölçümdür: amonyak ve nitrit birkaç ölçüm üst üste sıfırsa balık eklenebilir.</p>
<p><strong>Akvaryum suyu kaç gün dinlenmeli?</strong> Su şartlandırıcı kullanıyorsanız dinlendirmeniz gerekmez. Kullanmıyorsanız en az 24 saat ağzı açık bekletin; ancak bu yöntem kloramini gidermez.</p>
<p><strong>Yeni kurulan akvaryum neden bulanık olur?</strong> İlk günlerde zemin tozundan, ilk haftada bakteri çoğalmasından. İkisi de genellikle birkaç gün içinde kendiliğinden geçer; suyun tamamını değiştirmeyin.</p>
<p><strong>Akvaryum suyu kaç derece olmalı?</strong> Çoğu tropikal balık için 24–26 °C. Japon balığı daha serin suyu sever, genellikle ısıtıcı istemez.</p>
<p><strong>Akvaryuma kaç balık konur?</strong> Balığın yetişkin boyuna, atığına ve filtreye göre değişir. 20 litrede tek betta ya da birkaç küçük balık iyi bir üst sınırdır. Emin değilseniz az koyun.</p>
<p><strong>Akvaryum suyu ne sıklıkla değiştirilir?</strong> Haftada bir, suyun %20–30'u. Yeni suyun sıcaklığı akvaryumunkine yakın olsun ve şartlandırıcı eklenmiş olsun.</p>
<p><strong>Akvaryum kurmak kaç saat sürer?</strong> Küçük bir akvaryumda malzemeler hazırsa 1–3 saat. Suyun olgunlaşması ise haftalar sürer.</p>

<h2>Kurulumla uğraşmak istemiyorsanız</h2>
<p>Tankled'da doğal ahşap gövdeli akvaryumları elde üretiyoruz, Ankara'da eve teslim edip yerinde kuruyoruz. Zemin ve bitki yerleşimini biz yaparız, ilk haftalarda ne yapacağınızı anlatırız. Süreci <a href="../eryaman-akvaryum-kurulumu/">yerinde kurulum örneğimizde</a> görebilirsiniz. <a href="https://wa.me/905312172006?text=Merhaba%20Tankled%2C%20akvaryum%20kurulumu%20hakk%C4%B1nda%20bilgi%20almak%20istiyorum." target="_blank" rel="noopener">Akvaryum kurulumu için WhatsApp'tan yazın</a>.</p>
""",
    },
    {
        "slug": "3-renk-abajur", "guncel": "2026-12-26", "ilgili": ['dekoratif-abajur-fikirleri', 'gece-lambasi-olarak-isikli-teraryum', 'isikli-bitki-saksisi'],
        "baslik": "3 Renk Abajur ve 3 Renk Lamba: Hangi Işık Nerede? | Tankled",
        "h1": "3 renk abajur: 3 renk lambada sarı, beyaz ve gün ışığı nerede kullanılır?",
        "aciklama": "3 renk abajur nedir? 3 renk lambada 3000K sarı, 4500K doğal beyaz ve 6500K gün ışığı farkı; yatak odası, salon ve çalışma masası için doğru ışık.",
        "tarih": "2026-12-26",
        "gorsel": "assets/blog/3-renk-abajur.webp", "gorsel_g": 1024, "gorsel_y": 768,
        "gorsel_alt": "3 renk abajur: konsolda yan yana üç ahşap Tankled lamba, soldan sağa 3000K sarı, 4500K doğal beyaz ve 6500K gün ışığı",
        "etiketler": ["3 renk abajur", "3 renk lamba", "3 renk masa lambası"],
        "govde": """
<div class="ozet"><p><strong>Kısa cevap:</strong> 3 renk abajur, aynı lambada üç beyaz ışık tonu sunar: 3000K sarı (sıcak beyaz), 4000–4500K doğal beyaz ve 6500K gün ışığı. Akşam ve yatak odasında 3000K, okuma ve günlük işlerde 4500K, gündüz çalışırken ve bitkiler için 6500K kullanın. Tek lamba, günün üç farklı saatine uyar.</p></div>
<p><strong>3 renk abajur</strong> denince akla kırmızı, yeşil, mavi gelebilir. Aydınlatmada "3 renk" bunu anlatmaz; beyazın üç tonunu anlatır. Kutuda "3 renk ışık", "CCT" ya da "3000K / 4000K / 6500K" yazıyorsa aynı özellikten söz ediliyordur. Bu yazıda her tonun nerede işe yaradığını ve <strong>3 renk lamba</strong> alırken nelere bakacağınızı anlatıyoruz.</p>

<h2>3 renk lambanın ışık tonları: Kelvin tablosu</h2>
<p>Işık rengi Kelvin (K) ile ölçülür. Sayı küçüldükçe ışık sarıya, büyüdükçe maviye yaklaşır. Kelvin parlaklığı göstermez; parlaklık lümenle ölçülür.</p>
<div class="tablo"><table>
<thead><tr><th>Ton</th><th>Bilinen adı</th><th>Nasıl görünür</th><th>Ne zaman</th></tr></thead>
<tbody>
<tr><td>2700–3000K</td><td>Sarı ışık, sıcak beyaz, gün batımı</td><td>Mum ışığına yakın</td><td>Akşam, dinlenme, misafir</td></tr>
<tr><td>4000–4500K</td><td>Doğal beyaz, ılık beyaz, nötr</td><td>Ne sarı ne mavi</td><td>Okuma, yemek, günlük iş</td></tr>
<tr><td>6000–6500K</td><td>Gün ışığı, soğuk beyaz</td><td>Hafif mavimsi, parlak</td><td>Gündüz çalışma, bitki, akvaryum</td></tr>
</tbody></table></div>
<p>Üretici adları karışıktır: "ılık beyaz" bir markada 3000K, diğerinde 4000K olabilir. Ada değil, Kelvin değerine bakın.</p>

<h2>Sarı ışık, beyaz ışık ve gün ışığı farkı</h2>
<ul>
  <li><strong>Sarı ışık (3000K)</strong> ahşabı, teni ve sıcak renkleri güzel gösterir. Odayı daha yakın ve sakin hissettirir.</li>
  <li><strong>Doğal beyaz (4500K)</strong> renkleri en az değiştiren tondur. Kitap okurken kâğıt ne sararır ne mavileşir.</li>
  <li><strong>Gün ışığı (6500K)</strong> ayrıntıyı öne çıkarır. Akşam geç saatte uyarıcı gelebilir; mavi ağırlıklı ışık uykuya geçişi zorlaştırabilir.</li>
</ul>

<h2>Hangi odada hangi ışık rengi?</h2>
<h3>Yatak odası ışık rengi ne olmalı?</h3>
<p>3000K ve altı. Abajuru komodine, ışığı göze değil duvara gelecek şekilde koyun. Gece lambası olarak kullanacaksanız <a href="../gece-lambasi-olarak-isikli-teraryum/">ışıklı teraryum gece lambası</a> yazımıza bakın.</p>
<h3>Salon ışık rengi nasıl olmalı?</h3>
<p>Akşam 3000K, gündüz ya da misafirsiz saatlerde 4500K. Aynı odadaki lambaları aynı tona ayarlayın; sarı ve mavi ışık yan yana dağınık görünür.</p>
<h3>Çalışma ve okuma köşesi</h3>
<p>Kitap için 4500K, ekran başında gündüz 4500–6500K. Akşam çalışıyorsanız 6500K yerine 4500K'de kalın.</p>
<h3>Bitki ve akvaryum yanında</h3>
<p>Bitkiler için 6500K iyi bir seçimdir. Akşam aynı lambayı 3000K'ye alınca bitki ışığı abajura dönüşür. Bunu <a href="../isikli-bitki-saksisi/">ışıklı bitki saksısı</a> yazımızda ayrıntılı anlattık.</p>

<h2>3 renk abajur gün içinde nasıl kullanılır?</h2>
<ol>
  <li><strong>Sabah ve gündüz, 6500K:</strong> Oda karanlıksa güne parlak bir ışıkla başlayın.</li>
  <li><strong>Akşamüstü, 4500K:</strong> Yemek, ödev, okuma.</li>
  <li><strong>Akşam, 3000K:</strong> Tavan ışığını kapatın, yalnızca abajuru yakın.</li>
</ol>

<h2>3 renk masa lambası alırken nelere bakmalı?</h2>
<ul>
  <li><strong>Kelvin değerleri:</strong> Üç ton açıkça yazıyor mu? "3 renk" yazıp değer vermeyen üründen emin olamazsınız.</li>
  <li><strong>Renksel geriverim (CRI):</strong> 80 yeterli, 90 ve üzeri renkleri daha doğru gösterir.</li>
  <li><strong>Parlaklık ayarı:</strong> Üç ton, kısılabilir ışık demek değildir. İkisi ayrı özelliktir.</li>
  <li><strong>Ton nasıl değişiyor:</strong> Düğme, dokunma ya da aç-kapa. Başucunda kolay ulaşılan düğme rahattır.</li>
  <li><strong>Son ayarı hatırlama:</strong> Her açılışta 6500K ile başlayan lamba gece rahatsız eder.</li>
  <li><strong>Kamaşma:</strong> Işık kaynağı otururken doğrudan görünmemeli.</li>
</ul>

<h2>Evdeki abajuru 3 renk yapmak mümkün mü?</h2>
<p>Çoğu zaman evet. Duya uygun (genellikle E27 ya da E14) bir "3 renk LED ampul" takmanız yeterlidir. Bu ampullerin çoğu anahtarı kısa süre kapatıp açınca bir sonraki tona geçer. Abajurun üzerinde yazan en yüksek watt değerini aşmayın ve ampulü elektrik kapalıyken değiştirin.</p>

<h2>Tankled: aynı gövdede 3 renk abajur, teraryum ve akvaryum</h2>
<p>Tankled'ın ahşap gövdeli ürünlerinde LED aydınlatma üç tonludur: 3000K, 4500K ve 6500K. Cam hazneye birkaç taş ve biraz yosun koyduğunuzda ürün dekoratif bir <strong>ahşap abajur</strong> olur. Bitki dikerseniz ışıklı teraryuma, su ve bitkiyle kurarsanız akvaryuma dönüşür. Gövde doğal ahşaptır, elde yapılır ve her birinin damarı farklıdır. Yukarıdaki görselde aynı ürünü üç ışık tonunda yan yana görebilirsiniz.</p>
<p>Yerleştirme fikirleri için <a href="../dekoratif-abajur-fikirleri/">dekoratif abajur fikirleri</a>, tüm sahneler için <a href="../../galeri/">galeri</a> sayfamıza bakın.</p>

<h2>Sık sorulanlar</h2>
<p><strong>3 renk abajur ne demek?</strong> Aynı lambanın üç farklı beyaz tonunda yanabilmesi demektir: sarı (yaklaşık 3000K), doğal beyaz (4000–4500K) ve gün ışığı (6500K). Kırmızı, yeşil, mavi gibi renkli ışık anlamına gelmez.</p>
<p><strong>3 renk lamba nasıl renk değiştirir?</strong> Modele göre düğmeyle, dokunmayla, kumandayla ya da anahtarı kısa süre kapatıp açarak. Kullanma kılavuzunda "CCT" ya da "ışık rengi" başlığına bakın.</p>
<p><strong>Sarı ışık mı beyaz ışık mı gözü yorar?</strong> Gözü yoran çoğunlukla renk değil, yetersiz ya da fazla parlaklık, titreşim ve doğrudan göze gelen ışıktır. Okurken 4000–4500K çoğu kişiye rahat gelir.</p>
<p><strong>Sarı ışık mı beyaz ışık mı daha çok elektrik yakar?</strong> Tüketimi renk değil watt belirler. Aynı watt değerindeki LED, hangi tonda yanarsa yansın yaklaşık aynı elektriği harcar.</p>
<p><strong>Abajur ampulü sarı mı beyaz mı olmalı?</strong> Akşam kullanılan abajurda sarı, yani 2700–3000K. Okuma için de kullanacaksanız 3 renk ampul ya da 3 renk lamba daha esnektir.</p>
<p><strong>4000K ile 4500K arasında fark var mı?</strong> Gözle zor ayırt edilir. İkisi de doğal beyaz sayılır.</p>

<h2>Size uygun lambayı birlikte seçelim</h2>
<p>Lambayı nereye koyacağınızı ve ne için kullanacağınızı yazın, uygun ve hazır olan modeli birlikte belirleyelim. <a href="https://wa.me/905312172006?text=Merhaba%20Tankled%2C%203%20renk%20%C4%B1%C5%9F%C4%B1kl%C4%B1%20ah%C5%9Fap%20abajur%20modellerini%20%C3%B6%C4%9Frenmek%20istiyorum." target="_blank" rel="noopener">3 renk abajur için WhatsApp'tan yazın</a>.</p>
""",
    },
    {
        "slug": 'filtresiz-akvaryum-walstad', "guncel": "2026-12-25", "ilgili": ['bitkili-akvaryum-kurulumu', 'karides-akvaryumu', 'akvaryum-filtresi-ve-pompasi'],
        "baslik": 'Filtresiz Akvaryum Kurulumu: Walstad Metodu | Tankled',
        "h1": 'Filtresiz akvaryum kurulumu: Walstad metoduyla bitkili akvaryum nasıl kurulur?',
        "aciklama": "Filtresiz akvaryum olur mu, hangi balıklar yaşar, suyu kaç günde değişir? Walstad metoduyla topraklı, bitkili akvaryum kurulumunu adım adım anlattık.",
        "tarih": "2026-12-25",
        "gorsel": 'assets/blog/filtresiz-akvaryum-walstad.webp', "gorsel_g": 1024, "gorsel_y": 768,
        "gorsel_alt": 'Toprak ve kum katmanı görünen, bol bitkili filtresiz Walstad akvaryumu',
        "etiketler": ['filtresiz akvaryum', 'walstad yöntemi', 'low-tech akvaryum'],
        "govde": """
<div class="ozet"><p><strong>Kısa cevap:</strong> Filtresiz akvaryum olur; ama yalnızca bol bitkili, topraklı ve az canlılıysa. Walstad metodunda dibe 2–3 cm toprak, üzerine 2–3 cm kum serilir, zemin ilk günden sık dikilir ve amonyak ile nitrit üst üste sıfır ölçülene kadar canlı eklenmez.</p></div>
<p><strong>Filtresiz akvaryum</strong> (motorsuz akvaryum da denir) kurmak mümkün, ama filtreyi çıkarıp geri kalanını aynı bırakarak değil. Filtrenin işini başka bir şeyin üstlenmesi gerekir: bol bitki, canlı bir zemin ve az sayıda balık. Biyolog Diana Walstad'ın <em>Ecology of the Planted Aquarium</em> kitabıyla yaygınlaştırdığı <strong>Walstad metodu</strong> tam olarak bunu yapar. Bu yazıda yöntemin nasıl çalıştığını, adım adım kurulumunu ve hangi durumda filtre kullanmanız gerektiğini anlatıyoruz.</p>

<h2>Walstad metodu nedir?</h2>
<p>Akvaryumun dibine ince bir toprak katmanı serilir, üzeri kum ya da ince çakılla kapatılır ve ilk günden bol bitki dikilir. Balıkların atığından oluşan amonyağı bitkiler besin olarak kullanır; zemindeki ve yüzeylerdeki faydalı bakteriler de bu işe ortak olur. Topraktaki organik madde çözünürken bitkilere besin ve bir miktar karbondioksit verir. Bu yüzden CO₂ tüpüne ve yoğun gübrelemeye çoğu zaman gerek kalmaz.</p>

<h2>Filtresiz akvaryum kimlere uygun?</h2>
<ul>
  <li><strong>Uygun:</strong> Bitki yetiştirmeyi seven, az canlıyla yetinen ve sessiz, sade bir akvaryum isteyenler.</li>
  <li><strong>Uygun değil:</strong> Kalabalık balık isteyenler ve <a href="../japon-baligi-bakimi/">japon balığı</a> gibi çok atık üreten türleri besleyecek olanlar. Bu durumda <a href="../akvaryum-filtresi-ve-pompasi/">doğru filtreyi seçmek</a> şarttır.</li>
</ul>
<p>Hacim de önemlidir. Su azaldıkça değerler daha hızlı değişir ve hata payı küçülür. İlk denemenizi masaüstü boyda yapıyorsanız yalnızca bitkilerle ya da birkaç karidesle başlamak, balık eklemekten daha güvenlidir.</p>

<h2>Filtresiz akvaryumda yaşayan balıklar ve canlılar</h2>
<p>Ortak kural şudur: az atık üreten, küçük ve sakin türler, dengesi oturmuş bitkili bir akvaryumda yaşar.</p>
<div class="tablo"><table>
<thead><tr><th>Canlı</th><th>Filtresiz bitkili akvaryum</th><th>Dikkat edilecek nokta</th></tr></thead>
<tbody>
<tr><td>Salyangoz</td><td>Uygun</td><td>İlk eklenecek canlı; fazla yem sayısını hızla artırır</td></tr>
<tr><td>Neocaridina karides</td><td>Uygun</td><td>Amonyak ve nitrite duyarlıdır, su olgunlaşmadan eklenmez</td></tr>
<tr><td>Betta</td><td>Koşullu</td><td>Tek başına, ısıtıcılı ve kapaklı; hacim büyüdükçe güvenli olur</td></tr>
<tr><td>Küçük tetra ve rasbora</td><td>Koşullu</td><td>Sürü balığıdır; masaüstü boylar için değil, daha geniş akvaryumlar için</td></tr>
<tr><td>Lepistes</td><td>Koşullu</td><td>Hızlı çoğalır, sayı kontrol edilmezse denge bozulur</td></tr>
<tr><td>Japon balığı</td><td>Uygun değil</td><td>Çok atık üretir, bitkileri söker ve yer</td></tr>
<tr><td>Toprağı kazan türler</td><td>Uygun değil</td><td>Kum örtüyü açar, toprak suya karışır</td></tr>
</tbody></table></div>

<h2>Filtreli mi, filtresiz mi?</h2>
<div class="tablo"><table>
<thead><tr><th></th><th>Filtresiz (Walstad)</th><th>Filtreli akvaryum</th></tr></thead>
<tbody>
<tr><td>Suyu temizleyen</td><td>Bitkiler ve zemindeki bakteriler</td><td>Filtre malzemesindeki bakteriler ve bitkiler</td></tr>
<tr><td>Canlı sayısı</td><td>Az</td><td>Daha fazla olabilir</td></tr>
<tr><td>Ses</td><td>Sessiz</td><td>Modele göre hafif motor sesi</td></tr>
<tr><td>Hata payı</td><td>Düşük</td><td>Daha yüksek</td></tr>
<tr><td>Bitki</td><td>Zorunlu, sık dikim</td><td>İsteğe bağlı</td></tr>
</tbody></table></div>

<h2>Gerekli malzemeler</h2>
<ul>
  <li><strong>Toprak:</strong> Gübre, perlit ve ilaç katkısı olmayan sade saksı toprağı. İri dal parçalarını eleyin.</li>
  <li><strong>Örtü:</strong> İnce kum ya da küçük taneli çakıl. Seçim için <a href="../akvaryum-kumu-ve-zemin/">akvaryum kumu ve zemin</a> rehberimize bakın.</li>
  <li><strong>Bitki:</strong> Hızlı büyüyen türler ağırlıkta olmalı.</li>
  <li><strong>Işık:</strong> Bitkiler için 6500K gün ışığı tonunda LED.</li>
  <li><strong>Su testi:</strong> En azından amonyak ve nitrit ölçümü. Filtresiz akvaryumda bu test isteğe bağlı değildir.</li>
</ul>

<h2>Adım adım kurulum</h2>
<ol>
  <li><strong>Toprağı serin:</strong> Yaklaşık 2–3 cm. Daha kalın katman, içinde oksijensiz bölgeler oluşturabilir.</li>
  <li><strong>Üzerini kapatın:</strong> 2–3 cm kum ya da ince çakıl. Bu örtü toprağın suya karışmasını önler. Küçük akvaryumlarda iki katmanı da inceltin.</li>
  <li><strong>Taş ve kökü yerleştirin:</strong> Ağır parçaları suyu doldurmadan önce, sağlam oturacak şekilde koyun.</li>
  <li><strong>Sık dikin:</strong> Zeminin büyük bölümü ilk günden bitkiyle kaplı olmalı. Yöntemin en sık atlanan ve en önemli adımı budur.</li>
  <li><strong>Suyu yavaş doldurun:</strong> Küçük bir tabağın üzerine dökerseniz zemin dağılmaz. Klorunu gidermek için su düzenleyici kullanın.</li>
  <li><strong>Bekleyin ve ölçün:</strong> Canlı eklemeden önce amonyak ve nitritin birkaç ölçümde üst üste sıfır çıkmasını bekleyin. Bu genellikle birkaç hafta sürer.</li>
</ol>

<h2>Hangi bitkiler seçilmeli?</h2>
<p>İlk aylarda işi hızlı büyüyenler yapar. <a href="../../bitkiler/">Bitkiler rehberimizde</a> her birinin ışık ve sıcaklık isteğini bulabilirsiniz.</p>
<ul>
  <li><strong>Hızlı sap bitkileri:</strong> Hygrophila polysperma, limnophila sessiliflora, egeria densa.</li>
  <li><strong>Yüzen bitkiler:</strong> Salvinia ve limnobium. Havadaki karbondioksiti kullandıkları için çok hızlı büyürler; yüzeyin yarısından fazlasını kaplamalarına izin vermeyin.</li>
  <li><strong>Kökten beslenenler:</strong> Cryptocoryne ve vallisneria, toprak katmanını iyi değerlendirir.</li>
  <li><strong>Tamamlayıcılar:</strong> Anubias ve <a href="../java-yosunu-akvaryum-yosunu/">java yosunu</a>. Dayanıklıdırlar ama yavaş büyürler, tek başlarına yetmezler.</li>
</ul>

<h2>Işık süresi</h2>
<p>Günde 6–8 saatle başlayın. Su yeşerir ya da camda yosun artarsa süreyi kısaltın; bitkiler solgun ve cılız kalırsa azar azar uzatın. Akvaryumu pencere önüne koymayın: doğrudan güneş hem yosunu hem su sıcaklığını kontrolden çıkarır.</p>

<h2>Balık ve karides ne zaman eklenir?</h2>
<p>Testler temiz çıktıktan sonra, azar azar. Önce salyangoz ve <a href="../karides-akvaryumu/">neocaridina karides</a>, ardından hacme göre az sayıda küçük balık ekleyin. Her eklemeden sonra bir iki hafta bekleyip yeniden ölçün. Betta gibi tropikal türler suyun yaklaşık 24–27 °C'de sabit kalmasını ister; filtresiz kurulum ısıtıcı ihtiyacını ortadan kaldırmaz.</p>

<h2>Bakımı gerçekten daha mı az?</h2>
<p>Temizlenecek filtre yoktur, ama bakım sıfıra inmez:</p>
<ul>
  <li>İlk iki ayda haftalık test ve gerektikçe kısmi su değişimi yapın.</li>
  <li>Denge kurulduktan sonra su değişimini test sonuçlarına göre seyreltebilirsiniz.</li>
  <li>Bitkileri budayın, çürüyen yaprakları alın.</li>
  <li>Az yem verin. Filtresiz akvaryumlarda sorunların çoğu fazla yemle başlar.</li>
  <li>Toprak katmanını karıştırmayın; bitki sökerken yavaş çekin.</li>
</ul>

<h2>Sık sorulanlar</h2>
<p><strong>Filtresiz akvaryumda balık yaşar mı?</strong> Bol bitkili, dengesi oturmuş ve az canlılı bir akvaryumda yaşar. Bitkisiz bir kavanoz ya da fanusta sağlıklı yaşamaz.</p>
<p><strong>Motorsuz akvaryum suyu kaç günde değişir?</strong> Yeni kurulumda haftada bir ölçüm yapın ve amonyak ya da nitrit görürseniz suyun %20–30'unu hemen değiştirin. Denge oturduktan sonra takvim yerine test sonucuna bakılır. Bitkisiz ve filtresiz bir kapta ise su çok daha hızlı kirlenir; bu düzeni önermiyoruz.</p>
<p><strong>Beta akvaryumu filtresiz olur mu?</strong> Bol bitkili ve oturmuş bir akvaryumda, tek betta ile olur. Isıtıcı ve kapak yine gerekir. Küçük hacimde su çabuk bozulduğu için hafif akışlı bir sünger filtre daha güvenlidir.</p>
<p><strong>Karides akvaryumu filtresiz olur mu?</strong> Olur. Neocaridina karides az atık üretir ve yosunlu, bitkili bir akvaryumda rahat eder. Suyun olgunlaşmasını beklemek şarttır.</p>
<p><strong>Japon balığı motorsuz akvaryumda yaşar mı?</strong> Hayır, önermiyoruz. Çok atık üretir; güçlü bir filtre ve geniş bir hacim ister.</p>
<p><strong>Walstad metodu için hangi toprak kullanılır?</strong> Gübre, perlit ve ilaç katkısı olmayan sade saksı toprağı. Hazır aktif bitki toprağı da bitki yetiştirir, ama klasik Walstad kurulumu sade toprağın kumla örtülmesine dayanır.</p>
<p><strong>Su kokar mı?</strong> Dengeli bir akvaryum hafif toprak kokar. Çürük yumurta kokusu zeminde oksijensiz bölge olduğunu gösterir; katman kalın gelmiş olabilir.</p>
<p><strong>Oksijen yeterli olur mu?</strong> Bitkiler ışık varken oksijen üretir, gece ise tüketir. Balıklar sabahları yüzeyde soluyorsa küçük bir hava motoru ekleyin ve canlı sayısını gözden geçirin.</p>
<p><strong>Sonradan filtre ekleyebilir miyim?</strong> Evet. Hafif akışlı bir sünger filtre yöntemi bozmaz, hata payınızı artırır.</p>

<h2>Low-tech akvaryum için Tankled</h2>
<p>Tankled akvaryumları üç ışık tonlu LED aydınlatmasıyla (3000K, 4500K, 6500K) low-tech bitkili kurulumlara uygundur: gündüz 6500K'de bitkiler büyür, akşam 3000K'de akvaryum odanın sıcak ışığına dönüşür. Temel kurulum adımları için <a href="../bitkili-akvaryum-kurulumu/">bitkili akvaryum kurulumu</a> yazımıza bakabilir, daha geniş bir hacim için <a href="../../ozel-olcu-akvaryum/">özel ölçü akvaryum</a> isteyebilirsiniz.</p>
""",
    },
    {
        "slug": 'paludaryum-nasil-kurulur', "guncel": "2026-12-25", "ilgili": ['teraryum-nasil-yapilir', 'teraryum-bitkileri-ve-bakimi', 'java-yosunu-akvaryum-yosunu'],
        "baslik": 'Paludaryum Nedir, Nasıl Yapılır? Kurulum Rehberi | Tankled',
        "h1": 'Paludaryum nedir, nasıl yapılır? Adım adım paludaryum kurulumu',
        "aciklama": "Paludaryum nedir ve nasıl yapılır? Malzemeler, su ve kara bölümü, paludaryum bitkileri, vampir yengeç akvaryumu ve bakım: adım adım kurulum rehberi.",
        "tarih": "2026-12-25",
        "gorsel": 'assets/blog/paludaryum-nasil-kurulur.webp', "gorsel_g": 1024, "gorsel_y": 768,
        "gorsel_alt": 'Ahşap gövdeli paludaryumun kurulumu: su bölümü, kayalık kara ve yosun yerleştirme',
        "etiketler": ['paludaryum', 'paludaryum kurulumu', 'yengeç akvaryumu'],
        "govde": """
<div class="ozet"><p><strong>Kısa cevap:</strong> Paludaryum (paludarium), su ve karayı aynı cam haznede birleştiren yaşam alanıdır; akvaryum ile teraryumun birleşimidir. Yapmak için sızdırmaz bir haznede taş ve kökle kara yükseltilir, altına drenaj serilir, su ve kara bitkileri dikilir. Canlılar ancak su olgunlaşınca eklenir.</p></div>
<p><strong>Paludaryum</strong>, bir bölümü su, bir bölümü kara olan yaşam alanıdır. Altta karidesler ya da küçük balıklar yüzer, üstte yosun tutmuş bir kökün üzerinde eğrelti büyür. Akvaryumdan da teraryumdan da biraz daha fazla planlama ister, çünkü iki dünyayı aynı camın içinde dengede tutmanız gerekir. Bu rehberde kurulumu baştan sona anlatıyoruz.</p>

<h2>Akvaryum, teraryum ve paludaryum farkı</h2>
<div class="tablo"><table>
<thead><tr><th></th><th>Akvaryum</th><th>Teraryum</th><th>Paludaryum</th></tr></thead>
<tbody>
<tr><td>Ortam</td><td>Tamamı su</td><td>Tamamı kara</td><td>Su ve kara birlikte</td></tr>
<tr><td>Bitkiler</td><td>Su altı bitkileri</td><td>Nem seven kara bitkileri</td><td>İkisi ve kıyı bitkileri</td></tr>
<tr><td>Canlılar</td><td>Balık, karides, salyangoz</td><td>Çoğunlukla yalnızca bitki</td><td>Yarı karasal yengeç ya da su bölümünde balık ve karides</td></tr>
<tr><td>Ekipman</td><td>Filtre, ışık, ısıtıcı</td><td>Işık</td><td>Işık, küçük filtre ya da pompa, gerekirse ısıtıcı</td></tr>
<tr><td>Zorluk</td><td>Orta</td><td>Kolay</td><td>Orta ile zor arası</td></tr>
</tbody></table></div>
<p>Teraryum tarafını merak ediyorsanız <a href="../teraryum-nasil-yapilir/">teraryum nasıl yapılır</a> yazımıza bakın.</p>

<h2>Önce canlıya, sonra tasarıma karar verin</h2>
<p>En sık yapılan hata önce dekoru kurup sonra içine canlı aramaktır. Su ve kara oranını yaşayacak canlı belirler:</p>
<ul>
  <li><strong>Yalnızca bitki:</strong> En kolay başlangıç. Oran tamamen size kalmış.</li>
  <li><strong>Karides ve küçük balık:</strong> Su bölümü ağırlıkta olmalı; türün istediği hacmi yalnızca su kısmına göre hesaplayın.</li>
  <li><strong>Yarı karasal yengeç:</strong> Vampir yengeç gibi türler sığ bir suya ve saklanabilecekleri geniş bir karaya ihtiyaç duyar.</li>
</ul>
<p>Yengeçleri balık ve karidesle aynı alana koymayın; yakalayabildiklerini yerler. Türlerin isteklerini <a href="../../baliklar/">balıklar rehberimizde</a> karşılaştırabilirsiniz.</p>

<h2>Vampir yengeç akvaryumu nasıl olmalı?</h2>
<p>Vampir yengeç (<em>Geosesarma</em>) zamanının çoğunu karada geçirir. Bu yüzden ona uygun düzen klasik bir akvaryum değil, karası ağır basan bir paludaryumdur:</p>
<ul>
  <li><strong>Kara ve su:</strong> En az yarısı kara; yaygın öneri %80 kara, %20 sığ tatlı su.</li>
  <li><strong>Sıcaklık ve nem:</strong> Yaklaşık 24–28 °C ve %75'in üzerinde nem.</li>
  <li><strong>Saklanma yeri:</strong> Kök, kabuk ve taş araları. Kabuk değiştirirken savunmasız kalır, saklanmak ister.</li>
  <li><strong>Ne yer?</strong> Hepçildir: yengeç ya da karides yemi, küçük böcekler ve bitkisel parçalar. Kabuğu için kalsiyum gerekir.</li>
  <li><strong>Kapak:</strong> Sıkı kapanmalı. Çok iyi tırmanır ve küçük aralıktan kaçar.</li>
</ul>
<p>Kızıl kıskaçlı yengeç (<em>Parasesarma bidens</em>) çoğu zaman tatlı su canlısı diye satılır, oysa hafif tuzlu (acı) su ister. Tatlı su bitkileriyle kurulan bir paludaryuma uygun değildir.</p>

<h2>Paludaryum malzemeleri</h2>
<ul>
  <li>Sızdırmaz, su basıncına uygun cam hazne ve sıkı kapanan kapak</li>
  <li>Karayı taşıyacak taş, kök ya da akvaryuma uygun yükseltici</li>
  <li>Drenaj için kil bilyesi veya lav taşı ve ayırıcı file</li>
  <li>Nemi tutan, gübresiz teraryum toprağı ile yosun</li>
  <li>Su bölümü için küçük bir filtre ya da pompa, gerekiyorsa ısıtıcı</li>
  <li>Bitkiler için LED ışık</li>
</ul>
<p>Yapıştırıcı kullanacaksanız yalnızca akvaryum silikonu seçin ve tam kuruyana kadar bekleyin. Küf önleyici katkılı banyo silikonları canlılara zarar verir.</p>

<h2>Paludaryum yapımı: adım adım kurulum</h2>
<ol>
  <li><strong>Sızdırmazlığı deneyin:</strong> Hazneyi su seviyesine kadar doldurup bir gün bekletin.</li>
  <li><strong>Karayı yükseltin:</strong> Taş ve kökle arka ya da yan tarafta bir set oluşturun. Parçalar sallanmamalı; kazan canlılar taşların altını boşaltabilir.</li>
  <li><strong>Drenajı kurun:</strong> Kara bölümünün altına kil bilyesi, üzerine file, en üste toprak gelsin. Toprak sürekli suyun içinde kalırsa kökler çürür.</li>
  <li><strong>Geçiş yapın:</strong> Suya eğimli bir kök ya da taş koyun. Suya düşen canlı kolayca çıkabilmeli.</li>
  <li><strong>Pompayı yerleştirin:</strong> Küçük bir akış suyu hareketlendirir, istenirse minik bir şelale besler. Temizlik için ulaşabileceğiniz bir yerde olsun.</li>
  <li><strong>Bitkileri dikin:</strong> Önce arka plan, sonra kıyı, en son yosunlar.</li>
  <li><strong>Suyu ekleyin ve bekleyin:</strong> Klorsuz su kullanın. Canlıları, amonyak ve nitrit birkaç ölçümde üst üste sıfır çıktıktan sonra ekleyin; bu birkaç hafta sürebilir.</li>
</ol>

<h2>Paludaryum bitkileri</h2>
<ul>
  <li><strong>Su altı:</strong> Anubias, java eğreltisi, bucephalandra, cryptocoryne.</li>
  <li><strong>Kıyı:</strong> Java yosunu ve anubias; ikisi de kökü suda, yaprağı nemli havada yaşayabilir.</li>
  <li><strong>Kara:</strong> Fittonia, pilea, ficus pumila, selaginella.</li>
  <li><strong>Kök ve taş üstü:</strong> Bromelya ve tillandsia. Bunları ıslak toprağa gömmeyin; havalanan bir yüzeye tutturun.</li>
</ul>
<p>Tüm türleri <a href="../../bitkiler/">bitkiler rehberimizde</a> "paludaryum" filtresiyle görebilirsiniz. Pothos ve philodendron da nemi sever, ama hızlı büyüdükleri için küçük haznelerde sık budama ister.</p>

<h2>Nem, ışık ve havalandırma</h2>
<p>Kapalı kapak nemi tutar, ama hiç hava almayan bir hazne küflenir ve camı sürekli buğulanır. Küçük bir havalandırma aralığı bırakın; yengeç besliyorsanız bu aralığı ince bir tel örgüyle kapatın, çünkü çok iyi kaçarlar. Işığı günde 8 saat civarında başlatıp yosun durumuna göre ayarlayın. 6500K gün ışığı tonu hem su hem kara bitkileri için uygundur.</p>

<h2>Haftalık bakım</h2>
<ul>
  <li>Su bölümünün bir kısmını değiştirin. Su hacmi az olduğu için değerler hızlı bozulur, ölçmeyi ihmal etmeyin.</li>
  <li>Kara bölümünü püskürtmeyle nemlendirin; toprak nemli olsun, çamur olmasın.</li>
  <li>Buharlaşan suyu tamamlayın.</li>
  <li>Ölü yaprakları ve yenmeyen yemi alın.</li>
  <li>Pompanın süngerini akvaryumdan aldığınız suda çalkalayın, musluk altında yıkamayın.</li>
</ul>

<h2>Sık sorulanlar</h2>
<p><strong>Paludaryumda hangi hayvanlar yaşar?</strong> Su bölümünde karides ve küçük balıklar, kara ağırlıklı düzende vampir yengeç yaşayabilir. Yengeçle balık ya da karidesi aynı alana koymayın.</p>
<p><strong>Paludaryum ile teraryum arasındaki fark nedir?</strong> Teraryumda yalnızca kara vardır. Paludaryumda karaya ek olarak içinde canlı yaşayabilen gerçek bir su bölümü bulunur.</p>
<p><strong>Paludaryum filtre ister mi?</strong> Su bölümünde balık ya da karides varsa küçük bir filtre ya da pompa öneririz. Yalnızca bitkili, az sulu düzenlerde düzenli su değişimi yeterli olabilir.</p>
<p><strong>Paludaryum fiyatları neye göre değişir?</strong> Ölçüye, ahşap gövdeye, cam ve kapak tipine, ışığa ve kurulu teslim isteyip istemediğinize göre değişir. Ölçünüzü WhatsApp'tan yazarsanız size özel fiyat veririz.</p>
<p><strong>Yeni başlayan biri paludaryum kurabilir mi?</strong> Evet. Yalnızca bitkili bir düzenle başlayın, birkaç ay sonra canlı eklemeyi düşünün.</p>
<p><strong>Paludaryumda betta beslenir mi?</strong> Su bölümü bettaya yetecek hacimde, ısıtmalı ve sakin akışlıysa mümkündür. Bettalar sıçrayabildiği için kapak kapalı olmalıdır.</p>
<p><strong>Mevcut akvaryumumu paludaryuma çevirebilir miyim?</strong> Su seviyesini düşürüp karayı yükselterek evet. Kapağın sıkı kapandığından ve içindeki balıklara kalan suyun yettiğinden emin olun.</p>

<h2>Hazır kurulu paludaryum</h2>
<p>Ankara'daki atölyemizde doğal masif ahşap gövdeli <a href="../../paludaryum/">paludaryumlar</a> üretiyoruz. Ön açılır cam seçeneği budamayı ve temizliği kolaylaştırır. Beslemek istediğiniz canlıyı ve yerinizin ölçüsünü yazın, su ve kara oranını birlikte planlayalım.</p>
""",
    },
]

CSS = """
  :root{--green:#52704f;--green-deep:#43603f;--green-dark:#33492f;--cream:#f4f1e9;--sand:#cbb98f;--sand-deep:#7a683b;
    --ink:#2b3329;--muted:#5f6a58;--on-green:#f3f1e7;--radius-sm:18px;--ease:cubic-bezier(.22,.61,.36,1)}
  *{box-sizing:border-box;margin:0;padding:0}
  body{background:var(--cream);color:var(--ink);font-family:'Poppins',sans-serif;font-weight:300;line-height:1.75;
    -webkit-font-smoothing:antialiased;min-height:100vh;display:flex;flex-direction:column}
  h1,h2,h3{font-weight:700;line-height:1.2;letter-spacing:-.02em;color:var(--green-dark)}
  h1{font-size:clamp(28px,5vw,44px)}
  a{color:inherit;text-decoration:none}
  img{max-width:100%;height:auto;display:block}
  .wrap{max-width:1180px;margin:0 auto;padding:0 16px;width:100%}
  .eyebrow{font-size:12px;letter-spacing:.28em;text-transform:uppercase;color:var(--sand-deep);font-weight:600;margin-bottom:12px;display:inline-block}
  header{border-bottom:1px solid rgba(67,96,63,.1);background:var(--cream)}
  .nav{max-width:1180px;margin:0 auto;padding:0 16px;display:flex;align-items:center;justify-content:space-between;gap:16px;height:96px}
  .logo img{height:64px;width:auto}
  .back{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:500;color:var(--green-deep);
    padding:10px 20px;border-radius:100px;border:1.5px solid rgba(67,96,63,.25);transition:background .3s,border-color .3s;white-space:nowrap}
  .back:hover{border-color:var(--green);background:rgba(92,122,90,.08)}
  main{flex:1;padding:44px 0 80px}
  .kirinti{font-size:13px;color:var(--muted);margin-bottom:22px}
  .kirinti a{color:var(--green-deep);text-decoration:underline;text-underline-offset:3px}
  .intro{text-align:center;max-width:720px;margin:0 auto}
  .intro p{color:var(--muted);margin-top:12px}
  .liste{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:22px;margin-top:40px}
  .kart{background:#fff;border-radius:var(--radius-sm);overflow:hidden;box-shadow:0 14px 30px -26px rgba(51,73,47,.6);
    display:flex;flex-direction:column;transition:transform .4s var(--ease)}
  .kart:hover{transform:translateY(-4px)}
  .kart img{width:100%;aspect-ratio:4/3;object-fit:cover}
  .kart .ic{padding:20px 22px 24px;display:flex;flex-direction:column;gap:8px}
  .kart h2{font-size:19px}
  .kart p{color:var(--muted);font-size:14px}
  .kart .devam{color:var(--green-deep);font-weight:600;font-size:14px;margin-top:4px}
  .meta{font-size:13px;color:var(--muted)}
  article{max-width:760px;margin:0 auto}
  article .kapak{border-radius:var(--radius-sm);margin:26px 0 30px;width:100%;max-height:520px;object-fit:cover}
  article h2{font-size:clamp(21px,3vw,26px);margin:36px 0 12px}
  article p,article li{font-size:16.5px;margin-bottom:14px}
  article ul,article ol{padding-left:22px;margin-bottom:14px}
  article li{margin-bottom:8px}
  article p a,article li a{color:var(--green-deep);font-weight:500;text-decoration:underline;text-underline-offset:3px}
  article strong{font-weight:600;color:var(--green-dark)}
  article h3{font-size:18px;margin:22px 0 6px}
  article h2,article h3{scroll-margin-top:120px}
  .ozet{margin:0 0 22px;padding:20px 22px;border-radius:var(--radius-sm);background:rgba(92,122,90,.12);border-left:4px solid var(--green)}
  .ozet p{margin:0}
  .icindekiler{margin:0 0 26px;padding:18px 22px;border:1px solid rgba(67,96,63,.18);border-radius:var(--radius-sm)}
  .icindekiler summary{cursor:pointer;font-weight:600;color:var(--green-dark)}
  .icindekiler ol{margin:12px 0 0}
  .tablo{overflow-x:auto;margin:0 0 20px}
  .tablo table{width:100%;min-width:520px;border-collapse:collapse;font-size:15px;line-height:1.5;background:#fff;border-radius:12px}
  .tablo th,.tablo td{padding:11px 14px;text-align:left;vertical-align:top;border-bottom:1px solid rgba(67,96,63,.12)}
  .tablo th{font-weight:600;color:var(--green-dark)}
  .etiketler{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
  .etiketler span{font-size:12px;padding:5px 12px;border-radius:100px;background:rgba(92,122,90,.12);color:var(--green-deep)}
  .cta{margin:44px 0 0;padding:28px;border-radius:var(--radius-sm);background:var(--green);color:var(--on-green)}
  .cta h2{color:var(--on-green);margin:0 0 8px;font-size:22px}
  .cta p{color:#e9eee3;margin-bottom:16px}
  .btn{display:inline-flex;align-items:center;gap:8px;padding:13px 26px;border-radius:100px;background:var(--sand);
    color:var(--green-dark);font-weight:600;font-size:14px;letter-spacing:.03em;margin:4px 8px 4px 0}
  .ilgili{margin-top:44px}
  .ilgili h2{font-size:22px;margin-bottom:6px}
  .ilgili .liste{margin-top:18px}
  .foto-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:8px 0 16px}
  .foto-grid img{width:100%;height:auto;aspect-ratio:3/4;object-fit:cover;border-radius:12px}
  @media(max-width:560px){.foto-grid{grid-template-columns:repeat(2,1fr)}}
  .foto-yer{aspect-ratio:3/4;border:2px dashed rgba(67,96,63,.3);border-radius:12px;display:flex;flex-direction:column;
    align-items:center;justify-content:center;gap:6px;padding:10px;text-align:center;background:rgba(92,122,90,.05)}
  .foto-yer span{font-size:13px;color:var(--muted)} .foto-yer figcaption{font-size:12px;color:var(--green-deep);font-weight:500}
  footer{padding:24px 0;font-size:13px;color:var(--muted);text-align:center;border-top:1px solid rgba(67,96,63,.1)}
  @media(max-width:560px){.nav{height:76px} .logo img{height:48px} .back{padding:9px 14px} main{padding:30px 0 60px}}
"""

AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]


def tarih_tr(t: str) -> str:
    y, a, g = t.split("-")
    return f"{int(g)} {AYLAR[int(a) - 1]} {y}"


def tablo_basliklari(govde: str) -> str:
    """Tablolarda sutun ve satir basliklarini ekran okuyucu icin isaretler."""
    def tablo(m):
        t = m.group(0).replace("<th>", '<th scope="col">')
        return re.sub(r"<tr><td>(.*?)</td>", r'<tr><th scope="row">\1</th>', t, flags=re.S)
    return re.sub(r"<table>.*?</table>", tablo, govde, flags=re.S)


def iskelet(baslik: str, aciklama: str, onek: str, govde: str) -> str:
    # <!-- SEO --> blogu ve baslik/aciklama seo.py tarafindan yeniden yazilir.
    govde = tablo_basliklari(govde)
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{baslik}</title>
<meta name="description" content="{aciklama}" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
<style>{CSS}</style>
</head>
<body>
<header>
  <div class="nav">
    <a href="{onek}" class="logo" aria-label="Tankled ana sayfa"><img src="{onek}assets/logo.png" alt="Tankled Aquarium" width="164" height="64" /></a>
    <a href="{onek}#contact" class="back">İletişim</a>
  </div>
</header>
<main>
  <div class="wrap">
{govde}
  </div>
</main>
<footer></footer>
<script>document.getElementById('year')&&(document.getElementById('year').textContent=new Date().getFullYear())</script>
</body>
</html>
"""


def kart(y: dict, onek: str, yazi_onek: str, baslik_etiketi: str = "h2") -> str:
    return (f'<a class="kart" href="{yazi_onek}{y["slug"]}/">'
            f'<img src="{onek}{y["gorsel"]}" alt="{y["gorsel_alt"]}" width="{y["gorsel_g"]}" height="{y["gorsel_y"]}" loading="lazy" />'
            f'<div class="ic"><span class="meta"><time datetime="{y["tarih"]}">{tarih_tr(y["tarih"])}</time></span>'
            f'<{baslik_etiketi}>{y["h1"]}</{baslik_etiketi}><p>{y["aciklama"]}</p>'
            f'<span class="devam">Devamını oku →</span></div></a>')


def webp_olcu(yol) -> tuple[int, int]:
    """Kayipli (VP8) WebP dosyasinin gercek olcusu; okunamazsa 1200x900."""
    b = yol.read_bytes()[:30]
    if b[12:16] == b"VP8 ":
        return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
    return 1200, 900


def _kimlik(metin: str) -> str:
    metin = metin.replace("İ", "i").replace("I", "ı").lower().translate(str.maketrans("çğıöşü", "cgiosu"))
    return re.sub(r"[^a-z0-9]+", "-", metin).strip("-")


SSS_KALIP = re.compile(r"<p><strong>([^<]+\?)</strong> (.+?)</p>", re.S)


def sss(y: dict) -> list[tuple[str, str]]:
    """"Sik sorulanlar" bolumundeki soru-cevaplar (duz metin). Yalniz "guncel" alani olan yazilarda kullanilir."""
    if "guncel" not in y or "<h2>Sık sorulanlar</h2>" not in y["govde"]:
        return []
    bolum = y["govde"].split("<h2>Sık sorulanlar</h2>", 1)[1].split("<h2>", 1)[0]
    return [(q, re.sub(r"<[^>]+>", "", c)) for q, c in SSS_KALIP.findall(bolum)]


def zengin_govde(y: dict) -> str:
    """"guncel" alani olan yazilara icindekiler, baslik kimlikleri ve h3 soru basliklari ekler."""
    g = y["govde"].strip()
    if "guncel" not in y:
        return g
    if "<h2>Sık sorulanlar</h2>" in g:
        on, son = g.split("<h2>Sık sorulanlar</h2>", 1)
        bolum, ayrac, kalan = son.partition("<h2>")
        g = on + "<h2>Sık sorulanlar</h2>" + SSS_KALIP.sub(r"<h3>\1</h3>\n<p>\2</p>", bolum) + ayrac + kalan
    basliklar = re.findall(r"<h2>(.+?)</h2>", g)
    g = re.sub(r"<h2>(.+?)</h2>", lambda m: f'<h2 id="{_kimlik(m[1])}">{m[1]}</h2>', g)
    liste = "".join(f'<li><a href="#{_kimlik(b)}">{b}</a></li>' for b in basliklar)
    ic = f'<details class="icindekiler"><summary>İçindekiler</summary><ol>{liste}</ol></details>'
    return g.replace("</div>\n", "</div>\n" + ic + "\n", 1) if g.startswith('<div class="ozet">') else ic + "\n" + g


def _uretilmis_gorseller() -> None:
    """_kaynak/gorsel/blog_gorsel.py ile uretilen assets/blog/<slug>.webp varsa kapak olarak onu kullan."""
    for y in YAZILAR:
        if (KOK / "assets" / "blog" / f"{y['slug']}.webp").exists():
            g, h = webp_olcu(KOK / "assets" / "blog" / f"{y['slug']}.webp")
            y.update(gorsel=f"assets/blog/{y['slug']}.webp", gorsel_g=g, gorsel_y=h)


_uretilmis_gorseller()


def sirali() -> list[dict]:
    return sorted(YAZILAR, key=lambda y: y["tarih"], reverse=True)


def uret() -> None:
    onek = "../"
    kartlar = "\n".join("      " + kart(y, onek, "") for y in sirali())
    govde = f"""    <nav class="kirinti" aria-label="Sayfa yolu"><a href="{onek}">Ana sayfa</a> › Blog</nav>
    <div class="intro">
      <span class="eyebrow">Tankled Blog</span>
      <h1>Akvaryum blogu: Ankara atölyemizden rehberler</h1>
      <p>Mobilyalı akvaryum seçiminden betta ve nano akvaryum kurulumuna, bakım rutinlerinden dekorasyon fikirlerine kadar Ankara Ostim'deki atölyemizde edindiğimiz deneyimleri paylaşıyoruz.</p>
    </div>
    <div class="liste">
{kartlar}
    </div>"""
    hedef = KOK / "blog" / "index.html"
    hedef.parent.mkdir(exist_ok=True)
    hedef.write_text(iskelet(BLOG_BASLIK, BLOG_ACIKLAMA, onek, govde), encoding="utf-8")

    onek = "../../"
    for y in YAZILAR:
        ilgili = ([d for s in y["ilgili"] for d in YAZILAR if d["slug"] == s] if "ilgili" in y
                  else [d for d in sirali() if d["slug"] != y["slug"]][:3])
        ilgili_html = "\n".join("        " + kart(d, onek, "../", "h3") for d in ilgili)
        etiketler = "".join(f"<span>{e}</span>" for e in y["etiketler"])
        govde = f"""    <article>
      <nav class="kirinti" aria-label="Sayfa yolu"><a href="{onek}">Ana sayfa</a> › <a href="../">Blog</a> › {y["h1"]}</nav>
      <span class="eyebrow">Tankled Blog</span>
      <h1>{y["h1"]}</h1>
      <p class="meta" style="margin-top:12px">Tankled Atölye · <time datetime="{y["tarih"]}">{tarih_tr(y["tarih"])}</time></p>
      <div class="etiketler">{etiketler}</div>
      <img class="kapak" src="{onek}{y["gorsel"]}" alt="{y["gorsel_alt"]}" width="{y["gorsel_g"]}" height="{y["gorsel_y"]}" />
{zengin_govde(y)}
      <section class="cta">
        <h2>Ankara'da el yapımı akvaryum</h2>
        <p>Ostim'deki atölyemizde doğal masif ahşaptan mobilyalı ve dekoratif akvaryumlar üretiyoruz. Türkiye'nin 81 iline ve yurt dışına kargo yapıyoruz. Ölçünüze özel tasarım için bize ulaşın.</p>
        <a class="btn" href="https://wa.me/905312172006?text=Merhaba%20Tankled%2C%20bilgi%20almak%20istiyorum." target="_blank" rel="noopener">WhatsApp ile yazın</a>
        <a class="btn" href="{onek}#products">Koleksiyonu inceleyin</a>
      </section>
      <section class="ilgili">
        <h2>Diğer yazılar</h2>
        <div class="liste">
{ilgili_html}
        </div>
      </section>
    </article>"""
        hedef = KOK / "blog" / y["slug"] / "index.html"
        hedef.parent.mkdir(parents=True, exist_ok=True)
        hedef.write_text(iskelet(y["baslik"], y["aciklama"], onek, govde), encoding="utf-8")


if __name__ == "__main__":
    uret()
