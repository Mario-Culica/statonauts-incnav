/*
 * Sensibilitatea scorului D1–D7 cu D3 plafonat la D1 (regula ODIN, fișa ODD 17.18.1).
 *
 * Reface procedura Monte Carlo din data/team4/analysis/pipeline.py (secțiunea 9):
 * 20.000 de extrageri, ponderi Dirichlet(1,...,1), coduri parțiale variate uniform ±0,25,
 * pragul de întârziere ±15 zile, pragurile categoriilor ±5. Singura diferență: D3 = min(D3, D1).
 * Generatorul de numere aleatoare nu e cel din NumPy, deci valorile pot diferi cu ±0,1–0,2.
 * Fără plafon, scriptul reproduce rezultatul original (41,4–69,2 față de 41,5–69,2 în pipeline).
 *
 * Rulare: node scripts/sensibilitate_plafon_odin.js
 */
'use strict';
function mulberry32(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

// Intrările României, din data/team4/analysis/out/indicator_scores.csv și coherence_checks.csv
const D1 = 100 * 4 / 6;                     // 4 din 6 statistici de bază publicate național
const COH = [1, 1, 0.5, 1, 1, 0.25, 0.25, 1, 0, 0, 0, 0, 0]; // punctele celor 13 verificări D6
const LAG = 14, REG = 1;                    // întârziere mediană (zile), regularitate pe 24 de luni

function run(cap, seed = 2026, N = 20000) {
  const R = mulberry32(seed), U = (a, b) => a + (b - a) * R();
  const ds = [], cats = { 'foarte scăzut': 0, 'scăzut': 0, 'ridicat': 0, 'foarte ridicat': 0 };
  for (let k = 0; k < N; k++) {
    const s = new Array(7);
    s[0] = D1;
    s[1] = 100 * (U(.25, .75) + U(.25, .75) + U(.25, .75)) / 6;
    s[3] = 100 * (1 + U(.25, .75)) / 5;
    s[6] = 100 * (2 + U(.25, .75) + U(.25, .75)) / 6;
    s[4] = 100 * (U(.25, .75) + 3 + 1) / 7;
    const pts = COH.map(p => (p === 0 || p === 1) ? p : U(Math.max(0, p - .25), Math.min(1, p + .25)));
    s[5] = 100 * pts.reduce((a, b) => a + b, 0) / pts.length;
    const sh = U(-15, 15), ls = LAG <= 30 + sh ? 1 : LAG <= 60 + sh ? 2 / 3 : 1 / 3;
    s[2] = 100 * (.5 * ls + .5 * REG);
    if (cap) s[2] = Math.min(s[2], s[0]);
    const e = s.map(() => -Math.log(1 - R())), se = e.reduce((a, b) => a + b, 0);
    const d = s.reduce((a, v, i) => a + v * e[i] / se, 0);
    const thr = U(-5, 5);
    cats[d >= 75 + thr ? 'foarte ridicat' : d >= 50 + thr ? 'ridicat' : d >= 25 + thr ? 'scăzut' : 'foarte scăzut']++;
    ds.push(d);
  }
  ds.sort((a, b) => a - b);
  const q = p => +ds[Math.floor(p * (N - 1))].toFixed(1);
  return { p05: q(.05), p50: q(.5), p95: q(.95), categorii: Object.fromEntries(Object.entries(cats).map(([k, v]) => [k, +(v / N).toFixed(3)])) };
}

// Variantele de agregare din tabelul de sensibilitate
function agregari(v) {
  const m = a => a.reduce((x, y) => x + y, 0) / a.length;
  const w = (ws) => v.reduce((a, x, i) => a + x * ws[i], 0) / ws.reduce((a, b) => a + b, 0);
  const r = x => +x.toFixed(1);
  const out = {
    'ponderi egale': r(m(v)), 'utilizatori întâi (D1, D2, D5 ×2)': r(w([2, 2, 1, 1, 2, 1, 1])), 'doar nucleul (D1–D4)': r(m(v.slice(0, 4))),
    'calitate întâi (D5, D6 ×2)': r(w([1, 1, 1, 1, 2, 2, 1])), 'tip ODIN (D2, D5 ×2)': r(w([1, 2, 1, 1, 2, 1, 1])), 'medie geometrică': r(Math.exp(m(v.map(Math.log))))
  };
  v.forEach((_, i) => { out[`fără D${i + 1}`] = r(m(v.filter((_, j) => j !== i))); });
  return out;
}

const plafonat = [66.7, 25, 66.7, 30, 64.3, 46.2, 50];
const original = [66.7, 25, 100, 30, 64.3, 46.2, 50];
const rezultat = {
  cu_plafon_ODIN: { scor: +(plafonat.reduce((a, b) => a + b, 0) / 7).toFixed(1), monte_carlo: run(true), agregari: agregari(plafonat) },
  fara_plafon_verificare: { scor: +(original.reduce((a, b) => a + b, 0) / 7).toFixed(1), monte_carlo: run(false), agregari: agregari(original) }
};
if (typeof module !== 'undefined' && require.main === module) console.log(JSON.stringify(rezultat, null, 2));
if (typeof module !== 'undefined') module.exports = { run, agregari, rezultat };
