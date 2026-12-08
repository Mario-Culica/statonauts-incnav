/* Statonauts · interactive series chart (Lab, "Compare the series"): a crosshair follows the pointer or the arrow keys and shows the three
   values of the month and the gap between IGI and Eurostat; the legend turns each series on and off. Values are read from the chart's own table. */
(function () {
  'use strict';
  var host = document.getElementById('seriesChart'); if (!host) return;
  var COL = { '#087b69': 'Eurostat · total', '#526fba': 'Eurostat · UA citizens', '#c26039': 'IGI · CA sheet' };
  var off = {};
  function enhance() {
    var svg = host.querySelector('svg'); if (!svg || svg.__hov) return; svg.__hov = 1;
    var rows = Array.prototype.slice.call(document.querySelectorAll('#seriesRows tr')).map(function (tr) { var t = tr.querySelectorAll('td'); return { m: t[0].textContent, igi: +t[1].textContent, tot: +t[2].textContent, ua: +t[3].textContent }; });
    var circles = Array.prototype.slice.call(svg.querySelectorAll('circle')); if (!rows.length || !circles.length) return;
    var xs = []; circles.forEach(function (c) { var x = +c.getAttribute('cx'); if (xs.indexOf(x) < 0) xs.push(x); }); xs.sort(function (a, b) { return a - b; });
    var vb = svg.viewBox.baseVal, NS = 'http://www.w3.org/2000/svg';
    var line = document.createElementNS(NS, 'line'); line.setAttribute('class', 'ch-x'); line.setAttribute('y1', 20); line.setAttribute('y2', vb.height - 48); svg.appendChild(line);
    var hit = document.createElementNS(NS, 'rect'); hit.setAttribute('x', 0); hit.setAttribute('y', 0); hit.setAttribute('width', vb.width); hit.setAttribute('height', vb.height); hit.setAttribute('fill', 'transparent'); svg.appendChild(hit);
    var tip = host.querySelector('.ch-tip') || document.createElement('div'); tip.className = 'ch-tip'; tip.setAttribute('role', 'status'); host.style.position = 'relative'; host.appendChild(tip);
    svg.setAttribute('tabindex', '0');
    var cur = -1;
    function show(i) {
      i = Math.max(0, Math.min(xs.length - 1, i)); cur = i; var x = xs[i], r = rows[i]; if (!r) return;
      line.setAttribute('x1', x); line.setAttribute('x2', x); line.classList.add('on');
      circles.forEach(function (c) { c.classList.toggle('ch-on', +c.getAttribute('cx') === x); });
      var gap = r.tot ? Math.round(100 * (r.igi - r.tot) / r.tot) : 0;
      tip.innerHTML = '<b>' + r.m + '</b><span class="t1"><i></i>Eurostat total <em>' + r.tot.toLocaleString('en-GB') + '</em></span><span class="t2"><i></i>Eurostat UA <em>' + r.ua.toLocaleString('en-GB') + '</em></span><span class="t3"><i></i>IGI CA sheet <em>' + r.igi.toLocaleString('en-GB') + '</em></span><span class="gap' + (Math.abs(gap) >= 5 ? ' big' : '') + '">IGI vs total: ' + (gap > 0 ? '+' : '') + gap + '%</span>';
      var box = svg.getBoundingClientRect(), hb = host.getBoundingClientRect(), px = box.left - hb.left + x * box.width / vb.width;
      tip.style.left = Math.max(8, Math.min(hb.width - 210, px + (px > hb.width / 2 ? -218 : 14))) + 'px'; tip.style.top = (box.top - hb.top + 12) + 'px'; tip.classList.add('on');
    }
    function hide() { line.classList.remove('on'); tip.classList.remove('on'); circles.forEach(function (c) { c.classList.remove('ch-on'); }); cur = -1; }
    function near(e) { var b = svg.getBoundingClientRect(), x = (e.clientX - b.left) * vb.width / b.width, best = 0; xs.forEach(function (v, i) { if (Math.abs(v - x) < Math.abs(xs[best] - x)) best = i; }); return best; }
    hit.addEventListener('pointermove', function (e) { show(near(e)); });
    hit.addEventListener('pointerleave', hide);
    svg.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') { show(cur + 1); e.preventDefault(); } else if (e.key === 'ArrowLeft') { show(cur < 0 ? xs.length - 1 : cur - 1); e.preventDefault(); } else if (e.key === 'Escape') hide(); });
    svg.addEventListener('blur', hide);
    apply();
  }
  // legend toggles
  function apply() { var svg = host.querySelector('svg'); if (!svg) return; Object.keys(COL).forEach(function (c) { svg.querySelectorAll('[stroke="' + c + '"],[fill="' + c + '"]').forEach(function (el) { el.style.display = off[c] ? 'none' : ''; }); }); }
  var legend = document.querySelector('#serii .chart-legend');
  if (legend) {
    legend.querySelectorAll('span').forEach(function (sp) {
      var i = sp.querySelector('i'), c = i && (i.getAttribute('style') || '').match(/#[0-9a-f]{6}/i); if (!c) return; c = c[0].toLowerCase();
      var b = document.createElement('button'); b.type = 'button'; b.className = 'ch-leg'; b.setAttribute('aria-pressed', 'true'); b.innerHTML = sp.innerHTML; sp.replaceWith(b);
      b.addEventListener('click', function () { off[c] = !off[c]; b.setAttribute('aria-pressed', off[c] ? 'false' : 'true'); apply(); });
    });
  }
  new MutationObserver(enhance).observe(host, { childList: true });
  enhance();
})();
