/*
 * Acordul dintre codarea echipei și recodarea independentă a unui al doilea om.
 *
 * Rulare:  node recodare/kappa_recodare.js recodare/fisa_recodare_D1-D7.csv
 * Compară coloana „level” (0–3) cu codarea echipei din
 * data/team4/analysis/input/coding_sheet_core_statistics.csv, pe aceleași perechi statistică × canal național.
 * Raportează: acordul exact, kappa Cohen, kappa ponderat pătratic și lista dezacordurilor.
 * Nu are dependențe; merge cu orice Node.js recent.
 */
'use strict';
const fs = require('fs'), path = require('path');

function parseCSV(text) {
  const rows = []; let row = [], cur = '', q = false;
  text = text.replace(/^﻿/, '');
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) { if (c === '"' && text[i + 1] === '"') { cur += '"'; i++; } else if (c === '"') q = false; else cur += c; continue; }
    if (c === '"') q = true; else if (c === ',') { row.push(cur); cur = ''; } else if (c === '\n') { row.push(cur.replace(/\r$/, '')); rows.push(row); row = []; cur = ''; } else cur += c;
  }
  if (cur.length || row.length) { row.push(cur.replace(/\r$/, '')); rows.push(row); }
  const head = rows.shift();
  return rows.filter(r => r.length > 1).map(r => Object.fromEntries(head.map((h, i) => [h.trim(), (r[i] || '').trim()])));
}

function kappa(pairs, K, weighted) {
  const n = pairs.length; if (!n) return NaN;
  const O = Array.from({ length: K }, () => Array(K).fill(0)), ra = Array(K).fill(0), rb = Array(K).fill(0);
  pairs.forEach(([a, b]) => { O[a][b]++; ra[a]++; rb[b]++; });
  const w = (i, j) => weighted ? ((i - j) * (i - j)) / ((K - 1) * (K - 1)) : (i === j ? 0 : 1);
  let num = 0, den = 0;
  for (let i = 0; i < K; i++) for (let j = 0; j < K; j++) { num += w(i, j) * O[i][j] / n; den += w(i, j) * (ra[i] / n) * (rb[j] / n); }
  return den === 0 ? 1 : 1 - num / den;
}

const ROOT = path.join(__dirname, '..');
const file = process.argv[2] || path.join(__dirname, 'fisa_recodare_D1-D7.csv');
const team = parseCSV(fs.readFileSync(path.join(ROOT, 'data/team4/analysis/input/coding_sheet_core_statistics.csv'), 'utf8')).filter(r => r.channel_type === 'national');
const rec = parseCSV(fs.readFileSync(file, 'utf8'));
const key = r => r.stat_id + '|' + r.channel;
const T = new Map(team.map(r => [key(r), r]));

const pairs = [], diff = [], missing = [];
rec.forEach(r => {
  const t = T.get(key(r));
  if (!t) return;
  if (r.level === '' || isNaN(+r.level)) { missing.push(key(r)); return; }
  const a = +t.level, b = +r.level;
  if (a < 0 || a > 3 || b < 0 || b > 3) throw new Error('Nivel în afara scalei 0–3 la ' + key(r));
  pairs.push([a, b]);
  if (a !== b) diff.push(`${r.stat_id} ${r.statistic} · ${r.channel}: echipa ${a}, recodare ${b}${r.note ? ' (' + r.note + ')' : ''}`);
});

if (!pairs.length) { console.log('Fișa de recodare nu are încă niveluri completate (coloana „level”).'); process.exit(0); }
const exact = pairs.filter(([a, b]) => a === b).length / pairs.length;
const out = {
  perechi_comparate: pairs.length,
  necompletate: missing.length,
  acord_exact: +exact.toFixed(3),
  kappa_cohen: +kappa(pairs, 4, false).toFixed(3),
  kappa_ponderat_patratic: +kappa(pairs, 4, true).toFixed(3),
  dezacorduri: diff
};
console.log(JSON.stringify(out, null, 2));
console.log('\nCitire: kappa peste 0,8 = acord foarte bun; 0,6–0,8 = bun; 0,4–0,6 = moderat. Dezacordurile se discută și se trec, cu decizia, în documentație.');
