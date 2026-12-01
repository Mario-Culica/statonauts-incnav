/* Statonauts · home page motion: the county map draws itself and answers the pointer, the score scale and the channel bars
   grow when they come into view. Without JavaScript, or with reduced motion, everything is shown in its final state. */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  // 1. inline the map so each county can be animated and hovered
  var img = document.querySelector('.hero-art img[src$="romania.svg"]');
  if (img && window.fetch && !reduce) {
    fetch(img.getAttribute('src')).then(function (r) { return r.text(); }).then(function (txt) {
      var doc = new DOMParser().parseFromString(txt, 'image/svg+xml'), svg = doc.documentElement;
      if (!svg || svg.nodeName.toLowerCase() !== 'svg') return;
      svg = document.importNode(svg, true);
      svg.setAttribute('class', 'hero-map'); svg.setAttribute('role', 'img'); svg.setAttribute('aria-label', img.getAttribute('alt') || '');
      img.replaceWith(svg);
      var paths = Array.prototype.slice.call(svg.querySelectorAll('path'));
      var xs = paths.map(function (p) { var b = p.getBBox(); return { p: p, k: b.x + b.width / 2 + (b.y + b.height / 2) * 0.35 }; });
      xs.sort(function (a, b) { return a.k - b.k; }).forEach(function (o, i) { o.p.style.setProperty('--i', i); o.p.classList.add('cty'); });
      requestAnimationFrame(function () { svg.classList.add('is-drawn'); });
    }).catch(function () { /* the static image stays */ });
  }
  // 2. bars and the score marker grow once, when visible
  var parts = document.querySelectorAll('.score-scale,.gap-bars');
  if (reduce || !('IntersectionObserver' in window)) return;
  document.documentElement.classList.add('home-anim');
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-on'); io.unobserve(e.target); } }); }, { threshold: 0.4 });
  parts.forEach(function (el) { io.observe(el); });
})();
