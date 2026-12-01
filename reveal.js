/* Statonauts – header state, reading progress, reveal-on-scroll, count-up figures and a pointer light on cards.
   Everything here is decoration: with reduced motion (or no IntersectionObserver) the page shows its final state at once. */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 40); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
    // reading progress: a 2px line under the header
    var bar = document.createElement('div'); bar.className = 'st-progress'; bar.setAttribute('aria-hidden', 'true'); header.appendChild(bar);
    var paint = function () { var h = document.documentElement.scrollHeight - innerHeight; bar.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, scrollY / h) : 0) + ')'; };
    window.addEventListener('scroll', paint, { passive: true }); window.addEventListener('resize', paint); paint();
  }
  // pointer light: cards follow the cursor with a faint highlight (fine pointers only)
  if (!reduce && window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    document.addEventListener('pointermove', function (e) {
      var c = e.target.closest && e.target.closest('.route-grid>a,.feature-card,.info-card,.kf-card,.fix-item,.chart-card');
      if (!c) return; var r = c.getBoundingClientRect();
      c.style.setProperty('--mx', (e.clientX - r.left) + 'px'); c.style.setProperty('--my', (e.clientY - r.top) + 'px');
    }, { passive: true });
  }
  // the explorer is a working tool with its own views: nothing there fades in
  var isApp = !!document.getElementById('themeToggle') || /explorator\.html$/.test(location.pathname);
  if (reduce || isApp || !('IntersectionObserver' in window)) return;
  document.documentElement.classList.add('st-js');
  var SEL = '.route-grid>a,.report-notes>article,.finding-grid article,.feature-card,.info-card,.analysis-card,.evidence-card,.fix-item,.chart-card,.score-feature,.panel,.indicator-row';
  // after the reveal, remove the classes so card hover uses its own transitions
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
  // count-up: big figures run from 0 to their printed value once, when they come into view; the final text is the original text
  var NUM_SEL = '.finding-number,.score-feature>b,.kf-num,.paired-score b,.metric-big,[data-countup]';
  var numIo = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { numIo.unobserve(e.target); countUp(e.target); } });
  }, { threshold: 0.5 });
  function tokens(txt) {
    var out = [], re = /\d{1,3}(?:([,.\u00a0\u202f ])\d{3})+(?:[.,]\d+)?|\d+(?:[.,]\d+)?/g, m;
    while ((m = re.exec(txt))) {
      var t = m[0], grp = m[1] || '', dec = '', decMark = '';
      var body = grp ? t.split(grp).join('') : t;
      var dm = body.match(/[.,](\d+)$/); if (dm && !(grp && dm[1].length === 3 && body.indexOf(grp) >= 0)) { dec = dm[1]; decMark = body.charAt(body.length - dec.length - 1); body = body.slice(0, -dec.length - 1); }
      out.push({ at: m.index, len: t.length, int: +body, dec: dec.length, decMark: decMark, grp: grp, val: +(body + (dec ? '.' + dec : '')) });
    }
    return out;
  }
  function fmt(tk, v) {
    var s = v.toFixed(tk.dec), i = s.split('.')[0], d = s.split('.')[1];
    if (tk.grp) i = i.replace(/\B(?=(\d{3})+(?!\d))/g, tk.grp);
    return i + (d ? tk.decMark + d : '');
  }
  function countUp(el) {
    if (el.children.length || el.dataset.stCounted) return;
    var final = el.textContent, tk = tokens(final);
    if (!tk.length || tk.length > 2) return;
    el.dataset.stCounted = '1'; el.setAttribute('aria-label', final.trim());
    var t0 = performance.now(), D = 900;
    (function step(now) {
      var p = Math.min(1, (now - t0) / D), k = 1 - Math.pow(1 - p, 3), out = '', last = 0;
      tk.forEach(function (x) { out += final.slice(last, x.at) + fmt(x, x.val * k); last = x.at + x.len; });
      el.textContent = p < 1 ? out + final.slice(last) : final;
      if (p < 1) requestAnimationFrame(step); else el.removeAttribute('aria-label');
    })(t0);
  }
  function watchNums(root) { (root.querySelectorAll ? root : document).querySelectorAll(NUM_SEL).forEach(function (el) { if (!el.dataset.stCounted && !el.dataset.stWatched) { el.dataset.stWatched = '1'; numIo.observe(el); } }); }
  watch(document); watchNums(document);
  // content generated later (results loaded by JS)
  new MutationObserver(function (muts) {
    muts.forEach(function (m) { m.addedNodes.forEach(function (n) { if (n.nodeType === 1) { watch(n.parentElement || document); watchNums(n.parentElement || document); } }); });
  }).observe(document.body, { childList: true, subtree: true });
  // safety net on scroll and resize: anything that is on screen is shown, even if the observer missed it
  var pend = false;
  var sweep = function () { if (pend) return; pend = true; requestAnimationFrame(function () { pend = false; document.querySelectorAll('.st-reveal:not(.st-in)').forEach(function (el) { var r = el.getBoundingClientRect(); if (r.top < innerHeight && r.bottom > 0 && r.width > 0) show(el); }); }); };
  addEventListener('scroll', sweep, { passive: true }); addEventListener('resize', sweep); document.addEventListener('click', function () { setTimeout(sweep, 60); });
  // safety net: nothing stays hidden
  setTimeout(function () { document.querySelectorAll('.st-reveal:not(.st-in)').forEach(function (el) {
    var r = el.getBoundingClientRect(); if (r.top < innerHeight) show(el); }); }, 1500);
})();
