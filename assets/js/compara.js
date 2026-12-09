/* Comparator: any two or three of Romania, Bulgaria, Poland and scenarios for Romania (the first 12 proposals, all 18, or your own plan
   from the scenario studio), side by side: score, the 3 indicators and the 7 components. Computed now with the app engine. The choice is in the URL. */
(async function () {
  'use strict';
  var $ = function (s) { return document.querySelector(s); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var C, E;
  try { C = await (await fetch('../data/team4/analysis/v2/coduri_v2.json')).json(); E = createTeam4EngineV2(); }
  catch (e) { $('#cmStatus').textContent = 'The engine could not be loaded (open the site through the local server).'; return; }
  var LG = window.STA_LANG || 'en';
  var CL = { ro: { r12: 'România + primele 12 propuneri', r18: 'România + toate cele 18 propuneri', plan: function (n) { return 'România + planul tău (' + n + ' intervenții)'; }, copied: 'Link copiat' }, uk: { r12: 'Румунія + перші 12 пропозицій', r18: 'Румунія + усі 18 пропозицій', plan: function (n) { return 'Румунія + ваш план (' + n + ' заходів)'; }, copied: 'Посилання скопійовано' } }[LG] || { r12: 'Romania + first 12 proposals', r18: 'Romania + all 18 proposals', plan: function (n) { return 'Romania + your plan (' + n + ' interventions)'; }, copied: 'Link copied' };
  var plan = {}; try { plan = JSON.parse(localStorage.getItem('sta-plan') || '{}'); } catch (e) { plan = {}; }
  var planIds = Object.keys(plan).map(Number);
  var all = function (n) { var a = []; for (var i = 0; i < n; i++) a.push(i); return a; };
  var S = function (T) { var x = E.score(T); return { score: x.score, groups: x.groups, ind: x.ind }; };
  var OPTS = [
    { id: 'RO', name: 'Romania', kind: 'country', r: S(C.tari.RO) },
    { id: 'BG', name: 'Bulgaria', kind: 'country', note: 'AI-assisted codes, checked by two people', r: S(C.tari.BG) },
    { id: 'PL', name: 'Poland', kind: 'country', note: 'AI-assisted codes, checked by two people', r: S(C.tari.PL) },
    { id: 'RO12', name: CL.r12, kind: 'scenario', r: S(E.applyFixes(C.tari.RO, all(12))) },
    { id: 'RO18', name: CL.r18, kind: 'scenario', r: S(E.applyFixes(C.tari.RO, all(18))) }
  ];
  if (planIds.length) OPTS.push({ id: 'PLAN', name: CL.plan(planIds.length), kind: 'scenario', r: S(E.applyFixes(C.tari.RO, planIds)) });
  var COL = ['#b45e3d', '#0b6f60', '#526fba'];
  var COMP = [['D1', 'Availability'], ['D7', 'Findability'], ['D2', 'Format and licence'], ['D5', 'Metadata'], ['D6', 'Coherence'], ['D3', 'Timeliness'], ['D4', 'Disaggregation']];
  var IND = [['I1', 'Availability and findability'], ['I2', 'Open, documented format'], ['I3', 'Timeliness and detail']];
  var q = (new URLSearchParams(location.search).get('c') || 'RO,BG,PL').split(',').filter(function (id) { return OPTS.some(function (o) { return o.id === id; }); });
  var chosen = q.length ? q.slice(0, 3) : ['RO', 'BG', 'PL'];
  var f1 = function (x) { return Number(x).toFixed(1); };
  function render() {
    $('#cmPick').innerHTML = OPTS.map(function (o) { var on = chosen.indexOf(o.id); return '<button type="button" data-pick="' + o.id + '" aria-pressed="' + (on >= 0) + '"' + (on >= 0 ? ' style="--c:' + COL[on] + '"' : '') + '><i aria-hidden="true"></i>' + esc(o.name) + (o.kind === 'scenario' ? ' <small>scenario</small>' : '') + '</button>'; }).join('');
    var sel = chosen.map(function (id) { return OPTS.filter(function (o) { return o.id === id; })[0]; });
    // headline cards
    $('#cmCards').innerHTML = sel.map(function (o, i) { return '<article class="cm-card" style="--c:' + COL[i] + '"><div class="cm-k">' + (o.kind === 'scenario' ? 'Scenario' : 'Country') + '</div><h2 class="cm-name">' + esc(o.name) + '</h2><div class="cm-s">' + f1(o.r.score) + '<small>/100</small></div>' + (o.note ? '<p>' + esc(o.note) + '</p>' : '') + '</article>'; }).join('');
    // radar
    var R = 150, cx = 200, cy = 185, n = COMP.length;
    var pt = function (k, v) { var a = -Math.PI / 2 + k * 2 * Math.PI / n, r = R * v / 100; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; };
    var grid = [25, 50, 75, 100].map(function (g) { return '<polygon class="cm-grid" points="' + COMP.map(function (_, k) { return pt(k, g).join(','); }).join(' ') + '"/>'; }).join('');
    var axes = COMP.map(function (c, k) { var e = pt(k, 100), l = pt(k, 118); return '<line class="cm-axis" x1="' + cx + '" y1="' + cy + '" x2="' + e[0] + '" y2="' + e[1] + '"/><text x="' + l[0] + '" y="' + (l[1] + 4) + '" text-anchor="middle" class="cm-lab">' + c[0] + ' ' + c[1] + '</text>'; }).join('');
    var polys = sel.map(function (o, i) { return '<polygon class="cm-poly" style="--c:' + COL[i] + '" points="' + COMP.map(function (c, k) { return pt(k, o.r.ind[c[0]]).join(','); }).join(' ') + '"/>'; }).join('');
    $('#cmRadar').innerHTML = '<svg viewBox="0 0 400 380" role="img" aria-label="Radar of the 7 components">' + grid + axes + polys + '</svg>';
    // indicator bars
    $('#cmBars').innerHTML = IND.map(function (c) { return '<div class="cm-row"><div class="cm-rl"><b>' + c[0] + '</b> ' + c[1] + '</div>' + sel.map(function (o, i) { var v = o.r.groups[c[0]]; return '<div class="cm-bar" style="--c:' + COL[i] + ';--w:' + v + '%"><i></i><span>' + f1(v) + '</span></div>'; }).join('') + '</div>'; }).join('');
    // table of components with differences against the first choice
    $('#cmTable').innerHTML = '<thead><tr><th>Component</th>' + sel.map(function (o, i) { return '<th style="--c:' + COL[i] + '"><i></i>' + esc(o.name) + '</th>'; }).join('') + '</tr></thead><tbody>' +
      [['Score', null]].concat(COMP).map(function (c) { return '<tr><th scope="row">' + (c[1] ? c[0] + ' ' + c[1] : '<b>Score</b>') + '</th>' + sel.map(function (o, i) { var v = c[1] ? o.r.ind[c[0]] : o.r.score, b = c[1] ? sel[0].r.ind[c[0]] : sel[0].r.score, d = v - b; return '<td>' + f1(v) + (i && Math.abs(d) >= 0.05 ? ' <small class="' + (d > 0 ? 'up' : 'down') + '">' + (d > 0 ? '+' : '') + f1(d) + '</small>' : '') + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody>';
    var u = new URL(location.href); u.searchParams.set('c', chosen.join(',')); history.replaceState(null, '', u.href);
    window.__compare = sel.map(function (o) { return [o.id, +f1(o.r.score)]; });
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-pick]'); if (b) { var id = b.dataset.pick, i = chosen.indexOf(id); if (i >= 0) { if (chosen.length > 2) chosen.splice(i, 1); } else { if (chosen.length >= 3) chosen.pop(); chosen.push(id); } render(); return; }
    if (e.target.closest('#cmShare')) { var u = location.href; (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(function () { var x = $('#cmShare'), o = x.textContent; x.textContent = CL.copied; setTimeout(function () { x.textContent = o; }, 1500); }, function () { window.prompt('Copy:', u); }); }
  });
  $('#cmStatus').hidden = true;
  render();
})();
