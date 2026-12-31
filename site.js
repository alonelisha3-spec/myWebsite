/* Shared behaviour for elisha-law.com: menu, accessibility tool, lead forms (Formspree), article filter. */
(function () {
  var d = document, root = d.documentElement;

  // ---- menu (approved design: the nav opens under the header below 1180px)
  var burger = d.getElementById('burger'), nav = d.getElementById('nav');
  if (burger && nav) {
    var closeNav = function (back) {
      if (!nav.classList.contains('on')) return;
      nav.classList.remove('on'); burger.setAttribute('aria-expanded', 'false');
      if (back) burger.focus();
    };
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('on');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (open) { var f = nav.querySelector('a'); if (f) f.focus(); }
    });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) closeNav(false); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeNav(true); });
    d.addEventListener('click', function (e) { if (!e.target.closest('header')) closeNav(false); });
    window.addEventListener('resize', function () { if (window.innerWidth > 1180) closeNav(false); });
  }

  // ---- accessibility tool (text size, contrast, grayscale, underline links); choice kept per browser
  var KEY = 'elA11y', btn = d.querySelector('.a11y-btn'), panel = d.getElementById('a11y');
  var st = { fs: 0, hc: false, gs: false, ul: false };
  try { var saved = JSON.parse(localStorage.getItem(KEY)); if (saved) st = saved; } catch (e) {}
  function apply() {
    root.classList.remove('fs1', 'fs2', 'fs-1');
    if (st.fs) root.classList.add(st.fs > 0 ? 'fs' + st.fs : 'fs-1');
    ['hc', 'gs', 'ul'].forEach(function (k) { root.classList.toggle(k, !!st[k]); });
    if (panel) ['hc', 'gs', 'ul'].forEach(function (k) {
      var b = panel.querySelector('[data-a11y="' + k + '"]'); if (b) b.setAttribute('aria-pressed', st[k] ? 'true' : 'false');
    });
    try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {}
  }
  apply();
  if (btn && panel) {
    var closeA = function (back) { panel.hidden = true; btn.setAttribute('aria-expanded', 'false'); if (back) btn.focus(); };
    btn.addEventListener('click', function () {
      panel.hidden = !panel.hidden; btn.setAttribute('aria-expanded', panel.hidden ? 'false' : 'true');
      if (!panel.hidden) panel.querySelector('button').focus();
    });
    panel.addEventListener('click', function (e) {
      var b = e.target.closest('[data-a11y]'); if (!b) return;
      var a = b.getAttribute('data-a11y');
      if (a === 'fs+') st.fs = Math.min(2, st.fs + 1);
      else if (a === 'fs-') st.fs = Math.max(-1, st.fs - 1);
      else if (a === 'reset') st = { fs: 0, hc: false, gs: false, ul: false };
      else st[a] = !st[a];
      apply();
    });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !panel.hidden) closeA(true); });
    d.addEventListener('click', function (e) { if (!panel.hidden && !e.target.closest('#a11y,.a11y-btn')) closeA(false); });
  }

  // ---- lead forms -> Formspree. Name, phone and consent are required; the message is optional.
  var FORMSPREE = 'https://formspree.io/f/mgopabze';
  var FAIL = 'השליחה לא הצליחה. הפרטים שכתבתם נשמרו בטופס. אפשר לנסות שוב, או להתקשר אליי: <a href="tel:+972549260698" dir="ltr">054-9260698</a>';
  d.querySelectorAll('form.lead-form').forEach(function (f) {
    var page = f.querySelector('input[name="page"]'), msg = f.querySelector('[role="status"]');
    if (page) page.value = location.pathname;
    f.querySelectorAll('input,textarea').forEach(function (el) {
      el.addEventListener('input', function () { el.removeAttribute('aria-invalid'); });
    });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = [], name = f.elements.name, phone = f.elements.phone, ok = f.elements.consent;
      if (!name.value.trim()) bad.push(name);
      if (phone.value.replace(/\D/g, '').length < 9) bad.push(phone);
      if (!ok.checked) bad.push(ok);
      f.querySelectorAll('[aria-invalid]').forEach(function (el) { el.removeAttribute('aria-invalid'); });
      if (bad.length) {
        bad.forEach(function (el) { el.setAttribute('aria-invalid', 'true'); });
        msg.textContent = 'חסרים שם, מספר טלפון או אישור מדיניות הפרטיות.';
        bad[0].focus(); return;
      }
      var b = f.querySelector('button[type="submit"]'); b.disabled = true;
      msg.textContent = 'שולח...';
      fetch(FORMSPREE, { method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(f) })
        .then(function (r) {
          if (!r.ok) throw 0;
          f.reset(); if (page) page.value = location.pathname;
          msg.textContent = 'תודה, הפרטים התקבלו. אחזור אליכם בהקדם.';
          if (window.elTrack) elTrack('form_sent', { page: location.pathname }); // nothing personal; sent only after consent
        })
        .catch(function () { msg.innerHTML = FAIL; })
        .then(function () { b.disabled = false; });
    });
  });

  // ---- articles list: filter by topic
  var filters = d.querySelector('.filters');
  if (filters) filters.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    var c = b.getAttribute('data-cat');
    filters.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    d.querySelectorAll('.arts-all a').forEach(function (a) { a.hidden = !!c && a.getAttribute('data-cat') !== c; });
  });
})();
