/* Shared behaviour: lead forms (Formspree) and click-to-load maps. */
(function () {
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
        .catch(function () { msg.textContent = 'משהו השתבש. אפשר להתקשר: 054-9260698'; });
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
