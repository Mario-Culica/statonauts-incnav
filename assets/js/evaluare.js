'use strict';
/* "Score a country": the coding sheet as a form; scored with team4-sheet-scorer.js (the published method). */
(function () {
  var $ = function (s) { return document.querySelector(s); };
  var S = window.Team4Sheet;
  var COLS = ['record_type', 'country', 'item', 'label', 'status', 'published', 'coverage_share', 'structured', 'open_licence', 'periodicity', 'lag_days', 'regularity_share',
    'sex', 'age', 'citizenship', 'location', 'disability', 'code', 'national_value', 'reference_value', 'evidence', 'notes'];
  var STATS = [['S1', 'Asylum applications (flow)', 'monthly'], ['S2', 'First-instance decisions', 'quarterly'], ['S3', 'Pending applications (stock)', 'monthly'],
    ['S4', 'Refugees and international protection beneficiaries (stock)', 'annual'], ['S5', 'Temporary protection', 'monthly'], ['S6', 'Stateless persons (stock)', 'annual']];
  var META = { pop: 'Population covered', concept: 'Concept (flow / stock)', period: 'Reference period', producer: 'Producer', date: 'Release date', method: 'Method / notes' };
  var FIND = { link: 'Producer page links to the data', portal: 'Listed on the national portal', calendar: 'Release calendar', stable_site: 'Producer site stable', stable_portal: 'Portal stable' };
  var SLOTS = ['S1 2024', 'S1 2025', 'S2 2024', 'S2 2025', 'S5 2024', 'S5 2025'];
  var BRK = ['yes', 'partial', 'no', 'n/a', 'protected', 'unknown'];
  var example = null, rows = [];

  function blankRows(c) {
    var r = [];
    STATS.forEach(function (s) { r.push({ record_type: 'statistic', country: c, item: s[0], label: s[1], periodicity: s[2], published: '0' }); });
    Object.keys(META).forEach(function (k) { r.push({ record_type: 'metadata', country: c, item: k, code: '' }); });
    Object.keys(FIND).forEach(function (k) { r.push({ record_type: 'findability', country: c, item: k, code: '' }); });
    SLOTS.forEach(function (k) { r.push({ record_type: 'd6_slot', country: c, item: k, status: '' }); });
    return r;
  }
  var find = function (t, item) { return rows.filter(function (r) { return r.record_type === t && r.item === item; })[0]; };
  var sel = function (opts, v, attrs) { return '<select ' + attrs + '>' + opts.map(function (o) { var k = Array.isArray(o) ? o[0] : o, l = Array.isArray(o) ? o[1] : o; return '<option value="' + k + '"' + (String(v) === String(k) ? ' selected' : '') + '>' + l + '</option>'; }).join('') + '</select>'; };
  var inp = function (v, attrs) { return '<input ' + attrs + ' value="' + (v == null ? '' : String(v).replace(/"/g, '&quot;')) + '">'; };
  var YN = [['', 'unknown'], ['1', 'yes'], ['0', 'no']];

  function relCells(r, kind) {
    var a = 'data-kind="' + kind + '" data-item="' + r.item + '"';
    return '<td>' + inp(r.coverage_share, a + ' data-f="coverage_share" type="number" min="0" max="1" step="0.001" placeholder="1"' + (kind === 'full' ? ' disabled' : '')) + '</td>' +
      '<td>' + sel(YN, r.structured == null ? '' : r.structured, a + ' data-f="structured"') + '</td>' +
      '<td>' + sel(YN, r.open_licence == null ? '' : r.open_licence, a + ' data-f="open_licence"') + '</td>' +
      '<td>' + sel(['monthly', 'quarterly', 'annual'], r.periodicity, a + ' data-f="periodicity"') + '</td>' +
      '<td>' + inp(r.lag_days, a + ' data-f="lag_days" type="number" min="0" step="1"') + '</td>' +
      '<td>' + inp(r.regularity_share, a + ' data-f="regularity_share" type="number" min="0" max="1" step="0.001"') + '</td>' +
      ['sex', 'age', 'citizenship', 'location', 'disability'].map(function (d) { return '<td>' + sel(BRK, r[d] || 'unknown', a + ' data-f="' + d + '"') + '</td>'; }).join('');
  }

  function render() {
    var h = '<thead><tr><th>Statistic</th><th>Published</th><th>Full release</th><th>Coverage</th><th>Structured</th><th>Open licence</th><th>Periodicity</th><th>Lag (days)</th><th>Regularity</th><th>Sex</th><th>Age</th><th>Citiz.</th><th>Location</th><th>Disability</th></tr></thead><tbody>';
    STATS.forEach(function (s) {
      var r = find('statistic', s[0]), fu = find('full_release', s[0]), pub = String(r.published) === '1';
      h += '<tr><th scope="row" title="' + s[1] + '">' + s[0] + ' · ' + s[1] + '</th><td>' + sel([['1', 'yes'], ['0', 'no']], pub ? '1' : '0', 'data-kind="stat" data-item="' + s[0] + '" data-f="published"') + '</td>' +
        '<td><input type="checkbox" data-full="' + s[0] + '"' + (fu ? ' checked' : '') + (pub ? '' : ' disabled') + ' aria-label="separate full-population release"></td>' + (pub ? relCells(r, 'stat') : '<td colspan="11" style="color:var(--muted)">not published: 0 on every element</td>') + '</tr>';
      if (pub && fu) h += '<tr class="full"><td colspan="3">↳ full-population release</td>' + relCells(fu, 'full') + '</tr>';
    });
    $('#evStats').innerHTML = h + '</tbody>';
    var m = '';
    Object.keys(META).forEach(function (k) { m += '<label>D5 · ' + META[k] + sel(['', 'yes', 'partial', 'no'], find('metadata', k).code, 'data-code="metadata" data-item="' + k + '"').replace('<option value="">', '<option value="">unknown') + '</label>'; });
    Object.keys(FIND).forEach(function (k) { m += '<label>D7 · ' + FIND[k] + sel(['', 'yes', 'partial', 'no'], find('findability', k).code, 'data-code="findability" data-item="' + k + '"').replace('<option value="">', '<option value="">unknown') + '</label>'; });
    $('#evMeta').innerHTML = m;
    var d = '<thead><tr><th>Slot</th><th>Status</th><th>National total</th><th>Reference total</th><th>Points</th></tr></thead><tbody>';
    SLOTS.forEach(function (k) {
      var r = find('d6_slot', k);
      d += '<tr><th scope="row">' + k + '</th><td>' + sel([['', 'not checked yet'], ['checked', 'checked (enter both)'], ['not_published', 'not published nationally'], ['not_comparable', 'different concept'], ['not_checked', 'unknown']], r.status, 'data-d6="' + k + '" data-f="status"') + '</td>' +
        '<td>' + inp(r.national_value, 'data-d6="' + k + '" data-f="national_value" type="number" min="0"') + '</td><td>' + inp(r.reference_value, 'data-d6="' + k + '" data-f="reference_value" type="number" min="0"') + '</td><td data-pts="' + k + '">–</td></tr>';
    });
    $('#evD6').innerHTML = d + '</tbody>';
    compute();
  }

  function compute() {
    $('#evErr').textContent = '';
    var c = $('#evCountry').value || 'XX';
    rows.forEach(function (r) { r.country = c; });
    $('#evName').textContent = c;
    SLOTS.forEach(function (k) {
      var r = find('d6_slot', k), cell = document.querySelector('[data-pts="' + k + '"]');
      if (!cell) return;
      if (r.status === 'checked' && +r.reference_value) { var p = Math.abs((r.national_value - r.reference_value) / r.reference_value * 100); cell.textContent = (p <= 2 ? 1 : p <= 5 ? 0.5 : 0) + ' (' + p.toFixed(1) + '%)'; }
      else cell.textContent = r.status === 'not_published' || r.status === 'not_comparable' ? '0' : '0.5 (unknown)';
    });
    try {
      var x = S.scoreWithBounds(rows);
      $('#evScore').innerHTML = x.score.toFixed(1) + '<small>/100</small>';
      $('#evCat').textContent = x.category; $('#evCat').setAttribute('data-cat', String(x.category).replace(/\s+/g, '-'));
      var sc = $('#evScale');
      if (!sc) { sc = document.createElement('div'); sc.id = 'evScale'; sc.className = 'score-scale'; sc.setAttribute('aria-hidden', 'true'); sc.innerHTML = '<div class="ss-track"><i class="ss-mark"></i></div><div class="ss-zones"><span>very low</span><span>low</span><span>high</span><span>very high</span></div><div class="ss-ticks"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>'; $('#evCat').after(sc); }
      sc.querySelector('.ss-mark').style.left = x.score + '%';
      var big = $('#evScore'); big.classList.remove('is-updated'); void big.offsetWidth; big.classList.add('is-updated');
      $('#evBounds').textContent = x.bounds[0].toFixed(1) + ' – ' + x.bounds[1].toFixed(1);
      var names = { I1: 'I1 Availability & findability', I2: 'I2 Open, documented', I3: 'I3 Timeliness & detail', D1: 'D1 Availability', D2: 'D2 Format & licence', D3: 'D3 Timeliness', D4: 'D4 Disaggregation', D5: 'D5 Metadata', D6: 'D6 Coherence', D7: 'D7 Findability' };
      var bar = function (k, v, cls) { return '<div class="ev-bar ' + cls + '"><span>' + names[k] + '</span><span class="t"><i style="width:' + v + '%"></i></span><b>' + v.toFixed(1) + '</b></div>'; };
      $('#evBars').innerHTML = ['I1', 'I2', 'I3'].map(function (k) { return bar(k, x.indicators[k], 'ind'); }).join('') + '<hr style="border:0;border-top:1px solid var(--line);margin:4px 0">' + Object.keys(x.components).map(function (k) { return bar(k, x.components[k], ''); }).join('');
      window.__evResult = x;
    } catch (e) { $('#evErr').textContent = 'The sheet cannot be scored: ' + e.message; }
  }

  document.addEventListener('change', function (e) {
    var t = e.target, f = t.dataset.f, it = t.dataset.item;
    if (t.dataset.kind === 'stat' || t.dataset.kind === 'full') {
      var r = find(t.dataset.kind === 'stat' ? 'statistic' : 'full_release', it); r[f] = t.value;
      if (f === 'published') { if (t.value === '1' && !r.coverage_share) r.coverage_share = '1'; render(); return; }
    } else if (t.dataset.full) {
      var s = find('statistic', t.dataset.full);
      if (t.checked) rows.push({ record_type: 'full_release', country: s.country, item: s.item, label: s.label + ' · separate full-population release', published: '1', coverage_share: '1', periodicity: s.periodicity });
      else rows = rows.filter(function (r) { return !(r.record_type === 'full_release' && r.item === t.dataset.full); });
      render(); return;
    } else if (t.dataset.code) { find(t.dataset.code, it).code = t.value; }
    else if (t.dataset.d6) { find('d6_slot', t.dataset.d6)[f] = t.value; }
    compute();
  });
  document.addEventListener('input', function (e) { if (e.target.type === 'number' || e.target.id === 'evCountry') e.target.dispatchEvent(new Event('change', { bubbles: true })); });

  function load(which) {
    if (which === 'blank') { rows = blankRows($('#evCountry').value || 'XX'); render(); return; }
    if (!example) return;
    $('#evCountry').value = which;
    rows = example.filter(function (r) { return r.country === which; }).map(function (r) { return Object.assign({}, r); });
    render();
  }
  var segs = document.querySelectorAll('[data-load]');
  segs.forEach(function (b) { b.setAttribute('aria-pressed', 'false'); b.addEventListener('click', function () { segs.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }); load(b.dataset.load); }); });
  $('#evFile').addEventListener('change', function (e) {
    var file = e.target.files[0]; if (!file) return;
    file.text().then(function (txt) {
      var all = S.parseCsv(txt), countries = Array.from(new Set(all.map(function (r) { return r.country; }).filter(function (c) { return c && c.charAt(0) !== '<'; })));
      if (!countries.length) { $('#evErr').textContent = 'No country found in the file (the “country” column is empty or still “<country>”).'; return; }
      $('#evCountry').value = countries[0];
      rows = all.filter(function (r) { return r.country === countries[0]; });
      render();
      if (countries.length > 1) $('#evErr').textContent = 'The file has ' + countries.length + ' countries; showing ' + countries[0] + '.';
    });
  });
  var download = function (name, type, text) { var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type: type })); a.download = name; a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000); };
  $('#evCsv').addEventListener('click', function () { download('coding_sheet_v2_' + ($('#evCountry').value || 'XX') + '.csv', 'text/csv', '﻿' + S.toCsv(rows, COLS)); });
  $('#evJson').addEventListener('click', function () { var x = window.__evResult || {}; download('score_v2_' + ($('#evCountry').value || 'XX') + '.json', 'application/json', JSON.stringify({ country: $('#evCountry').value, method: 'Statonauts IncNav Data Dissemination', computed_in: 'evaluare.html (team4-sheet-scorer.js)', result: x, sheet: rows }, null, 1)); });

  rows = blankRows('XX'); render();
  fetch('../data/team4/analysis/v2/coding_sheet_v2_RO_BG_PL_human_adjudicated.csv', { cache: 'no-store' }).then(function (r) { return r.text(); }).then(function (t) {
    example = S.parseCsv(t);
    var q = new URLSearchParams(location.search).get('tara');
    load(q && /^(RO|BG|PL)$/.test(q) ? q : 'RO');
  }).catch(function () { $('#evErr').textContent = 'The example sheets need the local server (python -m http.server); the blank sheet works without it.'; });
})();
