const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const crypto = require('node:crypto');
const { createTeam4Engine } = require('../team4-engine.js');
const data = require('../data/team4/analysis/out/results.json');
const engine = createTeam4Engine(data);
test('Scorul de bază reproduce rezultatele furnizate, cu D3 plafonat la D1 (ODIN)', () => {
 const result = engine.score(engine.romania());
 for(const indicator of data.indicators) {
  const expected = indicator.code === 'D3' ? Math.min(indicator.score, result.ind.D1) : indicator.score;
  assert.equal(result.ind[indicator.code], expected);
 }
 assert.equal(result.d3raw, 100);
 assert.equal(result.ind.D3, 66.7);
 assert.equal(result.dim.toFixed(1), '49.8');
});
test('Fără plafon, motorul ar da scorul original din arhivă (54,6)', () => {
 const result = engine.score(engine.romania());
 const vals = Object.entries(result.ind).map(([k, v]) => k === 'D3' ? result.d3raw : v);
 assert.equal(Math.round(vals.reduce((a, b) => a + b, 0) / vals.length * 10) / 10, (data.sensitivity.d3_cap_odin || {}).dimension_without_cap ?? data.sensitivity.dimension_mean_equal_weights);
});
test('Toate cele 14 intervenții duc la 100 (primele 12 la 97,1)', () => {
 const state = engine.romania();
 engine.fixes.forEach(fix => fix[3](state));
 assert.equal(engine.score(state).dim.toFixed(1), '100.0');
 const first12 = engine.romania(); engine.fixes.slice(0, 12).forEach(fix => fix[3](first12));
 assert.equal(engine.score(first12).dim.toFixed(1), '97.1');
});
test('Toate cele 2^n combinații (16.384 pentru 14 intervenții) păstrează scoruri finite și în intervalul 0–100', () => {
 for(let mask=0;mask<2**engine.fixes.length;mask++) {
  const state = engine.romania();
  engine.fixes.forEach((fix,i) => { if(mask & (1<<i)) fix[3](state); });
  const result = engine.score(state);
  assert.ok(result.dim >= 49.8 && result.dim <= 100);
  Object.values(result.ind).forEach(v => assert.ok(Number.isFinite(v) && v >= 0 && v <= 100));
  assert.ok(result.ind.D3 <= result.ind.D1);
 }
});
test('Fișierele importate corespund registrului SHA-256', () => {
 const provenance = require('../data/provenance.json');
 assert.ok(provenance.files.length >= 84);
 for(const entry of provenance.files) {
  const buffer=fs.readFileSync(require('node:path').join(__dirname,'..',entry.site_path));
  assert.equal(crypto.createHash('sha256').update(buffer).digest('hex'),entry.sha256);
  assert.ok(entry.archive_match===true || Boolean(entry.redaction));
 }
});
