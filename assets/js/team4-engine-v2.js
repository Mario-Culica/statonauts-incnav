/* Statonauts · methodology v2.2 (01.12.2026: publication coverage, lag thresholds by periodicity; v2 of 30.11.2026).
   The same rules as data/team4/analysis/v2/metodologie_v2.py; the codes come from data/team4/analysis/v2/coduri_v2.json.
   The v1 baseline (team4-engine.js, 49.8) stays unchanged.
   The rule "one defect, one component"; the denominator = the 6 applicable statistics (monotone: publishing more does not lower the score);
   the score = the mean of the 3 indicators; unknown ≠ 0 (0.5, the midpoint, with bounds reported). */
function createTeam4EngineV2() {
  const S = ['S1', 'S2', 'S3', 'S4', 'S5', 'S6'];
  const DIMS = ['sex', 'age', 'cit', 'loc', 'dis'];
  const META6 = ['pop', 'concept', 'period', 'producer', 'date', 'method'];
  const FIND5 = ['link', 'portal', 'calendar', 'stable_site', 'stable_portal'];
  const TRI = { yes: 1, protected: 1, partial: 0.5, no: 0 };
  const r1 = x => Math.floor(x * 10 + 0.5 + 1e-9) / 10;  // la fel ca rh() din metodologie_v2.py
  const pts = (n, r) => { const d = Math.abs((n - r) / r * 100); return d <= 2 ? 1 : d <= 5 ? 0.5 : 0; };
  // 'unknown' (a human code: necunoscut or temporarily inaccessible) takes the unknown value u (0.5, or a bound)
  const tv = (x, u) => typeof x === 'number' ? x : x === 'unknown' ? u : TRI[x];
  // coverage of the structured release: missing = 1; null = unknown (u)
  const covOf = (c, u) => Object.prototype.hasOwnProperty.call(c, 'cov') ? (c.cov === null ? u : c.cov) : 1;
  const d4stat = (c, u) => { const app = DIMS.filter(k => c.d4[k] !== 'n/a'); return app.reduce((a, k) => a + tv(c.d4[k], u == null ? 0.5 : u), 0) / app.length; };
  /* D6 on 6 fixed slots (S1, S2, S5 × 2024, 2025): not published or not comparable = 0; not checked by us = unknown. */
  function d6(T, fill) {
    // a slot (statistic, year) counts only once: duplicates do not change the score
    const seen = {}, uniq = T.d6_nucleu.filter(x => { const k = x[0] + '|' + x[1]; if (seen[k]) return false; seen[k] = 1; return true; });
    const done = uniq.map(x => pts(x[2], x[3])), miss = (T.d6_lipsa || []).filter(x => { const k = x[0] + '|' + x[1]; if (seen[k]) return false; seen[k] = 1; return true; });
    const unk = miss.filter(x => x[2] === 'neverificat').length;
    return 100 * (done.reduce((a, b) => a + b, 0) + unk * (fill === 'medie' ? 0.5 : fill)) / 6;
  }
  function score(T, opts) {
    opts = opts || {};
    const fill = opts.fill == null ? 'medie' : opts.fill, st = T.statistici;
    // S7 (IDPs) counts only where it applies; the denominator is then 7. opts.core6 gives the score on the common core of 6, for comparisons.
    const SS = S.concat(!opts.core6 && st.S7 && st.S7.aplicabil ? ['S7'] : []), N = SS.length;
    const pub = SS.filter(k => st[k].p);
    const u = fill === 'medie' ? 0.5 : fill; // unknown = 0.5 (monotone), with bounds 0 and 1
    const val = (r, f) => r[f] != null ? r[f] : u;
    // v2.2: a property is credited on the release that has it, multiplied by its coverage of the statistic's population
    const credit = (k, q) => { const c = st[k], b = covOf(c, u) * q(c); return c.full ? Math.max(b, q(c.full)) : b; };
    const den = opts.conditional ? pub.length : N;
    const v = {
      D1: 100 * pub.reduce((a, k) => a + Math.max(covOf(st[k], u), st[k].full ? 1 : 0), 0) / N,
      D2: 100 * pub.reduce((a, k) => a + credit(k, r => (r.f + val(r, 'lic')) / 2), 0) / den,
      D3: 100 * pub.reduce((a, k) => a + credit(k, r => val(r, 't')), 0) / den,
      D4: 100 * pub.reduce((a, k) => a + credit(k, r => d4stat(r, u)), 0) / den,
      D5: 100 * META6.reduce((a, k) => a + tv(T.meta[k], u), 0) / 6,
      D6: d6(T, fill),
      D7: 100 * FIND5.reduce((a, k) => a + tv(T.find[k], u), 0) / 5
    };
    Object.keys(v).forEach(k => { v[k] = r1(v[k]); });
    const ind = { I1: r1((v.D1 + v.D7) / 2), I2: r1((v.D2 + v.D5 + v.D6) / 3), I3: r1((v.D3 + v.D4) / 2) };
    return { ind: v, groups: ind, score: r1((ind.I1 + ind.I2 + ind.I3) / 3) };
  }
  /* The 18 interventions, the same as fx() in metodologie_v2.py; the first 14 are in the same order as in team4-engine.js (v1).
     They are always applied in index order (applyFixes), so the result does not depend on the order they are ticked.
     A newly published statistic gets structured format, an open licence and timeliness, but only the breakdowns the proposal names. */
  const full = () => ({ p: 1, f: 1, lic: 1, t: 1.0, d4: { sex: 'no', age: 'no', cit: 'no', loc: 'no', dis: 'no' } });
  const pubs = T => S.filter(k => T.statistici[k].p);
  const FIX = [
    ['IGI', 'D5', T => { T.meta.pop = 'yes'; T.meta.concept = 'yes'; }],
    ['IGI', 'D2 · D3 · D4', T => { T.statistici.S1.d4.cit = 'yes'; T.statistici.S1.d4.age = 'yes'; T.statistici.S1.cov = 1; T.statistici.S1.lic = 1; }],
    ['IGI', 'D1 · D2 · D3', T => { T.statistici.S4 = full(); }],
    ['IGI', 'D1 · D2 · D3', T => { T.statistici.S3 = full(); }],
    ['IGI + Eurostat', 'D6', T => {
      if ('cov' in T.statistici.S5) T.statistici.S5.cov = 1; // stocul publicat ca date deschise, declarat stoc
      T.d6_nucleu = T.d6_nucleu.map(x => x[0] === 'S5' ? [x[0], x[1], x[3], x[3], 'reconciliat'] : x);
      const lip = T.d6_lipsa || [];
      if (lip.some(x => x[0] === 'S5' && x[2] === 'necomparabil')) { T.d6_lipsa = lip.filter(x => !(x[0] === 'S5' && x[2] === 'necomparabil')); T.d6_nucleu = T.d6_nucleu.concat([['S5', 2025, 1, 1, 'reconciliat']]); }
    }],
    ['IGI', 'D7', T => { T.find.link = 'yes'; }],
    ['IGI', 'D7', T => { T.find.calendar = 'yes'; }],
    ['IGI', 'D5', T => { T.meta.method = 'yes'; }],
    ['IGI', 'D4', T => { ['S1', 'S2', 'S3', 'S4', 'S5'].forEach(k => { if (T.statistici[k].p) T.statistici[k].d4.loc = 'yes'; }); }],
    ['INS', 'D2 · D3', T => { Object.assign(T.statistici.S6, { lic: 1, t: 1.0, lag: 0, reg: 1.0 }); }],
    ['IGI / MAI', 'D7', T => { T.find.stable_site = 'yes'; }],
    ['IGI + INS', 'D4', T => { pubs(T).forEach(k => { T.statistici[k].d4.dis = 'yes'; }); }],
    ['IGI', 'D2 · D3 · D4 · D6', T => {
      Object.assign(T.statistici.S2, { f: 1, lic: 1, t: 1.0, lag: 0, reg: 1.0 }); T.statistici.S2.d4.cit = 'yes';
      if ('cov' in T.statistici.S2) T.statistici.S2.cov = 1; // the full quarterly series covers all decisions
      T.d6_lipsa = (T.d6_lipsa || []).map(x => (x[0] === 'S2' && x[2] === 'nepublicat') ? [x[0], x[1], 'neverificat'] : x);
    }],
    ['IGI + Eurostat', 'D6', T => { T.d6_nucleu = T.d6_nucleu.map(x => x[0] === 'S1' ? [x[0], x[1], x[3], x[3], 'reconciliat'] : x); }],
    // 15–18 (01.12.2026): the gaps left after the first 14; Eurostat has S2, S3, S5 by citizenship, sex and age, but S4 (migr_resvalid) without sex and age
    ['IGI', 'D4', T => { ['S1', 'S2', 'S3', 'S4', 'S5'].forEach(k => { const c = T.statistici[k]; if (c.p) { c.d4.sex = 'yes'; c.d4.age = 'yes'; } }); }],
    ['IGI', 'D4', T => { ['S3', 'S4', 'S5'].forEach(k => { const c = T.statistici[k]; if (c.p && c.d4.cit !== 'n/a') c.d4.cit = 'yes'; }); }],
    ['INS', 'D4', T => { const c = T.statistici.S6; if (c.p) c.d4.age = 'yes'; }],
    ['IGI + Eurostat', 'D6', T => {
      T.d6_nucleu = T.d6_nucleu.map(x => x[0] === 'S2' ? [x[0], x[1], x[3], x[3], 'reconciliat'] : x);
      const lip = T.d6_lipsa || [];
      if (lip.some(x => x[0] === 'S2' && x[2] === 'neverificat')) { T.d6_lipsa = lip.filter(x => !(x[0] === 'S2' && x[2] === 'neverificat')); T.d6_nucleu = T.d6_nucleu.concat([['S2', 2025, 1, 1, 'reconciliat']]); }
    }]
  ];
  function applyFixes(T, ids) {
    const C = JSON.parse(JSON.stringify(T));
    ids.slice().sort((a, b) => a - b).forEach(i => FIX[i][2](C));
    return C;
  }
  return { score, S, DIMS, fixes: FIX, applyFixes };
}
if (typeof module !== 'undefined') module.exports = { createTeam4EngineV2 };
