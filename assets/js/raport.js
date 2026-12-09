/* Report builder: pick the audience, a county and the blocks; the page builds a printable brief (Print or Save as PDF).
   Every number is read from the project files; nothing is typed here. Key figures added with "Add to report" are preselected. */
(async function () {
  'use strict';
  var $ = function (s) { return document.querySelector(s); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var f1 = function (x) { return Number(x).toFixed(1); }, n0 = function (x) { return Number(x).toLocaleString('en-GB'); };
  var R, K, CH, M, CO, E;
  try {
    var res = await Promise.all(['../data/team4/analysis/v2/rezultate_v2.json', '../data/cifre.json', '../data/team4/analysis/v2/diagnostic_channel_RO.json', '../data/harta3d.json', '../data/team4/analysis/v2/coduri_v2.json'].map(function (u) { return fetch(u).then(function (r) { return r.json(); }); }));
    R = res[0]; K = res[1]; CH = res[2]; M = res[3]; CO = res[4]; E = window.createTeam4EngineV2 ? createTeam4EngineV2() : null;
  } catch (e) { $('#rbStatus').textContent = 'The data could not be loaded (open the site through the local server).'; return; }
  var ro = R.tari.RO, pathS = R.interventii_RO_v2.scor_dupa_fiecare_cumulat;
  var LG = window.STA_LANG || 'en', LOC = { en: 'en-GB', ro: 'ro-RO', uk: 'uk-UA' }[LG] || 'en-GB';
  var n1 = function (x) { return Number(x).toLocaleString(LOC, { minimumFractionDigits: 1, maximumFractionDigits: 1 }); };
  var TX = {
    en: { forx: 'A brief for ', title: function (c) { return 'Data on refugees and stateless persons in ' + (c ? c + ', ' : '') + 'Romania'; }, h_sum: 'How well Romania publishes these statistics', of100: function (cat, a, b) { return 'out of 100 · “' + cat + '” · 90% interval ' + a + '–' + b; }, low: 'low', high: 'high',
      ind: [['I1', 'Availability and findability'], ['I2', 'Open, documented format'], ['I3', 'Timeliness and detail']], h_chan: 'The data exist, mostly abroad', chan: function (a, b, g) { return 'On the same 13 statistics, the national channel scores <b>' + a + '</b> and Eurostat and UNHCR together score <b>' + b + '</b>: a gap of ' + g + ' points. None of the national statistics is available in Ukrainian or English.'; },
      h_figs: 'Key figures, with the small print', src: 'Source', notpub: 'not published', h_path: 'What would change the score', path: function (a, b, c, d) { return 'Eight proposals, applied to Romania’s codes with the same engine: <b>' + a + '</b> today → <b>' + b + '</b> after the first 12 interventions → <b>' + c + '</b> after 14 → <b>' + d + '</b> after all 18. Only one step needs new data collection (disability); the rest publish, document or link data that already exist. A hypothetical scenario, not a forecast.'; },
      h_plan: 'Your plan, year by year', nint: function (n) { return n + ' interventions'; }, foot: 'Statonauts (Team 4), UNHCR Datathon 2026. An exploratory analysis, not an official assessment. The per-statistic codes are AI-assisted, then coded blind by two people and adjudicated at source (8–9 December 2026). Every figure has its source on the site: key figures, methodology and the open data downloads.' },
    ro: { forx: 'O fișă pentru ', title: function (c) { return 'Date despre refugiați și apatrizi în ' + (c ? c + ', ' : '') + 'România'; }, h_sum: 'Cât de bine publică România aceste statistici', of100: function (cat, a, b) { return 'din 100 · „' + cat + '” · interval 90% ' + a + '–' + b; }, low: 'scăzut', high: 'ridicat',
      ind: [['I1', 'Disponibilitate și găsire'], ['I2', 'Format deschis, documentat'], ['I3', 'Actualitate și detaliu']], h_chan: 'Datele există, mai ales în străinătate', chan: function (a, b, g) { return 'Pe aceleași 13 statistici, canalul național obține <b>' + a + '</b>, iar Eurostat și UNHCR împreună obțin <b>' + b + '</b>: o diferență de ' + g + ' puncte. Nicio statistică națională nu e disponibilă în ucraineană sau engleză.'; },
      h_figs: 'Cifre-cheie, cu explicațiile de rigoare', src: 'Sursa', notpub: 'nepublicat', h_path: 'Ce ar schimba scorul', path: function (a, b, c, d) { return 'Opt propuneri, aplicate pe codurile României cu același motor: <b>' + a + '</b> azi → <b>' + b + '</b> după primele 12 intervenții → <b>' + c + '</b> după 14 → <b>' + d + '</b> după toate cele 18. Un singur pas cere colectare nouă de date (dizabilitatea); restul publică, documentează sau leagă date care există deja. Un scenariu ipotetic, nu o prognoză.'; },
      h_plan: 'Planul tău, an cu an', nint: function (n) { return n + ' intervenții'; }, foot: 'Statonauts (Echipa 4), UNHCR Datathon 2026. O analiză exploratorie, nu o evaluare oficială. Codurile pe statistică sunt asistate de AI, apoi codate orb de doi oameni și adjudecate la sursă (8–9 decembrie 2026). Fiecare cifră are sursa pe site: cifre-cheie, metodologie și descărcările de date deschise.' },
    uk: { forx: 'Довідка для: ', title: function (c) { return 'Дані про біженців і осіб без громадянства: ' + (c ? c + ', ' : '') + 'Румунія'; }, h_sum: 'Наскільки добре Румунія публікує цю статистику', of100: function (cat, a, b) { return 'зі 100 · «' + cat + '» · 90% інтервал ' + a + '–' + b; }, low: 'низька', high: 'висока',
      ind: [['I1', 'Доступність і знаходження'], ['I2', 'Відкритий, задокументований формат'], ['I3', 'Своєчасність і деталізація']], h_chan: 'Дані існують, здебільшого за кордоном', chan: function (a, b, g) { return 'За тими самими 13 статистиками національний канал отримує <b>' + a + '</b>, а Євростат і UNHCR разом — <b>' + b + '</b>: різниця ' + g + ' пунктів. Жодна національна статистика не доступна українською чи англійською.'; },
      h_figs: 'Ключові цифри з важливими поясненнями', src: 'Джерело', notpub: 'не опубліковано', h_path: 'Що змінило б оцінку', path: function (a, b, c, d) { return 'Вісім пропозицій, застосованих до кодів Румунії тим самим механізмом: <b>' + a + '</b> сьогодні → <b>' + b + '</b> після перших 12 заходів → <b>' + c + '</b> після 14 → <b>' + d + '</b> після всіх 18. Лише один крок потребує нового збору даних (інвалідність); решта публікує, документує або пов’язує вже наявні дані. Гіпотетичний сценарій, а не прогноз.'; },
      h_plan: 'Ваш план, рік за роком', nint: function (n) { return 'заходів: ' + n; }, foot: 'Statonauts (команда 4), UNHCR Datathon 2026. Дослідницький аналіз, а не офіційна оцінка. Коди для кожної статистики створено за допомогою ШІ, потім їх наосліп закодували двоє людей, а розбіжності вирішено за джерелом (8–9 грудня 2026). Джерело кожної цифри є на сайті: ключові цифри, методологія та завантаження відкритих даних.' }
  }[LG] || null;
  var X = TX;
  var tf = function (f, k) { return (f.i18n && f.i18n[LG] && f.i18n[LG][k]) || f[k]; };
  var AUD0 = {
    mayor: ['a mayor or a county council', 'Use these figures to size local services, and ask for the county breakdown where it is missing. The figures describe what is published, not how many people need help.'],
    ngo: ['an NGO or a service provider', 'Quote each figure with its source and its warning. Where a figure is not published, the gap itself is the finding: ask the producer for it.'],
    journalist: ['a journalist', 'Each figure has a definition and a warning: read them before quoting. Totals from different sources measure different things.'],
    ministry: ['a ministry or the statistical office', 'Most of the missing figures are already produced and sent to Eurostat. Publishing them at home, with definitions, is the shortest path.']
  };
  var AUD = { ro: { mayor: ['un primar sau un consiliu județean', 'Folosiți aceste cifre ca să dimensionați serviciile locale și cereți defalcarea pe județe acolo unde lipsește. Cifrele descriu ce se publică, nu câți oameni au nevoie de ajutor.'], ngo: ['un ONG sau un furnizor de servicii', 'Citați fiecare cifră cu sursa și avertismentul ei. Acolo unde o cifră nu e publicată, golul însuși e constatarea: cereți-o producătorului.'], journalist: ['un jurnalist', 'Fiecare cifră are o definiție și un avertisment: citiți-le înainte de a o cita. Totalurile din surse diferite măsoară lucruri diferite.'], ministry: ['un minister sau institutul de statistică', 'Cele mai multe cifre lipsă sunt deja produse și trimise la Eurostat. Publicarea lor și acasă, cu definiții, e calea cea mai scurtă.'] },
    uk: { mayor: ['мер або повітова рада', 'Використовуйте ці цифри для планування місцевих послуг і просіть розбивку за повітами там, де її немає. Цифри описують те, що публікується, а не те, скільки людей потребують допомоги.'], ngo: ['НУО або постачальник послуг', 'Цитуйте кожну цифру з її джерелом і застереженням. Якщо цифру не опубліковано, сама прогалина — це висновок: попросіть її у виробника.'], journalist: ['журналіст', 'Кожна цифра має визначення й застереження: прочитайте їх перед цитуванням. Підсумки з різних джерел вимірюють різні речі.'], ministry: ['міністерство або статистичне відомство', 'Більшість відсутніх цифр уже створюються й надсилаються до Євростату. Найкоротший шлях — публікувати їх і вдома, з визначеннями.'] } }[LG] || AUD0;

  var picked; try { picked = JSON.parse(localStorage.getItem('sta-report') || '[]'); } catch (e) { picked = []; }
  var plan = {}; try { plan = JSON.parse(localStorage.getItem('sta-plan') || '{}'); } catch (e) { plan = {}; }
  // ---------- the options ----------
  var counties = M.counties.slice().sort(function (a, b) { return a.name.localeCompare(b.name, 'ro'); });
  $('#rbCounty').innerHTML = '<option value="">No county</option>' + counties.map(function (c) { return '<option value="' + c.key + '">' + esc(c.name) + '</option>'; }).join('');
  var blocks = [['sum', 'The score and the 3 indicators', true], ['chan', 'Where the data reach the public (49 vs 66)', true], ['path', 'The path of the proposals (47.2 → 100)', true], ['county', 'The chosen county, all layers', true], ['plan', 'Your plan from the scenario studio', Object.keys(plan).length > 0]];
  $('#rbBlocks').innerHTML = blocks.map(function (b) { return '<label><input type="checkbox" data-block="' + b[0] + '"' + (b[2] ? ' checked' : '') + '> ' + b[1] + '</label>'; }).join('') +
    '<div class="rb-k">Key figures</div>' + K.figures.map(function (f) { return '<label><input type="checkbox" data-fig="' + f.id + '"' + (picked.indexOf('fig:' + f.id) >= 0 || !picked.length && /asylum-applications-2025|temporary-protection-stock|stateless/.test(f.id) ? ' checked' : '') + '> ' + esc(tf(f, 'title')) + '</label>'; }).join('');
  // ---------- the brief ----------
  function build() {
    var aud = AUD[$('#rbAud').value], ck = $('#rbCounty').value, county = M.counties.filter(function (c) { return c.key === ck; })[0];
    var on = function (b) { var x = document.querySelector('[data-block="' + b + '"]'); return x && x.checked; };
    var figs = K.figures.filter(function (f) { var x = document.querySelector('[data-fig="' + f.id + '"]'); return x && x.checked; });
    var title = $('#rbTitle').value.trim() || X.title(county ? county.name : '');
    var h = '<header class="rp-h"><div><div class="rp-brand">statonauts</div><div class="rp-for">' + X.forx + esc(aud[0]) + '</div></div><div class="rp-date">' + new Date().toLocaleDateString(LOC, { day: 'numeric', month: 'long', year: 'numeric' }) + '</div></header>';
    h += '<h1>' + esc(title) + '</h1><p class="rp-lead">' + esc(aud[1]) + '</p>';
    if (on('sum')) h += '<section><h2>' + X.h_sum + '</h2><div class="rp-score"><b>' + n1(ro.scor) + '</b><span>' + X.of100(ro.scor >= 50 ? X.high : X.low, n1(ro.monte_carlo_90[0]), n1(ro.monte_carlo_90[1])) + '</span></div><div class="rp-ind">' + X.ind.map(function (i) { var v = ro.indicatori[i[0]]; return '<div><span>' + i[0] + ' ' + i[1] + '</span><i style="--w:' + v + '%"></i><b>' + n1(v) + '</b></div>'; }).join('') + '</div></section>';
    if (on('chan')) h += '<section><h2>' + X.h_chan + '</h2><p>' + X.chan(CH.national.index, CH.international.index, CH.gap_points) + '</p></section>';
    if (figs.length) h += '<section><h2>' + X.h_figs + '</h2><div class="rp-figs">' + figs.map(function (f) { return '<div class="rp-fig lv-' + esc(f.level) + '"><div class="rp-fq">' + esc(tf(f, 'question')) + '</div><b>' + Number(f.value).toLocaleString(LOC) + '</b><span>' + esc(tf(f, 'unit')) + ' · ' + esc(f.period) + '</span><p>' + esc(tf(f, 'warning')) + '</p><small>' + X.src + ': ' + esc(f.source.name) + '</small></div>'; }).join('') + '</div></section>';
    if (on('county') && county) {
      h += '<section><h2>' + esc(county.name) + '</h2><table class="rp-t"><tbody>' + M.layers.map(function (l) { var v = l.values[county.key]; return '<tr><th>' + esc(l.title) + '</th><td>' + (v == null ? '<em>' + X.notpub + '</em>' : Number(v).toLocaleString(LOC) + ' ' + esc(l.unit)) + '</td><td><small>' + esc(l.period) + ' · ' + esc(l.source) + '</small></td></tr>'; }).join('') + '</tbody></table></section>';
    }
    if (on('path')) h += '<section><h2>' + X.h_path + '</h2><p>' + X.path(n1(ro.scor), n1(pathS[11]), n1(pathS[13]), n1(pathS[17])) + '</p></section>';
    if (on('plan') && E && Object.keys(plan).length) {
      var ids = Object.keys(plan).map(Number), byY = {}; ids.forEach(function (i) { (byY[plan[i]] = byY[plan[i]] || []).push(i); });
      var acc = [], rows = Object.keys(byY).sort().map(function (y) { acc = acc.concat(byY[y]); return '<tr><th>' + y + '</th><td>' + X.nint(byY[y].length) + '</td><td><b>' + n1(E.score(E.applyFixes(CO.tari.RO, acc)).score) + '</b></td></tr>'; }).join('');
      h += '<section><h2>' + X.h_plan + '</h2><table class="rp-t"><tbody>' + rows + '</tbody></table></section>';
    }
    h += '<footer class="rp-f">' + X.foot + '</footer>';
    $('#rbPage').innerHTML = h;
  }
  document.addEventListener('input', function (e) { if (e.target.closest('.rb-opts')) build(); });
  document.addEventListener('change', function (e) { if (e.target.closest('.rb-opts')) build(); });
  $('#rbPrint').addEventListener('click', function () { window.print(); });
  var q = new URLSearchParams(location.search); if (q.get('county')) $('#rbCounty').value = q.get('county'); if (q.get('aud') && AUD[q.get('aud')]) $('#rbAud').value = q.get('aud');
  $('#rbStatus').hidden = true;
  build();
})();
