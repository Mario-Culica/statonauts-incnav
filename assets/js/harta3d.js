/* Statonauts · Romania in 3D. Each county rises with the value of the chosen layer; counties with no published value stay flat and grey,
   so the gaps are visible. Plain canvas, no library: drag to turn, Shift-drag or two fingers to tilt, wheel to zoom, click a county to fly to it.
   Data: data/harta3d.json (shapes and values copied from the explorer, with their sources). */
(async function () {
  'use strict';
  var $ = function (s) { return document.querySelector(s); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var LG = window.STA_LANG || 'en', LOC = { en: 'en-GB', ro: 'ro-RO', uk: 'uk-UA' }[LG] || 'en-GB';
  var LT = {
    ro: { src: 'sursa', np: 'nepublicat', rank: function (r, n, p) { return 'locul ' + r + ' din ' + n + ' · ' + p + '% din total'; }, gapTxt: 'Nicio cifră oficială pentru acest județ în acest strat. Fiecare gol e o întrebare fără răspuns.',
      L: { pt: ['Permise de protecție temporară emise', 'permise', 'cumulat până în iunie 2024', 'date IGI publicate de UNHCR (tabloul Directivei privind protecția temporară)', 'Unde au fost emise permisele, nu unde locuiesc oamenii acum.'], ct: ['Contracte de muncă active ale cetățenilor ucraineni', 'contracte', '24 feb. 2022 – 30 apr. 2025', 'Guvernul României, raportul privind integrarea refugiaților ucraineni (aprilie 2025), tabelul 2', 'Seria nu a mai fost publicată după aprilie 2025.'], an: ['Cetățeni ucraineni înregistrați la ANOFM', 'persoane', 'cumulat 24 feb. 2022 – 31 oct. 2026', 'raportul lunar ANOFM (PDF)', 'Raportul numește doar primele 12 județe; celelalte nu sunt publicate.'], ce: ['Centrele IGI de cazare (capacitate)', 'locuri', '2024', 'INS Tempo TCF0311; Analiza IGI pentru 2025', 'Șase centre regionale; județele fără centru nu au niciunul.'] } },
    uk: { src: 'джерело', np: 'не опубліковано', rank: function (r, n, p) { return 'місце ' + r + ' з ' + n + ' · ' + p + '% від загальної кількості'; }, gapTxt: 'Для цього повіту в цьому шарі немає офіційної цифри. Кожна прогалина — це питання без відповіді.',
      L: { pt: ['Видані дозволи на тимчасовий захист', 'дозволів', 'сукупно до червня 2024', 'дані IGI, опубліковані UNHCR (панель Директиви про тимчасовий захист)', 'Де видано дозволи, а не де люди живуть зараз.'], ct: ['Чинні трудові договори громадян України', 'договорів', '24 лют. 2022 – 30 квіт. 2025', 'Уряд Румунії, звіт про інтеграцію українських біженців (квітень 2025), таблиця 2', 'Після квітня 2025 року серію не публікували.'], an: ['Громадяни України, зареєстровані в ANOFM', 'осіб', 'сукупно 24 лют. 2022 – 31 жовт. 2026', 'щомісячний звіт ANOFM (PDF)', 'Звіт називає лише 12 повітів; інші не публікуються.'], ce: ['Центри розміщення IGI (місткість)', 'місць', '2024', 'INS Tempo TCF0311; Аналіз IGI за 2025', 'Шість регіональних центрів; у повітах без центру їх немає.'] } }
  }[LG];
  var lx = function (l, i, en) { return LT && LT.L[l.id] ? LT.L[l.id][i] : en; };
  var D;
  try { D = await (await fetch('../data/harta3d.json')).json(); } catch (e) { $('#h3Status').textContent = 'The map data could not be loaded (open the site through the local server).'; return; }
  var cv = $('#h3Canvas'), ctx = cv.getContext('2d');
  // ---------- geometry ----------
  var C = D.counties.map(function (c) {
    var rings = c.d.split('M').filter(Boolean).map(function (part) {
      return part.replace(/Z/g, '').split('L').map(function (p) { var xy = p.split(','); return [+xy[0], +xy[1]]; }).filter(function (p) { return !isNaN(p[0]); });
    });
    var sx = 0, sy = 0, n = 0, area = 0;
    rings[0].forEach(function (p) { sx += p[0]; sy += p[1]; n++; });
    rings.forEach(function (r) { for (var i = 0, j = r.length - 1; i < r.length; j = i++) area += (r[j][0] * r[i][1] - r[i][0] * r[j][1]) / 2; });
    return { id: c.id, name: c.name, key: c.key, rings: rings, cx: sx / n, cy: sy / n, h: 0, target: 0 };
  });
  var minX = 1e9, maxX = -1e9, minY = 1e9, maxY = -1e9;
  C.forEach(function (c) { c.rings.forEach(function (r) { r.forEach(function (p) { if (p[0] < minX) minX = p[0]; if (p[0] > maxX) maxX = p[0]; if (p[1] < minY) minY = p[1]; if (p[1] > maxY) maxY = p[1]; }); }); });
  var MX = (minX + maxX) / 2, MY = (minY + maxY) / 2;
  // ---------- camera ----------
  var cam = { yaw: -0.35, pitch: 0.95, zoom: 1, tx: 0, ty: 0 }, goal = null, auto = !reduce, W = 0, H = 0, DPR = 1;
  function resize() { var r = cv.getBoundingClientRect(); DPR = Math.min(2, window.devicePixelRatio || 1); W = r.width; H = r.height; cv.width = W * DPR; cv.height = H * DPR; ctx.setTransform(DPR, 0, 0, DPR, 0, 0); draw(); }
  function project(x, y, z) {
    var px = x - MX - cam.tx, py = y - MY - cam.ty;
    var cy = Math.cos(cam.yaw), sy = Math.sin(cam.yaw);
    var rx = px * cy - py * sy, ry = px * sy + py * cy;
    var cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
    var wide = W > 900, s = Math.min((wide ? W - 380 : W) / 820, H / 640) * cam.zoom;
    return [(wide ? 380 + (W - 380) / 2 : W / 2) + rx * s, H * (wide ? 0.6 : 0.52) + (ry * cp - z * sp) * s, ry * sp + z * cp];
  }
  // ---------- layers ----------
  var L = D.layers[0], maxV = 1;
  var ramp = function (t) { // light mint → deep green
    var a = [214, 240, 228], b = [11, 111, 96], c = [6, 58, 52], k = Math.max(0, Math.min(1, t));
    var m = k < 0.6 ? [a, b, k / 0.6] : [b, c, (k - 0.6) / 0.4];
    return m[0].map(function (v, i) { return Math.round(v + (m[1][i] - v) * m[2]); });
  };
  function setLayer(id) {
    L = D.layers.filter(function (l) { return l.id === id; })[0] || D.layers[0];
    maxV = Math.max.apply(null, Object.keys(L.values).map(function (k) { return L.values[k]; }));
    C.forEach(function (c) { var v = L.values[c.key]; c.v = v == null ? null : v; c.target = v == null ? 0 : 6 + 150 * Math.sqrt(v / maxV); });
    document.querySelectorAll('[data-layer]').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.layer === L.id ? 'true' : 'false'); });
    $('#h3Title').textContent = lx(L, 0, L.title);
    $('#h3Meta').textContent = lx(L, 1, L.unit) + ' · ' + lx(L, 2, L.period) + ' · ' + (LT ? LT.src : 'source') + ': ' + lx(L, 3, L.source);
    $('#h3Note').textContent = lx(L, 4, L.note);
    var withV = C.filter(function (c) { return c.v != null; }).length;
    $('#h3Gap').innerHTML = '<b>' + (C.length - withV) + '</b> ' + ({ ro: 'din ' + C.length + ' județe nu au o valoare publicată pentru acest strat', uk: 'з ' + C.length + ' повітів не мають опублікованого значення для цього шару' }[LG] || 'of ' + C.length + ' counties have no published value for this layer');
    var top = C.filter(function (c) { return c.v != null; }).sort(function (a, b) { return b.v - a.v; }).slice(0, 8);
    $('#h3Rank').innerHTML = top.map(function (c, i) { return '<li><button type="button" data-fly="' + c.key + '"><span>' + (i + 1) + '</span><b>' + esc(c.name) + '</b><i style="--w:' + (100 * c.v / maxV).toFixed(1) + '%"></i><em>' + c.v.toLocaleString(LOC) + '</em></button></li>'; }).join('');
    var u = new URL(location.href); u.searchParams.set('layer', L.id); history.replaceState(null, '', u.href);
    if (reduce) C.forEach(function (c) { c.h = c.target; });
    if (sel) showCard(sel);
    kick();
  }
  // ---------- drawing ----------
  var hover = null, sel = null, topPolys = [];
  var dark = function () { return document.documentElement.getAttribute('data-theme') === 'dark'; };
  function shade(rgb, f) { return 'rgb(' + rgb.map(function (v) { return Math.max(0, Math.min(255, Math.round(v * f))); }).join(',') + ')'; }
  function draw() {
    if (!W) return;
    ctx.clearRect(0, 0, W, H);
    var dk = dark(), grey = dk ? [44, 66, 70] : [221, 229, 230];
    // ground shadow plate
    var order = C.map(function (c) { var p = project(c.cx, c.cy, 0); return { c: c, d: p[2] }; }).sort(function (a, b) { return a.d - b.d; });
    topPolys = [];
    order.forEach(function (o) {
      var c = o.c, h = c.h, base = c.v == null ? grey : ramp(Math.sqrt((c.v || 0) / maxV));
      if (c === sel) base = dk ? [224, 138, 99] : [180, 54, 27];
      else if (c === hover) base = base.map(function (v) { return Math.min(255, v + 28); });
      c.rings.forEach(function (r) {
        // walls: draw the ones facing the camera, far edges first
        if (h > 0.5) {
          var walls = [];
          for (var i = 0; i < r.length; i++) {
            var a = r[i], b = r[(i + 1) % r.length];
            var A0 = project(a[0], a[1], 0), B0 = project(b[0], b[1], 0), A1 = project(a[0], a[1], h), B1 = project(b[0], b[1], h);
            var nx = b[1] - a[1], ny = -(b[0] - a[0]); var len = Math.hypot(nx, ny) || 1;
            var light = 0.62 + 0.3 * ((nx * Math.cos(cam.yaw + 0.6) + ny * Math.sin(cam.yaw + 0.6)) / len);
            walls.push({ d: (A0[2] + B0[2]) / 2, pts: [A0, B0, B1, A1], f: light });
          }
          walls.sort(function (x, y) { return x.d - y.d; }).forEach(function (w) {
            ctx.beginPath(); ctx.moveTo(w.pts[0][0], w.pts[0][1]); for (var k = 1; k < 4; k++) ctx.lineTo(w.pts[k][0], w.pts[k][1]); ctx.closePath();
            ctx.fillStyle = shade(base, w.f * (dk ? 0.8 : 0.86)); ctx.fill();
          });
        }
        ctx.beginPath();
        var pts = r.map(function (p) { return project(p[0], p[1], h); });
        pts.forEach(function (p, i) { if (i) ctx.lineTo(p[0], p[1]); else ctx.moveTo(p[0], p[1]); }); ctx.closePath();
        ctx.fillStyle = shade(base, 1); ctx.fill();
        ctx.strokeStyle = dk ? 'rgba(8,17,19,.7)' : 'rgba(255,255,255,.85)'; ctx.lineWidth = c === sel || c === hover ? 1.6 : 0.8; ctx.stroke();
        if (c.v == null) { ctx.save(); ctx.clip(); ctx.strokeStyle = dk ? 'rgba(255,255,255,.07)' : 'rgba(16,60,59,.09)'; ctx.lineWidth = 1; for (var s = -400; s < 400; s += 7) { var q0 = project(c.cx + s, c.cy - 60, h), q1 = project(c.cx + s + 60, c.cy + 60, h); ctx.beginPath(); ctx.moveTo(q0[0], q0[1]); ctx.lineTo(q1[0], q1[1]); ctx.stroke(); } ctx.restore(); }
        topPolys.push({ c: c, pts: pts, d: o.d });
      });
    });
    // label of the hovered or selected county
    [sel, hover].forEach(function (c, i) {
      if (!c || (i === 1 && c === sel)) return;
      var p = project(c.cx, c.cy, c.h + 4), txt = c.name + (c.v != null ? ' · ' + c.v.toLocaleString(LOC) : ' · ' + (LT ? LT.np : 'not published'));
      ctx.font = '600 13px "Public Sans", system-ui, sans-serif'; var w = ctx.measureText(txt).width + 18;
      ctx.fillStyle = dk ? 'rgba(226,237,235,.96)' : 'rgba(16,36,42,.94)'; roundRect(p[0] - w / 2, p[1] - 38, w, 26, 7); ctx.fill();
      ctx.beginPath(); ctx.moveTo(p[0] - 6, p[1] - 12); ctx.lineTo(p[0] + 6, p[1] - 12); ctx.lineTo(p[0], p[1] - 5); ctx.fill();
      ctx.fillStyle = dk ? '#10242a' : '#fff'; ctx.textAlign = 'center'; ctx.fillText(txt, p[0], p[1] - 20.5); ctx.textAlign = 'start';
    });
  }
  function roundRect(x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }
  // ---------- animation loop ----------
  var running = false;
  function kick() { if (!running) { running = true; requestAnimationFrame(step); } }
  function step() {
    var moving = false;
    C.forEach(function (c) { var d = c.target - c.h; if (Math.abs(d) > 0.3) { c.h += d * 0.09; moving = true; } else c.h = c.target; });
    if (goal) {
      ['yaw', 'pitch', 'zoom', 'tx', 'ty'].forEach(function (k) { if (goal[k] != null) cam[k] += (goal[k] - cam[k]) * 0.075; });
      if (['yaw', 'pitch', 'zoom', 'tx', 'ty'].every(function (k) { return goal[k] == null || Math.abs(goal[k] - cam[k]) < 0.002; })) goal = null; else moving = true;
    }
    if (auto && !dragging) { cam.yaw += 0.0016; moving = true; }
    draw();
    if (moving) requestAnimationFrame(step); else running = false;
  }
  // ---------- picking ----------
  function inside(pt, poly) { var x = pt[0], y = pt[1], ins = false; for (var i = 0, j = poly.length - 1; i < poly.length; j = i++) { var xi = poly[i][0], yi = poly[i][1], xj = poly[j][0], yj = poly[j][1]; if (((yi > y) !== (yj > y)) && (x < (xj - xi) * (y - yi) / (yj - yi) + xi)) ins = !ins; } return ins; }
  function pick(x, y) { for (var i = topPolys.length - 1; i >= 0; i--) if (inside([x, y], topPolys[i].pts)) return topPolys[i].c; return null; }
  function fly(c, zoom) {
    sel = c; auto = false; cv.parentNode.classList.add('zoomed');
    goal = { tx: c.cx - MX, ty: c.cy - MY, zoom: zoom || 1.55, pitch: 1.0 };
    showCard(c); kick();
  }
  function showCard(c) {
    var box = $('#h3Card');
    if (!c) { box.hidden = true; return; }
    var rank = C.filter(function (x) { return x.v != null; }).sort(function (a, b) { return b.v - a.v; }).indexOf(c) + 1;
    var tot = Object.keys(L.values).reduce(function (s, k) { return s + L.values[k]; }, 0);
    box.hidden = false;
    box.innerHTML = '<button type="button" class="h3-x" aria-label="Close">×</button><div class="h3-c-k">County</div><h3>' + esc(c.name) + '</h3>' +
      (c.v != null ? '<div class="h3-c-v">' + c.v.toLocaleString(LOC) + '<small> ' + esc(lx(L, 1, L.unit)) + '</small></div><div class="h3-c-r">' + (LT ? LT.rank(rank, C.filter(function (x) { return x.v != null; }).length, (100 * c.v / tot).toFixed(1)) : '#' + rank + ' of ' + C.filter(function (x) { return x.v != null; }).length + ' · ' + (100 * c.v / tot).toFixed(1) + '% of the total') + '</div>'
        : '<div class="h3-c-v gap">Not published</div><div class="h3-c-r">' + (LT ? LT.gapTxt : 'No official figure for this county in this layer. Every gap is an unanswered question.') + '</div>') +
      '<div class="h3-c-s">' + esc(lx(L, 2, L.period)) + ' · ' + esc(lx(L, 3, L.source)) + '</div>';
    box.querySelector('.h3-x').addEventListener('click', function () { sel = null; showCard(null); home(); });
  }
  function home() { cv.parentNode.classList.remove('zoomed'); goal = { tx: 0, ty: 0, zoom: 1, pitch: 0.95 }; kick(); }
  // ---------- interaction ----------
  var dragging = false, last = null, moved = 0;
  cv.addEventListener('pointerdown', function (e) { dragging = true; moved = 0; last = [e.clientX, e.clientY, e.shiftKey]; cv.setPointerCapture(e.pointerId); auto = false; goal = null; });
  cv.addEventListener('pointermove', function (e) {
    var r = cv.getBoundingClientRect();
    if (dragging) {
      var dx = e.clientX - last[0], dy = e.clientY - last[1]; moved += Math.abs(dx) + Math.abs(dy);
      if (e.shiftKey || e.buttons === 2) cam.pitch = Math.max(0.15, Math.min(1.35, cam.pitch + dy * 0.006)); else { cam.yaw += dx * 0.006; cam.pitch = Math.max(0.15, Math.min(1.35, cam.pitch + dy * 0.003)); }
      last = [e.clientX, e.clientY]; draw();
    } else { var c = pick(e.clientX - r.left, e.clientY - r.top); if (c !== hover) { hover = c; cv.style.cursor = c ? 'pointer' : 'grab'; draw(); } }
  });
  cv.addEventListener('pointerup', function (e) { dragging = false; if (moved < 6) { var r = cv.getBoundingClientRect(), c = pick(e.clientX - r.left, e.clientY - r.top); if (c) fly(c); } });
  cv.addEventListener('pointerleave', function () { if (!dragging && hover) { hover = null; draw(); } });
  cv.addEventListener('wheel', function (e) { e.preventDefault(); cam.zoom = Math.max(0.6, Math.min(4, cam.zoom * (e.deltaY < 0 ? 1.1 : 0.91))); auto = false; draw(); }, { passive: false });
  cv.addEventListener('contextmenu', function (e) { e.preventDefault(); });
  cv.addEventListener('keydown', function (e) {
    var k = e.key;
    if (k === 'ArrowLeft') cam.yaw -= 0.08; else if (k === 'ArrowRight') cam.yaw += 0.08; else if (k === 'ArrowUp') cam.pitch = Math.min(1.35, cam.pitch + 0.06); else if (k === 'ArrowDown') cam.pitch = Math.max(0.15, cam.pitch - 0.06);
    else if (k === '+' || k === '=') cam.zoom = Math.min(4, cam.zoom * 1.15); else if (k === '-') cam.zoom = Math.max(0.6, cam.zoom / 1.15); else if (k === '0') { sel = null; showCard(null); home(); return; } else return;
    auto = false; e.preventDefault(); draw();
  });
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-layer]'); if (b) { setLayer(b.dataset.layer); return; }
    var f = e.target.closest('[data-fly]'); if (f) { fly(C.filter(function (c) { return c.key === f.dataset.fly; })[0]); return; }
    if (e.target.closest('#h3Home')) { sel = null; showCard(null); home(); }
    if (e.target.closest('#h3Spin')) { auto = !auto; e.target.closest('#h3Spin').setAttribute('aria-pressed', auto ? 'true' : 'false'); kick(); }
    if (e.target.closest('#h3Tour')) tour();
  });
  $('#h3Search').addEventListener('change', function () { var q = this.value.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); var c = C.filter(function (x) { return x.key.indexOf(q) === 0 || x.key === q; })[0]; if (c) fly(c); });
  $('#h3Counties').innerHTML = C.slice().sort(function (a, b) { return a.name.localeCompare(b.name, 'ro'); }).map(function (c) { return '<option value="' + esc(c.name) + '">'; }).join('');
  // ---------- guided tour ----------
  var touring = false;
  function tour() {
    if (touring) return; touring = true;
    var top = C.filter(function (c) { return c.v != null; }).sort(function (a, b) { return b.v - a.v; }).slice(0, 5), i = 0;
    var cap = $('#h3Caption');
    var next = function () {
      if (i >= top.length) { touring = false; cap.hidden = true; sel = null; showCard(null); home(); auto = !reduce; kick(); return; }
      var c = top[i]; fly(c, 1.7);
      cap.hidden = false; cap.textContent = (i + 1) + ' / ' + top.length + ' · ' + c.name + ': ' + c.v.toLocaleString(LOC) + ' ' + lx(L, 1, L.unit);
      i++; setTimeout(next, reduce ? 1800 : 3200);
    };
    next();
  }
  // ---------- start ----------
  new MutationObserver(draw).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  addEventListener('resize', resize);
  var q = new URLSearchParams(location.search).get('layer');
  resize();
  if (!reduce) { cam.pitch = 0.05; cam.zoom = 0.85; goal = { pitch: 0.95, zoom: 1 }; }
  setLayer(q || D.layers[0].id);
  $('#h3Status').hidden = true;
  // a link can open the map at a county: harta3d.html?county=cluj
  var qc = new URLSearchParams(location.search).get('county');
  if (qc) { var cc = C.filter(function (c) { return c.key === qc.toLowerCase(); })[0]; if (cc) setTimeout(function () { fly(cc); }, reduce ? 0 : 900); }
  window.__h3 = { counties: C.length, layer: function () { return L.id; } };
})();
