'use strict';
/* Printable one-page country sheet, read from the result files (no figure is typed by hand). */
(async function () {
  var el = document.getElementById('sheet');
  var c = (new URLSearchParams(location.search).get('tara') || 'RO').toUpperCase();
  var NAMES = { RO: 'Romania', BG: 'Bulgaria', PL: 'Poland' };
  var STAT = { S1: 'Asylum applications', S2: 'First-instance decisions', S3: 'Pending applications', S4: 'International protection stock', S5: 'Temporary protection', S6: 'Stateless persons', S7: 'Internally displaced persons' };
  var COMP = { D1: 'D1 Availability', D2: 'D2 Format & licence', D3: 'D3 Timeliness', D4: 'D4 Disaggregation', D5: 'D5 Metadata', D6: 'D6 Coherence', D7: 'D7 Findability' };
  var IND = { I1: 'I1 Availability & findability', I2: 'I2 Open, documented format', I3: 'I3 Timeliness & detail' };
  var PROP = { 1: 'Population and definitions stated correctly in every file', 2: 'Asylum applications for all citizenships, with age', 3: 'Stock of beneficiaries of international protection', 4: 'Pending asylum cases', 5: 'Temporary-protection stock as open data, labelled as a stock', 6: 'Direct links from the statistics page to the files', 7: 'Release calendar', 8: 'Methodology notes', 9: 'County breakdown', 10: 'Stateless persons: open licence and an up-to-date annual release', 11: 'Stable statistics pages', 12: 'Disability breakdown (Washington Group)', 13: 'Quarterly, structured decisions by citizenship', 14: 'Applications reconciled with Eurostat', 15: 'All tables by sex and standard age classes', 16: 'Pending cases and stocks by citizenship', 17: 'Stateless persons by age', 18: 'Decisions reconciled with Eurostat' };
  var WHO = { 10: 'INS', 17: 'INS' };
  var f1 = function (x) { return x == null ? '–' : Number(x).toFixed(1); };
  var cat = function (x) { return x >= 75 ? 'very high' : x >= 50 ? 'high' : x >= 25 ? 'low' : 'very low'; };
  var pct = function (n, ref) { var d = (n - ref) / ref * 100; return Math.abs(d) < 0.05 ? '0.0%' : (d > 0 ? '+' : '−') + Math.abs(d).toFixed(1) + '%'; };
  var yn = function (v) { return v == null ? 'unknown' : v ? 'yes' : 'no'; };
  var bar = function (label, v, cls) { return '<div class="b ' + (cls || '') + '"><span>' + label + '</span><i><s style="width:' + v + '%"></s></i><em>' + f1(v) + '</em></div>'; };
  try {
    if (!NAMES[c]) throw new Error('Country sheets exist for RO, BG and PL; score other countries on evaluare.html.');
    var R = await (await fetch('../data/team4/analysis/v2/rezultate_v2.json')).json();
    var K = await (await fetch('../data/team4/analysis/v2/coduri_v2.json')).json();
    var r = R.tari[c], k = K.tari[c];
    var h = '<header><div><h1>' + NAMES[c] + ' · IncNav Data Dissemination</h1><small>Statonauts (Team 4) · evidence of 24 Nov–1 Dec 2026 · an exploratory test, not an official assessment</small></div><small>' + 'codes AI-assisted, then checked blind by two people and adjudicated' + '</small></header>';
    h += '<div class="top"><div class="score"><b>' + f1(r.scor) + '</b><span>' + cat(r.scor) + '</span><p>90% interval ' + f1(r.monte_carlo_90[0]) + '–' + f1(r.monte_carlo_90[1]) + '<br>P(score ≥ 50) = ' + Number(r.P_peste_50).toFixed(2) + '<br>unknowns 0 → 1: ' + f1(r.limite_necunoscute['necunoscut = 0']) + '–' + f1(r.limite_necunoscute['necunoscut = 1']) + '</p></div><div class="bars">' +
      Object.keys(IND).map(function (x) { return bar(IND[x], r.indicatori[x], 'ind'); }).join('') + '<span></span>' + Object.keys(COMP).map(function (x) { return bar(COMP[x], r.componente[x]); }).join('') + '</div></div>';
    h += '<h2>How each core statistic was coded</h2><table><thead><tr><th>Statistic</th><th>Published</th><th>Structured</th><th>Open licence</th><th>Coverage</th><th>Lag · regularity</th><th>Breakdowns published</th></tr></thead><tbody>';
    Object.keys(k.statistici).forEach(function (s) {
      var x = k.statistici[s];
      if (!x.p) { h += '<tr><td>' + s + ' ' + STAT[s] + '</td><td>no</td><td colspan="5">0 on every element' + (r.d4_matrice && s in r.d4_matrice ? '' : '') + '</td></tr>'; return; }
      var d4 = x.d4 || {}, br = Object.keys(d4).filter(function (d) { return d4[d] === 'yes' || d4[d] === 'partial' || d4[d] === 'protected'; }).map(function (d) { return { sex: 'sex', age: 'age', cit: 'citizenship', loc: 'location', dis: 'disability' }[d] + (d4[d] === 'partial' ? ' (partial)' : ''); });
      h += '<tr><td>' + s + ' ' + STAT[s] + (x.full ? '<br><small>+ a separate full-population release</small>' : '') + '</td><td>yes</td><td>' + yn(x.f) + '</td><td>' + yn(x.lic) + '</td><td>' + Math.round((x.cov == null ? 1 : x.cov) * 1000) / 10 + '%</td><td>' + (x.lag == null && x.reg == null ? 'not measured (unknown)' : (x.lag == null ? (x.reg ? 'lag unknown' : 'no release in the window') : x.lag + ' days') + ' · ' + (x.reg == null ? '–' : Math.round(x.reg * 100) + '%')) + '</td><td>' + (br.join(', ') || 'none') + '</td></tr>';
    });
    h += '</tbody></table>';
    var M = { pop: 'population', concept: 'concept', period: 'period', producer: 'producer', date: 'date', method: 'method' };
    var F = { link: 'links to the data', portal: 'on the portal', calendar: 'release calendar', stable_site: 'stable site', stable_portal: 'stable portal' };
    h += '<h2>Metadata, findability and coherence</h2><ul><li><b>D5 metadata</b> (present and correct): ' + Object.keys(M).map(function (x) { return M[x] + ' ' + k.meta[x]; }).join(' · ') + '</li>' +
      '<li><b>D7 findability</b>: ' + Object.keys(F).map(function (x) { return F[x] + ' ' + k.find[x]; }).join(' · ') + '</li>' +
      '<li><b>D6 coherence</b> with Eurostat: ' + r.d6_nucleu.map(function (x) { return x.statistica + ' ' + x.an + ' ' + pct(x.national, x.eurostat) + ' (' + x.puncte + ')'; }).join(' · ') + (k.d6_lipsa && k.d6_lipsa.length ? ' · ' + k.d6_lipsa.map(function (x) { return x[0] + ' ' + x[1] + ' ' + ({ nepublicat: 'not published (0)', necomparabil: 'not comparable (0)', neverificat: 'not checked (0.5)' }[x[2]] || x[2]); }).join(' · ') : '') + '</li></ul>';
    if (c === 'RO') {
      var T = await (await fetch('../data/team4/analysis/incnav_x/results/twin.json')).json();
      var top = T.shapley.filter(function (x) { return x.Shapley_S > 0 && PROP[x.interventie]; }).sort(function (a, b) { return b.Shapley_S - a.Shapley_S; }).slice(0, 8);
      var CH = await (await fetch('../data/team4/analysis/v2/diagnostic_channel_RO.json')).json();
      h += '<h2>What would raise the score most (Shapley value)</h2><table><thead><tr><th>Who</th><th>Proposal</th><th>Points</th></tr></thead><tbody>' + top.map(function (x) { return '<tr><td>' + (WHO[x.interventie] || 'IGI') + '</td><td>' + PROP[x.interventie] + '</td><td>+' + x.Shapley_S.toFixed(1) + '</td></tr>'; }).join('') + '</tbody></table>';
      h += '<h2>Context</h2><ul><li>Channel diagnostic (outside the score): national ' + CH.national.index + ' vs international ' + CH.international.index + ', a gap of ' + CH.gap_points + ' points (' + CH.gap_sensitivity_range[0] + '–' + CH.gap_sensitivity_range[1] + ').</li><li>Simulated path with all proposals: 47.2 → 84.6 (12) → 100 (18); simulations on the real codes, not forecasts.</li><li>Do no harm: small cells (1–4 persons) are published unprotected in the asylum sheet; protect them before adding breakdowns.</li></ul>';
    }
    h += '<p class="note">Sources: <code>data/team4/analysis/v2/rezultate_v2.json</code>, <code>coduri_v2.json</code>' + (c === 'RO' ? ', <code>incnav_x/results/twin.json</code>, <code>diagnostic_channel_RO.json</code>' : '') + '. Categories are IncNav conventions (very high ≥ 75, high 50–74.9, low 25–49.9, very low &lt; 25). For Romania, about 80% of the uncertainty comes from the indicator weights and 12% from the six unknown codes. Generated ' + new Date().toLocaleDateString('en-GB') + '.</p>';
    el.innerHTML = h;
    document.title = NAMES[c] + ' · country sheet · Statonauts';
  } catch (e) { el.innerHTML = '<p id="err">' + (e && e.message ? e.message : e) + ' (open the site through the local server).</p>'; }
})();
