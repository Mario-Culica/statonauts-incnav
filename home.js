/* Statonauts · home page motion: the county map draws itself and answers the pointer, the score scale and the channel bars
   grow when they come into view. Without JavaScript, or with reduced motion, everything is shown in its final state. */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  // 1. the hero map: Romania in 3D, each county raised by the temporary protection permits issued there (data/harta3d.json);
  //    it turns slowly, answers the pointer, and a click opens the full 3D map at that county. Falls back to the static image.
  var img = document.querySelector('.hero-art img[src$="romania.svg"]');
  var cvOk = !!document.createElement('canvas').getContext;
  if (img && window.fetch && cvOk) {
    fetch('data/harta3d.json').then(function (r) { return r.json(); }).then(function (D) {
      var L = D.layers.filter(function (l) { return l.id === 'pt'; })[0], mx = 0; Object.keys(L.values).forEach(function (k) { mx = Math.max(mx, L.values[k]); });
      var C = D.counties.map(function (c) {
        var rings = c.d.split('M').filter(Boolean).map(function (p) { return p.replace(/Z/g, '').split('L').map(function (q) { var a = q.split(','); return [+a[0], +a[1]]; }).filter(function (q) { return !isNaN(q[0]); }); });
        var sx = 0, sy = 0; rings[0].forEach(function (p) { sx += p[0]; sy += p[1]; });
        var v = L.values[c.key]; return { name: c.name, key: c.key, rings: rings, cx: sx / rings[0].length, cy: sy / rings[0].length, v: v, h: 0, t: v == null ? 0 : 5 + 120 * Math.sqrt(v / mx) };
      });
      var box = document.createElement('div'); box.className = 'hero3d';
      var cv = document.createElement('canvas'); cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', 'Romania in 3D: each county is raised by the temporary protection permits issued there. Select to open the full 3D map.'); cv.tabIndex = 0;
      var cap = document.createElement('a'); cap.className = 'hero3d-cap'; cap.href = 'harta3d.html'; cap.textContent = 'Height: temporary protection permits by county · open the 3D map →';
      box.appendChild(cv); box.appendChild(cap); img.replaceWith(box);
      var ctx = cv.getContext('2d'), W = 0, H = 0, yaw = -0.5, pitch = reduce ? 0.95 : 0.2, hover = null, polys = [];
      var MX = 500, MY = 355;
      var size = function () { var r = box.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; ctx.setTransform(d, 0, 0, d, 0, 0); };
      var P = function (x, y, z) { var px = x - MX, py = y - MY, c = Math.cos(yaw), s = Math.sin(yaw), rx = px * c - py * s, ry = px * s + py * c, k = Math.min(W / 980, H / 760); return [W * 0.47 + rx * k, H * 0.56 + (ry * Math.cos(pitch) - z * Math.sin(pitch)) * k, ry * Math.sin(pitch) + z * Math.cos(pitch)]; };
      var col = function (c, f) { var t = c.v == null ? 0 : Math.sqrt(c.v / mx), a = [184, 232, 207], b = [63, 165, 140], m = c === hover ? [255, 255, 255] : a.map(function (v, i) { return Math.round(v + (b[i] - v) * t); }); return 'rgb(' + m.map(function (v) { return Math.round(v * f); }).join(',') + ')'; };
      function draw() {
        ctx.clearRect(0, 0, W, H); polys = [];
        C.map(function (c) { return { c: c, d: P(c.cx, c.cy, 0)[2] }; }).sort(function (a, b) { return a.d - b.d; }).forEach(function (o) {
          var c = o.c;
          c.rings.forEach(function (r) {
            if (c.h > 0.5) { var ws = []; for (var i = 0; i < r.length; i++) { var a = r[i], b = r[(i + 1) % r.length], A = P(a[0], a[1], 0), B = P(b[0], b[1], 0), A1 = P(a[0], a[1], c.h), B1 = P(b[0], b[1], c.h); ws.push([(A[2] + B[2]) / 2, A, B, B1, A1, 0.5 + 0.25 * Math.sin(Math.atan2(b[1] - a[1], b[0] - a[0]) + yaw)]); }
              ws.sort(function (x, y) { return x[0] - y[0]; }).forEach(function (w) { ctx.beginPath(); ctx.moveTo(w[1][0], w[1][1]); ctx.lineTo(w[2][0], w[2][1]); ctx.lineTo(w[3][0], w[3][1]); ctx.lineTo(w[4][0], w[4][1]); ctx.closePath(); ctx.fillStyle = col(c, w[5]); ctx.fill(); }); }
            var pts = r.map(function (p) { return P(p[0], p[1], c.h); }); ctx.beginPath(); pts.forEach(function (p, i) { i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); }); ctx.closePath(); ctx.fillStyle = col(c, 1); ctx.fill(); ctx.strokeStyle = 'rgba(16,60,59,.55)'; ctx.lineWidth = .7; ctx.stroke();
            polys.push([c, pts]);
          });
        });
        if (hover) { var p = P(hover.cx, hover.cy, hover.h + 3), t = hover.name + ' · ' + hover.v.toLocaleString('en-GB'); ctx.font = '600 12.5px "Public Sans", system-ui, sans-serif'; var w = ctx.measureText(t).width + 16; ctx.fillStyle = 'rgba(246,251,247,.96)'; ctx.beginPath(); ctx.roundRect ? ctx.roundRect(p[0] - w / 2, p[1] - 34, w, 24, 6) : ctx.rect(p[0] - w / 2, p[1] - 34, w, 24); ctx.fill(); ctx.fillStyle = '#103c3b'; ctx.textAlign = 'center'; ctx.fillText(t, p[0], p[1] - 18); ctx.textAlign = 'start'; }
      }
      var inside = function (x, y, poly) { var ins = false; for (var i = 0, j = poly.length - 1; i < poly.length; j = i++) { var a = poly[i], b = poly[j]; if (((a[1] > y) !== (b[1] > y)) && (x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0])) ins = !ins; } return ins; };
      var pick = function (e) { var r = cv.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top; for (var i = polys.length - 1; i >= 0; i--) if (inside(x, y, polys[i][1])) return polys[i][0]; return null; };
      cv.addEventListener('pointermove', function (e) { var c = pick(e); if (c !== hover) { hover = c; cv.style.cursor = c ? 'pointer' : 'default'; draw(); } });
      cv.addEventListener('pointerleave', function () { hover = null; draw(); });
      cv.addEventListener('click', function (e) { var c = pick(e); location.href = 'harta3d.html' + (c ? '?layer=pt&county=' + encodeURIComponent(c.key) : ''); });
      cv.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); location.href = 'harta3d.html'; } });
      size(); addEventListener('resize', function () { size(); draw(); });
      var visible = true; if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }).observe(box);
      (function loop() {
        var moving = false;
        C.forEach(function (c) { var d = c.t - c.h; if (Math.abs(d) > .3) { c.h += d * (reduce ? 1 : .05); moving = true; } else c.h = c.t; });
        if (!reduce) { if (pitch < .95) { pitch += (.95 - pitch) * .04; moving = true; } if (!hover) { yaw += .0022; moving = true; } }
        if (visible && !document.hidden) draw();
        if (moving || !reduce) requestAnimationFrame(loop);
      })();
    }).catch(function () { /* the static image stays */ });
  }
  // 2. bars and the score marker grow once, when visible
  var parts = document.querySelectorAll('.score-scale,.gap-bars');
  if (reduce || !('IntersectionObserver' in window)) return;
  document.documentElement.classList.add('home-anim');
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-on'); io.unobserve(e.target); } }); }, { threshold: 0.4 });
  parts.forEach(function (el) { io.observe(el); });
})();
