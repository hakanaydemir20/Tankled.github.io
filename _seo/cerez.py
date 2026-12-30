"""Çerez bilgilendirme sayfası (cerezler/). İzin kartı ve ölçüm kodu: assets/cerez.js."""
import blog
import sayfalar

YOL = "cerezler/"
KISA = "Çerezler"
BASLIK = "Çerez Bilgilendirmesi ve Tercihleri | Tankled"
ACIKLAMA = ("Tankled web sitesinde hangi çerezler kullanılır, ne işe yarar ve tercihinizi nasıl değiştirirsiniz? "
            "Google Analytics yalnızca siz kabul ederseniz çalışır.")
GUNCEL = "30 Aralık 2026"


def uret() -> None:
    govde = f"""    <article>
      <nav class="kirinti" aria-label="Sayfa yolu"><a href="../">Ana sayfa</a> › {KISA}</nav>
      <span class="eyebrow">Tankled · Ankara</span>
      <h1>Çerez bilgilendirmesi</h1>
<p>Bu siteyi gezmek için çerez kabul etmeniz gerekmez. Ziyaret ölçümü yalnızca siz <strong>Kabul et</strong> derseniz başlar; reddederseniz site aynı şekilde çalışır.</p>
<p><button type="button" class="btn" style="border:0;cursor:pointer;font-family:inherit" data-cerez>Çerez tercihimi değiştir</button></p>

<h2>Kullanılan çerezler</h2>
<div class="tablo"><table>
<tr><th>Ad</th><th>Kimin</th><th>Ne işe yarar?</th><th>Süre</th></tr>
<tr><td>tankled-cerez</td><td>Tankled</td><td>Tercihinizi hatırlar (tarayıcınızda saklanır, bize gönderilmez)</td><td>1 yıl</td></tr>
<tr><td>_ga, _ga_*</td><td>Google Analytics</td><td>Ziyaretleri birbirinden ayırır; yalnızca kabul ederseniz oluşur</td><td>En çok 2 yıl</td></tr>
</table></div>

<h2>Neyi, neden ölçüyoruz?</h2>
<p>Hangi sayfaların ve modellerin ilgi gördüğünü anlayıp siteyi buna göre geliştirmek istiyoruz. Kabul ederseniz görüntülenen sayfalar, sayfada geçirilen süre, siteye nereden gelindiği, cihaz türü, yaklaşık konum (şehir düzeyinde) ve WhatsApp, telefon ya da model ayrıntısı gibi düğmelere yapılan tıklamalar Google Analytics ile ölçülür. Reklam amaçlı çerez kullanmıyoruz.</p>

<h2>Veriler nerede işlenir?</h2>
<p>Ölçüm verileri Google tarafından, yurt dışındaki sunucularda da işlenebilir. Ayrıntılar için <a href="https://policies.google.com/privacy?hl=tr" target="_blank" rel="noopener">Google Gizlilik Politikası</a>'na bakabilirsiniz. İletişim sayfamızdaki harita Google Haritalar'dan yüklenir; Google bu pencerede kendi çerezlerini kullanabilir.</p>

<h2>Tercihinizi değiştirme ve haklarınız</h2>
<p>Onayınızı istediğiniz an yukarıdaki düğmeden ya da sayfa altındaki "Çerez tercihleri" bağlantısından geri alabilirsiniz; Analytics çerezleri silinir. Çerezleri tarayıcınızın ayarlarından da temizleyebilirsiniz.</p>
<p>6698 sayılı Kişisel Verilerin Korunması Kanunu'nun 11. maddesindeki haklarınız için veri sorumlusu Tankled'e e-postayla (<a href="mailto:tankledaquarium@gmail.com">tankledaquarium@gmail.com</a>) ya da atölyemizden ({sayfalar.adres_metni()}) ulaşabilirsiniz.</p>
<p>Son güncelleme: {GUNCEL}</p>
    </article>"""
    hedef = blog.KOK / YOL / "index.html"
    hedef.parent.mkdir(exist_ok=True)
    hedef.write_text(blog.iskelet(BASLIK, ACIKLAMA, "../", govde), encoding="utf-8")
