/* Statonauts animated pitch: Reveal.js for the slides, D3 for the charts, GSAP for the motion.
   Every figure comes from data.js (generated from the project's result files) except the channel diagnostic C1–C4,
   which is the published diagnostic of the explorer (same values as the main deck). */
(function () {
  'use strict';
  var W = window.WOW, NS = 'http://www.w3.org/2000/svg';
  var reduced = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasG = !!window.gsap, hasD3 = !!window.d3;
  var f1 = function (x) { return Number(x).toFixed(1); };
  var fmt = function (n) { return Number(n).toLocaleString('en-US'); };
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  // ---------- words split for headline reveals ----------
  $$('.a-words').forEach(function (h) {
    var walk = function (node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (c) {
        if (c.nodeType === 3) {
          var frag = document.createDocumentFragment();
          c.textContent.split(/(\s+)/).forEach(function (t) {
            if (!t) return;
            if (/^\s+$/.test(t)) frag.appendChild(document.createTextNode(t));
            else { var s = document.createElement('span'); s.className = 'word'; s.textContent = t; frag.appendChild(s); }
          });
          node.replaceChild(frag, c);
        } else if (c.nodeType === 1 && c.tagName !== 'BR') walk(c);
      });
    };
    walk(h);
  });

  // ---------- 2 · hook ----------
  var CIRC = 2 * Math.PI * 160;
  (function () {
    var lo = 31.3, hi = 67.6; // 90% interval of the published score (rezultate_v2.json, sensitivity)
    var a = function (p) { return 2 * Math.PI * p / 100; };
    var pt = function (p) { return (200 + 160 * Math.cos(a(p))).toFixed(2) + ',' + (200 + 160 * Math.sin(a(p))).toFixed(2); };
    $('#gBand').setAttribute('d', 'M' + pt(lo) + 'A160,160 0 0 1 ' + pt(hi));
    var g = $('#gVal'); g.style.strokeDasharray = CIRC; g.style.strokeDashoffset = CIRC * (1 - W.score / 100);
    $('#hookNum').textContent = f1(W.score); $('#hookCi').textContent = lo + '–' + hi;
  })();

  // ---------- 3 · channels ----------
  // channel diagnostic (data/team4/analysis/v2/diagnostic_channel_RO.json): index = mean of C1, min(C2, C1), min(C3, C1), C4
  var CH = [['C1 · Published at all', 62, 69], ['C2 · Reusable and described', 50, 100], ['C3 · On time', 54, 69], ['C4 · Broken down (age, sex, county…)', 32, 58]];
  function svgEl(tag, attrs, parent) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
  (function () {
    var cap = function (c, j) { return (c === CH[1] || c === CH[2]) ? Math.min(c[j], CH[0][j]) : c[j]; };
    var idx = [49, 66];  // as the app's explorer shows them (national 49.5 from unrounded C1-C4 values, international 66.25)
    var w = 1500, rowH = 92, h = (CH.length + 1) * rowH + 34, L = 400, R = 330, bw = w - L - R;
    var s = svgEl('svg', { viewBox: '0 0 ' + w + ' ' + h, role: 'img', 'aria-label': 'Channel diagnostic: ' + CH.map(function (c) { return c[0] + ' national ' + c[1] + ', international ' + c[2]; }).join('; ') + '; index national ' + idx[0] + ', international ' + idx[1] });
    function row(y, label, a, b, strong) {
      svgEl('text', { x: 0, y: y + 36, class: 'lab' + (strong ? ' lab-strong' : '') }, s).textContent = label;
      [[a, 'warm', 0, 1], [b, 'cool', 36, 2]].forEach(function (v) {
        svgEl('rect', { x: L, y: y + v[2], width: bw, height: 28, rx: 8, class: 'track' }, s);
        svgEl('rect', { x: L, y: y + v[2], width: bw * v[0] / 100, height: 28, rx: 8, class: 'bar-' + v[1] + ' grow' }, s);
        var t = svgEl('text', { x: L + bw * v[0] / 100 + 16, y: y + v[2] + 25, class: 'val ' + v[1] + ' count' + (strong ? ' val-strong' : ''), 'data-to': v[0] }, s); t.textContent = v[0];
        return t;
      });
    }
    CH.forEach(function (c, i) {
      var y = i * rowH + 8;
      row(y, c[0], c[1], c[2]);
      [1, 2].forEach(function (j) {
        var used = cap(c, j);
        if (used !== c[j]) svgEl('text', { x: L + bw * c[j] / 100 + 80, y: y + (j === 1 ? 0 : 36) + 25, class: 'capnote' }, s).textContent = 'counts as ' + used + ': not more than C1';
      });
    });
    var yI = CH.length * rowH + 34;
    svgEl('line', { x1: 0, x2: w - 20, y1: yI - 14, y2: yI - 14, class: 'sep' }, s);
    row(yI, 'Index = average of the four', idx[0], idx[1], true);
    if ($('#chChart')) $('#chChart').appendChild(s);
  })();

  // ---------- 4 · method ----------
  (function () {
    var C = W.components, I = W.indicators;
    var spec = [['I1', 'Availability and findability', [['D1', 'Availability'], ['D7', 'Findability']]],
      ['I2', 'Open, documented format', [['D2', 'Open format'], ['D5', 'Metadata'], ['D6', 'Coherence']]],
      ['I3', 'Timeliness and detail', [['D3', 'Timeliness'], ['D4', 'Disaggregation']]]];
    if (!$('#indGrid')) return;
    $('#indGrid').innerHTML = spec.map(function (s) {
      return '<div class="ind' + (I[s[0]] < 25 ? ' low' : '') + '"><div class="code">Indicator ' + s[0].slice(1) + '</div><h3>' + s[1] + '</h3><div class="num count" data-to="' + I[s[0]] + '" data-dec="1">' + f1(I[s[0]]) + '</div><div class="comps">' +
        s[2].map(function (d) { return '<div class="comp" title="' + d[1] + '"><span>' + d[1] + '</span><i style="--w:' + C[d[0]] + '%"></i><b>' + f1(C[d[0]]) + '</b></div>'; }).join('') + '</div></div>';
    }).join('');
    var ms = $('#mSum');
    if (ms) ms.innerHTML = '<span class="mp">(</span>' + spec.map(function (s, i) { return (i ? '<span class="mp">+</span>' : '') + '<b class="mt">' + f1(I[s[0]]) + '</b>'; }).join('') +
      '<span class="mp">) / 3 =</span><b class="mr">' + f1(W.score) + '</b><span class="mb">“low”</span>';
  })();

  // ---------- 5 · levels ----------
  (function () {
    var names = ['Produced (sent to Eurostat)', 'Published nationally', 'Findable', 'Readable by software and reusable'];
    var w = 1500, rowH = 96, h = W.levels.length * rowH, L = 470, R = 260, bw = w - L - R, H0 = W.levels[0].bits;
    var s = svgEl('svg', { viewBox: '0 0 ' + w + ' ' + h, role: 'img', 'aria-label': W.levels.map(function (l, i) { return names[i] + ' ' + l.bits + ' bits'; }).join('; ') });
    W.levels.forEach(function (l, i) {
      var y = i * rowH + 10, pct = 100 * l.bits / H0, cls = i ? 'warm' : 'cool';
      svgEl('text', { x: 0, y: y + 38, class: 'lab' }, s).textContent = names[i];
      svgEl('rect', { x: L, y: y + 10, width: bw, height: 40, rx: 10, class: 'track' }, s);
      svgEl('rect', { x: L, y: y + 10, width: Math.max(10, bw * pct / 100), height: 40, rx: 10, class: 'bar-' + cls + ' grow' }, s);
      var t = svgEl('text', { x: L + Math.max(10, bw * pct / 100) + 18, y: y + 42, class: 'val ' + cls }, s);
      t.textContent = f1(pct) + '%';
      var b = svgEl('text', { x: w, y: y + 42, class: 'ax', 'text-anchor': 'end' }, s); b.textContent = '';
    });
    if ($('#lvChart')) $('#lvChart').appendChild(s);
  })();

  // ---------- discovery: IGI "asylum applications" file vs Eurostat (data/team4/analysis/out/results.json) ----------
  (function () {
    var S = W.asylum_series, w = 1500, h = 380, L = 70, R = 30, T = 20, B = 46, max = 550;
    var X = function (i) { return L + i * (w - L - R) / (S.length - 1); }, Y = function (v) { return h - B - v / max * (h - T - B); };
    var sv = svgEl('svg', { viewBox: '0 0 ' + w + ' ' + h, role: 'img', 'aria-label': 'Monthly asylum applications 2025–2026: IGI file, Eurostat Ukrainians, Eurostat total' });
    var i0 = S.findIndex(function (r) { return r.month === '2026-07'; });
    svgEl('rect', { x: X(i0) - 22, y: T, width: X(i0 + 1) - X(i0) + 44, height: h - T - B, rx: 12, class: 'alarm' }, sv);
    [0, 100, 200, 300, 400, 500].forEach(function (v) { svgEl('line', { x1: L, x2: w - R, y1: Y(v), y2: Y(v), class: 'grid' }, sv); svgEl('text', { x: L - 12, y: Y(v) + 6, class: 'ax', 'text-anchor': 'end' }, sv).textContent = v; });
    S.forEach(function (r, i) { if (/-(01|07)$/.test(r.month)) svgEl('text', { x: X(i), y: h - 12, class: 'ax', 'text-anchor': 'middle' }, sv).textContent = (r.month.slice(5) === '01' ? 'Jan ' : 'Jul ') + r.month.slice(0, 4); });
    [['es_total', 'ln-pale'], ['es_ua', 'ln-cool'], ['igi_ca', 'ln-warm']].forEach(function (k) {
      svgEl('path', { d: S.map(function (r, i) { return (i ? 'L' : 'M') + X(i).toFixed(1) + ',' + Y(r[k[0]]).toFixed(1); }).join(''), class: 'ln ' + k[1] + ' draw' }, sv);
    });
    svgEl('text', { x: X(i0) - 34, y: T + 34, 'text-anchor': 'end', class: 'callout warm' }, sv).textContent = 'Observatory alert · same month';
    svgEl('text', { x: X(4), y: Y(165) - 20, class: 'callout' }, sv).textContent = 'Real total: 50–150 a month';
    svgEl('text', { x: X(4), y: Y(6) - 16, class: 'callout warm' }, sv).textContent = 'The “asylum” file: 1–6 a month';
    if ($('#dtChart')) $('#dtChart').appendChild(sv);
    $('#detPct').textContent = f1(W.undercount) + '%';
  })();

  // ---------- 7 · map ----------
  (function () {
    var vals = W.anofm.values, keys = Object.keys(vals), xs = [], ys = [];
    W.counties.forEach(function (c) { var n = c.d.match(/-?\d+(\.\d+)?/g).map(Number); for (var i = 0; i + 1 < n.length; i += 2) { xs.push(n[i]); ys.push(n[i + 1]); } });
    var x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs), y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys), pad = 6;
    var s = svgEl('svg', { viewBox: (x0 - pad) + ' ' + (y0 - pad) + ' ' + (x1 - x0 + 2 * pad) + ' ' + (y1 - y0 + 2 * pad), role: 'img', 'aria-label': 'Map of Romania: ' + keys.length + ' of 42 counties have a published figure' });
    var defs = svgEl('defs', {}, s), p = svgEl('pattern', { id: 'hatch', width: 7, height: 7, patternUnits: 'userSpaceOnUse', patternTransform: 'rotate(45)' }, defs);
    svgEl('rect', { width: 7, height: 7, fill: '#0f2b2e' }, p); svgEl('line', { x1: 0, y1: 0, x2: 0, y2: 7, stroke: '#2a5256', 'stroke-width': 2.4 }, p);
    var max = Math.max.apply(null, keys.map(function (k) { return vals[k]; }));
    W.counties.forEach(function (c) {
      var has = vals[c.key] != null;
      var e = svgEl('path', { d: c.d, class: 'county ' + (has ? 'has' : 'none') }, s);
      if (has) e.style.fillOpacity = (0.35 + 0.65 * Math.sqrt(vals[c.key] / max)).toFixed(2);
      var t = svgEl('title', {}, e); t.textContent = c.name + (has ? ': ' + fmt(vals[c.key]) : ': nothing published');
    });
    if ($('#roMap')) { $('#roMap').appendChild(s); var sc = document.createElement('i'); sc.className = 'scan'; $('#roMap').appendChild(sc); }
    var top = keys.sort(function (a, b) { return vals[b] - vals[a]; }).slice(0, 2).map(function (k) { var c = W.counties.filter(function (x) { return x.key === k; })[0]; return (c ? c.name : k) + ' ' + fmt(vals[k]); });
    if ($('#mapN')) { $('#mapN').textContent = keys.length + ' of 42'; $('#mapTop').textContent = top.join(', '); }
  })();

  // ---------- 9 · frontier ----------
  (function () {
    var F = W.frontier, w = 1500, h = 430, L = 80, R = 30, T = 30, B = 60;
    var X = function (p) { return L + (p - 0.5) / 0.5 * (w - L - R); }, Y = function (u) { return h - B - u * (h - T - B); };
    var s = svgEl('svg', { viewBox: '0 0 ' + w + ' ' + h, role: 'img', 'aria-label': 'Privacy-utility frontier over ' + F.policies.length + ' publishing policies' });
    for (var g = 0; g <= 5; g++) {
      var u = g / 5, pv = 0.5 + g / 10;
      svgEl('line', { x1: L, x2: w - R, y1: Y(u), y2: Y(u), class: 'grid' }, s);
      svgEl('text', { x: L - 14, y: Y(u) + 6, class: 'ax', 'text-anchor': 'end' }, s).textContent = Math.round(100 * u) + '%';
      svgEl('text', { x: X(pv), y: h - B + 34, class: 'ax', 'text-anchor': 'middle' }, s).textContent = Math.round(100 * pv) + '%';
    }
    svgEl('text', { x: w - R, y: h - 2, class: 'ax', 'text-anchor': 'end' }, s).textContent = 'People protected (not shown in a group under 5) →';
    svgEl('text', { x: L, y: 8, class: 'ax' }, s).textContent = '↑ Useful detail kept';
    var fr = F.pareto.slice().sort(function (a, b) { return a.p - b.p; });
    svgEl('path', { d: fr.map(function (p, i) { return (i ? 'L' : 'M') + X(p.p) + ',' + Y(p.u); }).join(''), class: 'fr draw' }, s);
    F.policies.forEach(function (p) {
      var on = F.pareto.some(function (q) { return q.u === p.u && q.p === p.p; });
      var c = svgEl('circle', { cx: X(p.p), cy: Y(p.u), r: on ? 11 : 7, class: 'pt' + (on ? ' on' : '') }, s);
      svgEl('title', {}, c).textContent = 'round to ' + p.r + ', suppress below ' + (p.s || '–') + ', ' + p.c + ' citizenships, ' + p.t + ' table: information kept ' + f1(100 * p.u) + '%, protection ' + f1(100 * p.p) + '%';
    });
    Object.keys(F.refs).forEach(function (k) {
      var p = F.refs[k], right = p.p > 0.9, warm = /^Eurostat/.test(k);
      var t = svgEl('text', { x: X(p.p) + (right ? -24 : 24), y: Y(p.u) + (p.u > 0.95 ? -22 : 8), 'text-anchor': right ? 'end' : 'start', class: 'ref' + (warm ? ' warm' : '') }, s);
      t.textContent = (warm ? 'Eurostat practice: round to 5 · ' : /^full/.test(k) ? 'Everything published, small groups too · ' : 'Hide only groups under 5 · ') + Math.round(100 * p.u) + '%';
    });
    if ($('#frChart')) $('#frChart').appendChild(s);
  })();

  // ---------- 10 · scale ----------
  (function () {
    var C = W.countries, rows = [['Romania', C.RO, 'warm'], ['Bulgaria', C.BG, 'cool'], ['Poland', C.PL, 'cool']];
    var w = 1500, rowH = 92, h = rows.length * rowH, L = 230, R = 120, bw = w - L - R;
    var s = svgEl('svg', { viewBox: '0 0 ' + w + ' ' + h, role: 'img', 'aria-label': rows.map(function (r) { return r[0] + ' ' + r[1]; }).join(', ') });
    rows.forEach(function (r, i) {
      var y = i * rowH + 8;
      svgEl('text', { x: 0, y: y + 40, class: 'lab' }, s).textContent = r[0];
      svgEl('rect', { x: L, y: y + 10, width: bw, height: 44, rx: 10, class: 'track' }, s);
      svgEl('rect', { x: L, y: y + 10, width: bw * r[1] / 100, height: 44, rx: 10, class: 'bar-' + r[2] + ' grow' }, s);
      svgEl('text', { x: L + bw * r[1] / 100 + 18, y: y + 44, class: 'val ' + r[2] + ' count', 'data-to': r[1], 'data-dec': 1 }, s).textContent = f1(r[1]);
    });
    if ($('#scChart')) $('#scChart').appendChild(s);
  })();

  // ---------- 11 · path ----------
  (function () {
    var P = [W.score].concat(W.path), w = 1500, h = 360, L = 70, R = 40, T = 50, B = 50;
    var X = function (i) { return L + i * (w - L - R) / (P.length - 1); }, Y = function (v) { return h - B - v / 100 * (h - T - B); };
    var s = svgEl('svg', { viewBox: '0 0 ' + w + ' ' + h, role: 'img', 'aria-label': 'Score after each proposal: ' + P.map(f1).join(', ') });
    var defs = svgEl('defs', {}, s), lg = svgEl('linearGradient', { id: 'pathGrad', x1: 0, x2: 0, y1: 0, y2: 1 }, defs);
    svgEl('stop', { offset: 0, 'stop-color': '#3fcf9e', 'stop-opacity': 0.35 }, lg); svgEl('stop', { offset: 1, 'stop-color': '#3fcf9e', 'stop-opacity': 0 }, lg);
    [0, 25, 50, 75, 100].forEach(function (v) { svgEl('line', { x1: L, x2: w - R, y1: Y(v), y2: Y(v), class: 'grid' }, s); svgEl('text', { x: L - 14, y: Y(v) + 6, class: 'ax', 'text-anchor': 'end' }, s).textContent = v; });
    var d = P.map(function (v, i) { return (i ? 'L' : 'M') + X(i).toFixed(1) + ',' + Y(v).toFixed(1); }).join('');
    svgEl('path', { d: d + 'L' + X(P.length - 1) + ',' + Y(0) + 'L' + X(0) + ',' + Y(0) + 'Z', class: 'area' }, s);
    svgEl('path', { d: d, class: 'line draw' }, s);
    P.forEach(function (v, i) { svgEl('circle', { cx: X(i), cy: Y(v), r: 7, class: 'step' }, s); });
    [[0, 'Today ' + f1(P[0]), 'start'], [12, '12 → ' + f1(P[12]), 'middle'], [14, '14 → ' + f1(P[14]), 'middle'], [18, '18 → ' + f1(P[18]), 'end']].forEach(function (m) {
      var below = m[0] === 0 || m[0] === 14;
      svgEl('text', { x: X(m[0]) + (m[2] === 'start' ? 10 : 0), y: Y(P[m[0]]) + (below ? 52 : -24), 'text-anchor': m[2], class: 'milestone ms' }, s).textContent = m[1];
    });
    svgEl('text', { x: w - R, y: h - 8, class: 'ax', 'text-anchor': 'end' }, s).textContent = 'proposals applied, in order →';
    var rg = svgEl('g', { class: 'runner', opacity: 0 }, s); svgEl('circle', { r: 13, class: 'run-dot' }, rg);
    svgEl('rect', { x: -44, y: -62, width: 88, height: 38, rx: 10, class: 'run-tag' }, rg); var rt = svgEl('text', { x: 0, y: -35, 'text-anchor': 'middle', class: 'run-t' }, rg);
    s.pathRun = function (k) { var i = Math.min(P.length - 2, Math.floor(k)), f = k - i, v = P[i] + (P[i + 1] - P[i]) * f; rg.setAttribute('transform', 'translate(' + (X(i) + (X(i + 1) - X(i)) * f) + ',' + Y(v) + ')'); rt.textContent = f1(v); };
    if ($('#paChart')) $('#paChart').appendChild(s);
  })();

  // ---------- where refugees look for information (UNHCR SEIS 2025, as on the language slide of the main deck) ----------
  (function () {
    var box = $('#chanChart'); if (!box) return;
    var R = [['Telegram', 67, 'cool'], ['WhatsApp', 31, 'cool'], ['Official websites', 12, 'warm']];
    var w = 900, rowH = 62, h = R.length * rowH, L = 240, Rr = 90, bw = w - L - Rr;
    var sv = svgEl('svg', { viewBox: '0 0 ' + w + ' ' + h, role: 'img', 'aria-label': R.map(function (r) { return r[0] + ' ' + r[1] + '%'; }).join(', ') });
    R.forEach(function (r, i) {
      var y = i * rowH + 6;
      svgEl('text', { x: 0, y: y + 30, class: 'lab' }, sv).textContent = r[0];
      svgEl('rect', { x: L, y: y + 8, width: bw, height: 32, rx: 8, class: 'track' }, sv);
      svgEl('rect', { x: L, y: y + 8, width: bw * r[1] / 100, height: 32, rx: 8, class: 'bar-' + r[2] + ' grow' }, sv);
      svgEl('text', { x: L + bw * r[1] / 100 + 14, y: y + 34, class: 'val ' + r[2] + ' count', 'data-to': r[1], 'data-suf': '%' }, sv).textContent = r[1] + '%';
    });
    var t = svgEl('text', { x: L + bw * 12 / 100 + 70, y: 2 * rowH + 34, class: 'ax' }, sv); t.textContent = '← where the state publishes';
    box.appendChild(sv);
  })();

  // ---------- score anatomy: points per statistic (credits from CODEBOOK §2; weights from the score formula) ----------
  (function () {
    var C = W.components, WT = { D1: 1 / 6, D7: 1 / 6, D2: 1 / 9, D5: 1 / 9, D6: 1 / 9, D3: 1 / 6, D4: 1 / 6 };
    var IND = { D1: 'I1', D7: 'I1', D2: 'I2', D5: 'I2', D6: 'I2', D3: 'I3', D4: 'I3' };
    var CR = W.credits;  // per-statistic credits from the adjudicated sheet, written into data.js by scripts/build_wow_data.py
    var ST = [
      { k: 'S1', n: 'Asylum applications', t: 'flow · monthly', st: 'Published, partly', cls: 'part', d: 'Open XLSX on data.gov.ro, 14 days after each month, 24 of 24 months. Who it covers is not stated (in 2025 it held only Ukrainian applicants, 3.1%); the full total is only in a press release.' },
      { k: 'S2', n: 'First-instance decisions', t: 'flow · quarterly', st: 'PDF only', cls: 'part', d: 'Only in the IGI annual evaluation, a PDF marked “Copyright”, once a year; the release delay and how many decisions it covers are not stated.' },
      { k: 'S3', n: 'Pending applications', t: 'stock · monthly', st: 'Not published', cls: 'no', d: 'Produced and sent to Eurostat every month. Never published in Romania.' },
      { k: 'S4', short: 'Protection stock', n: 'Refugees and international protection', t: 'stock · annual', st: 'One figure', cls: 'part', d: 'One figure in an IGI press release (17.07.2026: 4,634 people), 10 days after the reference date; no table, no licence, no breakdowns.' },
      { k: 'S5', n: 'Temporary protection', t: 'stock · monthly · 226,710 people', st: 'Wrong concept', cls: 'part', d: 'The open sheet counts permits issued, not the people protected now. The stock appears once, in a PDF: 1 of 24 months.' },
      { k: 'S6', n: 'Stateless persons', t: 'stock · annual', st: 'Table, terms unclear', cls: 'part', d: 'INS TEMPO table POP105B, annual 2014–2025, by sex and age; county from the 2021 census. Licence and release delay not stated.' }
    ];
    var pts = ST.map(function (s, i) { var p = 0; ['D1', 'D2', 'D3', 'D4', 'D6'].forEach(function (d) { p += CR[d][i] / 6 * 100 * WT[d]; }); return p; });
    var rel = C.D5 * WT.D5 + C.D7 * WT.D7;
    var g = $('#bkGrid');
    if (g) {
      g.innerHTML = ST.map(function (s, i) {
        return '<div class="bk ' + s.cls + '"><div class="bk-h"><span class="code">' + s.k + '</span><span class="chip">' + s.st + '</span></div><b>' + s.n + '</b><small>' + s.t + '</small><p>' + s.d + '</p>' +
          '<div class="bk-p"><b class="count" data-to="' + pts[i].toFixed(2) + '" data-dec="1">0</b><span>of the ' + f1(W.score) + ' points</span></div></div>';
      }).join('');
      $('#bkFoot').innerHTML = 'The rest comes from the release as a whole, a correct description and being easy to find: <b>' + f1(rel) + '</b> points. Total: ' + pts.map(function (p) { return f1(p); }).join(' + ') + ' + ' + f1(rel) + ' = <b>' + f1(W.score) + '</b>.';
    }
    // sankey
    var box = $('#anChart'); if (!box) return;
    var Wd = 1520, Hd = 560, k = 12.2, NW = 16;
    var srcs = ST.map(function (s, i) { return { id: s.k, label: (s.short || s.n), v: pts[i] }; }).concat([{ id: 'R', label: 'The release: description, easy to find', v: rel }]);
    var comps = ['D1', 'D7', 'D2', 'D5', 'D6', 'D3', 'D4'];
    var CN = { D1: 'Published', D7: 'Easy to find', D2: 'Open format', D5: 'Correct description', D6: 'Agrees with Eurostat', D3: 'On time', D4: 'Breakdowns' };
    var links = [];
    ST.forEach(function (s, i) { ['D1', 'D2', 'D6', 'D3', 'D4'].forEach(function (d) { var v = CR[d][i] / 6 * 100 * WT[d]; if (v > 0.001) links.push({ s: s.k, t: d, v: v }); }); });
    links.push({ s: 'R', t: 'D7', v: C.D7 * WT.D7 }, { s: 'R', t: 'D5', v: C.D5 * WT.D5 });
    comps.forEach(function (d) { links.push({ s: d, t: IND[d], v: C[d] * WT[d] }); });
    ['I1', 'I2', 'I3'].forEach(function (i) { links.push({ s: i, t: 'S', v: W.indicators[i] / 3 }); });
    var cols = [
      { x: 330, gap: 22, nodes: srcs },
      { x: 760, gap: 16, nodes: comps.map(function (d) { return { id: d, label: CN[d], v: C[d] * WT[d] }; }) },
      { x: 1110, gap: 46, nodes: ['I1', 'I2', 'I3'].map(function (i) { return { id: i, label: 'Indicator ' + i.slice(1), v: W.indicators[i] / 3 }; }) },
      { x: 1400, gap: 0, nodes: [{ id: 'S', label: '', v: W.score }] }
    ];
    var N = {};
    cols.forEach(function (c) {
      var tot = c.nodes.reduce(function (a, n) { return a + Math.max(n.v * k, 6); }, 0) + c.gap * (c.nodes.length - 1), y = (Hd - tot) / 2;
      c.nodes.forEach(function (n) { n.x = c.x; n.h = Math.max(n.v * k, 6); n.y = y; n.oi = 0; n.oo = 0; y += n.h + c.gap; N[n.id] = n; });
    });
    var COL = { I1: '#3fcf9e', I2: '#5fb8c9', I3: '#ff8a5c' };
    function colr(l) { var t = l.t; return COL[IND[t] || t] || COL[l.s] || '#3fcf9e'; }
    var order = {}; [].concat(srcs.map(function (n) { return n.id; }), comps, ['I1', 'I2', 'I3', 'S']).forEach(function (id, i) { order[id] = i; });
    links.sort(function (a, b) { return order[a.s] - order[b.s] || order[a.t] - order[b.t]; });
    var sv = svgEl('svg', { viewBox: '0 0 ' + Wd + ' ' + Hd, width: '100%' });
    var defs = svgEl('defs', {}, sv), cp = svgEl('clipPath', { id: 'anClip' }, defs); svgEl('rect', { id: 'anClipR', x: 0, y: 0, width: Wd, height: Hd }, cp);
    var lg = svgEl('g', { 'clip-path': 'url(#anClip)' }, sv);
    var bySrc = links.slice().sort(function (a, b) { return order[a.s] - order[b.s] || order[a.t] - order[b.t]; });
    var y0s = {}; bySrc.forEach(function (l) { var n = N[l.s]; l.y0 = n.y + n.oo; n.oo += l.v * k; });
    links.slice().sort(function (a, b) { return order[a.t] - order[b.t] || order[a.s] - order[b.s]; }).forEach(function (l) { var n = N[l.t]; l.y1 = n.y + n.oi; n.oi += l.v * k; });
    links.forEach(function (l) {
      var a = N[l.s], b = N[l.t], x0 = a.x + NW, x1 = b.x, xm = (x0 + x1) / 2, h = l.v * k;
      var p = svgEl('path', { d: 'M' + x0 + ',' + l.y0 + 'C' + xm + ',' + l.y0 + ' ' + xm + ',' + l.y1 + ' ' + x1 + ',' + l.y1 + 'L' + x1 + ',' + (l.y1 + h) + 'C' + xm + ',' + (l.y1 + h) + ' ' + xm + ',' + (l.y0 + h) + ' ' + x0 + ',' + (l.y0 + h) + 'Z', class: 'an-link', fill: colr(l) }, lg);
      var tt = svgEl('title', {}, p); tt.textContent = l.s + ' → ' + l.t + ': ' + l.v.toFixed(2) + ' points';
    });
    var ng = svgEl('g', {}, sv);
    cols.forEach(function (c, ci) {
      c.nodes.forEach(function (n) {
        var zero = n.v < 0.001;
        if (n.id === 'S') {
          svgEl('rect', { x: n.x, y: n.y, width: 100, height: n.h, rx: 10, class: 'an-score' }, ng);
          var t = svgEl('text', { x: n.x + 50, y: n.y + n.h / 2 + 10, class: 'an-big count', 'text-anchor': 'middle', 'data-to': W.score, 'data-dec': 1 }, ng); t.textContent = f1(W.score);
          var t2 = svgEl('text', { x: n.x + 50, y: n.y + n.h / 2 + 40, class: 'an-sub', 'text-anchor': 'middle' }, ng); t2.textContent = 'score /100';
          return;
        }
        svgEl('rect', { x: n.x, y: n.y, width: NW, height: n.h, rx: 3, class: 'an-node' + (zero ? ' zero' : ''), fill: COL[n.id] || COL[IND[n.id]] || '#cfe9e2' }, ng);
        var right = ci > 0, tx = right ? n.x + NW + 10 : n.x - 12, ty = n.y + n.h / 2 + 6;
        var lab = svgEl('text', { x: tx, y: ty, class: 'an-lab' + (zero ? ' zero' : ''), 'text-anchor': right ? 'start' : 'end' }, ng);
        lab.textContent = n.label + '  ';
        var vv = svgEl('tspan', { class: 'an-v' }, lab); vv.textContent = zero ? '0 · not published' : f1(n.v);
      });
    });
    var hd = [['Statistic', 270], ['What we check', 778], ['Indicator', 1128], ['Score', 1400]];
    hd.forEach(function (x) { var t = svgEl('text', { x: x[1], y: -14, class: 'an-hd', 'text-anchor': x[0] === 'Statistic' ? 'end' : 'start' }, sv); t.textContent = x[0].toUpperCase(); });
    var dg = svgEl('g', { class: 'an-dots' }, sv), DOTS = [];
    links.forEach(function (l) {
      var a = N[l.s], b2 = N[l.t], h = l.v * k, x0 = a.x + NW, x1 = b2.x, xm = (x0 + x1) / 2, ya = l.y0 + h / 2, yb = l.y1 + h / 2;
      var cp = svgEl('path', { d: 'M' + x0 + ',' + ya + 'C' + xm + ',' + ya + ' ' + xm + ',' + yb + ' ' + x1 + ',' + yb, fill: 'none', stroke: 'none' }, dg), Lc = 0;
      var n = Math.max(1, Math.round(l.v * 0.8));
      for (var q = 0; q < n; q++) DOTS.push({ p: cp, o: q / n + Math.random() * 0.1, c: svgEl('circle', { r: 3.2, class: 'an-dot' }, dg) });
    });
    var t0 = performance.now(), anOn = false;
    function tick(now) {
      if (!anOn) return;
      var t = (now - t0) / 2600;
      DOTS.forEach(function (d) { var L2 = d.L || (d.L = d.p.getTotalLength()), u = (t + d.o) % 1, pt = d.p.getPointAtLength(u * L2); d.c.setAttribute('cx', pt.x); d.c.setAttribute('cy', pt.y); d.c.setAttribute('opacity', Math.sin(u * Math.PI).toFixed(2)); });
      requestAnimationFrame(tick);
    }
    window.addEventListener('wow:slide', function (e) { var on = e.detail.name === 'anatomy' && !reduced; if (on && !anOn) { anOn = true; t0 = performance.now(); requestAnimationFrame(tick); } else if (!on) anOn = false; });
    box.appendChild(sv);
  })();
  // ---------- how sure: interval on the band scale + Sobol total effects (rezultate_v2.json) ----------
  (function () {
    var box = $('#suScale'); if (!box) return;
    var Wd = 720, Hd = 250, L = 20, R = 700, x = function (v) { return L + (R - L) * v / 100; };
    var sv = svgEl('svg', { viewBox: '0 0 ' + Wd + ' ' + Hd, width: '100%' });
    [['very low', 0, 25], ['low', 25, 50], ['high', 50, 75], ['very high', 75, 100]].forEach(function (b, i) {
      svgEl('rect', { x: x(b[1]) + 2, y: 120, width: x(b[2]) - x(b[1]) - 4, height: 26, rx: 6, class: 'su-band b' + i }, sv);
      var t = svgEl('text', { x: (x(b[1]) + x(b[2])) / 2, y: 172, 'text-anchor': 'middle', class: 'ax' }, sv); t.textContent = b[0];
    });
    [0, 25, 50, 75, 100].forEach(function (v) { var t = svgEl('text', { x: x(v), y: 200, 'text-anchor': 'middle', class: 'ax' }, sv); t.textContent = v; });
    svgEl('rect', { x: x(31.3), y: 84, width: x(67.6) - x(31.3), height: 18, rx: 9, class: 'su-int grow' }, sv);
    var a = svgEl('text', { x: x(31.3), y: 72, 'text-anchor': 'middle', class: 'su-t' }, sv); a.textContent = '31.3';
    var b = svgEl('text', { x: x(67.6), y: 72, 'text-anchor': 'middle', class: 'su-t' }, sv); b.textContent = '67.6';
    svgEl('line', { x1: x(50), x2: x(50), y1: 4, y2: 150, class: 'su-50' }, sv);
    var c50 = svgEl('text', { x: x(50) + 44, y: 30, class: 'ax' }, sv); c50.textContent = 'chance of 50 or more: 0.38';
    var dot = svgEl('circle', { cx: x(W.score), cy: 93, r: 13, class: 'su-dot' }, sv);
    var draw = svgEl('text', { x: L, y: 240, class: 'su-draw' }, sv); draw.textContent = '';
    sv.mcRun = function (p) {
      if (p >= 1) { dot.setAttribute('cx', x(W.score)); draw.textContent = '20,000 weightings · equal weights give ' + f1(W.score); return; }
      var u = Math.random(), v = 31.3 + (67.6 - 31.3) * (Math.random() < 0.9 ? u : Math.random()) + (Math.random() < 0.07 ? 2 : 0);
      dot.setAttribute('cx', x(Math.min(56, v))); draw.textContent = 'weighting ' + Math.round(1 + p * 19999).toLocaleString('en-US') + ' → ' + f1(v);
    };
    var s = svgEl('text', { x: x(W.score), y: 32, 'text-anchor': 'middle', class: 'su-big' }, sv); s.textContent = f1(W.score);
    box.appendChild(sv);
    var SB = W.sobol, F = [['How much each question counts', SB.ponderi], ['Codes nobody could settle', SB.necunoscute], ['Which six statistics we chose', SB.selectia_statisticilor], ['Our 4 technical rules', SB.selectia_verificarilor_D6 + SB.cod_partial + SB.prag_intarziere + SB.toleranta_D6]];  // Sobol total effects, rezultate_v2.json via data.js
    var b2 = $('#suSobol'), Wb = 700, rh = 46, sv2 = svgEl('svg', { viewBox: '0 0 ' + Wb + ' ' + (F.length * rh + 6), width: '100%' }), LL = 330;
    F.forEach(function (f, i) {
      var y = i * rh + 6, t = svgEl('text', { x: LL - 14, y: y + 24, 'text-anchor': 'end', class: 'su-f' }, sv2); t.textContent = f[0];
      svgEl('rect', { x: LL, y: y + 6, width: Wb - LL - 80, height: 26, rx: 5, class: 'su-track' }, sv2);
      if (f[1] > 0) svgEl('rect', { x: LL, y: y + 6, width: Math.max(4, (Wb - LL - 80) * f[1]), height: 26, rx: 5, class: 'grow su-bar' + (i ? ' minor' : '') }, sv2);
      var v = svgEl('text', { x: Wb - 70, y: y + 25, class: 'su-v' }, sv2); v.textContent = f[1] ? Math.round(f[1] * 1000) / 10 + '%' : '0%';
    });
    b2.appendChild(sv2);
  })();

  // ---------- indicator deep dives (cell credits from CODEBOOK §2; component values from data.js) ----------
  (function () {
    var S6 = ['S1 Applications', 'S2 Decisions', 'S3 Pending', 'S4 Protection stock', 'S5 Temporary protection', 'S6 Stateless'];
    var D = {
      I1: { f: 'I1 = (D1 + D7) / 2', ask: 'Is there a national release at all, and can a mayor, a journalist or an NGO reach it from the institution’s own site?', comps: [
        { c: 'D1', n: 'Published nationally', cells: S6, v: [1, 1, 0, 1, 1, 1], ev: '5 of 6 core statistics have a national release. <b>Pending cases are produced and sent to Eurostat, but never published at home</b>; the protection stock appears only as one figure in a press release.' },
        { c: 'D7', n: 'Findable', cells: ['Linked from the IGI page', 'On the national portal', 'Release calendar', 'Stable site address', 'Stable portal address'], v: [0, 1, 0, 0.5, 1], ev: 'The files sit on data.gov.ro at a stable address, <b>but the IGI statistics page does not point to them and there is no release calendar</b>: you have to know where to look.' }] },
      I2: { f: 'I2 = (D2 + D5 + D6) / 3', ask: 'Can software reuse it under an open licence, does it say exactly who it counts, and does it agree with what Eurostat publishes?', comps: [
        { c: 'D2', n: 'Open format and licence', cells: S6, v: [0.385, 0, 0, 0, 0, 0.75], ev: 'Only the asylum sheet is an open XLSX, and it holds Ukrainians only without saying so (coverage coded unknown). <b>Decisions exist only in a PDF marked “Copyright”.</b>' },
        { c: 'D5', n: 'Metadata', cells: ['Population covered', 'Concept', 'Reference period', 'Producer', 'Release date', 'Method note'], v: [0, 0.5, 1, 1, 1, 0], ev: 'Period, producer and date are there. <b>The file called “asylum applications” counts Ukrainian citizens only</b>, the concept is ambiguous, and there is no method note.' },
        { c: 'D6', n: 'Coherence with Eurostat', cells: ['S1 · 2024', 'S1 · 2025', 'S2 · 2024', 'S2 · 2025', 'S5 · 2024', 'S5 · 2025'], v: [0.5, 1, 0.5, 0, 0, 0], ev: 'Applications agree within 3%. <b>Temporary protection differs by 9.8% in 2024, and in 2025 it is a cumulative count of permits, not a stock.</b>' }] },
      I3: { f: 'I3 = (D3 + D4) / 2', ask: 'Does each release arrive within the period Eurostat expects, every period, with the breakdowns that local decisions need?', comps: [
        { c: 'D3', n: 'Timely and regular', cells: S6, v: [0.5, 0.229, 0, 0.75, 0.021, 0.5], ev: 'Decisions appear only in an annual PDF, <b>with no confirmed release date</b>. The temporary-protection stock: <b>1 of 24 months</b>. Applications in full: a press-release total, no series.' },
        { c: 'D4', n: 'Breakdowns', cells: S6, v: [0.116, 0, 0, 0, 0, 0.75], ev: 'Sex, yes; age, in non-standard bands. <b>Citizenship, county and disability are missing</b>, except for stateless people (sex and age in INS TEMPO, county in the 2021 census).' }] }
    };
    var LOW = { I1: false, I2: true, I3: true };
    function fmt(x) { return x === 1 ? '1' : x === 0 ? '0' : x === 0.5 ? '½' : x.toFixed(2).replace(/^0/, ''); }
    ['I1', 'I2', 'I3'].forEach(function (k, idx) {
      var box = $('#indx' + (idx + 1)); if (!box) return;
      var d = D[k], val = W.indicators[k];
      var pips = ['I1', 'I2', 'I3'].map(function (p) { return '<span class="' + (p === k ? 'on' : '') + '">' + p + ' <b>' + f1(W.indicators[p]) + '</b></span>'; }).join('');
      var left = '<div class="ix-l"><div class="ix-num' + (LOW[k] ? ' low' : '') + '"><b class="count" data-to="' + val + '" data-dec="1">0</b><span>/100</span></div>' +
        '<p class="formula"><span>' + d.f + '</span></p><p class="ix-ask">' + d.ask + '</p><div class="ix-pips">' + pips + '</div>' +
        '<p class="ix-rule"><span>Each cell is one statistic or element, credited from 0 to 1.</span><i class="sw on"></i>credit <i class="sw off"></i>no credit</p></div>';
      var right = '<div class="ix-r n' + d.comps.length + '">' + d.comps.map(function (c) {
        var cells = c.cells.map(function (lab, i) {
          var x = c.v[i];
          return '<div class="cell' + (x === 0 ? ' zero' : '') + '" style="--v:' + x + '"><i></i><b>' + fmt(x) + '</b><small>' + lab + '</small></div>';
        }).join('');
        return '<div class="dc"><div class="dh"><span class="code">' + c.c + '</span><h3>' + c.n + '</h3><b class="count" data-to="' + W.components[c.c] + '" data-dec="1">0</b></div>' +
          '<div class="cells" style="grid-template-columns:repeat(' + c.cells.length + ',1fr)">' + cells + '</div><p class="ev">' + c.ev + '</p></div>';
      }).join('') + '</div>';
      box.innerHTML = left + right;
    });
  })();

  // ---------- motion ----------
  var ANIM = {
    basket: function (tl, el) {
      tl.fromTo($$('.bk', el), { opacity: 0, y: 50, rotateX: 25, transformPerspective: 1000 }, { opacity: 1, y: 0, rotateX: 0, duration: 0.8, stagger: 0.12, ease: 'power3.out' }, 0.4)
        .fromTo($$('.bk.no', el), { x: 0 }, { x: 8, duration: 0.07, repeat: 5, yoyo: true }, 1.8);
      counts(tl, el, 1.0);
    },
    anatomy: function (tl, el) {
      tl.fromTo($$('.an-dots', el), { opacity: 0 }, { opacity: 1, duration: 0.8 }, 3.3);
      tl.fromTo('#anClipR', { attr: { width: 0 } }, { attr: { width: 1520 }, duration: 3.2, ease: 'power2.inOut' }, 0.5)
        .fromTo($$('.an-node, .an-lab', el), { opacity: 0 }, { opacity: 1, duration: 0.5, stagger: 0.04 }, 0.4)
        .fromTo($$('.an-score', el), { scaleY: 0, transformOrigin: '50% 50%', transformBox: 'fill-box' }, { scaleY: 1, duration: 0.8, ease: 'back.out(1.6)' }, 3.2);
      counts(tl, el, 3.1);
    },
    rules: function (tl, el) { tl.fromTo($$('.ru .n', el), { scale: 0 }, { scale: 1, duration: 0.5, stagger: 0.12, ease: 'back.out(2.4)' }, 0.6); },
    sure: function (tl, el) {
      grow(tl, el, 0.6, 0.12);
      var svm = $('#suScale svg'), mc = { p: 0 };
      if (svm && svm.mcRun) tl.fromTo(mc, { p: 0 }, { p: 1, duration: 2.6, ease: 'power1.in', onUpdate: function () { svm.mcRun(mc.p); }, onComplete: function () { svm.mcRun(1); } }, 0.8);
      tl.fromTo($$('.su-dot', el), { scale: 0, transformOrigin: '50% 50%', transformBox: 'fill-box' }, { scale: 1, duration: 0.6, ease: 'back.out(2.5)' }, 1.6);
    },
    ind: function (tl, el) {
      tl.fromTo($$('.ix-num', el), { scale: 1.45, opacity: 0, filter: 'blur(14px)', transformOrigin: '0% 60%' }, { scale: 1, opacity: 1, filter: 'blur(0px)', duration: 1.1, ease: 'expo.out' }, 0.25);
      tl.fromTo($$('.dc', el), { opacity: 0, x: 60 }, { opacity: 1, x: 0, duration: 0.8, stagger: 0.25, ease: 'power3.out' }, 0.4);
      $$('.dc', el).forEach(function (dc, d) {
        tl.fromTo($$('.cell', dc), { '--k': 0 }, { '--k': 1, duration: 0.7, stagger: 0.09, ease: 'power2.out' }, 0.9 + d * 0.45)
          .fromTo($$('.cell.zero', dc), { opacity: 0.2 }, { opacity: 1, duration: 0.25, repeat: 1, yoyo: true }, 1.6 + d * 0.45).set($$('.cell.zero', dc), { opacity: 1 });
      });
      counts(tl, el, 0.4);
    },
    tour: function (tl, el) {
      tl.fromTo($$('.feat li', el), { opacity: 0, x: -30 }, { opacity: 1, x: 0, duration: 0.6, stagger: 0.15, ease: 'power3.out' }, 0.6)
        .fromTo($$('.stage .back', el), { opacity: 0, x: 120, rotate: 4 }, { opacity: 1, x: 0, rotate: 0, duration: 1.1, ease: 'power3.out' }, 0.4)
        .fromTo($$('.stage .main', el), { opacity: 0, y: 90, rotateY: -14, transformPerspective: 1400 }, { opacity: 1, y: 0, rotateY: 0, duration: 1.2, ease: 'power3.out' }, 0.6)
        .fromTo($$('.stage .main img', el), { scale: 1 }, { scale: 1.06, duration: 12, ease: 'none' }, 1.8);
    },
    journey: function (tl, el) {
      var items = $$('.trail li', el);
      tl.fromTo('.s-journey .trail', { '--p': 0 }, { '--p': 1, duration: items.length * 0.75, ease: 'none' }, 0.9);
      items.forEach(function (li, i) {
        tl.fromTo(li, { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.5, ease: 'power2.out' }, 0.9 + i * 0.75)
          .fromTo(li.querySelector('span'), { opacity: 0 }, { opacity: 1, duration: 0.4 }, 1.2 + i * 0.75);
      });
      tl.fromTo($$('.trail li.end strong', el), { scale: 3, rotate: -18, opacity: 0 }, { scale: 1, rotate: -4, opacity: 1, duration: 0.45, ease: 'back.out(2.2)', transformOrigin: '50% 50%' }, 0.9 + items.length * 0.75)
        .fromTo($$('.trail', el), { x: -6 }, { x: 6, duration: 0.05, repeat: 5, yoyo: true, clearProps: 'x' }, 1.3 + items.length * 0.75);
    },
    monday: function (tl, el) {
      var cs = $$('.mon-c', el), n = $('#monN'), o = { v: 0 };
      tl.set(cs, { attr: { fill: 'url(#hatch2)' } }, 0)
        .fromTo($$('.mon-pin', el), { scale: 0, transformOrigin: '50% 50%' }, { scale: 1, duration: 0.6, ease: 'back.out(3)' }, 0.8)
        .fromTo($$('.mon-ring', el), { attr: { r: 9 }, opacity: 0.9 }, { attr: { r: 60 }, opacity: 0, duration: 1.4, ease: 'power2.out' }, 1.0);
      cs.forEach(function (c, i) { tl.set(c, { attr: { fill: '#3fcf9e' } }, 1.4 + i * 0.085).fromTo(c, { opacity: 0.25 }, { opacity: 1, duration: 0.4, ease: 'power2.out', immediateRender: false }, 1.4 + i * 0.085); });
      tl.to(o, { v: cs.length, duration: 0.085 * cs.length + 0.3, ease: 'none', onUpdate: function () { n.textContent = Math.round(o.v); } }, 1.4);
    },
    people: function (tl, el) {
      var o = { v: 0 }, n = $('#ppN');
      tl.fromTo('.pp-num', { scale: 0.7, opacity: 0, filter: 'blur(16px)' }, { scale: 1, opacity: 1, filter: 'blur(0px)', duration: 1.2, ease: 'expo.out' }, 0.2)
        .to(o, { v: 226710, duration: 2.4, ease: 'power3.out', onUpdate: function () { n.textContent = Math.round(o.v).toLocaleString('en-US'); } }, 0.2)
        .fromTo('.pp-l1', { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.9, ease: 'power3.out' }, 1.6)
        .call(function () { window.dispatchEvent(new CustomEvent('wow:field', { detail: { op: 0.07, hiOp: 0.07 } })); }, null, 5.2)
        .fromTo('.pp-l2', { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.9, ease: 'power3.out' }, 5.8)
        .fromTo('.pp-l2 b', { scale: 2.4 }, { scale: 1, duration: 0.6, ease: 'back.out(2.5)' }, 6.1);
    },
    ask2: function (tl, el) {
      tl.fromTo($$('.ak', el), { rotationY: -80, opacity: 0, transformPerspective: 1200, transformOrigin: '0% 50%' }, { rotationY: 0, opacity: 1, duration: 1, stagger: 0.28, ease: 'back.out(1.3)' }, 0.5);
      tl.fromTo($$('.ak .n', el), { scale: 0, rotate: -30 }, { scale: 1, rotate: 0, duration: 0.6, stagger: 0.25, ease: 'back.out(2.2)' }, 0.8);
    },
    app: function (tl, el) {
      tl.fromTo($$('.shot', el), { opacity: 0, y: 80, rotateX: 18, scale: 0.94, transformPerspective: 1200 }, { opacity: 1, y: 0, rotateX: 0, scale: 1, duration: 1.1, stagger: 0.14, ease: 'power3.out' }, 0.5)
        .fromTo('.s-app .shot.big img', { scale: 1.02 }, { scale: 1.12, duration: 14, ease: 'none' }, 0.8);
    },
    detective: function (tl, el) {
      $$('.ln', el).forEach(function (p, i) { var Ln = p.getTotalLength() || 3000; tl.fromTo(p, { strokeDasharray: Ln, strokeDashoffset: Ln }, { strokeDashoffset: 0, duration: 2.2, ease: 'power1.inOut', onComplete: function () { p.style.strokeDasharray = ''; } }, 0.4 + i * 0.9); });
      tl.fromTo($$('.callout', el), { opacity: 0, y: 10 }, { opacity: 1, y: 0, stagger: 0.4, duration: 0.6 }, 2.6)
        .fromTo($$('.alarm', el), { opacity: 0 }, { opacity: 1, duration: 0.25, repeat: 3, yoyo: true }, 3.4).set($$('.alarm', el), { opacity: 1 })
        .fromTo('#alarmVig', { opacity: 0 }, { opacity: 1, duration: 0.18, repeat: 3, yoyo: true }, 3.4).set('#alarmVig', { opacity: 0 })
        .fromTo($$('.chart', el), { x: -7 }, { x: 7, duration: 0.05, repeat: 7, yoyo: true, clearProps: 'x' }, 3.4);
    },
    ask: function (tl, el) { tl.fromTo($$('.bg i', el), { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.4, stagger: 0.06, ease: 'power2.out' }, 1.0); },
    disagg: function (tl, el) { tl.fromTo($$('.cell', el), { opacity: 0, scale: 0.4, transformOrigin: '50% 50%', transformBox: 'fill-box' }, { opacity: 1, scale: 1, duration: 0.5, stagger: { each: 0.05, grid: [4, 5], from: 'start' }, ease: 'back.out(1.8)' }, 0.5); },
    time: function (tl, el) { grow(tl, el, 0.5, 0.25); },
    robust: function (tl, el) { grow(tl, el, 0.5, 0.2); tl.fromTo($$('.rdot', el), { scale: 0, transformOrigin: '50% 50%', transformBox: 'fill-box' }, { scale: 1, duration: 0.5, stagger: 0.2, ease: 'back.out(2)' }, 1.4); },
    ai: function (tl, el) { tl.fromTo('.s-ai .chat .aa', { opacity: 0 }, { opacity: 1, duration: 1 }, 1.8); },
    proof: function (tl, el) { counts(tl, el, 0.6); tl.fromTo($$('.methods i', el), { opacity: 0, y: 10 }, { opacity: 1, y: 0, stagger: 0.07, duration: 0.4 }, 1.2); },
    bonus: function (tl, el) { ANIM.proof(tl, el); },
    dimension: function (tl, el) { ANIM.ask2(tl, el); },
    pipeline: function (tl, el) { ANIM.ask2(tl, el); },
    derive: function (tl, el) { tl.fromTo($$('.dv-ar', el), { scaleX: 0 }, { scaleX: 1, duration: 0.5, stagger: 0.25, ease: 'power2.out' }, 0.9); tl.fromTo($$('.dv-i b', el), { scale: 0 }, { scale: 1, duration: 0.45, stagger: 0.25, ease: 'back.out(2.4)' }, 1.2); },
    hook: function (tl, el) {
      var go = el.querySelector('.guess-go');
      if (go && !go.classList.contains('visible')) { guessState(el, true); return; }
      guessState(el, false); ANIM.hookPlay(tl, el);
    },
    hookPlay: function (tl, el) {
      tl.set('#gVal', { opacity: 1 }, 0);
      tl.fromTo('.gauge-num', { scale: 1.35, filter: 'blur(12px)' }, { scale: 1, filter: 'blur(0px)', duration: 1.2, ease: 'expo.out' }, 0.1);
      var o = { v: 0 }, g = $('#gVal'), n = $('#hookNum');
      tl.fromTo(g, { strokeDashoffset: CIRC }, { strokeDashoffset: CIRC * (1 - W.score / 100), duration: 2.2, ease: 'power3.out' }, 0.2)
        .to(o, { v: W.score, duration: 2.2, ease: 'power3.out', onUpdate: function () { n.textContent = f1(o.v); } }, 0.2)
        .fromTo('#gBand', { opacity: 0 }, { opacity: 1, duration: 1 }, 2.0);
    },
    channels: function (tl, el) { grow(tl, el, 0.5); },
    method: function (tl, el) {
      tl.fromTo($$('.ind', el), { y: 60, opacity: 0 }, { y: 0, opacity: 1, stagger: 0.18, duration: 0.9, ease: 'power3.out' }, 0.3);
      $$('.ind .comp i', el).forEach(function (i, k) { tl.fromTo(i, { '--k': 0 }, { '--k': 1, duration: 1, ease: 'power2.out' }, 0.9 + k * 0.08); });
      counts(tl, el, 0.6);
      // the three indicator values drop out of their cards and add up to the score
      tl.fromTo($$('.m-sum .mt', el), { y: -140, opacity: 0, scale: 1.6 }, { y: 0, opacity: 1, scale: 1, duration: 0.8, stagger: 0.25, ease: 'power3.out' }, 2.2)
        .fromTo($$('.m-sum .mp', el), { opacity: 0 }, { opacity: 1, duration: 0.3, stagger: 0.1 }, 2.4)
        .fromTo($$('.m-sum .mr', el), { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.7, ease: 'back.out(2.2)' }, 3.4)
        .fromTo($$('.m-sum .mb', el), { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.5 }, 3.9);
    },
    limits: function (tl, el) {
      tl.fromTo($$('.lim-bar i', el), { scaleX: 0, transformOrigin: '0% 50%' }, { scaleX: 1, duration: 1.4, stagger: 1.2, ease: 'power3.out' }, 0.6)
        .fromTo($$('.lim-bar span', el), { opacity: 0 }, { opacity: 1, duration: 0.4, stagger: 1.2 }, 1.4)
        .fromTo($$('.tl', el), { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, stagger: 0.2, ease: 'power3.out' }, 2.6);
    },
    feasible: function (tl, el) { ANIM.proof(tl, el); },
    levels: function (tl, el) { grow(tl, el, 0.5, 0.45); },
    trust: function (tl, el) {
      var all = $$('#dots i', el), off = all.filter(function (i) { return !i.classList.contains('on'); }), on = all.filter(function (i) { return i.classList.contains('on'); });
      tl.fromTo(all, { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.5, stagger: { each: 0.012, from: 'random' }, ease: 'back.out(2)' }, 0.3)
        .set(all, { backgroundColor: '#3fcf9e' }, 1.9)
        .to(off, { backgroundColor: '#16393c', opacity: 0.55, duration: 0.9, stagger: { each: 0.008, from: 'random' } }, 2.4)
        .set(all, { clearProps: 'backgroundColor' }, 4.2)
        .fromTo(on, { scale: 1 }, { scale: 1.25, duration: 0.5, yoyo: true, repeat: 1 }, 4.2);
    },
    map: function (tl, el) {
      tl.fromTo('#roMap .scan', { left: '-12%', opacity: 1 }, { left: '104%', duration: 1.9, ease: 'power1.inOut' }, 0.15).set('#roMap .scan', { opacity: 0 });
      tl.fromTo($$('.county.none', el), { opacity: 0 }, { opacity: 1, duration: 0.6, stagger: { each: 0.025, from: 'center' } }, 0.2)
        .fromTo($$('.county.has', el), { opacity: 0, scale: 0.6, transformOrigin: '50% 50%', transformBox: 'fill-box' }, { opacity: 1, scale: 1, duration: 0.7, stagger: 0.12, ease: 'back.out(2)' }, 1.4);
    },
    lang: function (tl, el) {
      var o = { v: 7 }, n = $('#zeroA');
      tl.to(o, { v: 0, duration: 1.6, ease: 'steps(7)', onUpdate: function () { n.textContent = Math.round(o.v); } }, 0.9);
      grow(tl, el, 1.4, 0.2);
      tl.fromTo('.s-lang2 .phone', { y: 120, opacity: 0, rotate: 4 }, { y: 0, opacity: 1, rotate: 0, duration: 1.4, ease: 'power3.out' }, 0.3);
      var img = $('#uaImg'), sc = img.parentNode;
      var go = function () { var d = img.offsetHeight - sc.offsetHeight; if (d > 0) gsap.fromTo(img, { y: 0 }, { y: -d, duration: 16, ease: 'sine.inOut', repeat: -1, yoyo: true, delay: 2 }); };
      if (img.complete) go(); else img.onload = go;
    },
    frontier: function (tl, el) {
      tl.fromTo($$('.pt', el), { opacity: 0, scale: 0, transformOrigin: '50% 50%', transformBox: 'fill-box' }, { opacity: 1, scale: 1, duration: 0.4, stagger: { each: 0.02, from: 'random' } }, 0.4);
      draw(tl, el, 2.0); tl.fromTo($$('.ref', el), { opacity: 0, y: 12 }, { opacity: 1, y: 0, stagger: 0.35, duration: 0.6 }, 2.8);
    },
    scale: function (tl, el) {
      grow(tl, el, 0.5); var o = { v: 0 }, n = $('#n31');
      tl.to(o, { v: 31, duration: 1.6, ease: 'power2.out', onUpdate: function () { n.textContent = Math.round(o.v); } }, 1.2);
    },
    path: function (tl, el) {
      var ps = $('#paChart svg'), run = { k: 0 };
      if (ps && ps.pathRun) { ps.pathRun(0); tl.set('.runner', { opacity: 1 }, 0.4).to(run, { k: 18, duration: 3, ease: 'none', onUpdate: function () { ps.pathRun(Math.min(17.999, run.k)); } }, 0.4).to('.runner', { opacity: 0, duration: 0.5 }, 3.5); }
      draw(tl, el, 0.4, 3); tl.fromTo('.s-path .area', { opacity: 0 }, { opacity: 1, duration: 1.5 }, 1.2)
        .fromTo($$('.step', el), { scale: 0, transformOrigin: '50% 50%', transformBox: 'fill-box' }, { scale: 1, stagger: 0.15, duration: 0.3 }, 0.4)
        .fromTo($$('.ms', el), { opacity: 0, y: 10 }, { opacity: 1, y: 0, stagger: 0.6, duration: 0.6 }, 1.0);
    }
  };
  function grow(tl, el, at, stagger) {
    tl.fromTo($$('.grow', el), { scaleX: 0, transformOrigin: '0% 50%', transformBox: 'fill-box' }, { scaleX: 1, duration: 1.3, stagger: stagger || 0.14, ease: 'power3.out' }, at);
    counts(tl, el, at);
  }
  function counts(tl, el, at) {
    $$('.count', el).forEach(function (t, i) {
      var to = +t.dataset.to, dec = +(t.dataset.dec || 0), o = { v: 0 };
      tl.fromTo(t, { opacity: 0 }, { opacity: 1, duration: 0.3 }, at + 0.2 + i * 0.1)
        .to(o, { v: to, duration: 1.3, ease: 'power3.out', onUpdate: function () { t.textContent = o.v.toFixed(dec) + (t.dataset.suf || ''); } }, at + 0.2 + i * 0.1);
    });
  }
  function draw(tl, el, at, dur) {
    $$('.draw', el).forEach(function (p) { var L = p.getTotalLength ? p.getTotalLength() || 2000 : 2000; tl.fromTo(p, { strokeDasharray: L, strokeDashoffset: L }, { strokeDashoffset: 0, duration: dur || 1.4, ease: 'power2.inOut', onComplete: function () { p.style.strokeDasharray = ''; } }, at); });
  }

  var CHAP = { hook: 0, journey: 0, people: 0, derive: 1, method: 1, basket: 1, anatomy: 1, rules: 1, sure: 1, limits: 1, channels: 2, levels: 2, detective: 2, map: 2, lang: 2, frontier: 2, ai: 3, app: 3, proof: 3, scale: 3, feasible: 3, bonus: 3, path: 4, ask2: 4, monday: 4, close: 4 };
  var CHN = ['One number', 'How we measure', 'Where it goes', 'What we built', 'The way home'];
  function chapter(name) {
    var c = CHAP[name], box = $('#chapter'); if (!box) return;
    if (c == null) { box.classList.remove('on'); return; }
    box.classList.add('on'); $('#chNum').textContent = '0' + (c + 1); $('#chName').textContent = CHN[c];
    $$('#chBar em').forEach(function (e, i) { e.className = i < c ? 'done' : i === c ? 'now' : ''; });
  }
  // numbers in headlines decode like a readout (the final text is the original text)
  function decode(el) {
    var final = el.dataset.final || (el.dataset.final = el.textContent), n = 0, chars = '0123456789';
    if (!/\d/.test(final) || reduced) { el.textContent = final; return; }
    clearInterval(el._t);
    el._t = setInterval(function () {
      n++;
      el.textContent = final.replace(/\d/g, function (d, i) { return n > 10 + i * 2 ? d : chars[(Math.random() * 10) | 0]; });
      if (n > 14 + final.length * 2) { clearInterval(el._t); el.textContent = final; }
    }, 45);
  }
  // live app inside the pitch: press D, or click a screen on the app slide
  var LIVE = { harta3d: '../../pages/harta3d.html', explorer: '../../pages/explorator.html', scenarii: '../../pages/scenarii.html', informatie: '../../pages/informatie.html', observator: '../../pages/observator.html', laborator: '../../pages/laborator.html', evaluare: '../../pages/evaluare.html', raport: '../../pages/raport.html' };
  var live = document.createElement('div'); live.id = 'live'; live.hidden = true;
  live.innerHTML = '<div class="live-bar"><span class="dot"></span><b>Live app</b><span id="liveUrl"></span><button type="button" id="liveClose">Close · Esc</button></div><iframe id="liveFrame" title="Live app"></iframe>';
  document.body.appendChild(live);
  function openLive(url) { $('#liveFrame').src = url; $('#liveUrl').textContent = url.replace('../../', ''); live.hidden = false; if (hasG) gsap.fromTo(live, { opacity: 0, scale: 0.96 }, { opacity: 1, scale: 1, duration: 0.45, ease: 'power3.out' }); }
  function closeLive() { live.hidden = true; $('#liveFrame').src = 'about:blank'; }
  $('#liveClose').addEventListener('click', closeLive);
  document.addEventListener('keydown', function (e) { if (!live.hidden && e.key === 'Escape') { e.stopImmediatePropagation(); e.preventDefault(); closeLive(); } }, true);
  $$('.shot').forEach(function (f) {
    var key = (f.querySelector('.bar span') || {}).textContent;
    if (!LIVE[key]) return;
    f.classList.add('clickable'); f.setAttribute('tabindex', '0'); f.setAttribute('role', 'button'); f.setAttribute('aria-label', 'Open ' + key + ' live');
    f.addEventListener('click', function () { openLive(LIVE[key]); });
    f.addEventListener('keydown', function (e) { if (e.key === 'Enter') openLive(LIVE[key]); });
  });

  // ---------- stage effects: chapter card, 3D tilt ----------
  var flash = document.createElement('div'); flash.id = 'chapFlash'; flash.setAttribute('aria-hidden', 'true');
  flash.innerHTML = '<b id="cfNum"></b><span id="cfName"></span>'; document.body.appendChild(flash);
  var lastChap = null, firstSlide = true;
  function stageFx(name) {
    if (!hasG || reduced) return;
    var c = CHAP[name];
    if (c != null && lastChap != null && c !== lastChap) {
      $('#cfNum').textContent = '0' + (c + 1); $('#cfName').textContent = CHN[c];
      gsap.timeline().set(flash, { display: 'flex' })
        .fromTo(flash, { opacity: 0 }, { opacity: 1, duration: 0.25 })
        .fromTo('#cfNum', { yPercent: 60, opacity: 0 }, { yPercent: 0, opacity: 1, duration: 0.5, ease: 'expo.out' }, 0.05)
        .fromTo('#cfName', { y: 30, opacity: 0, letterSpacing: '0.4em' }, { y: 0, opacity: 1, letterSpacing: '0.02em', duration: 0.6, ease: 'expo.out' }, 0.12)
        .to(flash, { opacity: 0, duration: 0.35, delay: 0.55 })
        .set(flash, { display: 'none' });
    }
    if (c != null) lastChap = c;
    firstSlide = false;
  }
  if (hasG && !reduced && window.matchMedia('(hover: hover)').matches) {
    $$('.bk, .ak, .shot, .ru, .tl, .qc').forEach(function (card) {
      if (card.closest('.stage')) return;
      card.addEventListener('pointermove', function (e) {
        var r = card.getBoundingClientRect(), px = (e.clientX - r.left) / r.width - 0.5, py = (e.clientY - r.top) / r.height - 0.5;
        gsap.to(card, { rotationY: px * 10, rotationX: -py * 10, transformPerspective: 900, duration: 0.4, ease: 'power2.out' });
        card.style.setProperty('--gx', (px + 0.5) * 100 + '%'); card.style.setProperty('--gy', (py + 0.5) * 100 + '%');
      });
      card.addEventListener('pointerleave', function () { gsap.to(card, { rotationY: 0, rotationX: 0, duration: 0.6, ease: 'power3.out' }); });
      card.classList.add('tilt');
    });
  }

  // cursor spotlight and alarm vignette
  var spot = document.createElement('div'); spot.id = 'spot'; spot.setAttribute('aria-hidden', 'true'); document.body.appendChild(spot);
  var vig = document.createElement('div'); vig.id = 'alarmVig'; vig.setAttribute('aria-hidden', 'true'); document.body.appendChild(vig);
  if (!reduced) {
    var sx = 50, sy = 40, raf = 0;
    addEventListener('pointermove', function (e) {
      sx = e.clientX / innerWidth * 100; sy = e.clientY / innerHeight * 100;
      if (!raf) raf = requestAnimationFrame(function () { spot.style.setProperty('--mx', sx + '%'); spot.style.setProperty('--my', sy + '%'); raf = 0; });
    });
  }

  // the room guesses the score before it is shown
  function guessState(el, on) {
    if (!hasG) return;
    gsap.set($$('.hook-txt', el), { autoAlpha: on ? 0 : 1 }); gsap.set($$('.guess', el), { autoAlpha: on ? 1 : 0, y: 0 });
    if (on) { gsap.set('#gVal', { strokeDashoffset: CIRC, opacity: 0 }); gsap.set('#gBand', { opacity: 0 }); $('#hookNum').textContent = '?';
      gsap.fromTo($$('.guess .gq', el), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.9, ease: 'power3.out', delay: 0.3 });
      gsap.fromTo('#hookNum', { scale: 0.6, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.8, ease: 'back.out(2)' }); }
  }
  // decision 2 on the map: counties fill from Timișoara outwards (no values: none are published)
  (function () {
    var box = $('#monMap'); if (!box) return;
    var xs = [], ys = [];
    var cs = W.counties.map(function (c) { var n = c.d.match(/-?\d+(\.\d+)?/g).map(Number), sx = 0, sy = 0, m = 0; for (var i = 0; i + 1 < n.length; i += 2) { sx += n[i]; sy += n[i + 1]; m++; xs.push(n[i]); ys.push(n[i + 1]); } return { c: c, x: sx / m, y: sy / m }; });
    var x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs), y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys), pad = 8;
    var s = svgEl('svg', { viewBox: (x0 - pad) + ' ' + (y0 - pad) + ' ' + (x1 - x0 + 2 * pad) + ' ' + (y1 - y0 + 2 * pad), role: 'img', 'aria-label': 'Map of Romania filling county by county from Timișoara' });
    var defs = svgEl('defs', {}, s), pt = svgEl('pattern', { id: 'hatch2', width: 7, height: 7, patternUnits: 'userSpaceOnUse', patternTransform: 'rotate(45)' }, defs);
    svgEl('rect', { width: 7, height: 7, fill: '#0f2b2e' }, pt); svgEl('line', { x1: 0, y1: 0, x2: 0, y2: 7, stroke: '#2a5256', 'stroke-width': 2.4 }, pt);
    var cl = cs.filter(function (q) { return q.c.key === 'timis'; })[0] || cs[0];
    cs.sort(function (a, b) { return Math.hypot(a.x - cl.x, a.y - cl.y) - Math.hypot(b.x - cl.x, b.y - cl.y); });
    cs.forEach(function (q) { svgEl('path', { d: q.c.d, class: 'mon-c', fill: 'url(#hatch2)' }, s); });
    var pin = svgEl('g', { class: 'mon-pin', transform: 'translate(' + cl.x + ',' + cl.y + ')' }, s);
    svgEl('circle', { r: 9, class: 'mon-dot' }, pin); svgEl('circle', { r: 9, class: 'mon-ring' }, pin);
    var tx = svgEl('text', { x: 0, y: -18, 'text-anchor': 'middle', class: 'mon-t' }, pin); tx.textContent = 'Timișoara';
    box.appendChild(s);
  })();

  var current;
  function enter(el) {
    var name = el.dataset.anim;
    window.__wowSlide = name; chapter(name); stageFx(name);
    window.dispatchEvent(new CustomEvent('wow:slide', { detail: { name: name } }));
    if (!hasG) return;
    if (current) current.progress(1).kill();
    if (window.gsap) gsap.set('#alarmVig', { opacity: 0 });
    if (window.gsap) gsap.killTweensOf('#uaImg');
    var tl = gsap.timeline();
    var words = $$('.word', el), ups = $$('.a-up', el);
    if (words.length) tl.fromTo(words, { yPercent: 115, opacity: 0, rotate: 3 }, { yPercent: 0, opacity: 1, rotate: 0, duration: 1, stagger: 0.07, ease: 'power4.out' }, 0.1);
    if (ups.length) tl.fromTo(ups, { y: 36, opacity: 0 }, { y: 0, opacity: 1, duration: 0.9, stagger: 0.12, ease: 'power3.out' }, words.length ? 0.6 : 0.05);
    var kind = el.classList.contains('s-ind') ? 'ind' : el.classList.contains('s-tour') ? 'tour' : name;
    if (ANIM[kind]) ANIM[kind](tl, el);
    $$('h2 em', el).forEach(function (e, i) { tl.call(decode, [e], 0.7 + i * 0.2); tl.fromTo(e, { '--u': '0%' }, { '--u': '100%', duration: 0.9, ease: 'power3.inOut' }, 0.9 + i * 0.2); });
    if (reduced) tl.progress(1);
    current = tl;
  }

  if (!window.Reveal) { document.body.classList.add('no-reveal'); return; }
  Reveal.initialize({ width: 1600, height: 900, margin: 0.05, hash: true, center: false, display: 'flex', transition: 'fade', backgroundTransition: 'fade', controls: true, progress: true, slideNumber: 'c/t', plugins: window.RevealNotes ? [RevealNotes] : [] });
  Reveal.addKeyBinding({ keyCode: 68, key: 'D', description: 'Open the live app' }, function () { if (!live.hidden) return closeLive(); var s = Reveal.getCurrentSlide().querySelector('.shot.clickable .bar span'); openLive(LIVE[s ? s.textContent : 'harta3d']); });
  Reveal.on('ready', function (e) { enter(e.currentSlide); });
  Reveal.on('slidechanged', function (e) { enter(e.currentSlide); });
  // demo slide: each fragment puts the next screen in focus
  function demoStep(sec) {
    var shown = sec.querySelectorAll('.demo-step.visible').length;
    sec.dataset.step = shown || '';
    $$('.bento .shot', sec).forEach(function (f, i) { f.classList.toggle('focus', i === shown - 1); });
  }
  // recorded demo: the next → plays it over the slide; ← or leaving the slide stops it
  function demoVideo(on, frag) { var v = frag && frag.querySelector('video'); if (!v) return; if (on) { try { v.currentTime = 0; } catch (x) {} var p = v.play(); if (p && p.catch) p.catch(function () {}); } else { v.pause(); } }
  Reveal.on('fragmentshown', function (e) { if (e.fragment.classList.contains('demo-video')) demoVideo(true, e.fragment); });
  Reveal.on('fragmenthidden', function (e) { if (e.fragment.classList.contains('demo-video')) demoVideo(false, e.fragment); });
  Reveal.on('slidechanged', function (e) { if (e.previousSlide) $$('.demo-video video', e.previousSlide).forEach(function (v) { v.pause(); }); });
  Reveal.on('fragmentshown', function (e) { if (e.fragment.classList.contains('demo-step')) demoStep(e.fragment.closest('section')); });
  Reveal.on('fragmenthidden', function (e) { if (e.fragment.classList.contains('demo-step')) demoStep(e.fragment.closest('section')); });
  Reveal.on('fragmentshown', function (e) {
    if (!e.fragment.classList.contains('guess-go') || !hasG) return;
    var el = e.fragment.closest('section'), tl = gsap.timeline();
    tl.to($$('.guess', el), { autoAlpha: 0, y: -30, duration: 0.4, ease: 'power2.in' }, 0)
      .fromTo($$('.hook-txt', el), { autoAlpha: 0, y: 30 }, { autoAlpha: 1, y: 0, duration: 0.9, ease: 'power3.out' }, 2.2);
    ANIM.hookPlay(tl, el); $$('h2 em', el).forEach(function (x) { tl.call(decode, [x], 2.6); });
  });
  Reveal.on('fragmenthidden', function (e) { if (e.fragment.classList.contains('guess-go')) guessState(e.fragment.closest('section'), true); });
})();
