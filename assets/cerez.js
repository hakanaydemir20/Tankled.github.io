/* Tankled cerez izni ve olcum. Google Analytics (GTM) yalniz "Kabul et" secilirse yuklenir.
   Degistirince seo.py icindeki CEREZ_SURUM sayisini artir (js 7 gun onbellekte kalir). */
(function () {
  var betik = document.currentScript, GTM = betik.dataset.gtm, POLITIKA = betik.dataset.politika;
  var ANAHTAR = 'tankled-cerez', YIL = 365 * 864e5, kart = null, basladi = false;
  var CANLI = /(^|\.)tankled\.com\.tr$/.test(location.hostname); // demo ve yerel denemeler rakamlara karismasin
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }

  function oku() {
    try { var k = JSON.parse(localStorage.getItem(ANAHTAR)); return k && Date.now() - k.t < YIL ? k.d : null; } catch (e) { return null; }
  }
  function yaz(d) { try { localStorage.setItem(ANAHTAR, JSON.stringify({ d: d, t: Date.now() })); } catch (e) {} }

  function baslat() {
    if (basladi) return; basladi = true;
    gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'granted' });
    window.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
    if (!CANLI) return;
    var s = document.createElement('script'); s.async = true;
    s.src = 'https://www.googletagmanager.com/gtm.js?id=' + GTM; document.head.appendChild(s);
  }
  function cerezSil() {
    var alan = location.hostname.split('.');
    document.cookie.split(';').forEach(function (c) {
      var ad = c.split('=')[0].trim(); if (ad.indexOf('_ga') !== 0) return;
      for (var i = 0; i < alan.length; i++)
        document.cookie = ad + '=; path=/; max-age=0; domain=.' + alan.slice(i).join('.');
      document.cookie = ad + '=; path=/; max-age=0';
    });
  }

  /* ---- izin karti ---- */
  var CSS = '.cz{position:fixed;left:18px;bottom:18px;z-index:130;width:min(390px,calc(100vw - 36px));box-sizing:border-box;background:#fbf9f3;color:#33492f;' +
    'border:1px solid #d8d2c0;border-radius:18px;padding:18px 18px 16px;box-shadow:0 24px 50px -20px rgba(30,40,28,.45);font:400 14px/1.55 Poppins,system-ui,sans-serif;text-align:left}' +
    '.cz strong{display:block;font-size:15px;font-weight:600;margin:0 0 4px}.cz p{margin:0 0 14px;color:#4c5847;font-size:14px}' +
    '.cz a{color:#33492f;text-decoration:underline;text-underline-offset:2px}.cz div{display:flex;gap:10px}' +
    '.cz button{flex:1;min-height:44px;border:0;border-radius:100px;background:#52704f;color:#fff;font:600 14px/1 Poppins,system-ui,sans-serif;cursor:pointer}' +
    '.cz button:hover{background:#42603f}.cz button:focus-visible,.cz a:focus-visible{outline:2px solid #33492f;outline-offset:3px}' +
    '@media(max-width:560px){.cz{left:12px;bottom:78px;width:calc(100vw - 24px);padding:16px}}@media print{.cz{display:none}}';
  function goster(odakla) {
    if (kart) { if (odakla) kart.querySelector('button').focus(); return; }
    if (!document.getElementById('cz-css')) {
      var st = document.createElement('style'); st.id = 'cz-css'; st.textContent = CSS; document.head.appendChild(st);
    }
    kart = document.createElement('section'); kart.className = 'cz'; kart.setAttribute('aria-label', 'Çerez tercihi');
    kart.innerHTML = '<strong>Çerez tercihiniz</strong><p>Hangi sayfaların ilgi gördüğünü anlamak için Google Analytics çerezleri kullanmak istiyoruz. ' +
      'Reddederseniz site aynı şekilde çalışır. <a href="' + POLITIKA + '">Çerez ayrıntıları</a></p>' +
      '<div><button type="button" data-d="ret">Reddet</button><button type="button" data-d="kabul">Kabul et</button></div>';
    kart.addEventListener('click', function (e) {
      var d = e.target.dataset.d; if (!d) return;
      yaz(d); kart.remove(); kart = null;
      if (d === 'kabul') baslat();
      else { cerezSil(); if (basladi) location.reload(); }
    });
    document.body.appendChild(kart);
    if (odakla) kart.querySelector('button').focus();
  }

  /* ---- olcum: insanlar en cok neye tikliyor ---- */
  function olay(ad, tur, konu) { if (basladi) gtag('event', ad, { content_type: tur, content_id: konu.slice(0, 90) }); }
  function baslikBul(el) {
    var k = el.closest('article,.mini,.pencere,dialog'), h = k && k.querySelector('h2,h3');
    if (!h) return 'genel';
    h = h.cloneNode(true); h.querySelectorAll('small').forEach(function (s) { s.remove(); });
    return h.textContent.trim();
  }
  function waKonu(a) {
    if (a.id === 'waBtn') return '3D tasarım';
    try {
      var m = new URL(a.href).searchParams.get('text') || '';
      m = m.replace(/^Merhaba Tankled,\s*/, '');
      var k = m.match(/^(.*?)\s*(?:hakkında bilgi almak|modellerini öğrenmek|modelleri öğrenmek|için uygun modelleri)/);
      return k ? k[1] : 'genel';
    } catch (e) { return 'genel'; }
  }
  document.addEventListener('click', function (e) {
    var el = e.target.closest('a,button,summary'); if (!el) return;
    var h = el.getAttribute('href') || '';
    if (el.hasAttribute('data-cerez')) { e.preventDefault(); goster(true); }
    else if (h.indexOf('https://wa.me/') === 0) olay('whatsapp_tikla', 'iletisim', waKonu(el));
    else if (h.indexOf('tel:') === 0) olay('telefon_tikla', 'iletisim', 'telefon');
    else if (h.indexOf('mailto:') === 0) olay('eposta_tikla', 'iletisim', 'e-posta');
    else if (h.indexOf('https://www.instagram.com/') === 0) olay('instagram_tikla', 'iletisim', 'instagram');
    else if (el.hasAttribute('data-ozel-ac')) olay('urun_incele', 'urun', 'Özel Betta Serisi modelleri');
    else if (el.tagName === 'SUMMARY' && el.parentNode.classList.contains('detay')) { if (!el.parentNode.open) olay('urun_incele', 'urun', baslikBul(el)); }
    else if (el.hasAttribute('data-ac')) olay('urun_incele', 'urun', baslikBul(el));
    else if (el.hasAttribute('data-m')) olay('urun_incele', 'urun', 'Özel Betta ' + baslikBul(el));
  }, true);

  /* ---- baslangic ---- */
  var tercih = oku(), bosta = window.requestIdleCallback || function (f) { setTimeout(f, 200); };
  if (tercih !== 'kabul') cerezSil(); // izin sorulmadan once kalmis eski Analytics cerezleri
  if (!tercih) goster(false);
  else if (tercih === 'kabul') {
    if (document.readyState === 'complete') bosta(baslat); else addEventListener('load', function () { bosta(baslat, { timeout: 2000 }); });
  }
})();
