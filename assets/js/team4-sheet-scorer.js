/* Statonauts · the method scored from a coding sheet (the CSV in data/team4/analysis/v2/coding_sheet_v2_*.csv).
   The same rules as data/team4/analysis/v2/metodologie_v2.py and score_coding_sheet_v2.py; used by evaluare.html
   (score a new country) and reproducere.html (check that the sheet alone gives the published scores). */
(function (root) {
  'use strict';
  var DIMS = ['sex', 'age', 'citizenship', 'location', 'disability'];
  var META6 = ['pop', 'concept', 'period', 'producer', 'date', 'method'];
  var FIND5 = ['link', 'portal', 'calendar', 'stable_site', 'stable_portal'];
  var CORE = ['S1', 'S2', 'S3', 'S4', 'S5', 'S6'];
  var TRI = { yes: 1, protected: 1, partial: 0.5, no: 0 };  // 'unknown' takes u (0.5, or 0 / 1 for the bounds)
  var PRAG = { monthly: 30, quarterly: 45, annual: 90 };

  function parseCsv(txt) {
    var rows = [], row = [], f = '', q = false;
    txt = String(txt).replace(/^﻿/, '');
    for (var i = 0; i < txt.length; i++) {
      var ch = txt[i];
      if (q) { if (ch === '"') { if (txt[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += ch; }
      else if (ch === '"') q = true;
      else if (ch === ',') { row.push(f); f = ''; }
      else if (ch === '\n' || ch === '\r') { if (ch === '\r' && txt[i + 1] === '\n') i++; row.push(f); rows.push(row); row = []; f = ''; }
      else f += ch;
    }
    if (f || row.length) { row.push(f); rows.push(row); }
    var h = rows.shift() || [];
    return rows.filter(function (r) { return r.length > 1; }).map(function (r) { var o = {}; h.forEach(function (k, j) { o[k] = r[j] || ''; }); return o; });
  }

  function toCsv(rows, cols) {
    var esc = function (v) { v = v == null ? '' : String(v); return /[",\n\r]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; };
    return cols.join(',') + '\n' + rows.map(function (r) { return cols.map(function (c) { return esc(r[c]); }).join(','); }).join('\n') + '\n';
  }

  var rh = function (x) { return Math.floor(x * 10 + 0.5 + 1e-9) / 10; };
  var num = function (v) { v = v == null ? '' : String(v).trim(); return v === '' || v === 'unknown' ? null : +v; };
  /* d4 given: a score >= 75 with D4 below 25 is capped at 'high' (disaggregation floor; the band only, never the score) */
  var category = function (x, d4) { if (x >= 75 && d4 != null && d4 < 25) return 'high'; return x >= 75 ? 'very high' : x >= 50 ? 'high' : x >= 25 ? 'low' : 'very low'; };

  /* rows: the sheet rows of one country; u: the value given to unknowns (0.5, or 0 / 1 for the bounds) */
  function score(rows, u) {
    if (u == null) u = 0.5;
    var st = {}, full = {}, code = {}, slots = [];
    rows.forEach(function (r) {
      if (r.record_type === 'statistic') st[r.item] = r;
      else if (r.record_type === 'full_release') full[r.item] = r;
      else if (r.record_type === 'metadata' || r.record_type === 'findability') code[r.item] = String(r.code || '').trim();
      else if (r.record_type === 'd6_slot') slots.push(r);
    });
    var missing = CORE.filter(function (k) { return !st[k]; });
    if (missing.length) throw new Error('missing statistic rows: ' + missing.join(', '));
    if (slots.length !== 6) throw new Error('D6 needs exactly 6 slots, found ' + slots.length);
    var items = CORE.concat(st.S7 ? ['S7'] : []), N = items.length;
    var pub = items.filter(function (k) { return num(st[k].published) === 1; });
    var val = function (r, f) { var v = num(r[f]); return v == null ? u : v; };
    var lag = function (d, D) { return d <= D ? 1 : d <= 2 * D ? 2 / 3 : d <= 3 * D ? 1 / 3 : 0; };
    var tim = function (r) { var l = num(r.lag_days), g = num(r.regularity_share); if (l == null && g === 0) return 0; if (l == null || g == null) return u; return 0.5 * lag(l, PRAG[r.periodicity] || 90) + 0.5 * g; };
    var brk = function (r) { var a = DIMS.filter(function (d) { return String(r[d] || '').trim() !== 'n/a'; }); return a.length ? a.reduce(function (s, d) { var c = String(r[d] || '').trim() || 'unknown'; return s + (c in TRI ? TRI[c] : u); }, 0) / a.length : 0; };
    // coverage_share: blank = the whole population (1); 'unknown' = not established by the coders (u)
    var cov = function (k) { var c = String(st[k].coverage_share || '').trim(); return c === 'unknown' ? u : c === '' ? 1 : +c; };
    var credit = function (k, q) { var b = cov(k) * q(st[k]); return full[k] ? Math.max(b, q(full[k])) : b; };
    var sum = function (q) { return pub.reduce(function (s, k) { return s + credit(k, q); }, 0); };
    var tri = function (list) { return list.reduce(function (s, m) { var c = code[m] || 'unknown'; return s + (c in TRI ? TRI[c] : u); }, 0) / list.length; };
    var d6 = slots.reduce(function (s, r) {
      var stt = String(r.status || '').trim();
      if (stt === 'checked') { var n = num(r.national_value), ref = num(r.reference_value); if (n == null || !ref) return s + u; var d = Math.abs((n - ref) / ref * 100); return s + (d <= 2 ? 1 : d <= 5 ? 0.5 : 0); }
      return s + (stt === 'not_checked' || stt === '' ? u : 0);
    }, 0);
    var D = {
      D1: 100 * pub.reduce(function (s, k) { return s + Math.max(cov(k), full[k] ? 1 : 0); }, 0) / N,
      D2: 100 * sum(function (r) { return (val(r, 'structured') + val(r, 'open_licence')) / 2; }) / N,
      D3: 100 * sum(tim) / N, D4: 100 * sum(brk) / N,
      D5: 100 * tri(META6), D6: 100 * d6 / 6, D7: 100 * tri(FIND5)
    };
    Object.keys(D).forEach(function (k) { D[k] = rh(D[k]); });
    var I = { I1: rh((D.D1 + D.D7) / 2), I2: rh((D.D2 + D.D5 + D.D6) / 3), I3: rh((D.D3 + D.D4) / 2) };
    var s = rh((I.I1 + I.I2 + I.I3) / 3);
    return { components: D, indicators: I, score: s, category: category(s, D.D4) };
  }

  function scoreWithBounds(rows) {
    var r = score(rows, 0.5);
    r.bounds = [score(rows, 0).score, score(rows, 1).score];
    return r;
  }

  root.Team4Sheet = { parseCsv: parseCsv, toCsv: toCsv, score: score, scoreWithBounds: scoreWithBounds, category: category, CORE: CORE, DIMS: DIMS, META6: META6, FIND5: FIND5 };
})(typeof window !== 'undefined' ? window : globalThis);
