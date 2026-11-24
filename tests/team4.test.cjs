const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const crypto = require('node:crypto');
const { createTeam4Engine } = require('../team4-engine.js');
const data = require('../data/team4/analysis/out/results.json');
const engine = createTeam4Engine(data);
test('Scorul de bază reproduce rezultatele furnizate pentru D1–D7', () => {
 const result = engine.score(engine.romania());
 for(const indicator of data.indicators) assert.equal(result.ind[indicator.code], indicator.score);
 assert.equal(result.dim, data.sensitivity.dimension_mean_equal_weights);
});
test('Toate intervențiile reproduc scenariul Team 4 de 97,1', () => {
 const state = engine.romania();
 engine.fixes.forEach(fix => fix[3](state));
 assert.equal(engine.score(state).dim.toFixed(1), '97.1');
});
test('Cele 4096 de combinații păstrează scoruri finite și în intervalul 0–100', () => {
 for(let mask=0;mask<2**engine.fixes.length;mask++) {
  const state = engine.romania();
  engine.fixes.forEach((fix,i) => { if(mask & (1<<i)) fix[3](state); });
  const result = engine.score(state);
  assert.ok(result.dim >= 54.6 && result.dim <= 100);
  Object.values(result.ind).forEach(v => assert.ok(Number.isFinite(v) && v >= 0 && v <= 100));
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
