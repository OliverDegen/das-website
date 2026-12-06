/* DAS – Navigation wird beim Scrollen kompakter. Ohne dieses Skript funktioniert die Website unverändert. */
(function () {
  var header = document.querySelector('header');
  if (!header) return;
  function onScroll() { header.classList.toggle('scrolled', (window.scrollY || 0) > 30); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Sprachmenü schließt bei Klick daneben und mit Escape
  var lang = document.querySelector('details.lang');
  if (lang) {
    document.addEventListener('click', function (e) { if (lang.open && !lang.contains(e.target)) lang.open = false; });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') lang.open = false; });
  }
})();
