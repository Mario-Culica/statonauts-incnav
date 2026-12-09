/* Open data downloads: the main datasets (described) and every registered file from data/provenance.json, with size and SHA-256. */
(async function () {
  'use strict';
  var $ = function (s) { return document.querySelector(s); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var MAIN = [
    ['data/team4/analysis/v2/rezultate_v2.json', 'Results', 'Scores, indicators, components, intervals and the proposals path for Romania, Bulgaria and Poland.'],
    ['data/team4/analysis/v2/coduri_v2.json', 'Codes', 'Every code behind the scores, statistic by statistic, with the evidence it rests on.'],
    ['data/team4/analysis/v2/coding_sheet_v2_blank.csv', 'Coding sheet · blank', 'Fill it in for another country; the instructions are in coding_sheet_v2_instructions.txt.'],
    ['data/team4/analysis/v2/coding_sheet_v2_RO_BG_PL_ai_assisted.csv', 'Coding sheet · filled', 'Romania, Bulgaria and Poland (AI-assisted codes, then checked blind by two people and adjudicated; the earlier AI-assisted sheet is kept next to it).'],
    ['data/team4/analysis/v2/diagnostic_channel_RO.json', 'Channel diagnostic', 'The same 13 statistics on the national and the international channel (49 vs 66).'],
    ['data/team4/analysis/app/evidence.json', 'Evidence register', 'The 333 evidence records: source, format, HTTP status and notes.'],
    ['data/cifre.json', 'Key figures', 'The 8 figures with source, definition, warning and the message to the producer.'],
    ['data/team4/analysis/incnav_x/results/twin.json', 'Interventions', 'The Shapley value of each of the 20 interventions.'],
    ['observator/registry.jsonl', 'Observatory log', 'Every change the daily observatory recorded in the sources.'],
    ['observator/feed.xml', 'RSS feed', 'Subscribe to the changes in your reader.']
  ];
  var LG = window.STA_LANG || 'en';
  var DL = { ro: { of: function (a, b) { return a + ' din ' + b + ' fișiere'; }, data: 'Date', copyAria: 'Copiază SHA-256', none: 'Niciun fișier nu se potrivește.', M: [['Rezultate', 'Scoruri, indicatori, componente, intervale și calea propunerilor pentru România, Bulgaria și Polonia.'], ['Coduri', 'Fiecare cod din spatele scorurilor, statistică cu statistică, cu dovada pe care se sprijină.'], ['Foaie de codare · goală', 'Complet-o pentru altă țară; instrucțiunile sunt în coding_sheet_v2_instructions.txt.'], ['Foaie de codare · completată', 'România, Bulgaria și Polonia (coduri asistate de AI, apoi verificate orb de doi oameni și adjudecate; foaia anterioară, asistată de AI, rămâne alături).'], ['Diagnosticul canalelor', 'Aceleași 13 statistici pe canalul național și pe cel internațional (49 vs 66).'], ['Registrul dovezilor', 'Cele 333 de înregistrări: sursa, formatul, starea HTTP și notele.'], ['Cifre-cheie', 'Cele 8 cifre cu sursa, definiția, avertismentul și mesajul către producător.'], ['Intervenții', 'Valoarea Shapley a fiecăreia dintre cele 20 de intervenții.'], ['Jurnalul observatorului', 'Fiecare schimbare înregistrată de observatorul zilnic în surse.'], ['Flux RSS', 'Abonează-te la schimbări în cititorul tău.']], dl: 'Descarcă' },
    uk: { of: function (a, b) { return a + ' з ' + b + ' файлів'; }, data: 'Дані', copyAria: 'Копіювати SHA-256', none: 'Немає відповідних файлів.', M: [['Результати', 'Оцінки, індикатори, складові, інтервали та шлях пропозицій для Румунії, Болгарії та Польщі.'], ['Коди', 'Кожен код, що стоїть за оцінками, для кожної статистики, з доказом, на який він спирається.'], ['Аркуш кодування · порожній', 'Заповніть його для іншої країни; інструкції у coding_sheet_v2_instructions.txt.'], ['Аркуш кодування · заповнений', 'Румунія, Болгарія та Польща (коди, створені за допомогою ШІ, очікують перевірки двома людьми).'], ['Діагностика каналів', 'Ті самі 13 статистик на національному та міжнародному каналі (49 проти 66).'], ['Реєстр доказів', '333 записи: джерело, формат, статус HTTP і примітки.'], ['Ключові цифри', '8 цифр із джерелом, визначенням, застереженням і повідомленням виробнику.'], ['Заходи', 'Значення Шеплі для кожного з 20 заходів.'], ['Журнал обсерваторії', 'Кожна зміна в джерелах, зафіксована щоденною обсерваторією.'], ['RSS-стрічка', 'Підпишіться на зміни у своєму читачі.']], dl: 'Завантажити' } }[LG];
  if (DL) MAIN.forEach(function (m, i) { if (DL.M[i]) { m[1] = DL.M[i][0]; m[2] = DL.M[i][1]; } });
  var size = function (b) { return b == null ? '–' : b < 1024 ? b + ' B' : b < 1048576 ? (b / 1024).toFixed(1) + ' KB' : (b / 1048576).toFixed(1) + ' MB'; };
  var ext = function (p) { var m = p.match(/\.([a-z0-9]+)$/i); return m ? m[1].toUpperCase() : ''; };
  var head = function (p) { return fetch('../' + p, { method: 'HEAD', cache: 'no-store' }).then(function (r) { if (!r.ok) return null; var n = r.headers.get('content-length'); return n == null ? null : +n; }).catch(function () { return null; }); };
  var P = { files: [] }; try { P = await (await fetch('../data/provenance.json', { cache: 'no-store' })).json(); } catch (e) { /* the register is optional here */ }
  var sha = {}; P.files.forEach(function (f) { sha[f.site_path] = f.sha256; });
  var copy = function (t, el) { (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () { var o = el.textContent; el.textContent = '✓'; setTimeout(function () { el.textContent = o; }, 1200); }, function () { window.prompt('SHA-256:', t); }); };
  // main datasets
  $('#dlMain').innerHTML = MAIN.map(function (m) { return '<article class="dl-card"><div class="dl-type">' + ext(m[0]) + '</div><h3>' + esc(m[1]) + '</h3><p>' + esc(m[2]) + '</p><div class="dl-meta"><code>' + esc(m[0].split('/').pop()) + '</code><span data-size="' + esc(m[0]) + '">…</span></div><a class="button small" href="../' + esc(m[0]) + '" download>Download</a></article>'; }).join('');
  MAIN.forEach(function (m) { head(m[0]).then(function (n) { var el = document.querySelector('[data-size="' + m[0] + '"]'); if (el) el.textContent = size(n); }); });
  // the register
  var rows = P.files.map(function (f) { return { p: f.site_path, t: ext(f.site_path), h: f.sha256, s: null }; });
  var types = []; rows.forEach(function (r) { if (types.indexOf(r.t) < 0) types.push(r.t); }); types.sort();
  $('#dlType').innerHTML += types.map(function (t) { return '<option>' + t + '</option>'; }).join('');
  var draw = function () {
    var q = $('#dlSearch').value.trim().toLowerCase(), ty = $('#dlType').value;
    var vis = rows.filter(function (r) { return (!q || r.p.toLowerCase().indexOf(q) >= 0) && (!ty || r.t === ty); });
    $('#dlCount').textContent = DL ? DL.of(vis.length, rows.length) : vis.length + ' of ' + rows.length + ' files';
    $('#dlAll').innerHTML = vis.map(function (r) { var dir = r.p.split('/').slice(0, -1).join('/'); return '<tr><td><a href="../' + esc(r.p) + '" download>' + esc(r.p.split('/').pop()) + '</a><small>' + esc(dir) + '</small></td><td><span class="dl-pill">' + r.t + '</span></td><td class="num">' + size(r.s) + '</td><td><code title="' + esc(r.h) + '">' + esc((r.h || '').slice(0, 12)) + '…</code></td><td><button type="button" class="dl-copy" data-h="' + esc(r.h) + '" aria-label="Copy the SHA-256">Copy</button></td></tr>'; }).join('') || '<tr><td colspan="5">No file matches.</td></tr>';
  };
  $('#dlSearch').addEventListener('input', draw); $('#dlType').addEventListener('change', draw);
  $('#dlAll').addEventListener('click', function (e) { var b = e.target.closest('.dl-copy'); if (b) copy(b.dataset.h, b); });
  draw();
  // sizes, a few at a time
  var i = 0; (function next() { var batch = rows.slice(i, i + 8); i += 8; if (!batch.length) return; Promise.all(batch.map(function (r) { return head(r.p).then(function (n) { r.s = n; }); })).then(function () { draw(); next(); }); })();
})();
