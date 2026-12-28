/* Cookie consent + tracking loader for elisha-law.com
 * Nothing that sets cookies or sends data to a third party loads before the visitor chooses.
 *   analytics -> Google Analytics 4
 *   marketing -> Google Ads + Meta Pixel (only on pages that declare them)
 * Pages declare what they use:  <script src="consent.js" data-ga data-ads data-meta defer></script>
 * Any element with [data-cookie-settings] reopens the settings panel.
 * window.elTrack(name, params) sends an event only if analytics was granted.
 */
(function () {
  var KEY = 'elConsent';
  var GA_ID = 'G-ET42K00LTJ';
  var ADS_ID = 'AW-17250944282';
  var META_ID = '1944403559584252';

  var me = document.currentScript || document.querySelector('script[src*="consent.js"]');
  var uses = {
    ga: !me || me.hasAttribute('data-ga'),
    ads: !!me && me.hasAttribute('data-ads'),
    meta: !!me && me.hasAttribute('data-meta')
  };
  var hasMarketing = uses.ads || uses.meta;

  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { dataLayer.push(arguments); };
  gtag('consent', 'default', {
    analytics_storage: 'denied', ad_storage: 'denied',
    ad_user_data: 'denied', ad_personalization: 'denied'
  });

  function read() {
    try { var v = JSON.parse(localStorage.getItem(KEY)); return v && typeof v === 'object' ? v : null; }
    catch (e) { return null; }
  }
  function save(c) {
    c.ts = new Date().toISOString();
    try { localStorage.setItem(KEY, JSON.stringify(c)); localStorage.removeItem('ck'); } catch (e) {}
  }

  var loaded = {};
  function loadScript(src) {
    var s = document.createElement('script'); s.async = true; s.src = src; document.head.appendChild(s);
  }
  function apply(c) {
    gtag('consent', 'update', {
      analytics_storage: c.analytics ? 'granted' : 'denied',
      ad_storage: c.marketing ? 'granted' : 'denied',
      ad_user_data: c.marketing ? 'granted' : 'denied',
      ad_personalization: c.marketing ? 'granted' : 'denied'
    });
    var needGtag = (c.analytics && uses.ga) || (c.marketing && uses.ads);
    if (needGtag && !loaded.gtag) {
      loaded.gtag = true;
      loadScript('https://www.googletagmanager.com/gtag/js?id=' + (uses.ga ? GA_ID : ADS_ID));
      gtag('js', new Date());
    }
    if (c.analytics && uses.ga && !loaded.ga) { loaded.ga = true; gtag('config', GA_ID); }
    if (c.marketing && uses.ads && !loaded.ads) { loaded.ads = true; gtag('config', ADS_ID); }
    if (c.marketing && uses.meta && !loaded.meta) {
      loaded.meta = true;
      !function (f, b, e, v, n, t, s) {
        if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
        if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = [];
        t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
      }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
      fbq('init', META_ID); fbq('track', 'PageView');
    }
  }

  var consent = read();
  window.elConsent = function () { return consent || {}; };
  window.elTrack = function (name, params) {
    if (!consent || !consent.analytics) return;
    gtag('event', name, params || {});
  };
  if (consent) apply(consent);

  /* ---------- UI ---------- */
  var css = '' +
    '#elck{position:fixed;left:16px;bottom:16px;z-index:10050;width:min(400px,calc(100vw - 24px));background:#fff;color:#1b2333;border:1px solid #e4dcc0;border-radius:12px;' +
    'box-shadow:0 12px 36px rgba(7,13,31,.22);font-family:Heebo,Arial,sans-serif;direction:rtl;text-align:right}' +
    '@media (max-width:960px){#elck{left:0;right:0;width:auto;bottom:0;border-radius:12px 12px 0 0;border-bottom:0}#elck .ck-in{padding:10px 12px calc(10px + env(safe-area-inset-bottom))}#elck p{margin:0 0 8px;font-size:13px}body.ck-open .bar{display:none!important}}' +
    '#elck .ck-in{padding:14px 16px}' +
    '#elck p{margin:0 0 10px;font-size:14px;line-height:1.55}' +
    '#elck a{color:#0b2a55;text-decoration:underline}' +
    '#elck .ck-row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}' +
    '#elck button{font:inherit;font-size:15px;font-weight:700;min-height:44px;padding:6px 18px;border-radius:8px;cursor:pointer}' +
    '#elck .ck-p,#elck .ck-s{background:#070D1F;color:#fff;border:2px solid #070D1F;flex:1}' +
    '#elck .ck-l{background:none;border:0;color:#0b2a55;text-decoration:underline;padding:6px 4px;font-weight:600}' +
    '#elck button::after,#elck div::after{content:none!important}' +
    '#elck button:focus-visible,#elck input:focus-visible{outline:3px solid #c8a96e;outline-offset:2px}' +
    '#elck fieldset{border:1px solid #d8d2c2;border-radius:8px;margin:0 0 10px;padding:8px 12px}' +
    '#elck legend{font-weight:700;padding:0 6px;font-size:14px}' +
    '#elck label{display:flex;gap:10px;align-items:flex-start;margin:6px 0;font-size:13px;line-height:1.45}' +
    '#elck input{width:20px;height:20px;margin-top:1px;flex:none}' +
    '#elck [hidden]{display:none!important}';

  function build() {
    if (document.getElementById('elck')) return document.getElementById('elck');
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    var box = document.createElement('div');
    box.id = 'elck'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', 'הגדרות עוגיות'); box.hidden = true;
    box.innerHTML =
      '<div class="ck-in">' +
      '<p>' + (hasMarketing ? 'עוגיות מדידה ושיווק נטענות רק באישורכם.' : 'עוגיות מדידה נטענות רק באישורכם.') + '</p>' +
      '<div class="ck-set" hidden><fieldset><legend>בחירת עוגיות</legend>' +
      '<label><input type="checkbox" checked disabled> <span><b>חיוניות</b>. שמירת הבחירה שלכם ותפקוד האתר. תמיד פעילות.</span></label>' +
      '<label><input type="checkbox" id="elck-a"> <span><b>מדידה</b>. Google Analytics, כדי להבין אילו דפים עוזרים לגולשים.</span></label>' +
      (hasMarketing ? '<label><input type="checkbox" id="elck-m"> <span><b>שיווק</b>. Google Ads ו-Meta, כדי למדוד מודעות.</span></label>' : '') +
      '</fieldset></div>' +
      '<div class="ck-row">' +
      '<button type="button" class="ck-p" data-a="all">אישור</button>' +
      '<button type="button" class="ck-s" data-a="none">דחייה</button>' +
      '<button type="button" class="ck-l" data-a="open">הגדרות</button>' +
      '<button type="button" class="ck-p" data-a="save" hidden>שמירת הבחירה</button>' +
      '</div></div>';
    document.body.appendChild(box);
    box.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      var a = b.getAttribute('data-a');
      if (a === 'all') choose({ analytics: true, marketing: hasMarketing });
      else if (a === 'none') choose({ analytics: false, marketing: false });
      else if (a === 'open') openSettings();
      else if (a === 'save') {
        var m = document.getElementById('elck-m');
        choose({ analytics: document.getElementById('elck-a').checked, marketing: !!(m && m.checked) });
      }
    });
    box.addEventListener('keydown', function (e) { if (e.key === 'Escape' && consent) hide(); });
    return box;
  }
  function show() { var b = build(); b.hidden = false; document.body.classList.add('ck-open'); }
  function hide() { var b = document.getElementById('elck'); if (b) b.hidden = true; document.body.classList.remove('ck-open'); }
  function openSettings() {
    var b = build(); b.hidden = false; document.body.classList.add('ck-open');
    b.querySelector('.ck-set').hidden = false;
    b.querySelector('[data-a="open"]').hidden = true;
    b.querySelector('[data-a="save"]').hidden = false;
    var c = consent || {};
    document.getElementById('elck-a').checked = !!c.analytics;
    var m = document.getElementById('elck-m'); if (m) m.checked = !!c.marketing;
    document.getElementById('elck-a').focus();
  }
  function choose(c) {
    var revoked = consent && ((consent.analytics && !c.analytics) || (consent.marketing && !c.marketing));
    consent = c; save(c); hide();
    if (revoked) { location.reload(); return; } // scripts already running cannot be unloaded
    apply(c);
  }
  window.openCookieSettings = openSettings;

  function init() {
    document.addEventListener('click', function (e) {
      var t = e.target.closest('[data-cookie-settings]');
      if (t) { e.preventDefault(); openSettings(); return; }
      var a = e.target.closest('a'); if (!a) return;
      var href = a.getAttribute('href') || '';
      if (href.indexOf('tel:') === 0) elTrack('phone_click', { page: location.pathname });
      else if (href.indexOf('wa.me') > -1 || href.indexOf('whatsapp') > -1) elTrack('whatsapp_click', { page: location.pathname });
      else if (/hebrew-will-guide|lovable\.app|privacy-shield|privacy-scanner/.test(href)) elTrack('tool_start', { tool_url: href, page: location.pathname });
    });
    if (!document.querySelector('[data-cookie-settings]')) {
      var foot = document.querySelector('footer') || document.body;
      if (foot) {
        var l = document.createElement('a');
        l.href = '#'; l.setAttribute('data-cookie-settings', ''); l.textContent = 'הגדרות עוגיות';
        l.style.cssText = 'display:inline-block;margin:8px 0;color:inherit;text-decoration:underline;font-size:.85em';
        var wrap = document.createElement('div'); wrap.appendChild(l); foot.appendChild(wrap);
      }
    }
    if (!consent) show();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
