/* Shared behaviour: lead forms (Formspree) and click-to-load maps. */
(function () {
  // mobile / tablet menu
  var btn = document.querySelector('.menu-btn'), menu = document.getElementById('site-menu');
  if (btn && menu) {
    var open = function () {
      menu.hidden = false; btn.setAttribute('aria-expanded', 'true'); document.body.classList.add('menu-open');
      var first = menu.querySelector('.menu-close'); if (first) first.focus();
    };
    var close = function (back) {
      menu.hidden = true; btn.setAttribute('aria-expanded', 'false'); document.body.classList.remove('menu-open');
      if (back !== false) btn.focus();
    };
    btn.addEventListener('click', function () { menu.hidden ? open() : close(); });
    menu.addEventListener('click', function (e) {
      if (e.target.closest('[data-close]')) close();
      else if (e.target.closest('a')) close(false);
    });
    document.addEventListener('keydown', function (e) {
      if (menu.hidden) return;
      if (e.key === 'Escape') close();
      if (e.key === 'Tab') { // keep focus inside the panel
        var f = menu.querySelectorAll('a[href], button'), a = f[0], z = f[f.length - 1];
        if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
        else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
      }
    });
    window.addEventListener('resize', function () { if (!menu.hidden && window.innerWidth > 960) close(false); });
  }
  var FORMSPREE = 'https://formspree.io/f/mgopabze';
  document.querySelectorAll('form.lead-form').forEach(function (f) {
    var page = f.querySelector('input[name="page"]'); if (page) page.value = location.pathname;
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = f.querySelector('.form-msg');
      if (!f.checkValidity()) { msg.textContent = 'נא למלא שם, טלפון ולאשר את מדיניות הפרטיות.'; f.reportValidity(); return; }
      msg.textContent = 'שולח...';
      fetch(FORMSPREE, { method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(f) })
        .then(function (r) {
          if (!r.ok) throw 0;
          f.reset(); if (page) page.value = location.pathname;
          msg.textContent = 'תודה. קיבלתי, ואחזור אליכם.';
          if (window.elTrack) elTrack('form_submit', { form: f.getAttribute('data-form') || '', page: location.pathname });
        })
        .catch(function () { msg.innerHTML = 'השליחה לא עברה. הפרטים שכתבתם נשמרו בטופס. אפשר לנסות שוב או להתקשר: <a href="tel:+972549260698">054-9260698</a>'; });
    });
  });
  // Google Maps sets cookies, so it loads only when asked
  document.querySelectorAll('[data-map]').forEach(function (b) {
    b.addEventListener('click', function () {
      b.nextElementSibling.innerHTML = '<iframe title="מפה: הרצליה" src="https://maps.google.com/maps?q=Herzliya,+Israel&output=embed" width="100%" height="260" style="border:0" loading="lazy"></iframe>';
      b.remove();
    });
  });
})();
