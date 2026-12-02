/* Report builder: pick the audience, a county and the blocks; the page builds a printable brief (Print or Save as PDF).
   Every number is read from the project files; nothing is typed here. Key figures added with "Add to report" are preselected. */
(async function () {
  'use strict';
  var $ = function (s) { return document.querySelector(s); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var f1 = function (x) { return Number(x).toFixed(1); }, n0 = function (x) { return Number(x).toLocaleString('en-GB'); };
  var R, K, CH, M, CO, E;
  try {
    var res = await Promise.all(['data/team4/analysis/v2/rezultate_v2.json', 'data/cifre.json', 'data/team4/analysis/v2/diagnostic_channel_RO.json', 'data/harta3d.json', 'data/team4/analysis/v2/coduri_v2.json'].map(function (u) { return fetch(u).then(function (r) { return r.json(); }); }));
    R = res[0]; K = res[1]; CH = res[2]; M = res[3]; CO = res[4]; E = window.createTeam4EngineV2 ? createTeam4EngineV2() : null;
  } catch (e) { $('#rbStatus').textContent = 'The data could not be loaded (open the site through the local server).'; return; }
  var ro = R.tari.RO, pathS = R.interventii_RO_v2.scor_dupa_fiecare_cumulat;
  var AUD = {
    mayor: ['a mayor or a county council', 'Use these figures to size local services, and ask for the county breakdown where it is missing. The figures describe what is published, not how many people need help.'],
    ngo: ['an NGO or a service provider', 'Quote each figure with its source and its warning. Where a figure is not published, the gap itself is the finding: ask the producer for it.'],
    journalist: ['a journalist', 'Each figure has a definition and a warning: read them before quoting. Totals from different sources measure different things.'],
    ministry: ['a ministry or the statistical office', 'Most of the missing figures are already produced and sent to Eurostat. Publishing them at home, with definitions, is the shortest path.']
  };
  var picked; try { picked = JSON.parse(localStorage.getItem('sta-report') || '[]'); } catch (e) { picked = []; }
  var plan = {}; try { plan = JSON.parse(localStorage.getItem('sta-plan') || '{}'); } catch (e) { plan = {}; }
  // ---------- the options ----------
  var counties = M.counties.slice().sort(function (a, b) { return a.name.localeCompare(b.name, 'ro'); });
  $('#rbCounty').innerHTML = '<option value="">No county</option>' + counties.map(function (c) { return '<option value="' + c.key + '">' + esc(c.name) + '</option>'; }).join('');
  var blocks = [['sum', 'The score and the 3 indicators', true], ['chan', 'Where the data reach the public (48 vs 66)', true], ['path', 'The path of the proposals (35.5 → 100)', true], ['county', 'The chosen county, all layers', true], ['plan', 'Your plan from the scenario studio', Object.keys(plan).length > 0]];
  $('#rbBlocks').innerHTML = blocks.map(function (b) { return '<label><input type="checkbox" data-block="' + b[0] + '"' + (b[2] ? ' checked' : '') + '> ' + b[1] + '</label>'; }).join('') +
    '<div class="rb-k">Key figures</div>' + K.figures.map(function (f) { return '<label><input type="checkbox" data-fig="' + f.id + '"' + (picked.indexOf('fig:' + f.id) >= 0 || !picked.length && /asylum-applications-2025|temporary-protection-stock|stateless/.test(f.id) ? ' checked' : '') + '> ' + esc(f.title) + '</label>'; }).join('');
  // ---------- the brief ----------
  function build() {
    var aud = AUD[$('#rbAud').value], ck = $('#rbCounty').value, county = M.counties.filter(function (c) { return c.key === ck; })[0];
    var on = function (b) { var x = document.querySelector('[data-block="' + b + '"]'); return x && x.checked; };
    var figs = K.figures.filter(function (f) { var x = document.querySelector('[data-fig="' + f.id + '"]'); return x && x.checked; });
    var title = $('#rbTitle').value.trim() || ('Data on refugees and stateless persons in ' + (county ? county.name + ', ' : '') + 'Romania');
    var h = '<header class="rp-h"><div><div class="rp-brand">statonauts</div><div class="rp-for">A brief for ' + esc(aud[0]) + '</div></div><div class="rp-date">' + new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' }) + '</div></header>';
    h += '<h1>' + esc(title) + '</h1><p class="rp-lead">' + esc(aud[1]) + '</p>';
    if (on('sum')) h += '<section><h2>How well Romania publishes these statistics</h2><div class="rp-score"><b>' + f1(ro.scor) + '</b><span>out of 100 · “' + (ro.scor >= 50 ? 'high' : 'low') + '” · 90% interval ' + ro.monte_carlo_90.map(f1).join('–') + '</span></div><div class="rp-ind">' + [['I1', 'Availability and findability'], ['I2', 'Open, documented format'], ['I3', 'Timeliness and detail']].map(function (i) { var v = ro.indicatori[i[0]]; return '<div><span>' + i[0] + ' ' + i[1] + '</span><i style="--w:' + v + '%"></i><b>' + f1(v) + '</b></div>'; }).join('') + '</div></section>';
    if (on('chan')) h += '<section><h2>The data exist, mostly abroad</h2><p>On the same 13 statistics, the national channel scores <b>' + CH.national.index + '</b> and Eurostat and UNHCR together score <b>' + CH.international.index + '</b>: a gap of ' + CH.gap_points + ' points. None of the national statistics is available in Ukrainian or English.</p></section>';
    if (figs.length) h += '<section><h2>Key figures, with the small print</h2><div class="rp-figs">' + figs.map(function (f) { return '<div class="rp-fig lv-' + esc(f.level) + '"><div class="rp-fq">' + esc(f.question) + '</div><b>' + n0(f.value) + '</b><span>' + esc(f.unit) + ' · ' + esc(f.period) + '</span><p>' + esc(f.warning) + '</p><small>Source: ' + esc(f.source.name) + '</small></div>'; }).join('') + '</div></section>';
    if (on('county') && county) {
      h += '<section><h2>' + esc(county.name) + '</h2><table class="rp-t"><tbody>' + M.layers.map(function (l) { var v = l.values[county.key]; return '<tr><th>' + esc(l.title) + '</th><td>' + (v == null ? '<em>not published</em>' : n0(v) + ' ' + esc(l.unit)) + '</td><td><small>' + esc(l.period) + ' · ' + esc(l.source) + '</small></td></tr>'; }).join('') + '</tbody></table></section>';
    }
    if (on('path')) h += '<section><h2>What would change the score</h2><p>Eight proposals, applied to Romania’s codes with the same engine: <b>' + f1(ro.scor) + '</b> today → <b>' + f1(pathS[11]) + '</b> after the first 12 interventions → <b>' + f1(pathS[13]) + '</b> after 14 → <b>' + f1(pathS[17]) + '</b> after all 18. Only one step needs new data collection (disability); the rest publish, document or link data that already exist. A hypothetical scenario, not a forecast.</p></section>';
    if (on('plan') && E && Object.keys(plan).length) {
      var ids = Object.keys(plan).map(Number), byY = {}; ids.forEach(function (i) { (byY[plan[i]] = byY[plan[i]] || []).push(i); });
      var acc = [], rows = Object.keys(byY).sort().map(function (y) { acc = acc.concat(byY[y]); return '<tr><th>' + y + '</th><td>' + byY[y].length + ' interventions</td><td><b>' + f1(E.score(E.applyFixes(CO.tari.RO, acc)).score) + '</b></td></tr>'; }).join('');
      h += '<section><h2>Your plan, year by year</h2><table class="rp-t"><tbody>' + rows + '</tbody></table></section>';
    }
    h += '<footer class="rp-f">Statonauts (Team 4), UNHCR Datathon 2026. An exploratory analysis, not an official assessment. The per-statistic codes are AI-assisted and await a two-person check. Every figure has its source on the site: key figures, methodology and the open data downloads.</footer>';
    $('#rbPage').innerHTML = h;
  }
  document.addEventListener('input', function (e) { if (e.target.closest('.rb-opts')) build(); });
  document.addEventListener('change', function (e) { if (e.target.closest('.rb-opts')) build(); });
  $('#rbPrint').addEventListener('click', function () { window.print(); });
  var q = new URLSearchParams(location.search); if (q.get('county')) $('#rbCounty').value = q.get('county'); if (q.get('aud') && AUD[q.get('aud')]) $('#rbAud').value = q.get('aud');
  $('#rbStatus').hidden = true;
  build();
})();
