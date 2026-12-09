/* Statonauts – reproducible audit in the browser (27–28.11.2026).
   Recalculates, from the files published in the project, the checks requested by the audit:
   H1 (monthly table, one- and two-sided McNemar, block bootstrap), application totals,
   H2 (stock–flow identity, joint Wald test, Newey–West HAC errors, beta-binomial),
   H4 (deterministic rounding bound), H5 (Fisher), H7 (analytic Dirichlet moments vs Monte Carlo,
   alternative concentrations, leave-one-out, alternative aggregations), D3 variants and exact Shapley values for the interventions.
   Changes no input. Fixed-seed random generator, so the results repeat exactly. */
(function () {
  'use strict';
  // site root, taken from this script's own address, so the page can live in any folder
  const BASE = window.AUDIT_BASE || (document.currentScript && document.currentScript.src ? document.currentScript.src.replace(/data\/team4\/analysis\/audit\/audit\.js.*$/, '') : '');

  /* ---------- utilities ---------- */
  function rng(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function gammaSample(a, R) { // Marsaglia–Tsang
    if (a < 1) { const u = R(); return gammaSample(1 + a, R) * Math.pow(u, 1 / a); }
    const d = a - 1 / 3, c = 1 / Math.sqrt(9 * d);
    for (;;) { let x, v; do { const u1 = R(), u2 = R(); x = Math.sqrt(-2 * Math.log(u1 || 1e-300)) * Math.cos(2 * Math.PI * u2); v = 1 + c * x; } while (v <= 0); v = v * v * v; const u = R(); if (u < 1 - 0.0331 * x ** 4 || Math.log(u) < 0.5 * x * x + d * (1 - v + Math.log(v))) return d * v; }
  }
  function dirichlet(K, a, R) { const g = Array.from({ length: K }, () => gammaSample(a, R)); const s = g.reduce((x, y) => x + y, 0); return g.map(x => x / s); }
  const sum = a => a.reduce((x, y) => x + y, 0), mean = a => sum(a) / a.length;
  const quant = (a, q) => { const s = [...a].sort((x, y) => x - y); const i = (s.length - 1) * q, lo = Math.floor(i), hi = Math.ceil(i); return s[lo] + (s[hi] - s[lo]) * (i - lo); };
  const r = (x, d = 4) => x == null || !isFinite(x) ? x : Math.round(x * 10 ** d) / 10 ** d;
  function lnGamma(z) { const g = 7, c = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059, 12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7]; if (z < 0.5) return Math.log(Math.PI / Math.sin(Math.PI * z)) - lnGamma(1 - z); z -= 1; let x = c[0]; for (let i = 1; i < g + 2; i++) x += c[i] / (z + i); const t = z + g + 0.5; return 0.5 * Math.log(2 * Math.PI) + (z + 0.5) * Math.log(t) - t + Math.log(x); }
  const lnChoose = (n, k) => lnGamma(n + 1) - lnGamma(k + 1) - lnGamma(n - k + 1);
  function betacf(a, b, x) { const MAXIT = 300, EPS = 3e-14, FPMIN = 1e-300; let qab = a + b, qap = a + 1, qam = a - 1, c = 1, d = 1 - qab * x / qap; if (Math.abs(d) < FPMIN) d = FPMIN; d = 1 / d; let h = d; for (let m = 1; m <= MAXIT; m++) { const m2 = 2 * m; let aa = m * (b - m) * x / ((qam + m2) * (a + m2)); d = 1 + aa * d; if (Math.abs(d) < FPMIN) d = FPMIN; c = 1 + aa / c; if (Math.abs(c) < FPMIN) c = FPMIN; d = 1 / d; h *= d * c; aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2)); d = 1 + aa * d; if (Math.abs(d) < FPMIN) d = FPMIN; c = 1 + aa / c; if (Math.abs(c) < FPMIN) c = FPMIN; d = 1 / d; const del = d * c; h *= del; if (Math.abs(del - 1) < EPS) break; } return h; }
  function ibeta(x, a, b) { if (x <= 0) return 0; if (x >= 1) return 1; const bt = Math.exp(lnGamma(a + b) - lnGamma(a) - lnGamma(b) + a * Math.log(x) + b * Math.log(1 - x)); return x < (a + 1) / (a + b + 2) ? bt * betacf(a, b, x) / a : 1 - bt * betacf(b, a, 1 - x) / b; }
  const pF = (F, d1, d2) => ibeta(d2 / (d2 + d1 * F), d2 / 2, d1 / 2); // P(F > f)
  const pT2 = (t, df) => ibeta(df / (df + t * t), df / 2, 0.5);     // two-sided
  const binomCdf = (k, n, p) => { let s = 0; for (let i = 0; i <= k; i++) s += Math.exp(lnChoose(n, i) + i * Math.log(p) + (n - i) * Math.log(1 - p)); return Math.min(1, s); };
  const betaBinomPmf = (k, n, a, b) => Math.exp(lnChoose(n, k) + lnGamma(k + a) + lnGamma(n - k + b) - lnGamma(n + a + b) - lnGamma(a) - lnGamma(b) + lnGamma(a + b));
  function fisher2x2(a, b, c, d) { const n = a + b + c + d, r1 = a + b, c1 = a + c; const pAt = x => Math.exp(lnChoose(r1, x) + lnChoose(n - r1, c1 - x) - lnChoose(n, c1)); const p0 = pAt(a); let p = 0; for (let x = Math.max(0, c1 - (n - r1)); x <= Math.min(r1, c1); x++) { const px = pAt(x); if (px <= p0 * (1 + 1e-7)) p += px; } return Math.min(1, p); }
  function parseCSV(t) { const L = t.replace(/\r/g, '').split('\n').filter(Boolean); const h = L[0].split(','); return L.slice(1).map(l => { const v = l.split(','); const o = {}; h.forEach((k, i) => o[k] = v[i]); return o; }); }
  function parseCSVq(t) { // CSV with quotes
    const rows = []; let row = [], f = '', q = false;
    for (let i = 0; i < t.length; i++) { const ch = t[i];
      if (q) { if (ch === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += ch; }
      else if (ch === '"') q = true; else if (ch === ',') { row.push(f); f = ''; } else if (ch === '\n') { row.push(f); rows.push(row); row = []; f = ''; } else if (ch !== '\r') f += ch; }
    if (f || row.length) { row.push(f); rows.push(row); }
    const h = rows[0]; return rows.slice(1).filter(x => x.length > 1).map(v => { const o = {}; h.forEach((k, i) => o[k] = v[i]); return o; });
  }
  async function get(p, kind) { const res = await fetch(BASE + p); if (!res.ok) throw new Error(p + ' ' + res.status); return kind === 'json' ? res.json() : res.text(); }

  /* ---------- OLS with classical and HAC errors ---------- */
  function ols(y, x) { // y = a + b x
    const n = y.length, mx = mean(x), my = mean(y); let sxx = 0, sxy = 0; for (let i = 0; i < n; i++) { sxx += (x[i] - mx) ** 2; sxy += (x[i] - mx) * (y[i] - my); }
    const b = sxy / sxx, a = my - b * mx, e = y.map((v, i) => v - a - b * x[i]), sse = sum(e.map(v => v * v)), s2 = sse / (n - 2);
    // (X'X)^-1
    const sx = sum(x), sxx0 = sum(x.map(v => v * v)), det = n * sxx0 - sx * sx; const XtXi = [[sxx0 / det, -sx / det], [-sx / det, n / det]];
    const V = XtXi.map(row => row.map(v => v * s2));
    return { a, b, e, n, V, XtXi, sse, r2: 1 - sse / sum(y.map(v => (v - my) ** 2)) };
  }
  function hac(fit, x, L) { // Newey–West, Bartlett
    const n = fit.n, X = x.map(v => [1, v]), e = fit.e; let S = [[0, 0], [0, 0]];
    const add = (w, i, j) => { for (let p = 0; p < 2; p++) for (let q = 0; q < 2; q++) S[p][q] += w * e[i] * e[j] * (X[i][p] * X[j][q] + (i !== j ? X[j][p] * X[i][q] : 0)); };
    for (let i = 0; i < n; i++) add(1, i, i);
    for (let l = 1; l <= L; l++) { const w = 1 - l / (L + 1); for (let i = l; i < n; i++) add(w, i, i - l); }
    const A = fit.XtXi, M = (P, Q) => [[P[0][0] * Q[0][0] + P[0][1] * Q[1][0], P[0][0] * Q[0][1] + P[0][1] * Q[1][1]], [P[1][0] * Q[0][0] + P[1][1] * Q[1][0], P[1][0] * Q[0][1] + P[1][1] * Q[1][1]]];
    return M(M(A, S), A);
  }
  function wald(a, b, V, a0, b0) { const d = [a - a0, b - b0], det = V[0][0] * V[1][1] - V[0][1] * V[1][0], Vi = [[V[1][1] / det, -V[0][1] / det], [-V[1][0] / det, V[0][0] / det]]; return d[0] * (Vi[0][0] * d[0] + Vi[0][1] * d[1]) + d[1] * (Vi[1][0] * d[0] + Vi[1][1] * d[1]); }
  const dw = e => sum(e.slice(1).map((v, i) => (v - e[i]) ** 2)) / sum(e.map(v => v * v));
  const acf1 = e => { const m = mean(e); return sum(e.slice(1).map((v, i) => (v - m) * (e[i] - m))) / sum(e.map(v => (v - m) ** 2)); };

  async function run() {
    const OUT = { generat: new Date().toISOString(), note: 'Statonauts audit run in the browser; seed 20261127.' };
    /* ================= H1: monthly table ================= */
    const h1 = parseCSV(await get('data/team4/analysis/statistica/H1_serie_lunara.csv'));
    const asy = parseCSV(await get('data/team4/analysis/audit/input/migr_asyappctzm_RO_TOTAL_UA.csv'));
    const E = {}; asy.forEach(o => { const k = o.citizen + '|' + o.applicant; (E[k] = E[k] || {})[o.TIME_PERIOD] = o.OBS_VALUE === '' ? null : +o.OBS_VALUE; });
    const tol = 2; // rounding to a multiple of 5, integer values: |error| ≤ 2
    const rows = h1.map(o => {
      const m = o.luna, igi = +o.igi_CA, tot = E['TOTAL|TOTAL'][m], ua = E['UA|TOTAL'][m];
      const cT = Math.abs(igi - tot) <= tol, cU = Math.abs(igi - ua) <= tol;
      const scope = cT && !cU ? 'total' : cU && !cT ? 'ucraineni' : cT && cU ? 'ambiguu' : 'niciunul';
      return { luna: m, IGI: igi, Eurostat_total: tot, Eurostat_UA: ua, err_abs_total: igi - tot, err_abs_UA: igi - ua, err_rel_total: r((igi - tot) / tot, 4), err_rel_UA: ua ? r((igi - ua) / ua, 4) : null, compatibil_total_rotunjire: cT, compatibil_UA_rotunjire: cU, scop_plauzibil: scope, raw_eq_csv: (+o.eurostat_total === tot && +o.eurostat_UA === ua) };
    });
    const nUA = rows.filter(x => x.scop_plauzibil === 'ucraineni').length, nT = rows.filter(x => x.scop_plauzibil === 'total').length;
    const b = rows.filter(x => x.compatibil_UA_rotunjire && !x.compatibil_total_rotunjire).length, c = rows.filter(x => x.compatibil_total_rotunjire && !x.compatibil_UA_rotunjire).length;
    let tail = 0; for (let k = 0; k <= Math.min(b, c); k++) tail += Math.exp(lnChoose(b + c, k) - (b + c) * Math.log(2));
    const y25 = rows.filter(x => x.luna.startsWith('2025')), oct = rows.find(x => x.luna === '2026-10');
    // circular block bootstrap for the share of months compatible with UA (temporal dependence)
    const R = rng(20261127), ind = rows.map(x => x.scop_plauzibil === 'ucraineni' ? 1 : 0), bs = {};
    for (const L of [1, 3, 6]) { const v = []; for (let it = 0; it < 10000; it++) { let s = 0, n = 0; while (n < ind.length) { const st = Math.floor(R() * ind.length); for (let j = 0; j < L && n < ind.length; j++, n++) s += ind[(st + j) % ind.length]; } v.push(s / ind.length); } bs['bloc_' + L] = [r(quant(v, 0.025), 3), r(quant(v, 0.975), 3)]; }
    OUT.H1 = { tabel_lunar: rows, toate_valorile_Eurostat_identice_cu_CSV_H1: rows.every(x => x.raw_eq_csv), luni_UA: nUA, luni_total: nT, luni_ambigue: rows.filter(x => x.scop_plauzibil === 'ambiguu').length,
      luni_total_lista: rows.filter(x => x.scop_plauzibil === 'total').map(x => x.luna), luni_dupa_august_2026: rows.filter(x => x.luna > '2026-08').map(x => x.luna + ': ' + x.scop_plauzibil),
      mcnemar_b_c: [b, c], mcnemar_exact_p_unilateral: tail, mcnemar_exact_p_bilateral: Math.min(1, 2 * tail),
      subestimare_2025: r(1 - sum(y25.map(x => x.IGI)) / sum(y25.map(x => x.Eurostat_total)), 4), subestimare_oct_2026: r(1 - oct.IGI / oct.Eurostat_total, 4),
      pondere_UA_bootstrap_blocuri_IC95: bs, pondere_UA: r(nUA / rows.length, 4),
      concluzie: 'The CA sheet follows the applications of Ukrainians in 20 of 22 months; in July and August 2026 it follows the total, and in September and October 2026 it returns to Ukrainians. The change in coverage is temporary, not permanent.' };

    /* ================= application totals ================= */
    const months = Object.keys(E['TOTAL|TOTAL']).filter(m => m >= '2022-01' && m <= '2026-10').sort();
    const sT = sum(months.map(m => E['TOTAL|TOTAL'][m] || 0)), sF = sum(months.map(m => E['TOTAL|FRST'][m] || 0)), sS = sum(months.map(m => E['TOTAL|SSEQ'][m] || 0));
    const byY = {}; months.forEach(m => { const y = m.slice(0, 4); byY[y] = (byY[y] || 0) + (E['TOTAL|TOTAL'][m] || 0); });
    OUT.cereri_totaluri = { perioada: months[0] + '–' + months[months.length - 1], luni: months.length, total_applicant_TOTAL: sT, prima_cerere_FRST: sF, ulterioare_SSEQ: sS, FRST_plus_SSEQ: sF + sS, diferenta_TOTAL_minus_suma: sT - sF - sS, pe_ani: byY,
      explicatie: 'Eurostat rounds each cell to a multiple of 5, independently. The total (TOTAL) and the sum of the categories (FRST + SSEQ) differ because of rounding, not error; both figures are correct for their definition.' };

    /* ================= H2 ================= */
    const st = parseCSV(await get('data/team4/analysis/audit/input/migr_asytpsm_UE_total.csv')), gr = parseCSV(await get('data/team4/analysis/audit/input/migr_asytpfm_UE_total.csv'));
    const S = {}, G = {}; st.forEach(o => { if (o.OBS_VALUE !== '') (S[o.geo] = S[o.geo] || {})[o.TIME_PERIOD] = +o.OBS_VALUE; }); gr.forEach(o => { if (o.OBS_VALUE !== '') (G[o.geo] = G[o.geo] || {})[o.TIME_PERIOD] = +o.OBS_VALUE; });
    const ps = Object.keys(S.RO).filter(p => G.RO[p] != null).sort(), dS = [], g = [], mon = [];
    for (let i = 1; i < ps.length; i++) { dS.push(S.RO[ps[i]] - S.RO[ps[i - 1]]); g.push(G.RO[ps[i]]); mon.push(ps[i]); }
    const f = ols(dS, g), tq = 2.0057; // t(0.975; 52)
    const W = wald(f.a, f.b, f.V, 0, 1), Fst = W / 2, pW = pF(Fst, 2, f.n - 2);
    const out2 = {};
    for (const L of [1, 3, 6]) { const Vh = hac(f, g, L); const Wh = wald(f.a, f.b, Vh, 0, 1); out2['NW_lag' + L] = { se_a: r(Math.sqrt(Vh[0][0]), 2), se_b: r(Math.sqrt(Vh[1][1]), 4), wald_chi2: r(Wh, 2), p_chi2_2df: r(Math.exp(-Wh / 2), 6) }; }
    const fDrop = ols(dS.slice(3), g.slice(3)), Wd = wald(fDrop.a, fDrop.b, fDrop.V, 0, 1);
    // beta-binomial for decreases (heterogeneity between countries)
    const cnt = Object.keys(S).filter(k => !k.startsWith('EU') && k !== 'RO').map(k => { const p = Object.keys(S[k]).sort(); let neg = 0; for (let i = 1; i < p.length; i++) if (S[k][p[i]] < S[k][p[i - 1]]) neg++; return { k, n: p.length - 1, neg }; }).filter(o => o.n > 0);
    const pr = cnt.map(o => o.neg / o.n), mu = mean(pr), vv = sum(pr.map(p => (p - mu) ** 2)) / (pr.length - 1), nbar = mean(cnt.map(o => o.n));
    const rho = Math.max(1e-6, Math.min(0.99, (vv / (mu * (1 - mu)) - 1 / nbar) / (1 - 1 / nbar))), ab = (1 - rho) / rho;
    const roN = ps.length - 1, roNeg = (() => { let n = 0; const p = Object.keys(S.RO).sort(); for (let i = 1; i < p.length; i++) if (S.RO[p[i]] < S.RO[p[i - 1]]) n++; return n; })();
    const pPool = sum(cnt.map(o => o.neg)) / sum(cnt.map(o => o.n));
    const ratio = S.RO[ps[ps.length - 1]] / sum(ps.map(p => G.RO[p]));
    OUT.H2 = { n: f.n, intercept_a: r(f.a, 2), panta_b: r(f.b, 5), R2: r(f.r2, 4), se_clasic_a: r(Math.sqrt(f.V[0][0]), 2), se_clasic_b: r(Math.sqrt(f.V[1][1]), 5),
      IC95_a: [r(f.a - tq * Math.sqrt(f.V[0][0]), 1), r(f.a + tq * Math.sqrt(f.V[0][0]), 1)], IC95_b: [r(f.b - tq * Math.sqrt(f.V[1][1]), 4), r(f.b + tq * Math.sqrt(f.V[1][1]), 4)],
      interpretare_diferenta: 'G_t − ΔS_t = −a + (1 − b) G_t = ' + r(-f.a, 1) + ' − ' + r(f.b - 1, 4) + '·G_t; this is not “' + r(-f.a, 0) + ' exits per month” but the mean net difference (exits minus revisions/adjustments), which decreases slightly as grants increase.',
      test_comun_a0_b1: { F: r(Fst, 3), df: [2, f.n - 2], p: pW, wald_chi2: r(W, 3) }, HAC: out2, durbin_watson: r(dw(f.e), 3), autocorelatie_lag1: r(acf1(f.e), 3),
      fara_primele_3_luni: { n: fDrop.n, a: r(fDrop.a, 1), b: r(fDrop.b, 4), wald_chi2: r(Wd, 2), p_chi2_2df: Math.exp(-Wd / 2) },
      scaderi_RO: roNeg, tranzitii_RO: roN, p_pooled: r(pPool, 4), P_zero_binomial_pooled: binomCdf(0, roN, pPool),
      beta_binomial: { tari: cnt.length, medie_pondere: r(mu, 4), rho_supradispersie: r(rho, 4), alpha: r(mu * ab, 3), beta: r((1 - mu) * ab, 3), P_zero_scaderi: betaBinomPmf(0, roN, mu * ab, (1 - mu) * ab) },
      raport_stoc_la_cumul_acordari: r(ratio, 4), denumire_corecta: 'ratio of stock to cumulative grants (not a “retention rate”: we do not follow individuals)' };

    /* ================= H4: deterministic bound ================= */
    const h4 = parseCSV(await get('data/team4/analysis/statistica/H4_coerenta_anuala.csv'));
    OUT.H4 = { regula: 'Each monthly Eurostat value is rounded to the nearest multiple of 5. The true values are integers, so the monthly error is in {−2,…,2}; annually, |error| ≤ 12 × 2 = 24. The continuous approximation (±2.5 per month) gives 30 and overstates the bound.', limita_intreaga: 24, limita_continua: 30,
      ani: h4.map(o => ({ an: o.an, IGI: +o.IGI, Eurostat: +o.Eurostat_suma_lunara, dif: +o.dif_IGI_Eurostat, dif_pct: +o.dif_pct, explicabila_prin_rotunjire: Math.abs(+o.dif_IGI_Eurostat) <= 24, z_original: +o.z_rotunjire, p_original_normal: +o.p_doua_cozi })),
      nota_z: 'The original z test uses a normal approximation; for |dif| > 24 the event has probability exactly 0 under the rounding model, so p-values of the order of 1e-30 or 1e-41 have no numerical meaning. We keep them as historical analysis; the correct conclusion is deterministic.' };

    /* ================= H5 ================= */
    OUT.H5 = { CA: { celule: 54, nenule: 42, mici_1_4: 34 }, PT: { celule: 54, nenule: 54, mici_1_4: 0 }, fisher_CA_vs_PT_p: fisher2x2(34, 8, 0, 54),
      nota: 'The original binomial test has H0: p = 0, so any small cell rejects it; p = 1e-110 measures nothing useful and should not enter the Holm family. The CA–PT difference also reflects the very different population sizes (tens of applications vs hundreds of thousands of permits); it does not prove a different protection policy. The threshold of 5 is a screening criterion, not a universal disclosure threshold.' };

    /* ================= Engine: score, H7, D3, Shapley (v1 baseline) ================= */
    const D = await get('data/team4/analysis/out/results.json', 'json'), eng = createTeam4Engine(D), base = eng.romania(), sc = eng.score(base);
    const keys = ['D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7'], d = keys.map(k => sc.ind[k]), K = 7, dbar = mean(d);
    const varA = a => sum(d.map(v => (v - dbar) ** 2)) / (K * (K * a + 1)); // Var(Σ w_i d_i), w ~ Dir(a,…,a)
    const mc = {}; const R2 = rng(20261127);
    for (const a of [0.5, 1, 2, 5, 20]) { const v = []; for (let it = 0; it < 20000; it++) { const w = dirichlet(K, a, R2); v.push(sum(w.map((x, i) => x * d[i]))); } mc['alpha_' + a] = { E_analitic: r(dbar, 3), E_MC: r(mean(v), 3), SD_analitic: r(Math.sqrt(varA(a)), 3), SD_MC: r(Math.sqrt(sum(v.map(x => (x - mean(v)) ** 2)) / (v.length - 1)), 3), P5: r(quant(v, 0.05), 2), P95: r(quant(v, 0.95), 2), P_peste_50: r(v.filter(x => x >= 50).length / v.length, 4) }; }
    const loo = keys.map((k, i) => ({ fara: k, scor: r(mean(d.filter((_, j) => j !== i)), 2) }));
    const geo = Math.exp(mean(d.map(v => Math.log(Math.max(v, 1e-9)))));
    const gr3 = sc.groups;
    OUT.scor = { componente: sc.ind, indicatori: gr3, scor_media_7: r(sc.dim, 3), media_3_indicatori: r(mean(Object.values(gr3)), 3), D3_necalculat_plafon: sc.d3raw,
      H7_momente_Dirichlet: mc, leave_one_out: loo, agregari_alternative: { media_aritmetica: r(dbar, 2), media_geometrica: r(geo, 2), minimul_non_compensator: Math.min(...d), mediana: quant(d, 0.5), media_3_indicatori: r(mean(Object.values(gr3)), 2), minimul_pe_indicatori: Math.min(...Object.values(gr3)) },
      nota_MC_istoric: 'v1 baseline. The values 0.68 / 0.70 and 41.5–69.2 / 41.9–68.9 come from simulations without the ODIN cap on D3 (D3 = 100): pipeline.py (weights + thresholds + partial codes) and statistica.py (another generator, another set of perturbations). The v1 value with the cap is P = 0.503 and 39.7–58.8 (scripts/sensibilitate_plafon_odin.js). The simulation here varies only the weights and gives 40.0–58.8 (α = 1), almost identical to 39.7–58.8: the uncertainty of the capped score comes almost entirely from the weights; the thresholds and partial codes add very little. The primary result is methodology v2.2 (47.2, 90% interval 31.3–67.6).' };

    // D3: variants
    const reg = parseCSV(await get('data/team4/analysis/out/igi_regularity_24m.csv'));
    const lagS = x => x <= 30 ? 1 : x <= 60 ? 2 / 3 : x <= 90 ? 1 / 3 : 0;
    const last12 = reg.slice(-12), pub = reg.filter(o => o.status === 'publicat'), lags12 = last12.filter(o => o.lag_days !== '').map(o => +o.lag_days);
    const regularity = pub.length / reg.length, medLag = quant(lags12, 0.5);
    const best = k => Math.max(+base.core[k].a, +base.core[k].b, +base.core[k].c), app = Object.keys(base.core).filter(k => base.core[k].applies), structured = app.filter(k => best(k) >= 2);
    const v1 = 100 * (0.5 * lagS(medLag) + 0.5 * regularity), v2 = 100 * (0.5 * mean(lags12.map(lagS)) + 0.5 * regularity), v3 = v1 * structured.length / app.length;
    const scoreWith = d3 => { const dd = [...d]; dd[2] = d3; return r(mean(dd), 2); };
    const cat = s => s >= 75 ? 'very high' : s >= 50 ? 'high' : s >= 25 ? 'low' : 'very low';
    OUT.D3 = { luni_24: reg.length, luni_publicate: pub.length, regularitate: r(regularity, 4), intarziere_mediana_ultimele_12: medLag, pondere_sub_30_zile_ultimele_12: r(lags12.filter(x => x <= 30).length / lags12.length, 3), serii_aplicabile: app.length, serii_structurate: structured.length, serii_structurate_lista: structured,
      variante: [
        { v: '1. original (median of the last 12 months + regularity)', D3: r(v1, 1), cu_plafon_ODIN: r(Math.min(v1, sc.ind.D1), 1), scor: scoreWith(Math.min(v1, sc.ind.D1)) },
        { v: '2. mean over releases (the lag score for each month)', D3: r(v2, 1), cu_plafon_ODIN: r(Math.min(v2, sc.ind.D1), 1), scor: scoreWith(Math.min(v2, sc.ind.D1)) },
        { v: '3. mean over the applicable series (series without a structured release = 0)', D3: r(v3, 1), scor: scoreWith(v3) },
        { v: '4. conditional on the series produced and structured', D3: r(v1, 1), scor_daca_nu_ar_fi_plafonat: scoreWith(v1) },
        { v: '5. missing series represented explicitly (= variant 3; the ODIN cap gives the same order of magnitude)', D3: r(v3, 1), scor: scoreWith(v3) }
      ].map(o => ({ ...o, categorie: cat(o.scor || o.scor_daca_nu_ar_fi_plafonat) })),
      concluzie: 'An unmodified D3 = 100 comes from calculating it only on the structured monthly series (median lag in the last 12 months ≤ 30 days and 24/24 months published). With the missing series represented explicitly, D3 falls to the level of the ODIN cap or below it; the cap D3 ≤ D1 already captures most of the problem (v1 baseline).' };

    // exact Shapley values for all interventions (2^14 = 16,384 subsets)
    const nF = eng.fixes.length, val = new Float64Array(1 << nF);
    for (let m = 0; m < (1 << nF); m++) { const s = eng.romania(); for (let i = 0; i < nF; i++) if (m & (1 << i)) eng.fixes[i][3](s); val[m] = eng.score(s).dim; }
    const fact = [1]; for (let i = 1; i <= nF; i++) fact[i] = fact[i - 1] * i;
    const pc = m => { let c2 = 0; while (m) { c2 += m & 1; m >>>= 1; } return c2; };
    const sh = Array(nF).fill(0);
    for (let m = 0; m < (1 << nF); m++) { const s = pc(m); for (let i = 0; i < nF; i++) if (!(m & (1 << i))) sh[i] += fact[s] * fact[nF - s - 1] / fact[nF] * (val[m | (1 << i)] - val[m]); }
    const full = val[(1 << nF) - 1] - val[0], indiv = eng.fixes.map((_, i) => val[1 << i] - val[0]);
    // pairwise interactions
    const pairs = []; for (let i = 0; i < nF; i++) for (let j = i + 1; j < nF; j++) { const it = val[(1 << i) | (1 << j)] - val[1 << i] - val[1 << j] + val[0]; if (Math.abs(it) > 0.05) pairs.push({ i, j, interactiune: r(it, 2) }); }
    OUT.Shapley = { baza: r(val[0], 3), toate: r(val[(1 << nF) - 1], 3), castig_total: r(full, 3), suma_Shapley: r(sum(sh), 3), eficienta_verificata: Math.abs(sum(sh) - full) < 1e-9, suma_castigurilor_individuale: r(sum(indiv), 3),
      interventii: eng.fixes.map((fx, i) => ({ id: i, cine: fx[0], ce: fx[1], componente: fx[2], castig_individual: r(indiv[i], 2), Shapley: r(sh[i], 2) })).sort((x, y) => y.Shapley - x.Shapley), interactiuni_perechi: pairs,
      nota: 'v1 baseline. The score with all interventions (' + r(val[(1 << nF) - 1], 1) + ') is a counterfactual scenario under the current scoring rules, not a prediction. The sum of the individual gains (' + r(sum(indiv), 2) + ') differs from the combined gain (' + r(full, 2) + ') through overlaps: ' + (pairs.length ? pairs.map(p => 'interventions ' + p.i + ' and ' + p.j + ' (' + p.interactiune + ')').join(', ') : 'no pair above 0.05 points') + '. The Shapley values add up exactly to the combined gain.' };

    /* ================= Intervention optimisation: score–effort Pareto frontier (HYPOTHETICAL SCENARIO) ================= */
    // Hypothetical effort, not an official cost: 1 = only publishing what exists; 2 = aggregation from existing registers; 3 = new collection.
    const EFF = [1, 2, 1, 1, 1, 1, 1, 1, 2, 1, 1, 3, 1, 1];
    const PRIV = [0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0]; // 1 = raises the small-cell risk; needs rounding or suppression before publication
    const pts = []; for (let m = 0; m < (1 << nF); m++) { let e = 0, pv = 0; for (let i = 0; i < nF; i++) if (m & (1 << i)) { e += EFF[i]; pv += PRIV[i]; } pts.push({ m, scor: val[m], efort: e, risc: pv }); }
    const front = []; for (const p of pts) { if (!pts.some(q => q.efort <= p.efort && q.scor >= p.scor + 1e-9 && (q.efort < p.efort || q.scor > p.scor + 1e-9))) front.push(p); }
    const uniq = {}; front.forEach(p => { const k = p.efort; if (!uniq[k] || uniq[k].scor < p.scor) uniq[k] = p; });
    const ids = m => eng.fixes.map((_, i) => i).filter(i => m & (1 << i));
    const budget = B => { let best = null; for (const p of pts) if (p.efort <= B && (!best || p.scor > best.scor + 1e-9 || (Math.abs(p.scor - best.scor) < 1e-9 && p.efort < best.efort))) best = p; return { buget: B, scor: r(best.scor, 2), efort: best.efort, interventii: ids(best.m), risc_celule_mici: best.risc }; };
    const pubOnly = (() => { let m = 0; EFF.forEach((e, i) => { if (e === 1) m |= 1 << i; }); return { interventii: ids(m), scor: r(val[m], 2) }; })();
    OUT.Optimizare = { ETICHETA: 'HYPOTHETICAL SCENARIO: the effort (1 publishing, 2 aggregation from registers, 3 new collection) is a team classification, not an official cost.', efort_ipotetic: EFF, risc_confidentialitate: PRIV,
      frontiera_Pareto: Object.values(uniq).sort((a, b) => a.efort - b.efort).map(p => ({ efort: p.efort, scor: r(p.scor, 2), interventii: ids(p.m), risc_celule_mici: p.risc })),
      buget: [3, 6, 9, 12, 15].map(budget), doar_publicare: pubOnly,
      nota: 'v1 baseline. The scores are counterfactuals under the current rules, not predictions. The interventions flagged with risk (all citizenships, counties, disability) must be accompanied by rounding or suppression.' };

    /* ================= NLP: per-class metrics, agreement, prevalence ================= */
    const n6 = parseCSVq(await get('data/team4/analysis/nlp/N6_validare_manuala_etichetata.csv'));
    const KV = await get("data/team4/analysis/statistica/kappa_validare.json", "json");
    const wil = (k, n) => { if (!n) return [null, null]; const z = 1.96, p = k / n, den = 1 + z * z / n, c0 = (p + z * z / (2 * n)) / den, h = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den; return [r(c0 - h, 3), r(c0 + h, 3)]; };
    const byV = {}; n6.forEach(o => { const v = (o.verdict || '').split(' (')[0].trim(); const ok1 = o.decizie_audit_corecta === '1' || o.decizie_audit_corecta === '1.0'; (byV[v] = byV[v] || { n: 0, corecte: 0 }); byV[v].n++; if (ok1) byV[v].corecte++; });
    Object.values(byV).forEach(o => { o.acuratete = r(o.corecte / o.n, 3); o.IC95_Wilson = wil(o.corecte, o.n); });
    const accs = Object.values(byV).map(o => o.corecte / o.n), nAll = n6.length, okAll = sum(Object.values(byV).map(o => o.corecte));
    const kap = (a, b) => { const n = a.length, po = a.filter((x, i) => x === b[i]).length / n, pa = mean(a), pb = mean(b), pe = pa * pb + (1 - pa) * (1 - pb); return { n, acord: r(po, 3), kappa: r((po - pe) / (1 - pe), 3), PABAK: r(2 * po - 1, 3), prevalenta_coder1: r(pa, 3), prevalenta_coder2: r(pb, 3) }; };
    const pick = (o, k) => o[k] === '' || o[k] == null ? null : (+o[k] >= 1 ? 1 : 0);
    const pv = n6.map(o => [pick(o, 'corect_valoare(0/1)'), pick(o, 'coder2_value_correct')]).filter(x => x[0] != null && x[1] != null);
    OUT.NLP = { esantion: nAll, decizie_corecta: okAll, acuratete_decizie: r(okAll / nAll, 4), IC95_Wilson: wil(okAll, nAll), pe_clase_verdict: byV, acuratete_echilibrata_pe_clase: r(mean(accs), 4),
      acord_valoare: (() => { const kv = KV.N6_extraction.value_correct; return { n: kv.n, acord: kv.agreement, kappa: kv.kappa, kappa_IC95: kv.kappa_CI95_bootstrap, PABAK: r(2 * kv.agreement - 1, 3), sursa: "statistica/kappa_validare.json (the coder 1 column is not in the public CSV)" }; })(),
      topicuri_NMF: { calculate_pe_limba: 8, raportate: 7, motiv: 'T7 (RO) contains names of people from the author list and is withdrawn (do no harm); hence “8” in the code and “7” in the text. Both are correct, with the reason written down.' },
      regula_subtotal_20pct: 'nlp.py, lines 170–172: a value below 20% of the reference total is flagged “possible sub-total”. The rule is circular for H1: a real undercount would automatically be classified as a subpopulation. Interpretation correction: the flag stays only a screening signal; the scope (subpopulation or undercount) is decided from the text of the sentence (the scope_specific column), not from the size.',
      nota_kappa: 'Kappa 0.25 with 87.5% agreement is the prevalence paradox: almost all values are correct for both coders, so the expected agreement is very high. PABAK shows the adjusted agreement; the real problem remains that the second coder is AI-assisted, not human.' };

    /* ================= Synthetic benchmark with injected errors (SIMULATION) ================= */
    const RB = rng(777), pois = l => { if (l > 50) { const u = RB(), v = RB(); return Math.max(0, Math.round(l + Math.sqrt(l) * Math.sqrt(-2 * Math.log(u || 1e-12)) * Math.cos(2 * Math.PI * v))); } let L = Math.exp(-l), k = 0, p = 1; do { k++; p *= RB(); } while (p > L); return k - 1; };
    const round5 = x => 5 * Math.round(x / 5);
    const classify = (igi, tot, ua) => { const cT = Math.abs(igi - tot) <= 2, cU = Math.abs(igi - ua) <= 2; return cT && !cU ? 'total' : cU && !cT ? 'ua' : cT && cU ? 'ambiguu' : 'niciunul'; };
    const scen = { 'no_change (negative control)': () => null, 'temporary_change_2_months': () => { const s = 6 + Math.floor(RB() * 12); return [s, s + 2]; }, 'permanent_change': () => { const s = 6 + Math.floor(RB() * 12); return [s, 22]; }, 'temporary_change_1_month': () => { const s = 6 + Math.floor(RB() * 14); return [s, s + 1]; } };
    const bench = {};
    for (const SH of [[0.03, 0.15], [0.5, 0.95]]) for (const [name0, gen] of Object.entries(scen)) { const name = name0 + (SH[0] < 0.4 ? " · UA 3–15% of total" : " · UA 50–95% of total (hard case, like August 2026)");
      let tp = 0, fp = 0, fn = 0, tn = 0, amb = 0, detectedSeries = 0, locErr = [];
      for (let rep = 0; rep < 2000; rep++) {
        const win = gen(), lamT = 40 + RB() * 120, share = SH[0] + RB() * (SH[1] - SH[0]); let firstTrue = null, firstDet = null, anyDet = false;
        for (let t = 0; t < 22; t++) {
          const ua = pois(lamT * share), oth = pois(lamT * (1 - share)), tot = ua + oth, isTot = win && t >= win[0] && t < win[1];
          const igi = isTot ? tot : ua, c2 = classify(igi, round5(tot), round5(ua));
          if (c2 === 'ambiguu') amb++;
          const det = c2 === 'total';
          if (det && isTot) tp++; else if (det && !isTot) fp++; else if (!det && isTot) fn++; else tn++;
          if (isTot && firstTrue == null) firstTrue = t; if (det && firstDet == null) firstDet = t; if (det) anyDet = true;
        }
        if (anyDet) detectedSeries++; if (firstTrue != null && firstDet != null) locErr.push(Math.abs(firstDet - firstTrue));
      }
      const prec = tp / (tp + fp || 1), rec = tp / (tp + fn || 1);
      bench[name] = { serii: 2000, luni_pozitive: tp + fn, precizie: r(prec, 4), recall: r(rec, 4), F1: r(2 * prec * rec / (prec + rec || 1), 4), rata_fals_pozitive: r(fp / (fp + tn || 1), 5), luni_ambigue: amb, serii_cu_alarma: detectedSeries, eroare_localizare_medie_luni: locErr.length ? r(mean(locErr), 3) : null };
    }
    // coherence: injected discrepancy vs legitimate rounding
    const coh = {};
    for (const mag of [0, 10, 25, 50, 100]) { let flagDet = 0, flag2pct = 0; for (let rep = 0; rep < 3000; rep++) { const m12 = Array.from({ length: 12 }, () => pois(20 + RB() * 200)), trueSum = sum(m12), pub = sum(m12.map(round5)), nat = trueSum + mag; const dif = Math.abs(nat - pub); if (dif > 24) flagDet++; if (dif / pub > 0.02) flag2pct++; } coh['discrepanta_' + mag] = { regula_determinista_peste_24: r(flagDet / 3000, 4), regula_relativa_peste_2pct: r(flag2pct / 3000, 4) }; }
    // stock vs cumulative: the “zero decreases in 54 months” rule
    const sc2 = {};
    for (const exitRate of [0, 0.005, 0.01, 0.02, 0.04]) { let zero = 0; for (let rep = 0; rep < 3000; rep++) { let S2 = 50000, dec = 0; for (let t = 0; t < 54; t++) { const gT = pois(3000 * (t < 6 ? 5 : 1) * (0.5 + RB())), ex = exitRate * S2 * (0.5 + RB()); const nS = S2 + gT - ex; if (nS < S2) dec++; S2 = nS; } if (dec === 0) zero++; } sc2['iesiri_' + exitRate] = { P_zero_scaderi: r(zero / 3000, 4) }; }
    OUT.Benchmark = { ETICHETA: 'SYNTHETIC VALIDATION. The results show how the rules behave on generated data, not their performance on real errors.', scop_H1: bench, coerenta_H4_D6: coh, stoc_vs_cumul_H2: sc2,
      interpretare: 'The rounding-compatibility rule also detects one-month temporary changes (unlike a single PELT change point). The deterministic rule (|dif| > 24) gives no false alarms under pure rounding, but misses small discrepancies; the 2% rule depends on the annual volume. “Zero decreases” also occurs for a true stock with small exits, so on its own it does not prove a cumulative count.' };

    /* ================= Conceptual behaviour: hypothetical statistical systems (SCENARIOS) ================= */
    const mk = f => { const s = eng.romania(); f(s); return eng.score(s); };
    const allCore = (s, lvl) => Object.keys(s.core).forEach(k => { if (s.core[k].applies) { s.core[k].a = 0; s.core[k].b = lvl; s.core[k].c = 0; } });
    const allYes = o => Object.keys(o).forEach(k => o[k] = 'yes');
    const perfect = s => { allCore(s, 3); allYes(s.dims); allYes(s.meta); allYes(s.find); s.lag = 10; s.pub = s.exp; s.coh.forEach(c => { c.type = 'aligned'; c.nat = c.ref; }); };
    const SC = {
      'produced but not public (nothing national)': mk(s => { allCore(s, 0); }),
      'public, scanned PDFs only': mk(s => { perfect(s); allCore(s, 1); }),
      'structured, with the wrong population definition': mk(s => { perfect(s); s.meta.pop = 'no'; s.meta.concept = 'no'; s.coh.forEach(c => { c.type = 'different'; }); }),
      'up to date, but only for a subpopulation (partial)': mk(s => { perfect(s); allCore(s, 2); }),
      'complete, but impossible to find': mk(s => { perfect(s); Object.keys(s.find).forEach(k => s.find[k] = 'no'); }),
      'complete system (reference)': mk(s => perfect(s))
    };
    const v = k => SC[k].ind;
    const CT = [];
    const exp = (name, cond, det) => CT.push({ test: name, trecut: !!cond, detaliu: det });
    exp('Nothing published nationally → D1 = 0 and D2 = 0, and D3 cannot exceed D1', v('produced but not public (nothing national)').D1 === 0 && v('produced but not public (nothing national)').D2 === 0 && v('produced but not public (nothing national)').D3 === 0, JSON.stringify(v('produced but not public (nothing national)')));
    exp('PDF only → D1 = 100, but D2 = 0 (format is penalised separately from availability)', v('public, scanned PDFs only').D1 === 100 && v('public, scanned PDFs only').D2 === 0, JSON.stringify(v('public, scanned PDFs only')));
    exp('Wrong definition → D5 and D6 fall, D1/D2 stay 100 (the problem is interpretation, not availability)', v('structured, with the wrong population definition').D1 === 100 && v('structured, with the wrong population definition').D2 === 100 && v('structured, with the wrong population definition').D5 < 100 && v('structured, with the wrong population definition').D6 === 0, JSON.stringify(v('structured, with the wrong population definition')));
    exp('Subpopulation only (code 2) → D2 = 50, D1 = 100', v('up to date, but only for a subpopulation (partial)').D2 === 50 && v('up to date, but only for a subpopulation (partial)').D1 === 100, JSON.stringify(v('up to date, but only for a subpopulation (partial)')));
    exp('Impossible to find → only D7 = 0; the rest stay 100', v('complete, but impossible to find').D7 === 0 && ['D1', 'D2', 'D4', 'D5', 'D6'].every(k => v('complete, but impossible to find')[k] === 100), JSON.stringify(v('complete, but impossible to find')));
    exp('Complete system → score 100', Math.abs(SC['complete system (reference)'].dim - 100) < 1e-9, String(SC['complete system (reference)'].dim));
    OUT.Scenarii = { ETICHETA: 'HYPOTHETICAL SCENARIOS built with the app engine (v1 baseline); they show the logical response of the indicators, not real data.',
      scoruri: Object.fromEntries(Object.entries(SC).map(([k, r]) => [k, { componente: r.ind, indicatori: r.groups, scor: r1(r.dim, 1) }])), teste: CT,
      limita_cunoscuta: 'Justified suppression of small cells has no separate code in the current engine: a breakdown protected by suppression gets “partial”, not “yes”. A “justified protected” code is proposed in the codebook (CODEBOOK.md), not implemented in the score.' };
    function r1(x, n) { return Math.round(x * 10 ** n) / 10 ** n; }

    /* ================= automated tests (properties) ================= */
    const T = [];
    const ok = (name, cond, det) => T.push({ test: name, trecut: !!cond, detaliu: det });
    ok('v1 baseline: the components are in [0, 100]', d.every(v => v >= 0 && v <= 100), d.join(', '));
    ok('ODIN cap: D3 ≤ D1', sc.ind.D3 <= sc.ind.D1, sc.ind.D3 + ' ≤ ' + sc.ind.D1);
    ok('v1 baseline: score = mean of the 7 components', Math.abs(sc.dim - dbar) < 1e-9, r(sc.dim, 4));
    ok('Indicators = mean of their components', Math.abs(gr3.I1 - r(mean([sc.ind.D1, sc.ind.D7]), 1)) < 1e-9 && Math.abs(gr3.I3 - r(mean([sc.ind.D3, sc.ind.D4]), 1)) < 1e-9, JSON.stringify(gr3));
    ok('Invariance to permuting the coherence checks', (() => { const s2 = structuredClone(base); s2.coh.reverse(); return Math.abs(eng.score(s2).dim - sc.dim) < 1e-9; })(), 'order of checks C01–C13 reversed');
    ok('Invariance to duplicating a check? (no: a duplicated check changes D6, so duplicates must be removed at input)', (() => { const s2 = structuredClone(base); s2.coh.push(structuredClone(s2.coh[0])); return eng.score(s2).ind.D6 !== sc.ind.D6; })(), 'sensitivity test: confirms that D6 is not invariant to duplicates');
    ok('Monotonicity: no single intervention lowers the score', indiv.every(x => x >= -1e-9), indiv.map(x => r(x, 2)).join(', '));
    ok('Monotonicity over all ' + (1 << nF).toLocaleString('en-GB') + ' combinations (adding an intervention never lowers the score)', (() => { for (let m = 0; m < (1 << nF); m++) for (let i = 0; i < nF; i++) if (!(m & (1 << i)) && val[m | (1 << i)] < val[m] - 1e-9) return false; return true; })(), '');
    ok('Dirichlet moments: MC mean = analytic mean (±0.2)', Math.abs(mc.alpha_1.E_MC - mc.alpha_1.E_analitic) < 0.2, mc.alpha_1.E_MC + ' vs ' + mc.alpha_1.E_analitic);
    ok('Dirichlet moments: MC SD = analytic SD (±3%)', Math.abs(mc.alpha_1.SD_MC / mc.alpha_1.SD_analitic - 1) < 0.03, mc.alpha_1.SD_MC + ' vs ' + mc.alpha_1.SD_analitic);
    ok('Shapley: sum = combined gain', OUT.Shapley.eficienta_verificata, OUT.Shapley.suma_Shapley + ' = ' + OUT.Shapley.castig_total);
    ok('H1: Eurostat values in the CSV = raw extract', OUT.H1.toate_valorile_Eurostat_identice_cu_CSV_H1, '22 months');
    ok('H1: one-sided McNemar ≈ 6.06e-5 and two-sided ≈ 1.21e-4', Math.abs(OUT.H1.mcnemar_exact_p_unilateral - 6.0558e-5) < 1e-8 && Math.abs(OUT.H1.mcnemar_exact_p_bilateral - 1.2112e-4) < 1e-8, OUT.H1.mcnemar_exact_p_unilateral + ' / ' + OUT.H1.mcnemar_exact_p_bilateral);
    ok('H2: slope and intercept reproduce statistica.py', Math.abs(f.b - 1.02066) < 1e-4 && Math.abs(f.a + 418.92) < 0.05, f.b + ', ' + f.a);
    ok('v1 baseline score = 49.8', r(sc.dim, 1) === 49.8, r(sc.dim, 3));
    (OUT.Scenarii.teste || []).forEach(t => T.push({ test: "Scenario: " + t.test, trecut: t.trecut, detaliu: t.detaliu }));
    /* International pilot (AI-assisted coding, checked blind by two people and adjudicated): same engine, same rules */
    try {
      const P = await get('data/team4/analysis/pilot/pilot_tari.json', 'json'), ps = {};
      P.tari.forEach(t => { const s = eng.score(t); ps[t.cod] = { scor: r(s.dim, 1), componente: s.ind, indicatori: s.groups, d3_inainte_de_plafon: s.d3raw }; });
      OUT.Pilot = { ETICHETA: 'Preliminary AI-assisted coding (v1 baseline engine); to be checked by a person.', scoruri: ps };
      ok('Pilot, v1 baseline: Bulgaria = 53.4 and Poland = 76.5 with the unchanged engine', ps.BG && ps.PL && ps.BG.scor === 53.4 && ps.PL.scor === 76.5, ps.BG && ps.PL ? ps.BG.scor + ' / ' + ps.PL.scor : 'missing');
      ok('Pilot: D3 ≤ D1 (the ODIN cap) in both countries', P.tari.every(t => { const s = eng.score(t); return s.ind.D3 <= s.ind.D1; }), 'BG ' + ps.BG.componente.D3 + ' ≤ ' + ps.BG.componente.D1 + ' · PL ' + ps.PL.componente.D3 + ' ≤ ' + ps.PL.componente.D1);
    } catch (e) { ok('Pilot: the file loads', false, String(e)); }
    /* Codebook L1: elements coded “partial” only because the source was temporarily unreachable → lower (no) and upper (yes) bound */
    try {
      const P = await get('data/team4/analysis/pilot/pilot_tari.json', 'json');
      const lim = (st, keys) => { const lo = JSON.parse(JSON.stringify(st)), hi = JSON.parse(JSON.stringify(st)); keys.forEach(k => { lo.find[k] = 'no'; hi.find[k] = 'yes'; }); return [r(eng.score(lo).dim, 1), r(eng.score(st).dim, 1), r(eng.score(hi).dim, 1)]; };
      const bg = P.tari.find(t => t.cod === 'BG');
      OUT.Limite_L1 = { ETICHETA: 'Bounds for temporarily unreachable access (codebook L1, v1 baseline). The main score does not change.',
        Romania: { elemente: ['D7 · stable_site (intermittent 502 errors at IGI)'], inferior_principal_superior: lim(base, ['stable_site']) },
        Bulgaria: { elemente: ['D7 · stable_portal (the portal returned 403 twice)'], inferior_principal_superior: lim(bg, ['stable_portal']) } };
      const tp = JSON.parse(JSON.stringify(base)); tp.dims.age = 'protected';
      OUT.Cod_protejat_L2 = { ETICHETA: 'The “protected” code (codebook L2) counts as “yes”. In Romania\'s coding no breakdown is partial because of suppression, so the score does not change.',
        test_age_protected: r(eng.score(tp).ind.D4, 1) };
      ok('L1: the bounds bracket the v1 baseline score (Romania)', OUT.Limite_L1.Romania.inferior_principal_superior[0] <= 49.8 && OUT.Limite_L1.Romania.inferior_principal_superior[2] >= 49.8, OUT.Limite_L1.Romania.inferior_principal_superior.join(' / '));
      ok('L2: “protected” counts as “yes” in D4', OUT.Cod_protejat_L2.test_age_protected === 40, 'D4 with age protected = ' + OUT.Cod_protejat_L2.test_age_protected);
    } catch (e) { ok('L1/L2: calculation', false, String(e)); }
    OUT.teste ={ total: T.length, trecute: T.filter(t => t.trecut).length, lista: T };
    window.AUDIT = OUT; return OUT;
  }
  window.runAudit = run;
})();
