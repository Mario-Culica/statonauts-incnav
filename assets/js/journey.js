/* Statonauts · home page: "Follow one number".
   As each step scrolls into view, the dot travels the schematic route (Timișoara → Bucharest → Luxembourg → home)
   and the meter shows how much of the detail is visible at that stop. All figures are in the HTML (data-kept);
   this script only moves the dot and the meter. Without JavaScript, or with reduced motion, the steps read as a list. */
(function () {
  'use strict';
  var root = document.getElementById('drum');
  if (!root || !('IntersectionObserver' in window)) return;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var path = root.querySelector('.jy-path'), done = root.querySelector('.jy-done'), dot = root.querySelector('.jy-dot');
  var steps = Array.prototype.slice.call(root.querySelectorAll('.jy-step'));
  var stops = Array.prototype.slice.call(root.querySelectorAll('.jy-stop'));
  var fill = root.querySelector('.jy-fill'), pct = root.querySelector('.jy-pct'), where = root.querySelector('.jy-where');
  if (!path || !dot || !steps.length) return;
  root.classList.add('is-live');
  var L = path.getTotalLength();
  // share of the route at each stop: start, Bucharest, Luxembourg, back home
  var AT = [0, 0.3, 0.66, 1];
  var cur = 0, shown = -1, raf = 0;
  done.style.strokeDasharray = L + ' ' + L;

  function place(t) {
    var p = path.getPointAtLength(L * t);
    dot.setAttribute('cx', p.x.toFixed(1)); dot.setAttribute('cy', p.y.toFixed(1));
    done.style.strokeDashoffset = (L * (1 - t)).toFixed(1);
  }
  function go(i) {
    if (i === shown) return;
    shown = i;
    var s = steps[i], kept = +s.getAttribute('data-kept');
    steps.forEach(function (x, k) { x.classList.toggle('is-on', k === i); });
    stops.forEach(function (x, k) { x.classList.toggle('is-on', k === i); x.classList.toggle('is-past', k < i); });
    fill.style.width = Math.max(kept, 0.6) + '%';
    fill.classList.toggle('is-low', kept < 50);
    pct.textContent = kept + '%';
    where.textContent = s.querySelector('.jy-place').textContent;
    var from = cur, to = AT[i], t0 = performance.now(), dur = reduce ? 0 : 900;
    cancelAnimationFrame(raf);
    (function tick(now) {
      var k = dur ? Math.min(1, (now - t0) / dur) : 1;
      var e = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
      cur = from + (to - from) * e; place(cur);
      if (k < 1) raf = requestAnimationFrame(tick);
    })(t0);
  }
  place(0); go(0);
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) go(steps.indexOf(e.target)); });
  }, { rootMargin: '-45% 0px -45% 0px' });
  steps.forEach(function (s) { io.observe(s); });
})();
