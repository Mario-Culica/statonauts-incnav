const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const crypto = require('node:crypto');
const { createTeam4Engine } = require('../assets/js/team4-engine.js');
const data = require('../data/team4/analysis/out/results.json');
const engine = createTeam4Engine(data);
test('The baseline score reproduces the supplied results, with D3 capped at D1 (ODIN)', () => {
 const result = engine.score(engine.romania());
 for(const indicator of data.indicators) {
  const expected = indicator.code === 'D3' ? Math.min(indicator.score, result.ind.D1) : indicator.score;
  assert.equal(result.ind[indicator.code], expected);
 }
 assert.equal(result.d3raw, 100);
 assert.equal(result.ind.D3, 66.7);
 assert.equal(result.dim.toFixed(1), '49.8');
});
test('Without the cap, the engine gives the original archive score (54.6)', () => {
 const result = engine.score(engine.romania());
 const vals = Object.entries(result.ind).map(([k, v]) => k === 'D3' ? result.d3raw : v);
 assert.equal(Math.round(vals.reduce((a, b) => a + b, 0) / vals.length * 10) / 10, (data.sensitivity.d3_cap_odin || {}).dimension_without_cap ?? data.sensitivity.dimension_mean_equal_weights);
});
test('All 14 interventions reach 100 (the first 12 reach 97.1)', () => {
 const state = engine.romania();
 engine.fixes.forEach(fix => fix[3](state));
 assert.equal(engine.score(state).dim.toFixed(1), '100.0');
 const first12 = engine.romania(); engine.fixes.slice(0, 12).forEach(fix => fix[3](first12));
 assert.equal(engine.score(first12).dim.toFixed(1), '97.1');
});
test('All 2^n combinations (16,384 for 14 interventions) keep scores finite and within 0–100', () => {
 for(let mask=0;mask<2**engine.fixes.length;mask++) {
  const state = engine.romania();
  engine.fixes.forEach((fix,i) => { if(mask & (1<<i)) fix[3](state); });
  const result = engine.score(state);
  assert.ok(result.dim >= 49.8 && result.dim <= 100);
  Object.values(result.ind).forEach(v => assert.ok(Number.isFinite(v) && v >= 0 && v <= 100));
  assert.ok(result.ind.D3 <= result.ind.D1);
 }
});
const TEXT=['.csv','.md','.json','.py','.txt','.html','.htm','.ipynb','.sh','.js','.css','.xml','.svg'];
test('Imported files match the SHA-256 register', () => {
 const provenance = require('../data/provenance.json');
 assert.ok(provenance.files.length >= 84);
 for(const entry of provenance.files) {
  let buffer=fs.readFileSync(require('node:path').join(__dirname,'..',entry.site_path));
  // same rule as reproducere.html and the register: text files are hashed with CRLF line endings normalised to LF
  if(TEXT.includes(require('node:path').extname(entry.site_path).toLowerCase())) buffer=Buffer.from(buffer.toString('latin1').replace(/\r\n/g,'\n'),'latin1');
  assert.equal(crypto.createHash('sha256').update(buffer).digest('hex'),entry.sha256,entry.site_path);
  assert.ok(entry.archive_match===true || Boolean(entry.redaction));
 }
});

test('The coding sheet alone gives the published v2.2 scores (team4-sheet-scorer.js)', () => {
 require('../assets/js/team4-sheet-scorer.js');
 const S = globalThis.Team4Sheet;
 const rows = S.parseCsv(fs.readFileSync(require('node:path').join(__dirname,'..','data/team4/analysis/v2/coding_sheet_v2_RO_BG_PL_human_adjudicated.csv'),'utf8'));
 const R = require('../data/team4/analysis/v2/rezultate_v2.json');
 for (const c of ['RO','BG','PL']) {
  const rc = rows.filter(r => r.country === c), x = S.scoreWithBounds(rc);
  assert.equal(x.score, R.tari[c].scor, c);
  assert.deepEqual(x.components, R.tari[c].componente, c);
  assert.deepEqual(x.bounds, [R.tari[c].limite_necunoscute['necunoscut = 0'], R.tari[c].limite_necunoscute['necunoscut = 1']], c);
 }
});
