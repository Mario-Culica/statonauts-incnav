'use strict';
/* Statonauts Lab, extra tools: indicator weights (v2.2), a live Eurostat freshness check, and the printable country sheet link. */
(async function () {
  var $ = function (s) { return document.querySelector(s); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var rh = function (x) { return Math.floor(x * 10 + 0.5 + 1e-9) / 10; };
  var cat = function (x) { return x >= 75 ? 'very high' : x >= 50 ? 'high' : x >= 25 ? 'low' : 'very low'; };
  var NAMES = { AT: 'Austria', BE: 'Belgium', BG: 'Bulgaria', CH: 'Switzerland', CY: 'Cyprus', CZ: 'Czechia', DE: 'Germany', DK: 'Denmark', EE: 'Estonia', EL: 'Greece', ES: 'Spain', FI: 'Finland', FR: 'France', HR: 'Croatia', HU: 'Hungary', IE: 'Ireland', IS: 'Iceland', IT: 'Italy', LI: 'Liechtenstein', LT: 'Lithuania', LU: 'Luxembourg', LV: 'Latvia', MT: 'Malta', NL: 'Netherlands', NO: 'Norway', PL: 'Poland', PT: 'Portugal', RO: 'Romania', SE: 'Sweden', SI: 'Slovenia', SK: 'Slovakia' };

  /* ---------- 1. indicator weights ---------- */
  try {
    var R = await (await fetch('data/team4/analysis/v2/rezultate_v2.json')).json();
    var C = ['RO', 'BG', 'PL'], W = { I1: 1, I2: 1, I3: 1 };
    var draw = function () {
      var sw = W.I1 + W.I2 + W.I3 || 1;
      ['I1', 'I2', 'I3'].forEach(function (k) { $('#lxW' + k).textContent = Math.round(W[k] / sw * 100) + '%'; });
      $('#lxScores').innerHTML = C.map(function (c) {
        var ind = R.tari[c].indicatori, s = rh((W.I1 * ind.I1 + W.I2 * ind.I2 + W.I3 * ind.I3) / sw), base = R.tari[c].scor, d = rh(s - base);
        return '<div class="lx-country"><span>' + NAMES[c] + (c === 'RO' ? '' : '*') + '</span><b>' + s.toFixed(1) + '</b><em class="lx-cat lx-' + cat(s).replace(' ', '-') + '">' + cat(s) + '</em><small>' + (d === 0 ? 'equal weights' : (d > 0 ? '+' : '') + d.toFixed(1) + ' vs equal weights') + '</small></div>';
      }).join('');
    };
    ['I1', 'I2', 'I3'].forEach(function (k) { $('#lxR' + k).addEventListener('input', function (e) { W[k] = +e.target.value; draw(); }); });
    $('#lxReset').addEventListener('click', function () { ['I1', 'I2', 'I3'].forEach(function (k) { W[k] = 1; $('#lxR' + k).value = 1; }); draw(); });
    draw();
  } catch (e) { $('#lxScores').textContent = 'The v2.2 results could not be loaded (open the site through the local server).'; }

  /* ---------- 2. live Eurostat freshness check ---------- */
  var SERIES = [
    ['cereri', 'Asylum applications (S1)', 'migr_asyappctzm', 'citizen=TOTAL&sex=T&age=TOTAL&applicant=TOTAL&unit=PER'],
    ['decizii', 'First-instance decisions (S2)', 'migr_asydcfstq', 'citizen=TOTAL&sex=T&age=TOTAL&decision=TOTAL&unit=PER'],
    ['asteptare', 'Pending applications (S3)', 'migr_asypenctzm', 'citizen=TOTAL&sex=T&age=TOTAL&unit=PER'],
    ['pt_stoc', 'Temporary protection stock (S5)', 'migr_asytpsm', 'citizen=TOTAL&sex=T&age=TOTAL&unit=PER']];
  var SNAP = null;
  try { SNAP = await (await fetch('cod/strat_international.json')).json(); } catch (e) { /* shown below */ }
  var selC = $('#lxCountry');
  Object.keys(NAMES).sort(function (a, b) { return NAMES[a].localeCompare(NAMES[b]); }).forEach(function (c) { var o = document.createElement('option'); o.value = c; o.textContent = NAMES[c]; if (c === 'RO') o.selected = true; selC.appendChild(o); });
  async function latest(code, filters, geo) {
    var url = 'https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/' + code + '?geo=' + geo + '&' + filters + '&lastTimePeriod=6&format=JSON&lang=EN';
    var j = await (await fetch(url)).json();
    if (j.error) throw new Error(j.error.label || 'Eurostat error');
    var times = Object.keys(j.dimension.time.category.index), idx = j.dimension.time.category.index, best = null;
    times.forEach(function (t) { if (j.value[idx[t]] != null) best = t; });
    return { period: best, value: best ? j.value[idx[best]] : null, updated: j.updated };
  }
  $('#lxCheck').addEventListener('click', async function () {
    var geo = selC.value, btn = this; btn.disabled = true; $('#lxLiveStatus').textContent = 'Asking the Eurostat API…';
    var rows = await Promise.all(SERIES.map(async function (s) {
      var snap = SNAP && SNAP[geo] && SNAP[geo][s[0]] ? SNAP[geo][s[0]].latest : null;
      try { var x = await latest(s[2], s[3], geo); return [s, snap, x, null]; } catch (e) { return [s, snap, null, e.message]; }
    }));
    var newer = 0;
    $('#lxLive').innerHTML = '<table><thead><tr><th>Series</th><th>In our snapshot (24 Nov 2026)</th><th>Eurostat now</th><th></th></tr></thead><tbody>' + rows.map(function (r) {
      var s = r[0], snap = r[1], x = r[2], err = r[3], state;
      if (err || !x) state = '<span class="lx-tag lx-err">not reachable</span>';
      else if (!snap) state = '<span class="lx-tag">no snapshot</span>';
      else if (x.period > snap) { state = '<span class="lx-tag lx-new">newer data</span>'; newer++; }
      else state = '<span class="lx-tag lx-same">same period</span>';
      return '<tr><th scope="row">' + esc(s[1]) + '<br><code>' + s[2] + '</code></th><td>' + esc(snap || '–') + '</td><td>' + (x ? esc(x.period) + (x.value != null ? ' · ' + Number(x.value).toLocaleString('en-GB') : '') + '<br><small>table updated ' + esc((x.updated || '').slice(0, 10)) + '</small>' : esc(err || '–')) + '</td><td>' + state + '</td></tr>';
    }).join('') + '</tbody></table>';
    $('#lxLiveStatus').textContent = NAMES[geo] + ': ' + (newer ? newer + ' series have a newer period than our snapshot. The method reads them the same way; re-running the collection would update D3 for the international channel.' : 'no series is newer than our snapshot.') + ' Checked ' + new Date().toLocaleString('en-GB') + '.';
    btn.disabled = false;
  });
})();
