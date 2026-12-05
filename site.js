/* DAS – Bewegungseffekte für alle Seiten (Design 2.0)
   Ohne dieses Skript funktioniert die Website unverändert, nur ohne Animationen. */
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // 1) Navigation wird beim Scrollen kompakter, Fortschrittsbalken oben
  var header = document.querySelector('header');
  var bar = document.createElement('div');
  bar.className = 'progress';
  document.body.appendChild(bar);
  function onScroll() {
    var y = window.scrollY || 0;
    if (header) header.classList.toggle('scrolled', y > 30);
    var max = document.documentElement.scrollHeight - window.innerHeight;
    bar.style.width = (max > 0 ? Math.min(100, (y / max) * 100) : 0) + '%';
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // 2) Lichtpunkt auf Karten folgt der Maus
  var spot = '.card, .range a, .glance-card, .stat, .value, .fact, .variants figure, .gate-types div';
  document.addEventListener('pointermove', function (e) {
    var el = e.target.closest && e.target.closest(spot);
    if (!el) return;
    var r = el.getBoundingClientRect();
    el.style.setProperty('--mx', (e.clientX - r.left) + 'px');
    el.style.setProperty('--my', (e.clientY - r.top) + 'px');
  }, { passive: true });

  if (reduce || !('IntersectionObserver' in window)) return;

  // 3) Zahlen zählen hoch (z. B. "30+")
  function countUp(el) {
    var m = /^(\d+)(.*)$/.exec(el.textContent.trim());
    if (!m) return;
    var end = parseInt(m[1], 10), rest = m[2], t0 = null;
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min(1, (t - t0) / 1100);
      el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))) + rest;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  // 4) Elemente blenden beim Scrollen sanft ein (nur was noch nicht sichtbar ist)
  var sel = '.section-head, .card, .range a, .feature, .service-grid > div, .glance-card, .sec, .stat, .value, ' +
    '.variants figure, .split > *, .table-wrap, .cta, .fazit, .product-row, .fact, .imprint-card, .form-card, ' +
    '.next-steps, .map-box, .gate-types > div, .eco > div, .about-text, .big-num-wrap';
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      var el = en.target;
      io.unobserve(el);
      el.classList.add('in');
      var num = el.matches('.stat') ? el.querySelector('strong') : el.querySelector('.big-num');
      if (num) countUp(num);
      setTimeout(function () { el.classList.remove('rv', 'in'); el.style.removeProperty('--d'); }, 1300);
    });
  }, { threshold: 0.05 });

  var vh = window.innerHeight;
  document.querySelectorAll(sel).forEach(function (el) {
    if (el.closest('.rv')) return;                        // nicht doppelt (Kind eines animierten Elements)
    if (el.getBoundingClientRect().top < vh * 0.92) return; // schon sichtbar: nicht verstecken
    var i = Array.prototype.indexOf.call(el.parentNode.children, el);
    el.style.setProperty('--d', Math.min(i, 5) * 80 + 'ms');
    el.classList.add('rv');
    io.observe(el);
  });
})();
