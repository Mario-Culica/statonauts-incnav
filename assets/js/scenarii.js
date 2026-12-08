/* Scenario studio: put the 18 interventions on a timeline (2027–2030) and see the score path, computed now with the app engine
   (team4-engine-v2.js on data/team4/analysis/v2/coduri_v2.json). A hypothetical scenario, not a forecast. The plan lives in the URL, so it can be shared. */
(async function () {
  'use strict';
  var $ = function (s) { return document.querySelector(s); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var LABELS = ['Add the definition of the population and the concept to every monthly file', 'Publish asylum applications for all citizenships, with standard breakdowns', 'Publish the stock of beneficiaries of international protection as open data', 'Publish the stock of pending asylum applications monthly', 'Clarify the temporary-protection stock and reconcile the differences', 'Link the data.gov.ro datasets from the IGI statistics page', 'Announce a release calendar', 'Add a methodology note and a contact', 'Add a county or region breakdown', 'Publish in TEMPO the stateless count sent to Eurostat and explain the differences', 'Keep the statistics pages reliably reachable', 'Collect and publish a disability breakdown', 'Publish first-instance decisions monthly as open data', 'Reconcile the annual asylum totals with Eurostat and publish the explanation', 'Publish all tables by sex and standard age classes', 'Publish pending applications and protection stocks by citizenship', 'Publish stateless persons by standard age classes', 'Reconcile first-instance decisions with Eurostat for 2024 and 2025'];
  var LG = window.STA_LANG || 'en';
  var SL = { ro: { today: 'azi', by: 'până în 2030', planned: 'din 18 intervenții planificate', cats: ['foarte scăzut', 'scăzut', 'ridicat', 'foarte ridicat'], copied: 'Link copiat' }, uk: { today: 'сьогодні', by: 'до 2030 року', planned: 'з 18 заходів заплановано', cats: ['дуже низька', 'низька', 'висока', 'дуже висока'], copied: 'Посилання скопійовано' } }[LG] || { today: 'today', by: 'by 2030', planned: 'of 18 interventions planned', cats: ['very low', 'low', 'high', 'very high'], copied: 'Link copied' };
  var NEW = { 11: 1 }; // the only step that needs new collection (disability)
  var YEARS = [2027, 2028, 2029, 2030];
  var C, E, base;
  try { C = await (await fetch('../data/team4/analysis/v2/coduri_v2.json')).json(); E = createTeam4EngineV2(); base = E.score(C.tari.RO); }
  catch (e) { $('#scStatus').textContent = 'The engine could not be loaded (open the site through the local server).'; return; }
  var plan = {}; // intervention index -> year
  var fromUrl = new URLSearchParams(location.search).get('plan');
  if (fromUrl) fromUrl.split(',').forEach(function (p) { var a = p.split(':'); if (a.length === 2 && LABELS[+a[0]] && YEARS.indexOf(+a[1]) >= 0) plan[+a[0]] = +a[1]; });
  else { try { plan = JSON.parse(localStorage.getItem('sta-plan') || '{}'); } catch (e) { plan = {}; } }
  var cat = function (s) { return SL.cats[s >= 75 ? 3 : s >= 50 ? 2 : s >= 25 ? 1 : 0]; };
  var path = function () {
    var out = [{ y: 'Today', s: base.score, ind: base.ind }], ids = [];
    YEARS.forEach(function (y) { Object.keys(plan).forEach(function (k) { if (plan[k] === y) ids.push(+k); }); var x = E.score(E.applyFixes(C.tari.RO, ids)); out.push({ y: y, s: x.score, ind: x.ind, n: ids.length }); });
    return out;
  };
  function cardHtml(i) {
    return '<div class="sc-card" draggable="true" data-i="' + i + '"><span class="sc-n">' + (i + 1) + '</span><span class="sc-t">' + esc(LABELS[i]) + '</span><span class="sc-meta">' + esc(E.fixes[i][0]) + ' · ' + esc(E.fixes[i][1]) + (NEW[i] ? ' · <b>new collection</b>' : '') + '</span>' +
      '<label class="sr-only" for="sc-y' + i + '">Year</label><select id="sc-y' + i + '" data-year="' + i + '"><option value="">Not planned</option>' + YEARS.map(function (y) { return '<option' + (plan[i] === y ? ' selected' : '') + '>' + y + '</option>'; }).join('') + '</select></div>';
  }
  function render() {
    var cols = [['', 'Not planned']].concat(YEARS.map(function (y) { return [y, String(y)]; }));
    $('#scBoard').innerHTML = cols.map(function (c) {
      var ids = LABELS.map(function (_, i) { return i; }).filter(function (i) { return c[0] === '' ? !plan[i] : plan[i] === c[0]; });
      return '<section class="sc-col" data-col="' + c[0] + '"><h2 class="sc-colh">' + c[1] + ' <small>' + ids.length + '</small></h2><div class="sc-drop">' + ids.map(cardHtml).join('') + '</div></section>';
    }).join('');
    var P = path();
    // chart
    var W = 640, H = 240, pad = 34, x = function (i) { return pad + i * (W - 2 * pad) / (P.length - 1); }, y = function (s) { return H - pad - s * (H - 2 * pad) / 100; };
    var bands = [[0, 25, 'very low'], [25, 50, 'low'], [50, 75, 'high'], [75, 100, 'very high']];
    var line = P.map(function (p, i) { return (i ? 'L' : 'M') + x(i).toFixed(1) + ',' + y(p.s).toFixed(1); }).join('');
    $('#scChart').innerHTML = '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Score path: ' + P.map(function (p) { return p.y + ' ' + p.s.toFixed(1); }).join(', ') + '">' +
      bands.map(function (b, i) { return '<rect x="' + pad + '" y="' + y(b[1]) + '" width="' + (W - 2 * pad) + '" height="' + (y(b[0]) - y(b[1])) + '" class="sc-band b' + i + '"/><text x="' + (W - pad - 4) + '" y="' + (y(b[1]) + 13) + '" class="sc-bl" text-anchor="end">' + b[2] + '</text>'; }).join('') +
      '<path d="' + line + '" class="sc-line"/>' +
      P.map(function (p, i) { return '<circle cx="' + x(i) + '" cy="' + y(p.s) + '" r="6" class="sc-dot"/><text x="' + x(i) + '" y="' + (y(p.s) - 12) + '" text-anchor="middle" class="sc-v">' + p.s.toFixed(1) + '</text><text x="' + x(i) + '" y="' + (H - 10) + '" text-anchor="middle" class="sc-x">' + p.y + '</text>'; }).join('') + '</svg>';
    var last = P[P.length - 1];
    $('#scSum').innerHTML = '<div><b>' + base.score.toFixed(1) + '</b><span>' + SL.today + ' · ' + cat(base.score) + '</span></div><div class="arrow" aria-hidden="true">→</div><div><b>' + last.s.toFixed(1) + '</b><span>' + SL.by + ' · ' + cat(last.s) + '</span></div><div><b>' + (last.n || 0) + '</b><span>' + SL.planned + '</span></div>';
    localStorage.setItem('sta-plan', JSON.stringify(plan));
    var u = new URL(location.href), enc = Object.keys(plan).map(function (k) { return k + ':' + plan[k]; }).join(',');
    if (enc) u.searchParams.set('plan', enc); else u.searchParams.delete('plan'); history.replaceState(null, '', u.href);
    window.__scenario = { path: P.map(function (p) { return +p.s.toFixed(1); }) };
  }
  // interaction: selects, drag and drop, presets
  document.addEventListener('change', function (e) { var s = e.target.closest('[data-year]'); if (!s) return; var i = +s.dataset.year; if (s.value) plan[i] = +s.value; else delete plan[i]; render(); var n = document.getElementById('sc-y' + i); if (n) n.focus(); });
  var dragI = null;
  document.addEventListener('dragstart', function (e) { var c = e.target.closest && e.target.closest('.sc-card'); if (!c) return; dragI = +c.dataset.i; e.dataTransfer.effectAllowed = 'move'; c.classList.add('dragging'); });
  document.addEventListener('dragend', function () { dragI = null; document.querySelectorAll('.dragging,.over').forEach(function (x) { x.classList.remove('dragging', 'over'); }); });
  document.addEventListener('dragover', function (e) { var col = e.target.closest && e.target.closest('.sc-col'); if (col && dragI != null) { e.preventDefault(); document.querySelectorAll('.sc-col.over').forEach(function (x) { if (x !== col) x.classList.remove('over'); }); col.classList.add('over'); } });
  document.addEventListener('drop', function (e) { var col = e.target.closest && e.target.closest('.sc-col'); if (!col || dragI == null) return; e.preventDefault(); var y = col.dataset.col; if (y) plan[dragI] = +y; else delete plan[dragI]; dragI = null; render(); });
  var presets = {
    proposals: function () { plan = {}; for (var i = 0; i < 18; i++) plan[i] = i < 12 ? 2027 : i < 14 ? 2028 : 2029; },
    publish: function () { plan = {}; for (var i = 0; i < 18; i++) if (!NEW[i]) plan[i] = 2027; },
    slow: function () { plan = {}; for (var i = 0; i < 18; i++) plan[i] = YEARS[i % 4]; },
    clear: function () { plan = {}; }
  };
  document.addEventListener('click', function (e) {
    var p = e.target.closest('[data-preset]'); if (p) { presets[p.dataset.preset](); render(); return; }
    if (e.target.closest('#scShare')) { var u = location.href; (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(function () { var b = $('#scShare'), o = b.textContent; b.textContent = SL.copied; setTimeout(function () { b.textContent = o; }, 1500); }, function () { window.prompt('Copy:', u); }); }
    if (e.target.closest('#scCompare')) { location.href = 'compara.html?c=RO,PLAN'; }
  });
  $('#scStatus').hidden = true;
  render();
})();
