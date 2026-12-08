/* Information loss and privacy: draws A (levels), B (forms of publication) and C (the privacy-utility frontier)
   from data/team4/analysis/informatie/rezultate_informatie.json. Nothing is typed here. */
(async function () {
  'use strict';
  var $ = function (s) { return document.querySelector(s); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var R;
  try { R = await (await fetch('../data/team4/analysis/informatie/rezultate_informatie.json')).json(); }
  catch (e) { $('#ifStatus').textContent = 'The results could not be loaded (open the site through the local server).'; return; }
  $('#ifStatus').hidden = true;
  var A = R.A_levels, B = R.B_information_loss, C = R.C_privacy_utility;
  var f1 = function (x) { return Number(x).toFixed(1); };
  // ---------- headline numbers ----------
  var smallP = B.people_in_cells_of_1_to_4_pct.median, oneWay = B.structure[2].kept_pct.median, r5 = B.rounding[0].kept_pct.median;
  var supp5 = B.suppression[1].kept_pct.median, l1 = A.kept_pct['L1 published nationally'];
  $('#ifKey').innerHTML = [
    [f1(l1) + '%', 'of the information produced about 2025 asylum applicants is published in Romania (S1)'],
    [f1(smallP) + '%', 'of applicants sit in cells of 1 to 4 people in the full table'],
    [f1(supp5) + '%', 'of the information is kept by suppressing cells below 5, against ' + f1(r5) + '% by rounding to 5'],
    [f1(oneWay) + '%', 'is kept by one-way tables instead of the cross table']
  ].map(function (k) { return '<div><b>' + k[0] + '</b><span>' + esc(k[1]) + '</span></div>'; }).join('');
  // ---------- A: the chain ----------
  var H0 = A.levels[0].bits;
  $('#ifChain').innerHTML = A.levels.map(function (l, i) {
    var w = 100 * l.bits / H0;
    return '<div class="if-step"><div class="if-lab"><b>' + esc(l.level) + '</b><span>' + esc(l.basis) + '</span></div><div class="if-bar"><i style="width:' + Math.max(0.6, w) + '%"></i></div><div class="if-val"><b>' + l.bits.toFixed(2) + '</b> bits<small>' + f1(w) + '%</small></div></div>';
  }).join('') + '<p class="if-mis"><b>Misreading.</b> ' + esc(A.misreading.note) + ' Divergence: ' + A.misreading.JS_bits_sex_age_month.toFixed(2) + ' bits.</p>';
  $('#ifProduced').innerHTML = A.produced_not_published.map(function (p) { return '<li><b>' + esc(p.statistic) + '</b>: produced (independent evidence: ' + esc(p.evidence) + '), not published in Romania, so nothing reaches level 1.</li>'; }).join('');
  // ---------- B: forms of publication ----------
  var rows = [];
  rows.push(['Structure', null]);
  B.structure.forEach(function (s) { rows.push([s.structure, s.kept_pct]); });
  rows.push(['Rounding (people moved to 0)', null]);
  B.rounding.forEach(function (r) { rows.push(['round to ' + r.base + ' (' + f1(r.people_in_cells_rounded_to_0_pct.median) + '% of people shown as 0)', r.kept_pct]); });
  rows.push(['Grouping citizenships', null]);
  B.citizenship_detail.forEach(function (r) { rows.push([r.top === 1 ? 'only the largest citizenship, the rest as other' : 'top ' + r.top + ' citizenships, the rest as other', r.kept_pct]); });
  rows.push(['Suppressing small cells (protection, not a gap)', null]);
  B.suppression.forEach(function (r) { rows.push(['suppress cells below ' + r.threshold + ' (' + f1(r.people_in_suppressed_cells_pct.median) + '% of people in them)', r.kept_pct, 'prot']); });
  $('#ifForms').innerHTML = rows.map(function (r) {
    if (!r[1]) return '<div class="if-h">' + esc(r[0]) + '</div>';
    var m = r[1].median, lo = r[1].MC90[0], hi = r[1].MC90[1];
    return '<div class="if-row' + (r[2] ? ' prot' : '') + '"><span class="l">' + esc(r[0]) + '</span><span class="b"><i style="width:' + m + '%"></i><em style="left:' + lo + '%;width:' + Math.max(0.4, hi - lo) + '%"></em></span><span class="v">' + f1(m) + '%</span></div>';
  }).join('');
  var dl = B.delay.lags;
  $('#ifDelay').innerHTML = dl.map(function (d) { return '<div class="if-row"><span class="l">' + d.lag_months + ' month' + (d.lag_months > 1 ? 's' : '') + ' late (ρ ' + d.rho.toFixed(2) + ')</span><span class="b"><i style="width:' + d.kept_vs_1_month_pct + '%"></i></span><span class="v">' + f1(d.kept_vs_1_month_pct) + '%</span></div>'; }).join('');
  $('#ifTC').textContent = B.total_correlation_bits.median.toFixed(2);
  $('#ifH').textContent = B.H_full_bits.median.toFixed(2);
  // ---------- C: the frontier ----------
  var W = 720, Hh = 440, L = 60, Rr = 20, T = 48, Bb = 50;
  var umin = Math.min.apply(null, C.policies.map(function (p) { return p.utility; })), pmin = Math.min.apply(null, C.policies.map(function (p) { return p.protection; }));
  var u0 = Math.max(0, Math.floor(umin * 10) / 10), p0 = Math.max(0, Math.floor(pmin * 10) / 10);
  var X = function (p) { return L + (p - p0) / (1 - p0) * (W - L - Rr); }, Y = function (u) { return Hh - Bb - (u - u0) / (1 - u0) * (Hh - T - Bb); };
  var svg = '<svg viewBox="0 0 ' + W + ' ' + Hh + '" class="if-svg" role="img" aria-label="Privacy-utility frontier: ' + C.policies.length + ' publishing policies">';
  for (var g = 0; g <= 5; g++) { var pv = p0 + (1 - p0) * g / 5, uv = u0 + (1 - u0) * g / 5; svg += '<line class="g" x1="' + L + '" x2="' + (W - Rr) + '" y1="' + Y(uv) + '" y2="' + Y(uv) + '"/><text class="ax" x="' + (L - 8) + '" y="' + (Y(uv) + 4) + '" text-anchor="end">' + Math.round(100 * uv) + '%</text><text class="ax" x="' + X(pv) + '" y="' + (Hh - Bb + 18) + '" text-anchor="middle">' + Math.round(100 * pv) + '%</text>'; }
  svg += '<text class="axt" x="' + (W - Rr) + '" y="' + (Hh - 8) + '" text-anchor="end">Protection: people not in a small published cell →</text><text class="axt" x="' + L + '" y="12">↑ Utility: information kept</text>';
  var fr = C.pareto.slice().sort(function (a, b) { return a.protection - b.protection; });
  svg += '<path class="fr" d="' + fr.map(function (p, i) { return (i ? 'L' : 'M') + X(p.protection) + ',' + Y(p.utility); }).join('') + '"/>';
  C.policies.forEach(function (p, i) {
    var onF = C.pareto.some(function (q) { return q.utility === p.utility && q.protection === p.protection; });
    svg += '<circle class="pt' + (onF ? ' on' : '') + (p.structure === 'one-way' ? ' ow' : '') + '" data-i="' + i + '" cx="' + X(p.protection) + '" cy="' + Y(p.utility) + '" r="' + (onF ? 7 : 4.5) + '" tabindex="0"><title>' + esc(desc(p)) + '</title></circle>';
  });
  var refs = C.reference_points, ri = 0;
  Object.keys(refs).forEach(function (k) { var p = refs[k]; ri++; svg += '<text class="ref" x="' + (X(p.protection) + (p.protection > 0.9 ? -14 : 14)) + '" y="' + (Y(p.utility) + (p.utility > 0.95 ? -14 : 5)) + '" text-anchor="' + (p.protection > 0.9 ? 'end' : 'start') + '">' + esc(k.split(' (')[0]) + '</text>'; });
  svg += '</svg>';
  $('#ifFrontier').innerHTML = svg;
  function desc(p) { return 'round to ' + p.rounding + ', suppress below ' + (p.suppress_below || '–') + ', ' + p.citizenships + ' citizenships, ' + p.structure + ' table · utility ' + f1(100 * p.utility) + '% · protection ' + f1(100 * p.protection) + '%'; }
  var tip = $('#ifTip');
  $('#ifFrontier').addEventListener('pointerover', function (e) { var c = e.target.closest('circle'); if (!c) return; tip.textContent = desc(C.policies[+c.dataset.i]); tip.hidden = false; });
  $('#ifFrontier').addEventListener('focusin', function (e) { var c = e.target.closest('circle'); if (c) { tip.textContent = desc(C.policies[+c.dataset.i]); tip.hidden = false; } });
  $('#ifBest').innerHTML = '<thead><tr><th>Protection at least</th><th>Best policy</th><th>Utility</th><th>Protection</th></tr></thead><tbody>' + C.best_at_protection.map(function (b) { return '<tr><td>' + Math.round(100 * b.protection_at_least) + '%</td><td>' + esc((b.suppress_below ? 'suppress cells below ' + b.suppress_below : 'no suppression') + ', ' + (b.rounding > 1 ? 'round to ' + b.rounding : 'no rounding') + ', ' + b.citizenships + ' citizenships, ' + b.structure + ' table') + '</td><td>' + f1(100 * b.utility) + '%</td><td>' + f1(100 * b.protection) + '%</td></tr>'; }).join('') + '</tbody>';
  $('#ifRefs').innerHTML = Object.keys(refs).map(function (k) { var p = refs[k]; return '<li><b>' + esc(k) + '</b>: utility ' + f1(100 * p.utility) + '%, protection ' + f1(100 * p.protection) + '%</li>'; }).join('');
  $('#ifLimits').textContent = C.limits;
  $('#ifSrc').innerHTML = 'Eurostat migr_asyappctzm, first-time applicants, Romania, ' + esc(R.source.months[0]) + ' to ' + esc(R.source.months[1]) + ' (Eurostat update ' + esc(String(R.source.eurostat_updated).slice(0, 10)) + '); reference year ' + esc(R.source.reference_year) + ': ' + R.source.published_total + ' applicants, of whom the published cross table shows ' + R.source.published_cross_table_sum + '. ' + B.plausible_tables.draws + ' plausible unrounded tables (simulated). <a href="../data/team4/analysis/informatie/rezultate_informatie.json" download>Results (JSON)</a> · <a href="../data/team4/analysis/informatie/informatie.py" download>Script</a>';
})();
