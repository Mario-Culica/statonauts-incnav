/* Statonauts – apariție la scroll pentru carduri și antet cu sticlă mată. */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 40); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }
  if (reduce || !('IntersectionObserver' in window)) return;
  document.documentElement.classList.add('st-js');
  var SEL = '.route-grid>a,.report-notes>article,.finding-grid article,.feature-card,.info-card,.analysis-card,.evidence-card,.fix-item,.chart-card,.score-feature,.panel,.indicator-row';
  // după apariție scoatem clasele, ca hover-ul cardului să-și folosească propriile tranziții
  function show(el) {
    el.classList.add('st-in');
    var d = parseInt(el.style.getPropertyValue('--st-delay'), 10) || 0;
    setTimeout(function () { el.classList.remove('st-reveal', 'st-in'); el.classList.add('st-done'); el.style.removeProperty('--st-delay'); }, 850 + d);
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { show(e.target); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
  function watch(root) {
    var groups = new Map();
    (root.querySelectorAll ? root : document).querySelectorAll(SEL).forEach(function (el) {
      if (el.classList.contains('st-reveal') || el.classList.contains('st-done')) return;
      var p = el.parentElement, i = groups.get(p) || 0; groups.set(p, i + 1);
      el.style.setProperty('--st-delay', Math.min(i, 6) * 70 + 'ms');
      el.classList.add('st-reveal'); io.observe(el);
    });
  }
  watch(document);
  // conținutul generat ulterior (rezultate încărcate prin JS)
  new MutationObserver(function (muts) {
    muts.forEach(function (m) { m.addedNodes.forEach(function (n) { if (n.nodeType === 1) watch(n.parentElement || document); }); });
  }).observe(document.body, { childList: true, subtree: true });
  // plasă de siguranță: nimic nu rămâne ascuns
  setTimeout(function () { document.querySelectorAll('.st-reveal:not(.st-in)').forEach(function (el) {
    var r = el.getBoundingClientRect(); if (r.top < innerHeight) show(el); }); }, 1500);
})();
