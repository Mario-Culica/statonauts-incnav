/* Full analysis · interactive charts. Each chart with clean data gets an interactive view next to the original image:
   hover or focus shows the exact values, bar charts let you choose the measure, Romania is marked. The data are the CSV files
   already linked under each chart; the original image stays one click away. Charts without a data file keep their image. */
(function () {
  'use strict';
  var SPEC = {
    h1: { file: 'H1_serie_lunara.csv', type: 'line', x: 'luna', y: ['igi_CA', 'eurostat_total', 'eurostat_UA'] },
    h2: { file: 'H2_tari_stoc_vs_cumul.csv', type: 'bar', label: 'tara', y: ['pondere_scaderi', 'raport_stoc_cumul', 'stoc_ultima_luna', 'cumul_acordari'] },
    h4: { file: 'H4_coerenta_anuala.csv', type: 'group', x: 'an', y: ['IGI', 'Eurostat_suma_lunara', 'UNHCR_RDF'] },
    m2: { file: 'M2_alerte_anomalii.csv', type: 'bar', label: ['cetatenie', 'luna'], y: ['z_robust', 'valoare', 'scor_IF'] },
    m3: { file: 'M3_tari_caracteristici_clustere.csv', type: 'scatter', label: 'tara', x: 'PC1', y: 'PC2', group: 'cluster' },
    n4: { file: 'N4_citari_per_10k_cuvinte.csv', type: 'heat' },
    t1: { file: 'T2_profil_tari_portal.csv', type: 'bar', label: 'tara', y: ['seturi', 'acoperire_statistici_baza', 'pondere_machine_readable', 'MQA_median_pct', 'actualitate_scor'] },
    t3: { file: 'T3_eurostat_actualitate_tari.csv', type: 'bar', label: 'tara', y: ['decalaj_luni_cereri', 'decalaj_luni_PT', 'completitudine_cereri_2022'] },
    v1: { file: 'V1_tari_incnav_vs_SPI.csv', type: 'scatter', label: 'tara', x: 'compozit', y: 'IQ.SPI.OVRL' },
    a1: { file: 'A1_audit_pdf.csv', type: 'bar', label: 'fisier', y: ['MB_per_pagina', 'pagini', 'caractere_pe_pagina'], top: 20 },
    a2: { file: 'A2_gasibilitate_data_gov_ro.csv', type: 'bar', label: 'cautare', y: ['rezultate', 'seturi_IGI_in_top10', 'pozitia_primului_set_IGI'] }
  };
  var NAME = {
    igi_CA: 'IGI · CA sheet', eurostat_total: 'Eurostat · total', eurostat_UA: 'Eurostat · Ukrainian citizens', pondere_scaderi: 'Share of months with a fall', raport_stoc_cumul: 'Stock ÷ cumulative grants',
    stoc_ultima_luna: 'Stock, latest month', cumul_acordari: 'Cumulative grants', IGI: 'IGI', Eurostat_suma_lunara: 'Eurostat (sum of months)', UNHCR_RDF: 'UNHCR Refugee Data Finder',
    z_robust: 'Robust z-score', valoare: 'Value', scor_IF: 'Isolation-forest score', PC1: 'Component 1', PC2: 'Component 2', seturi: 'Datasets', acoperire_statistici_baza: 'Coverage of core statistics',
    pondere_machine_readable: 'Share machine-readable', MQA_median_pct: 'Metadata quality (median, %)', actualitate_scor: 'Timeliness score', decalaj_luni_cereri: 'Lag, applications (months)',
    decalaj_luni_PT: 'Lag, temporary protection (months)', completitudine_cereri_2022: 'Completeness since 2022', compozit: 'Our screening composite', 'IQ.SPI.OVRL': 'World Bank SPI, overall',
    MB_per_pagina: 'MB per page', pagini: 'Pages', caractere_pe_pagina: 'Characters per page', rezultate: 'Search results', seturi_IGI_in_top10: 'IGI datasets in the top 10', pozitia_primului_set_IGI: 'Position of the first IGI dataset'
  };
  var COL = ['#c26039', '#087b69', '#526fba', '#9a7b20'];
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var num = function (v) { var n = parseFloat(v); return isNaN(n) ? null : n; };
  var fmt = function (v) { if (v == null) return '–'; if (Number.isInteger(v)) return v.toLocaleString('en-GB'); var a = Math.abs(v); return a >= 1000 ? Math.round(v).toLocaleString('en-GB') : a >= 10 ? (Math.round(v * 10) / 10).toLocaleString('en-GB') : a >= 1 ? v.toFixed(2) : v.toFixed(3); };
  function parseCsv(t) {
    var rows = [], row = [], f = '', q = false;
    for (var i = 0; i < t.length; i++) { var c = t[i]; if (q) { if (c === '"' && t[i + 1] === '"') { f += '"'; i++; } else if (c === '"') q = false; else f += c; } else if (c === '"') q = true; else if (c === ',') { row.push(f); f = ''; } else if (c === '\n' || c === '\r') { if (c === '\r' && t[i + 1] === '\n') i++; row.push(f); rows.push(row); row = []; f = ''; } else f += c; }
    if (f || row.length) { row.push(f); rows.push(row); }
    var h = rows.shift(); return rows.filter(function (r) { return r.length > 1; }).map(function (r) { var o = {}; h.forEach(function (k, j) { o[k || '_'] = r[j]; }); return o; });
  }
  // one tooltip for the whole page
  var tip = document.createElement('div'); tip.className = 'ac-tip'; tip.setAttribute('role', 'status'); document.body.appendChild(tip);
  function showTip(html, x, y) { tip.innerHTML = html; tip.classList.add('on'); var w = tip.offsetWidth, h = tip.offsetHeight; tip.style.left = Math.max(8, Math.min(innerWidth - w - 8, x + 14)) + 'px'; tip.style.top = Math.max(8, y - h - 12) + 'px'; }
  function hideTip() { tip.classList.remove('on'); }
  function bind(el, html) {
    el.setAttribute('tabindex', '0');
    el.addEventListener('pointermove', function (e) { showTip(html, e.clientX, e.clientY); });
    el.addEventListener('pointerleave', hideTip);
    el.addEventListener('focus', function () { var b = el.getBoundingClientRect(); showTip(html, b.left + b.width / 2, b.top); });
    el.addEventListener('blur', hideTip);
  }
  var NS = 'http://www.w3.org/2000/svg';
  function svgEl(tag, attrs, parent) { var e = document.createElementNS(NS, tag); Object.keys(attrs).forEach(function (k) { e.setAttribute(k, attrs[k]); }); if (parent) parent.appendChild(e); return e; }
  function txt(parent, x, y, s, cls, anchor) { var t = svgEl('text', { x: x, y: y, class: cls || 'ac-ax', 'text-anchor': anchor || 'start' }, parent); t.textContent = s; return t; }
  // ---------- renderers ----------
  function line(box, D, S) {
    var W = 760, H = 300, L = 52, R = 16, T = 16, B = 40, n = D.length, mx = 0;
    D.forEach(function (r) { S.y.forEach(function (k) { var v = num(r[k]); if (v > mx) mx = v; }); });
    mx = mx || 1; var x = function (i) { return L + i * (W - L - R) / Math.max(1, n - 1); }, y = function (v) { return H - B - v / mx * (H - T - B); };
    var s = svgEl('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'ac-svg', role: 'img', 'aria-label': S.y.map(function (k) { return NAME[k] || k; }).join(', ') + ' by ' + S.x });
    for (var g = 0; g <= 4; g++) { var v = mx * g / 4; svgEl('line', { x1: L, x2: W - R, y1: y(v), y2: y(v), class: 'ac-grid' }, s); txt(s, L - 8, y(v) + 4, fmt(v), 'ac-ax', 'end'); }
    var step = Math.ceil(n / 7); D.forEach(function (r, i) { if (i % step === 0 || i === n - 1) txt(s, x(i), H - 14, r[S.x], 'ac-ax', 'middle'); });
    S.y.forEach(function (k, j) { svgEl('path', { d: D.map(function (r, i) { return (i ? 'L' : 'M') + x(i) + ',' + y(num(r[k]) || 0); }).join(''), class: 'ac-line', style: 'stroke:' + COL[j] }, s); });
    D.forEach(function (r, i) {
      var band = svgEl('rect', { x: x(i) - (W - L - R) / Math.max(1, n - 1) / 2, y: T, width: (W - L - R) / Math.max(1, n - 1), height: H - T - B, class: 'ac-hit' }, s);
      bind(band, '<b>' + esc(r[S.x]) + '</b>' + S.y.map(function (k, j) { return '<span><i style="background:' + COL[j] + '"></i>' + esc(NAME[k] || k) + '<em>' + fmt(num(r[k])) + '</em></span>'; }).join(''));
    });
    box.appendChild(legend(S.y)); box.appendChild(s);
  }
  function group(box, D, S) {
    var W = 760, H = 300, L = 60, R = 16, T = 16, B = 40, mx = 0;
    D.forEach(function (r) { S.y.forEach(function (k) { var v = num(r[k]); if (v > mx) mx = v; }); });
    var y = function (v) { return H - B - v / mx * (H - T - B); }, gw = (W - L - R) / D.length, bw = gw * 0.8 / S.y.length;
    var s = svgEl('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'ac-svg', role: 'img', 'aria-label': 'Grouped bars by ' + S.x });
    for (var g = 0; g <= 4; g++) { var v = mx * g / 4; svgEl('line', { x1: L, x2: W - R, y1: y(v), y2: y(v), class: 'ac-grid' }, s); txt(s, L - 8, y(v) + 4, fmt(v), 'ac-ax', 'end'); }
    D.forEach(function (r, i) {
      var x0 = L + i * gw + gw * 0.1; txt(s, L + i * gw + gw / 2, H - 14, r[S.x], 'ac-ax', 'middle');
      S.y.forEach(function (k, j) { var v = num(r[k]) || 0, b = svgEl('rect', { x: x0 + j * bw, y: y(v), width: bw - 3, height: H - B - y(v), rx: 3, style: 'fill:' + COL[j], class: 'ac-bar' }, s); bind(b, '<b>' + esc(r[S.x]) + '</b><span><i style="background:' + COL[j] + '"></i>' + esc(NAME[k] || k) + '<em>' + fmt(v) + '</em></span>'); });
    });
    box.appendChild(legend(S.y)); box.appendChild(s);
  }
  function bar(box, D, S) {
    var sel = document.createElement('label'); sel.className = 'ac-sel'; sel.innerHTML = 'Measure <select>' + S.y.map(function (k) { return '<option value="' + esc(k) + '">' + esc(NAME[k] || k) + '</option>'; }).join('') + '</select>';
    var area = document.createElement('div'); box.appendChild(sel); box.appendChild(area);
    var lab = function (r) { return Array.isArray(S.label) ? S.label.map(function (k) { return r[k]; }).join(' · ') : String(r[S.label]).split(/[\\/]/).pop(); };
    function draw(k) {
      var rows = D.map(function (r) { return { l: lab(r), v: num(r[k]), r: r }; }).filter(function (o) { return o.v != null; }).sort(function (a, b) { return b.v - a.v; }).slice(0, S.top || 40);
      var mx = Math.max.apply(null, rows.map(function (o) { return o.v; })) || 1;
      area.innerHTML = '<div class="ac-bars" role="list">' + rows.map(function (o, i) { var ro = /^RO$|^RO ·|^RO$/.test(o.l) || o.l === 'RO'; return '<div class="ac-br' + (ro ? ' is-ro' : '') + '" role="listitem" data-i="' + i + '"><span class="l">' + esc(o.l) + '</span><span class="b"><i style="--w:' + Math.max(0.5, 100 * o.v / mx).toFixed(1) + '%"></i></span><span class="v">' + fmt(o.v) + '</span></div>'; }).join('') + '</div>';
      area.querySelectorAll('.ac-br').forEach(function (el) { var o = rows[+el.dataset.i]; bind(el, '<b>' + esc(o.l) + '</b>' + S.y.map(function (m) { return '<span' + (m === k ? ' class="cur"' : '') + '>' + esc(NAME[m] || m) + '<em>' + fmt(num(o.r[m])) + '</em></span>'; }).join('')); });
    }
    sel.querySelector('select').addEventListener('change', function () { draw(this.value); });
    draw(S.y[0]);
  }
  function scatter(box, D, S) {
    var W = 760, H = 360, L = 56, R = 20, T = 16, B = 44;
    var pts = D.map(function (r) { return { x: num(r[S.x]), y: num(r[S.y]), l: r[S.label], g: S.group ? r[S.group] : null, r: r }; }).filter(function (p) { return p.x != null && p.y != null; });
    var xs = pts.map(function (p) { return p.x; }), ys = pts.map(function (p) { return p.y; });
    var x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs), y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys), px = (x1 - x0) * 0.06 || 1, py = (y1 - y0) * 0.08 || 1; x0 -= px; x1 += px; y0 -= py; y1 += py;
    var X = function (v) { return L + (v - x0) / (x1 - x0) * (W - L - R); }, Y = function (v) { return H - B - (v - y0) / (y1 - y0) * (H - T - B); };
    var s = svgEl('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'ac-svg', role: 'img', 'aria-label': (NAME[S.y] || S.y) + ' against ' + (NAME[S.x] || S.x) });
    for (var g = 0; g <= 4; g++) { var vy = y0 + (y1 - y0) * g / 4, vx = x0 + (x1 - x0) * g / 4; svgEl('line', { x1: L, x2: W - R, y1: Y(vy), y2: Y(vy), class: 'ac-grid' }, s); txt(s, L - 8, Y(vy) + 4, fmt(vy), 'ac-ax', 'end'); txt(s, X(vx), H - 22, fmt(vx), 'ac-ax', 'middle'); }
    txt(s, W - R, H - 4, NAME[S.x] || S.x, 'ac-axt', 'end'); txt(s, L, 12, NAME[S.y] || S.y, 'ac-axt', 'start');
    var groups = []; pts.forEach(function (p) { if (p.g != null && groups.indexOf(p.g) < 0) groups.push(p.g); });
    pts.forEach(function (p) {
      var ro = p.l === 'RO', c = svgEl('circle', { cx: X(p.x), cy: Y(p.y), r: ro ? 8 : 5.5, class: 'ac-dot' + (ro ? ' is-ro' : ''), style: 'fill:' + (p.g != null ? COL[groups.indexOf(p.g) % 4] : COL[1]) }, s);
      txt(s, X(p.x) + 8, Y(p.y) - 7, p.l, ro ? 'ac-lab is-ro' : 'ac-lab');
      bind(c, '<b>' + esc(p.l) + '</b><span>' + esc(NAME[S.x] || S.x) + '<em>' + fmt(p.x) + '</em></span><span>' + esc(NAME[S.y] || S.y) + '<em>' + fmt(p.y) + '</em></span>' + (p.g != null ? '<span>Cluster<em>' + esc(p.g) + '</em></span>' : ''));
    });
    box.appendChild(s);
  }
  function heat(box, D) {
    var cols = Object.keys(D[0]).filter(function (k) { return k !== '_' && k !== ''; }), first = Object.keys(D[0])[0], mx = 0;
    D.forEach(function (r) { cols.forEach(function (k) { var v = num(r[k]); if (v > mx) mx = v; }); });
    var t = '<div class="ac-heatwrap"><table class="ac-heat"><thead><tr><th></th>' + cols.map(function (c) { return '<th>' + esc(c) + '</th>'; }).join('') + '</tr></thead><tbody>' +
      D.map(function (r) { return '<tr><th>' + esc(r[first]) + '</th>' + cols.map(function (c) { var v = num(r[c]) || 0, a = Math.sqrt(v / mx); return '<td style="--a:' + a.toFixed(3) + '" data-r="' + esc(r[first]) + '" data-c="' + esc(c) + '" data-v="' + v + '">' + (v ? fmt(v) : '') + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table></div>';
    box.insertAdjacentHTML('beforeend', t);
    box.querySelectorAll('td').forEach(function (td) { bind(td, '<b>' + esc(td.dataset.r) + '</b><span>' + esc(td.dataset.c) + '<em>' + fmt(+td.dataset.v) + '</em></span><span>citations per 10,000 words</span>'); });
  }
  function legend(keys) { var d = document.createElement('div'); d.className = 'ac-legend'; d.innerHTML = keys.map(function (k, j) { return '<span><i style="background:' + COL[j] + '"></i>' + esc(NAME[k] || k) + '</span>'; }).join(''); return d; }
  // ---------- mount ----------
  Object.keys(SPEC).forEach(function (id) {
    var card = document.getElementById(id); if (!card) return;
    var S = SPEC[id], fig = card.querySelector('figure'), link = Array.prototype.slice.call(card.querySelectorAll('a[download]')).filter(function (a) { return a.getAttribute('href').split('/').pop() === S.file; })[0];
    if (!fig || !link) return;
    var wrap = document.createElement('div'); wrap.className = 'ac-wrap';
    var tabs = document.createElement('div'); tabs.className = 'ac-tabs'; tabs.setAttribute('role', 'group'); tabs.setAttribute('aria-label', 'Chart view');
    tabs.innerHTML = '<button type="button" aria-pressed="true" data-v="i">Interactive</button><button type="button" aria-pressed="false" data-v="p">Original image</button>';
    var box = document.createElement('div'); box.className = 'ac-box'; box.innerHTML = '<p class="ac-load">Loading the data…</p>';
    fig.parentNode.insertBefore(wrap, fig); wrap.appendChild(tabs); wrap.appendChild(box); wrap.appendChild(fig); fig.hidden = true;
    tabs.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; var i = b.dataset.v === 'i'; tabs.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }); box.hidden = !i; fig.hidden = i; });
    fetch(link.getAttribute('href')).then(function (r) { return r.text(); }).then(function (t) {
      var D = parseCsv(t.replace(/^﻿/, '')); box.innerHTML = '';
      ({ line: line, group: group, bar: bar, scatter: scatter, heat: heat })[S.type](box, D, S);
      var src = document.createElement('p'); src.className = 'ac-src'; src.innerHTML = 'Data: <a href="' + esc(link.getAttribute('href')) + '" download>' + esc(S.file) + '</a>'; box.appendChild(src);
    }).catch(function () { box.hidden = true; fig.hidden = false; tabs.hidden = true; });
  });
  addEventListener('scroll', hideTip, { passive: true });
  window.__acharts = Object.keys(SPEC).filter(function (id) { return document.getElementById(id); }).length;
})();
