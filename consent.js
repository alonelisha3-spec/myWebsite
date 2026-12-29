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
  /* Same look as the approved design's cookie box: off-white, gold top line, navy buttons, square corners.
     Desktop: bottom left, clear of the WhatsApp button. Phone: inside the page, right under the header, so it never covers a button, a form or the call bar. */
  var css = '' +
    '#elck{position:fixed;z-index:10;bottom:24px;left:100px;width:min(520px,calc(100vw - 220px));background:#f0efea;color:#0d1b2e;border-top:3px solid #c8a84b;' +
    'box-shadow:0 6px 28px rgba(0,0,0,.4);font:400 15px/1.45 Heebo,Arial,sans-serif;direction:rtl;text-align:right}' +
    '#elck .ck-in{padding:14px 18px;display:flex;flex-wrap:wrap;align-items:center;gap:10px}' +
    '#elck p{flex:1 1 220px;margin:0}' +
    '#elck a{color:#0d1b2e;text-decoration:underline}' +
    '#elck .ck-row{display:flex;flex-wrap:wrap;gap:10px;align-items:center}' +
    '#elck button{font:700 15px Heebo,Arial,sans-serif;min-height:44px;padding:8px 18px;background:#0d1b2e;color:#fff;border:0;border-radius:0;cursor:pointer}' +
    '#elck .ck-l{background:none;color:#0d1b2e;text-decoration:underline;padding:8px 4px;font-weight:500}' +
    '#elck button:focus-visible,#elck input:focus-visible,#elck a:focus-visible{outline:3px solid #c8a84b;outline-offset:2px}' +
    '#elck .ck-set{flex:1 1 100%}' +
    '#elck fieldset{border:1px solid #c9c6ba;margin:0;padding:8px 12px}' +
    '#elck legend{font-weight:700;padding:0 6px;font-size:14px}' +
    '#elck label{display:flex;gap:10px;align-items:flex-start;margin:6px 0;font-size:14px;line-height:1.45}' +
    '#elck input{width:18px;height:18px;margin-top:2px;flex:none;accent-color:#0d1b2e}' +
    '#elck [hidden]{display:none!important}' +
    '@media (min-width:861px) and (max-width:1180px){#elck{width:min(440px,calc(46vw - 110px))}}' +
    '@media (max-width:860px){#elck{position:relative;z-index:1;left:auto;bottom:auto;width:auto;box-shadow:none;border-top-width:2px;border-bottom:1px solid #c9c6ba;font-size:13px;line-height:1.35}#elck .ck-in{padding:8px 16px;gap:8px;flex-wrap:nowrap}#elck p{flex:1 1 auto}#elck .ck-long{display:none}#elck .ck-row{flex:none;gap:6px;flex-wrap:nowrap}#elck button{font-size:13px;min-height:40px;padding:6px 12px}#elck .ck-l{padding:6px 2px}#elck.ck-open-set .ck-in{flex-wrap:wrap}#elck.ck-open-set p,#elck.ck-open-set .ck-row{flex:1 0 100%}}';

  function build() {
    if (document.getElementById('elck')) return document.getElementById('elck');
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    var box = document.createElement('div');
    box.id = 'elck'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', 'הגדרות עוגיות'); box.hidden = true;
    box.innerHTML =
      '<div class="ck-in">' +
      '<p><span class="ck-long">האתר משתמש בעוגיות לשיפור חוויית הגלישה. </span>' + (hasMarketing ? 'עוגיות מדידה ושיווק נטענות רק באישורכם.' : 'עוגיות מדידה נטענות רק באישורכם.') + ' <a href="privacy-policy.html">מדיניות<span class="ck-long"> פרטיות</span></a></p>' +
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
    var hd = document.querySelector('header');
    if (hd && hd.parentNode === document.body) hd.insertAdjacentElement('afterend', box); else document.body.insertBefore(box, document.body.firstChild);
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
  function pad(b) { // leave room under the page so the box never hides its end
    document.body.style.paddingBottom = b && !b.hidden && window.innerWidth > 860 ? (b.offsetHeight + 36) + 'px' : '';
  }
  function show() { var b = build(); b.hidden = false; document.body.classList.add('ck-open'); pad(b); }
  function hide() { var b = document.getElementById('elck'); if (b) { b.hidden = true; b.classList.remove('ck-open-set'); } document.body.classList.remove('ck-open'); pad(null); }
  function openSettings() {
    var b = build(); b.hidden = false; document.body.classList.add('ck-open');
    b.querySelector('.ck-set').hidden = false; b.classList.add('ck-open-set');
    b.querySelector('[data-a="open"]').hidden = true;
    b.querySelector('[data-a="save"]').hidden = false;
    var c = consent || {};
    document.getElementById('elck-a').checked = !!c.analytics;
    var m = document.getElementById('elck-m'); if (m) m.checked = !!c.marketing;
    document.getElementById('elck-a').focus();
    pad(b);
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
        var l = document.createElement('button'); l.type = 'button'; l.setAttribute('data-cookie-settings', ''); l.textContent = 'הגדרות עוגיות';
        l.style.cssText = 'display:inline-block;margin:8px 0;background:none;border:0;padding:0;font:inherit;color:inherit;text-decoration:underline;font-size:.85em;cursor:pointer';
        var wrap = document.createElement('div'); wrap.appendChild(l); foot.appendChild(wrap);
      }
    }
    if (!consent) show();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
