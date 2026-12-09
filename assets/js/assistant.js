/* Statonaut AI Assistant · v3
 * Answers only from the project's verified data, in English (default) or Romanian, and acts in the app:
 *  - opens the map on the chosen county and switches the country in the Explorer;
 *  - ticks interventions in the simulator and computes the new score with the scoring engine;
 *  - presents the project in a 2-minute guided tour across several pages;
 *  - listens to the question through the microphone and reads the answer aloud (browser APIs, no server).
 * It uses no API keys and sends the questions nowhere.
 * Language: T(ro, en) picks the text for LANG; English is the default, the RO/EN buttons switch it.
 */
(function () {
  'use strict';
  if (window.__staLoaded) return; window.__staLoaded = true;

  /* =============================================================== utilities */
  var BASE = (function () { var s = document.currentScript && document.currentScript.src; return s ? s.replace(/assets\/js\/assistant\.js.*$/, '') : ''; })();
  var PAGE = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
  var norm = function (s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var LANG = 'en';
  var fmt = function (n) { return Number(n).toLocaleString(LANG === 'en' ? 'en-GB' : 'ro-RO', { maximumFractionDigits: 1 }); };
  var T = function (ro, en) { return LANG === 'en' && en != null ? en : ro; };
  var store = { get: function (k) { try { return JSON.parse(sessionStorage.getItem(k)); } catch (e) { return null; } }, set: function (k, v) { try { sessionStorage.setItem(k, JSON.stringify(v)); } catch (e) {} } };
  var local = { get: function (k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }, set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} } };
  function lev(a, b) { if (Math.abs(a.length - b.length) > 2) return 9; var d = [], i, j; for (i = 0; i <= a.length; i++) d[i] = [i]; for (j = 1; j <= b.length; j++) d[0][j] = j; for (i = 1; i <= a.length; i++) for (j = 1; j <= b.length; j++) d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); return d[a.length][b.length]; }
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* =============================================================== mini charts */
  function bars(rows, max) {
    return '<div class="sta-bars">' + rows.map(function (r) {
      var w = Math.max(2, Math.round(100 * r[1] / (max || 100)));
      return '<div class="sta-bar"><span class="sta-bar-l">' + esc(r[0]) + '</span><span class="sta-bar-t"><i style="--w:' + w + '%"' + (r[2] ? ' class="' + r[2] + '"' : '') + '></i></span><b>' + fmt(r[1]) + '</b></div>';
    }).join('') + '</div>';
  }
  function duo(rows) {
    return '<div class="sta-duo"><div class="sta-duo-leg"><span class="n">' + T('național', 'national') + '</span><span class="i">' + T('internațional', 'international') + '</span></div>' + rows.map(function (r) {
      return '<div class="sta-duo-row"><span class="sta-bar-l">' + esc(r[0]) + '</span><span class="sta-duo-t"><i class="n" style="--w:' + r[1] + '%"></i><i class="i" style="--w:' + r[2] + '%"></i></span><b><em class="n">' + r[1] + '</em> / <em class="i">' + r[2] + '</em></b></div>';
    }).join('') + '</div>';
  }
  function gauge(v, label, sub) {
    var a = Math.max(0, Math.min(100, v)) / 100, c = Math.PI * 46;
    return '<div class="sta-gauge"><svg viewBox="0 0 120 70" aria-hidden="true"><defs><linearGradient id="staG" x1="0" x2="1"><stop offset="0" stop-color="#b45e3d"/><stop offset=".5" stop-color="#3fa58c"/><stop offset="1" stop-color="#0b6f60"/></linearGradient></defs>' +
      '<path d="M14 62 A46 46 0 0 1 106 62" fill="none" stroke="#e3ecea" stroke-width="11" stroke-linecap="round"/>' +
      '<path class="sta-gauge-arc" d="M14 62 A46 46 0 0 1 106 62" fill="none" stroke="url(#staG)" stroke-width="11" stroke-linecap="round" stroke-dasharray="' + (c * a).toFixed(1) + ' ' + c.toFixed(1) + '"/>' +
      '<line x1="60" y1="10" x2="60" y2="20" stroke="#103c3b" stroke-width="1.6" opacity=".45"/></svg>' +
      '<div class="sta-gauge-v"><b>' + fmt(v) + '</b><small>/100</small><span>' + esc(label) + '</span>' + (sub ? '<em>' + esc(sub) + '</em>' : '') + '</div></div>';
  }
  function table(head, rows) { return '<div class="sta-table"><table><thead><tr>' + head.map(function (h) { return '<th>' + esc(h) + '</th>'; }).join('') + '</tr></thead><tbody>' + rows.map(function (r) { return '<tr>' + r.map(function (c, i) { return i ? '<td>' + c + '</td>' : '<th scope="row">' + c + '</th>'; }).join('') + '</tr>'; }).join('') + '</tbody></table></div>'; }

  /* =============================================================== verified data (methodology v2.2, data/team4/analysis/v2/rezultate_v2.json) */
  function GRP() { return [[T('I1 Disponibilitate și găsire', 'I1 Availability and findability'), 77.5], [T('I2 Format deschis și documentat', 'I2 Open, documented format'), 39.6], [T('I3 Actualitate și detaliu', 'I3 Timeliness and detail'), 24.4]]; }
  function IND() { return [[T('D1 Disponibilitate', 'D1 Availability'), 75.0], [T('D2 Format și licență', 'D2 Format and licence'), 18.8], [T('D3 Actualitate', 'D3 Timeliness'), 33.7], [T('D4 Dezagregare', 'D4 Disaggregation'), 15.0], [T('D5 Metadate', 'D5 Metadata'), 66.7], [T('D6 Coerență', 'D6 Coherence'), 33.3], [T('D7 Găsibilitate', 'D7 Findability'), 80]]; }
  var YEARS = {
    azil: { label: ['cereri de azil', 'asylum applications'], rows: { 2022: [12369, 12360], 2023: [10157, 10100], 2024: [2467, 2400], 2025: [1200, 1185], 2026: [935, 935, ['ianuarie–august', 'January–August']] },
      src: ['IGI (analize anuale, Evaluarea 2024, comunicate); Eurostat migr_asyappctzm', 'IGI (annual analyses, 2024 evaluation, press releases); Eurostat migr_asyappctzm'], note: ['Fișierul lunar IGI de pe data.gov.ro numără în majoritatea lunilor doar ucrainenii; cifrele de aici sunt totalurile din rapoarte și comunicate.', 'The monthly IGI file on data.gov.ro counts Ukrainians only in most months; these are the totals from reports and press releases.'] },
    pt: { label: ['beneficiari de protecție temporară', 'temporary protection beneficiaries'], rows: { 2023: [146020, 145850], 2024: [162147, 179735], 2025: [201890, 201890], 2026: [223808, 222825, ['august', 'August']] },
      src: ['IGI (Analiza 2023, Evaluarea 2024, Analiza 2025, comunicat 14.09.2026); Eurostat migr_asytpsm', 'IGI (2023 analysis, 2024 evaluation, 2025 analysis, press release of 14.09.2026); Eurostat migr_asytpsm'], note: ['Pentru 2024, IGI e cu 9,8% sub Eurostat și nicio sursă nu explică de ce. Pentru 2025 cifra e identică, dar IGI o descrie drept cumulat de la începutul conflictului.', 'For 2024 IGI is 9.8% below Eurostat and no source explains why. For 2025 the figure is identical, but IGI describes it as cumulative since the start of the war.'] },
    apatrizi: { label: ['apatrizi', 'stateless persons'], rows: { 2021: [61, 316, ['Recensământ vs UNHCR', 'Census vs UNHCR']], 2022: [null, 297, ['INS→Eurostat, 1 ianuarie', 'INS→Eurostat, 1 January']], 2025: [null, 293, ['Eurostat; UNHCR: 257', 'Eurostat; UNHCR: 257']] },
      src: ['INS, Recensământul 2021, tabelul 1.18; Eurostat migr_pop1ctz (STLS); UNHCR Population API', 'INS, 2021 Census, table 1.18; Eurostat migr_pop1ctz (STLS); UNHCR Population API'], note: ['INS publică anual cifra în Tempo (POP105B) și o trimite la Eurostat, fără dată de publicare.', 'INS publishes the yearly figure in Tempo (POP105B) and sends it to Eurostat, with no release date.'] },
    decizii: { label: ['decizii pozitive de azil', 'positive asylum decisions'], rows: { 2023: [933, 965], 2024: [724, 745] },
      src: ['IGI, Evaluarea pentru 2024 (PDF); Eurostat migr_asydcfsta', 'IGI, 2024 evaluation (PDF); Eurostat migr_asydcfsta'], note: ['Analiza IGI pentru 2025 nu mai publică deciziile.', 'The IGI 2025 analysis no longer publishes decisions.'] }
  };
  /* transferability test, methodology v2.2 (rezultate_v2.json): AI-assisted national codes, checked blind by two team members and adjudicated on 08.12.2026 */
  var PILOT = {
    BG: { s: 55.0, mc: [44.0, 65.2], i: [67.5, 56.9, 40.7], ro: 'Bulgaria: 55,0, „ridicat”, peste România, dar diferența nu e sigură: România − Bulgaria = −7,5 (interval 90%: −17,6 până la 5,4). Multe coduri bulgărești au rămas necunoscute (limite 39,2–72,4).', en: 'Bulgaria: 55.0, “high”, above Romania, but the gap is not firm: Romania − Bulgaria = −7.5 (90% interval: −17.6 to 5.4). Many Bulgarian codes stayed unknown (bounds 39.2–72.4).' },
    PL: { s: 74.1, mc: [56.6, 87.6], i: [90.0, 84.7, 47.6], ro: 'Polonia: 74,1, „ridicat”, peste România și Bulgaria.', en: 'Poland: 74.1, “high”, above both Romania and Bulgaria.' }
  };
  var COUNTRIES = { austria: 'AT', belgia: 'BE', belgium: 'BE', bulgaria: 'BG', croatia: 'HR', cipru: 'CY', cyprus: 'CY', cehia: 'CZ', czechia: 'CZ', danemarca: 'DK', denmark: 'DK', estonia: 'EE', finlanda: 'FI', finland: 'FI', franta: 'FR', france: 'FR', germania: 'DE', germany: 'DE', grecia: 'EL', greece: 'EL', ungaria: 'HU', hungary: 'HU', irlanda: 'IE', ireland: 'IE', italia: 'IT', italy: 'IT', letonia: 'LV', latvia: 'LV', lituania: 'LT', lithuania: 'LT', luxemburg: 'LU', luxembourg: 'LU', malta: 'MT', olanda: 'NL', 'tarile de jos': 'NL', netherlands: 'NL', polonia: 'PL', poland: 'PL', portugalia: 'PT', portugal: 'PT', slovacia: 'SK', slovakia: 'SK', slovenia: 'SI', spania: 'ES', spain: 'ES', suedia: 'SE', sweden: 'SE', islanda: 'IS', iceland: 'IS', liechtenstein: 'LI', norvegia: 'NO', norway: 'NO', elvetia: 'CH', switzerland: 'CH' };
  var CNAME = { AT: ['Austria', 'Austria'], BE: ['Belgia', 'Belgium'], BG: ['Bulgaria', 'Bulgaria'], HR: ['Croația', 'Croatia'], CY: ['Cipru', 'Cyprus'], CZ: ['Cehia', 'Czechia'], DK: ['Danemarca', 'Denmark'], EE: ['Estonia', 'Estonia'], FI: ['Finlanda', 'Finland'], FR: ['Franța', 'France'], DE: ['Germania', 'Germany'], EL: ['Grecia', 'Greece'], HU: ['Ungaria', 'Hungary'], IE: ['Irlanda', 'Ireland'], IT: ['Italia', 'Italy'], LV: ['Letonia', 'Latvia'], LT: ['Lituania', 'Lithuania'], LU: ['Luxemburg', 'Luxembourg'], MT: ['Malta', 'Malta'], NL: ['Țările de Jos', 'Netherlands'], PL: ['Polonia', 'Poland'], PT: ['Portugalia', 'Portugal'], SK: ['Slovacia', 'Slovakia'], SI: ['Slovenia', 'Slovenia'], ES: ['Spania', 'Spain'], SE: ['Suedia', 'Sweden'], IS: ['Islanda', 'Iceland'], LI: ['Liechtenstein', 'Liechtenstein'], NO: ['Norvegia', 'Norway'], CH: ['Elveția', 'Switzerland'] };
  var GLOSAR = {
    'protectie temporara|temporary protection': ['Protecție temporară', 'Temporary protection', 'Statut acordat rapid unui grup mare de persoane strămutate, fără analiză individuală. În UE se aplică persoanelor fugite din Ucraina din martie 2022.', 'Status granted quickly to a large group of displaced people, without individual assessment. In the EU it applies to people who fled Ukraine since March 2022.'],
    'protectie subsidiara|subsidiary protection': ['Protecție subsidiară', 'Subsidiary protection', 'Protecție internațională pentru cine nu îndeplinește criteriile de refugiat, dar ar risca vătămări grave dacă s-ar întoarce acasă.', 'International protection for people who do not meet the refugee criteria but would face serious harm if returned.'],
    'refugiat|refugee': ['Refugiat', 'Refugee', 'Persoană recunoscută ca având o teamă întemeiată de persecuție în țara de origine, conform Convenției din 1951.', 'A person recognised as having a well-founded fear of persecution at home, under the 1951 Convention.'],
    'solicitant|asylum seeker': ['Solicitant de azil', 'Asylum seeker', 'Persoană care a cerut protecție internațională și așteaptă decizia.', 'A person who applied for international protection and is waiting for a decision.'],
    'apatrid|stateless': ['Apatrid', 'Stateless person', 'Persoană pe care niciun stat nu o consideră cetățean al său.', 'A person not considered a national by any state.'],
    'egriss': ['EGRISS', 'EGRISS', 'Grupul de experți al ONU pentru statistici despre refugiați, persoane strămutate intern și apatrizi. A scris recomandările IRRS, IRIS și IROSS.', 'The UN expert group on refugee, IDP and statelessness statistics, author of the IRRS, IRIS and IROSS recommendations.'],
    'irrs': ['IRRS', 'IRRS', 'Recomandările internaționale pentru statisticile despre refugiați (EGRISS). De aici vin populațiile și statisticile de bază.', 'International Recommendations on Refugee Statistics (EGRISS): the source of the populations and core statistics.'],
    'iross': ['IROSS', 'IROSS', 'Recomandările internaționale pentru statisticile despre apatridie (EGRISS, 2023).', 'International Recommendations on Statelessness Statistics (EGRISS, 2023).'],
    'odin': ['ODIN', 'ODIN', 'Open Data Inventory: indicele de deschidere a datelor folosit pentru ODD 17.18.1. De aici vine regula că un element de calitate nu poate depăși acoperirea.', 'Open Data Inventory, the openness index used for SDG 17.18.1. It is the source of the rule that a quality element cannot exceed coverage.'],
    'fair': ['FAIR', 'FAIR', 'Principii pentru date: Findable (se găsesc), Accessible (se pot accesa), Interoperable (se pot combina), Reusable (se pot refolosi, cu licență).', 'Data principles: Findable, Accessible, Interoperable and Reusable (with a licence).'],
    'mqa': ['MQA', 'MQA', 'Metadata Quality Assessment: scorul oficial de pe data.europa.eu pentru calitatea metadatelor; „good” începe de la 221 de puncte.', 'Metadata Quality Assessment, the official metadata score on data.europa.eu; “good” starts at 221 points.'],
    'ckan': ['CKAN', 'CKAN', 'Platforma pe care rulează data.gov.ro. Are un API din care am citit datele de publicare ale celor 144 de seturi IGI.', 'The platform behind data.gov.ro; its API gave us the release dates of the 144 IGI datasets.'],
    'incnav': ['IncNav', 'IncNav', 'Cadrul UNHCR pentru incluziunea statistică a persoanelor strămutate și apatride. Proiectul tratează dimensiunea Data Dissemination.', 'UNHCR’s framework for the statistical inclusion of displaced and stateless people. This project covers the Data Dissemination dimension.'],
    'kappa': ['Kappa Cohen', 'Cohen’s kappa', 'Măsură a acordului dintre doi codori, corectată pentru întâmplare: 1 = acord perfect, 0 = cât ar da întâmplarea.', 'Agreement between two coders, corrected for chance: 1 = perfect, 0 = chance level.'],
    'monte carlo': ['Monte Carlo', 'Monte Carlo', 'Rulăm calculul de 20.000 de ori, cu ponderi, praguri și coduri ușor schimbate, ca să vedem cât de stabil e scorul.', 'We rerun the score 20,000 times with slightly changed weights, thresholds and codes to see how stable it is.'],
    'eurostat': ['Eurostat', 'Eurostat', 'Oficiul de statistică al UE. Primește datele de azil și protecție temporară de la statele membre și le publică armonizat.', 'The EU statistical office; it receives asylum and temporary protection data from member states and publishes them harmonised.'],
    'igi': ['IGI', 'IGI', 'Inspectoratul General pentru Imigrări: instituția care gestionează azilul și protecția temporară în România.', 'General Inspectorate for Immigration, which handles asylum and temporary protection in Romania.'],
    'do no harm': ['Do no harm', 'Do no harm', 'Publicarea nu trebuie să permită identificarea unei persoane. De aceea celulele sub 5 persoane se rotunjesc sau se ascund.', 'Publishing must not allow anyone to be identified, so cells under 5 persons are rounded or suppressed.'],
    'nepublicat|not published|unpublished': ['Nepublicat', 'Not published', 'Nicio instituție nu dă cifra, deci nu știm câte persoane sunt. Nu e același lucru cu 0, care apare doar când o sursă a publicat chiar zero.', 'No institution releases the figure, so we do not know how many people there are. It is not the same as 0, which appears only when a source actually published zero.']
  };

  /* =============================================================== actions in the app */
  var ACT_KEY = 'sta-act';
  function runAction(a) {
    if (!a) return;
    // on another page: go there, keep the panel closed so the result is visible; the conversation is kept
    if (a.page && a.page !== PAGE) { store.set(ACT_KEY, a); store.set('sta-open', false); location.href = a.page + (a.hash || ''); return; }
    // two-step scrolling: smooth, then an instant correction if the page is still settling (fonts, late data)
    var goTo = function (sel) {
      var f = function (b) { var h = document.querySelector(sel); if (!h) return; var r = h.getBoundingClientRect(); if (Math.abs(r.top - 90) < 40) return; document.documentElement.style.scrollBehavior = 'auto'; window.scrollTo({ top: Math.max(0, scrollY + r.top - 90), behavior: b }); setTimeout(function () { document.documentElement.style.scrollBehavior = ''; }, 50); };
      f(reduce ? 'auto' : 'smooth'); setTimeout(function () { f('auto'); }, 900); setTimeout(function () { f('auto'); }, 1800);
    };
    if (a.type === 'county') waitFor('#selJ option[value="' + a.slug + '"]', function () { var s = document.querySelector('#selJ'); s.value = a.slug; s.dispatchEvent(new Event('change')); goTo('#harta'); });
    if (a.type === 'country') waitFor('#selC option[value="' + a.code + '"]', function () { var s = document.querySelector('#selC'); s.value = a.code; s.dispatchEvent(new Event('change')); goTo('#ue'); });
    if (a.type === 'fixes') waitFor('#fixList [data-fix]', function () {
      document.querySelectorAll('#fixList [data-fix]').forEach(function (cb) { cb.checked = a.ids.indexOf(+cb.dataset.fix) >= 0; });
      document.querySelector('#fixList').dispatchEvent(new Event('change', { bubbles: true }));
      goTo('#simulator');
    });
    if (a.hl) { store.set('sta-hl', a.hl); setTimeout(highlight, 450); }
  }
  function waitFor(sel, fn, n) { var el = document.querySelector(sel); if (el) return fn(el); if ((n || 0) > 40) return; setTimeout(function () { waitFor(sel, fn, (n || 0) + 1); }, 150); }

  // v1 scoring engine (49.8, history): loaded on demand, on any page
  var ENGINE = null;
  function engine() {
    if (ENGINE) return ENGINE;
    ENGINE = new Promise(function (res) {
      function go() { fetch(BASE + 'data/team4/analysis/out/results.json').then(function (r) { return r.json(); }).then(function (D) { res(window.createTeam4Engine(D)); }).catch(function () { res(null); }); }
      if (window.createTeam4Engine) return go();
      var s = document.createElement('script'); s.src = BASE + 'assets/js/team4-engine.js'; s.onload = go; s.onerror = function () { res(null); }; document.head.appendChild(s);
    });
    return ENGINE;
  }
  var FIXMAP = [ // index in team4-engine-v2.js (same order as v1 for 0–13) → keywords, labels
    [0, /(definiti|definitie|metadate in fisier|foaie de definit)/, ['Definiții în fiecare fișier lunar', 'Definitions in every monthly file']],
    [1, /(toate cetateniile|azil pentru toti|cereri pentru toate|all citizenship)/, ['Cereri de azil pentru toate cetățeniile', 'Asylum applications for all citizenships']],
    [2, /(stoc(ul)? de refugiati|stocul refugiat|refugiati si beneficiari|protectie internationala|refugee stock|international protection stock)/, ['Stocul de refugiați ca date deschise', 'Refugee stock as open data']],
    [3, /(in curs|asteptare|pending)/, ['Cererile în curs, lunar', 'Pending applications, monthly']],
    [4, /(stoc(ul)? (de )?(protectie temporara|pt)|clarific|reconcilia|temporary protection stock|tp stock)/, ['Stocul de protecție temporară clarificat', 'Temporary protection stock clarified']],
    [5, /(link|leaga|citeaz)/, ['Link de la IGI către date', 'Link from IGI to the data']],
    [6, /calendar/, ['Calendar de publicare', 'Release calendar']],
    [7, /(metodolog|methodolog|contact)/, ['Notă de metodologie și contact', 'Methodology and contact note']],
    [8, /(pe judete|judet|regiun|county|region)/, ['Dezagregare pe județe', 'County breakdown']],
    [9, /(apatrizi in tempo|apatrizi|tempo|stateless)/, ['Apatrizii publicați în Tempo', 'Stateless figure in Tempo']],
    [10, /(accesibil|stabil|502|disponibil|stable)/, ['Pagini accesibile stabil', 'Stable pages']],
    [11, /(dizabilit|disabilit|washington)/, ['Dezagregare după dizabilitate', 'Disability breakdown']],
    [12, /(decizii|decisions|first.instance)/, ['Deciziile în primă instanță, lunar, ca date deschise', 'First-instance decisions, monthly, as open data']],
    [13, /(dublin|totaluri(le)? (anuale )?de azil|asylum totals)/, ['Totalurile anuale de azil reconciliate cu Eurostat', 'Annual asylum totals reconciled with Eurostat']],
    [14, /( pe sex|sex si varst|by sex|sex and age)/, ['Toate tabelele pe sex și vârstă', 'All tables by sex and age']],
    [15, /(pe cetatenie|by citizenship)/, ['Cererile în curs și stocurile pe cetățenie', 'Pending cases and stocks by citizenship']],
    [16, /(apatrizi pe (clase de )?varst|stateless by age)/, ['Apatrizii pe clase de vârstă', 'Stateless persons by age group']],
    [17, /(reconcilia\w* decizi|reconcile (the )?decisions)/, ['Deciziile reconciliate cu Eurostat', 'Decisions reconciled with Eurostat']]
  ];
  var eng2P = null;
  function engine2() {
    if (eng2P) return eng2P;
    eng2P = new Promise(function (res) {
      function go() { fetch(BASE + 'data/team4/analysis/v2/coduri_v2.json').then(function (r) { return r.json(); }).then(function (C) { res({ E: window.createTeam4EngineV2(), C: C }); }).catch(function () { res(null); }); }
      if (window.createTeam4EngineV2) return go();
      var s = document.createElement('script'); s.src = BASE + 'assets/js/team4-engine-v2.js'; s.onload = go; s.onerror = function () { res(null); }; document.head.appendChild(s);
    });
    return eng2P;
  }
  function simulate(q) {
    var ids = [];
    if (/(toate|all of them|toti pasii|toate interventiile|all interventions|all proposals|all steps|all 18|everything)/.test(q)) ids = FIXMAP.map(function (f) { return f[0]; });
    else if (/(ieftin|fara colectare|cheap|usor|no new collection|easy)/.test(q)) ids = [0, 9, 5];
    else FIXMAP.forEach(function (f) { if (f[1].test(q)) ids.push(f[0]); });
    if (!ids.length) return null;
    return engine2().then(function (X) {
      if (!X) return null;
      var E = X.E, base = E.score(X.C.tari.RO).score, rr = E.score(E.applyFixes(X.C.tari.RO, ids)), r = { dim: rr.score, ind: rr.ind }, lab = ids.map(function (i) { var f = FIXMAP.filter(function (x) { return x[0] === i; })[0]; return '<li>' + esc(T(f[2][0], f[2][1])) + '</li>'; }).join('');
      var cat = r.dim >= 75 ? T('foarte ridicat', 'very high') : r.dim >= 50 ? T('ridicat', 'high') : T('scăzut', 'low');
      return { a: '<p>' + T('Am aplicat în simulator:', 'I applied in the simulator:') + '</p><ul>' + lab + '</ul>' + gauge(r.dim, cat, '+' + fmt(r.dim - base) + T(' puncte față de 47,2', ' points from 47.2')) + bars(Object.keys(r.ind).map(function (k) { return [k, r.ind[k]]; }), 100),
        s: T('Calculat acum cu motorul aplicației (team4-engine-v2.js), pe codurile din coduri_v2.json', 'Computed now with the app engine (team4-engine-v2.js) on coduri_v2.json'),
        g: ['laborator.html#simulator', T('Vezi în simulator', 'Open in the simulator'), '#simulator'], act: { type: 'fixes', ids: ids, page: 'laborator.html', hash: '#simulator', hl: '#simulator' },
        f: [T('Ce-ar fi dacă se fac toate intervențiile?', 'What if all interventions are made?'), T('Ce trebuie să schimbe IGI?', 'What should IGI change?')] };
    });
  }

  /* =============================================================== intents (keywords are matched on the normalised question, without diacritics) */
  function I(id, keys, fn, follow) { return { id: id, k: keys, fn: fn, f: follow || [] }; }
  var INTENTS = [
    I('tur', ['tur ', 'turul', 'prezinta', 'prezentare', 'tour', 'present the project', 'walk me', 'ghideaza', 'arata-mi proiectul', 'show me around', 'guided tour', 'give me the tour', 'show me the project'], function () { return { a: '<p>' + T('Pornesc turul: 6 pași, cam 2 minute. Poți merge înainte sau înapoi cu butoanele de jos, sau îl închizi oricând.', 'Starting the tour: 6 steps, about 2 minutes. Use the buttons at the bottom to move, or close it any time.') + '</p>', tour: true }; }),
    I('scor', ['scor', 'scorul', 'nota', 'rezultat', 'punctaj', 'cat a luat', 'cat obtine', 'evaluare', ' 35 ', ' 49 ', 'rating', 'result', 'current score', 'headline', 'how does romania score', 'how did romania'], function () {
      return { a: gauge(47.2, T('„scăzut”', '“low”'), T('interval 31,3–67,6', 'range 31.3–67.6')) + T('<p>România obține <b>47,2 din 100</b> la Data Dissemination: „scăzut”. Doar 38% din cele 20.000 de scenarii o pun „ridicat”. Indicatorii: I1 77,5 · I2 39,6 · I3 24,4. Foaia de azil deschisă numără doar ucrainenii (38,5% din solicitanți, după comparația noastră cu Eurostat; cei doi codori i-au lăsat acoperirea necunoscută), iar cea de protecție temporară numără permise, nu stocul; actualitatea și defalcările, măsurate pe fiecare statistică, o trag în jos.</p><p>Graficul de mai jos arată indicatorii:</p>', '<p>Romania scores <b>47.2 out of 100</b> on Data Dissemination: “low”. Only 38% of the 20,000 scenarios put it “high”. Indicators: I1 77.5 · I2 39.6 · I3 24.4. The open asylum sheet counts Ukrainians only (38.5% of applicants by our comparison with Eurostat; the two coders left its coverage unknown), and the temporary-protection sheet counts permits, not the stock; timeliness and breakdowns, measured per statistic, pull it down.</p><p>The chart below shows the indicators:</p>') + bars(GRP(), 100),
        s: T('Metodologia: media celor 3 indicatori (I1–I3), din componentele D1–D7; rezultate_v2.json', 'Methodology: mean of the 3 indicators (I1–I3), built from components D1–D7; rezultate_v2.json'), g: ['laborator.html#profil', T('Vezi profilul României', 'See Romania’s profile'), '.score-feature'] };
    }, [['Ce înseamnă fiecare indicator?', 'What does each indicator mean?'], ['De ce e scorul mic?', 'Why is the score low?'], ['Cum stă Bulgaria?', 'How is Bulgaria doing?']]),
    I('indicatori', ['indicator', ' d1 ', ' d4 ', ' d5 ', ' d6 ', ' d7 ', ' i1 ', ' i2 ', ' i3 ', 'trei indicatori', '3 indicatori', 'componente', 'component', 'grupat', 'sapte', 'ce masoara', 'profil', 'd1-d7', 'd1 d7', 'what does it measure', 'profile'], function () {
      return { a: '<p>' + T('<b>3 indicatori</b>, calculați pe cele 6 statistici de bază. Fiecare are componentele lui:', '<b>3 indicators</b>, computed on the 6 core statistics. Each has its own components:') + '</p>' + bars(GRP(), 100) + '<ul><li>' + T('<b>I1</b> = D1 Disponibilitate (75,0) + D7 Găsibilitate (80)', '<b>I1</b> = D1 Availability (75.0) + D7 Findability (80)') + '</li><li>' + T('<b>I2</b> = D2 Format și licență (18,8) + D5 Metadate (66,7) + D6 Coerență (33,3)', '<b>I2</b> = D2 Format and licence (18.8) + D5 Metadata (66.7) + D6 Coherence (33.3)') + '</li><li>' + T('<b>I3</b> = D3 Actualitate (33,7) + D4 Dezagregare (15,0)', '<b>I3</b> = D3 Timeliness (33.7) + D4 Disaggregation (15.0)') + '</li></ul><p>' + T('I1 și I2 urmează cei doi indicatori ilustrativi din Background paper IncNav; I3 răspunde la întrebările „cât de des” și „cât de detaliat” din Task Outline. Scorul de 47,2 e media celor 3 indicatori. Punctele slabe sunt <b>actualitatea</b> (33,3), <b>dezagregarea</b> (15,0) și <b>formatul și licența</b> (18,8).', 'I1 and I2 follow the two illustrative indicators of the IncNav Background paper; I3 answers the Task Outline questions “how often” and “how detailed”. The 47.2 score is the mean of the 3 indicators. The weak points are <b>timeliness</b> (33.3), <b>disaggregation</b> (15.0) and <b>format and licence</b> (18.8).') + '</p>',
        s: 'data/team4/analysis/v2/rezultate_v2.json', g: ['laborator.html#profil', T('Vezi fiecare indicator', 'See each indicator'), '#teamIndicators'] };
    }, [['De ce D2 e doar 18,8?', 'Why is D2 only 18.8?'], ['De ce e scorul mic?', 'Why is the score low?'], ['Ce trebuie să schimbe IGI?', 'What should IGI change?']]),
    I('d2', [' d2 ', 'format deschis', 'open format', 'prelucrabil', ' csv ', 'xlsx', 'machine readable', 'machine-readable', 'licence', 'license', 'format and licence'], function () {
      return { a: T('<p><b>D2 = 18,8</b>. Fiecare publicare e creditată cu partea din populație pe care o acoperă:</p><ul><li>prelucrabile de mașină: 3 din 6 statistici (cererile de azil, protecția temporară, apatrizii, INS);</li><li>licență deschisă: 2 din 3 verificate (licența INS pentru apatrizi nu e verificată);</li><li>descărcare integrală: 1 din 3 (doar apatrizii, INS; seria IGI cere 156 de descărcări separate);</li><li>citire fără intervenție manuală: 0 din 3.</li></ul><p>Foaia de azil deschisă conține doar ucraineni (38,5% din solicitanți, după comparația noastră cu Eurostat); fiindcă nu spune asta, acoperirea ei e codată necunoscută.</p>', '<p><b>D2 = 18.8</b>. Each release is credited by the share of the population it covers:</p><ul><li>machine-readable: 3 of 6 statistics (asylum applications, temporary protection, stateless persons, INS);</li><li>open licence: 2 of 3 checked (the INS licence for stateless persons is unverified);</li><li>full download: 1 of 3 (stateless persons only, INS; the IGI series needs 156 separate downloads);</li><li>parsing without manual work: 0 of 3.</li></ul><p>The open asylum sheet holds Ukrainians only (38.5% of applicants by our comparison with Eurostat); because it does not say so, its coverage is coded unknown.</p>'),
        s: T('rezultate_v2.json, diagnosticele D2; foaia de codare', 'rezultate_v2.json, D2 diagnostics; coding sheet'), g: ['laborator.html#profil', T('Vezi D2', 'See D2'), '#teamIndicators'] };
    }, [['Ce statistici lipsesc?', 'Which statistics are missing?'], ['Ce trebuie să schimbe IGI?', 'What should IGI change?']]),
    I('plafon', ['plafon', 'odin', 'de ce d3', ' d3 ', 'de ce nu 100', ' 54 ', 'capped', ' cap ', 'odin rule'], function () {
      return { a: T('<p>D3 (actualitatea) se măsoară pe toate cele 6 statistici de bază, iar o statistică nepublicată primește 0. D3 nu poate depăși acoperirea, deci plafonul nu mai e necesar: D3 = <b>33,7</b>.</p>', '<p>D3 (timeliness) is measured over all 6 core statistics, and an unpublished statistic gets 0. D3 cannot exceed coverage, so the cap is no longer needed: D3 = <b>33.7</b>.</p>'),
        s: T('Fișa de metadate ODD 17.18.1 (ODIN); team4-engine-v2.js', 'SDG 17.18.1 metadata (ODIN); team4-engine-v2.js'), g: ['metodologie.html', T('Vezi metodologia', 'See the methodology')] };
    }, [['Cât e scorul României?', 'What is Romania’s score?'], ['Ce e ODIN?', 'What is ODIN?']]),
    I('diagnostic', ['diagnostic', 'de ce e scorul mic', 'de ce e mic', 'de ce scorul', 'de ce e scazut', 'why is the score low', 'why so low', 'why low', 'why 35', 'de ce 35', 'how did you get 35', 'cum ati obtinut 35', 'score low', 'low score', 'why is it low', 'why is romania', 'pulls it down', 'pull it down', 'what pulls', 'weak points', 'complementar', 'complementary'], function () {
      return { a: T('<p><b>Într-o frază:</b> România publică acasă doar o parte din ce produce, iar o publicare primește credit doar pentru partea din populație pe care o acoperă. Cinci din cele șase statistici de bază au o publicare națională; cererile în curs sunt trimise la Eurostat, dar nu sunt publicate în România.</p><p>Scorul e <b>47,2</b>, „scăzut”, mai ales din cauza lui <b>I3 Actualitate și detaliu (24,4)</b>:</p><ul><li>deciziile apar doar într-un PDF anual, fără dată de publicare sau regularitate confirmate;</li><li>apatrizii apar o dată pe an în INS TEMPO (POP105B), fără o dată de publicare confirmată;</li><li>fișierul structurat de azil numără doar ucrainenii, iar cel de protecție temporară numără permise, nu stocul.</li></ul><p><b>Diagnosticul</b>, în afara scorului, arată de unde vin golurile:</p><ul><li><b>Canal (C1–C4): 49 față de 66.</b> Aceleași 13 statistici, notate pe site-urile românești și pe Eurostat și UNHCR. Datele există, dar ajung la public mai bine prin străinătate (exemplu: permisele PT pe județe le publică UNHCR, nu IGI).</li><li><b>Limbă (C5): 0 din 8.</b> Nicio statistică națională nu e publicată în ucraineană sau engleză.</li></ul><p>Diagnosticul nu intră în scor pentru că decalajul e o diferență între două note calculate din aceleași elemente, iar limba relevantă diferă de la o țară la alta.</p>', '<p><b>In one sentence:</b> Romania releases at home only part of what it produces, and a release gets credit only for the share of the population it covers. Five of the six core statistics have a national release; pending applications are sent to Eurostat but not published in Romania.</p><p>The score is <b>47.2</b>, “low”, mainly because of <b>I3 Timeliness and detail (24.4)</b>:</p><ul><li>decisions appear only in an annual PDF, with no confirmed publication date or regularity;</li><li>stateless persons appear once a year in INS TEMPO (POP105B), with no confirmed release date;</li><li>the structured asylum file counts Ukrainians only, and the temporary-protection file counts permits, not the stock.</li></ul><p>The <b>diagnostic</b>, outside the score, shows where the gaps come from:</p><ul><li><b>Channel (C1–C4): 49 vs 66.</b> The same 13 statistics, scored on Romanian websites and on Eurostat and UNHCR. The data exist but reach the public better from abroad (example: county TP permits are published by UNHCR, not IGI).</li><li><b>Language (C5): 0 of 8.</b> No national statistic is published in Ukrainian or English.</li></ul><p>The diagnostic stays outside the score because the gap is a difference between two scores built from the same elements, and the relevant language differs by country.</p>'),
        s: T('Fișa dimensiunii; metodologie, „Un scor, un diagnostic”', 'Dimension card; methodology, “One score, one diagnostic”'), g: ['metodologie.html', T('Vezi metodologia', 'See the methodology')] };
    }, [['De ce 49 față de 66?', 'Why 49 versus 66?'], ['Ce trebuie să schimbe IGI?', 'What should IGI change?'], ['Ce înseamnă fiecare indicator?', 'What does each indicator mean?']]),
    I('canal', [' 43 ', ' 49 ', ' 66 ', 'decalaj', 'canal', 'national', 'international', 'acasa', ' gap ', 'channel', ' c1 ', ' c2 ', ' c3 ', ' c4 ', '49 vs 66', '49 versus 66'], function () {
      return { a: '<p>' + T('<b>Diagnosticul de canal.</b> Pe aceleași 13 statistici: <b>49</b> pe site-urile românești, <b>66</b> pe Eurostat și UNHCR. Decalajul de <b>17 puncte</b> rămâne între 15 și 41 în toate scenariile.', '<b>Channel diagnostic.</b> On the same 13 statistics: <b>49</b> on Romanian websites, <b>66</b> on Eurostat and UNHCR. The <b>17-point</b> gap stays between 15 and 41 in every scenario.') + '</p>' +
        duo([[T('C1 Disponibilitate', 'C1 Availability'), 62, 69], [T('C2 Format și metadate', 'C2 Format and metadata'), 50, 100], [T('C3 Actualitate', 'C3 Timeliness'), 54, 69], [T('C4 Dezagregare', 'C4 Disaggregation'), 32, 58]]) +
        '<p>' + T('Datele există, România le trimite la Eurostat, dar acasă le publică fragmentat. Motivul e scris în Programul statistic național 2025: lucrarea IGI are ca obiectiv „transmiterea la Eurostat”, iar pentru public prevede doar comunicate de presă. Se rezolvă prin publicare, nu prin colectare nouă.', 'The data exist and Romania sends them to Eurostat, but at home it publishes them in fragments. The reason is written in the 2025 National Statistical Programme: the IGI work aims at “transmission to Eurostat” and provides only press releases for the public. The fix is publication, not new collection.') + '</p>',
        s: T('Diagnosticul de canal C1–C4 (Explorator)', 'Channel diagnostic C1–C4 (Explorer)'), g: ['explorator.html', T('Vezi comparația canalelor', 'See the channel comparison'), '.overview-chart'] };
    }, [['Ce statistici lipsesc?', 'Which statistics are missing?'], ['Cum stă Polonia?', 'How is Poland doing?'], ['Ce trebuie să schimbe IGI?', 'What should IGI change?']]),
    I('lipsa', ['lipsesc', 'ce nu se publica', 'ce lipseste', 'missing', 'cosul', ' cos ', '13 statistici', 'ce nu stim', 'basket', 'not published', 'unpublished', '13 statistics', 'what we do not know'], function () {
      return { a: T('<p>Din cele 13 statistici ale coșului, 7 sunt publicate național, majoritatea în PDF. Complet <b>nepublicate</b> la nivel național:</p><ul><li>stocul de refugiați și beneficiari de protecție internațională;</li><li>cererile de azil în așteptare;</li><li>minorii neînsoțiți;</li><li>dobândirea cetățeniei;</li><li>apatrizii care cer azil;</li><li>protecția socială.</li></ul><p>Cu excepția integrării, toate există la Eurostat.</p>', '<p>Of the 13 basket statistics, 7 are published nationally, mostly as PDFs. <b>Not published</b> at all nationally:</p><ul><li>the stock of refugees and international protection beneficiaries;</li><li>pending asylum applications;</li><li>unaccompanied minors;</li><li>acquisition of citizenship;</li><li>stateless asylum seekers;</li><li>social protection.</li></ul><p>Except integration, all of them exist at Eurostat.</p>'),
        s: T('Coșul de 13 statistici, codarea canalului național', 'Basket of 13 statistics, national channel coding'), g: ['explorator.html#cos', T('Vezi coșul', 'See the basket'), '#cos'] };
    }, [['Ce trebuie să schimbe IGI?', 'What should IGI change?'], ['De ce 49 față de 66?', 'Why 49 versus 66?']]),
    I('refugiati', ['cati refugiati', 'cate persoane', 'how many refugees', 'numar de refugiati', 'refugiati sunt', 'refugees are', 'cati sunt', 'how many people', 'how many are there', 'number of refugees'], function () {
      return { a: '<p>' + T('Depinde ce numeri. Cifrele verificate pentru România:', 'It depends what you count. Verified figures for Romania:') + '</p>' + bars([[T('Protecție temporară (sep. 2026)', 'Temporary protection (Sep 2026)'), 226710], [T('Permise statut de refugiat (2025)', 'Refugee status permits (2025)'), 2248], [T('Permise protecție subsidiară (2025)', 'Subsidiary protection permits (2025)'), 2346], [T('Cereri de azil (2025)', 'Asylum applications (2025)'), 1185], [T('Apatrizi (2022, INS→Eurostat)', 'Stateless (2022, INS→Eurostat)'), 297]], 226710) +
        '<p>' + T('Stocul de refugiați și beneficiari de protecție internațională <b>nu e publicat național</b>; cifrele de permise vin de la Eurostat (migr_resvalid).', 'The stock of refugees and international protection beneficiaries is <b>not published nationally</b>; the permit figures come from Eurostat (migr_resvalid).') + '</p>',
        s: 'Eurostat migr_asytpsm, migr_resvalid, migr_asyappctzm, migr_pop1ctz', g: ['explorator.html#cos', T('Vezi coșul de statistici', 'See the basket'), '#cos'] };
    }, [['Și în fiecare județ?', 'And in each county?'], ['Ce statistici lipsesc?', 'Which statistics are missing?']]),
    I('asteptare', ['asteptare', 'in curs', 'pending', 'nesolutionat', 'backlog'], function () {
      return { a: T('<p>Cererile de azil <b>în așteptare</b> sunt <b>nepublicate</b> la nivel național: Analiza IGI pentru 2025 le menționează, dar fără cifră.</p><p>Eurostat le publică lunar, pe cetățenie, sex și vârstă (migr_asypenctzm).</p>', '<p><b>Pending</b> asylum applications are <b>not published</b> nationally: the IGI 2025 analysis mentions them without a number.</p><p>Eurostat publishes them monthly by citizenship, sex and age (migr_asypenctzm).</p>'),
        s: T('Analiza IGI 2025; Eurostat migr_asypenctzm', 'IGI 2025 analysis; Eurostat migr_asypenctzm'), g: ['explorator.html#cos', T('Vezi coșul', 'See the basket'), '#cos'] };
    }, [['Ce statistici lipsesc?', 'Which statistics are missing?']]),
    I('minori', ['minori neinsotiti', 'neinsotit', 'unaccompanied', 'copii singuri'], function () {
      return { a: T('<p>Minorii neînsoțiți care cer azil <b>nu sunt publicați de nicio instituție română</b>. Eurostat îi publică anual (migr_asyunaa).</p><p>Datele există totuși în evidențe. DGASPC Sector 1 scrie că în 2025 a fost reprezentant legal pentru <b>7 copii ucraineni neînsoțiți</b> în procedura de protecție temporară și că raportează lunar copiii refugiați în protecție specială. Un singur sector nu acoperă țara, deci în coș rămâne „nepublicat”.</p><p><b>UNHCR</b> publică însă, din date IGI, <b>1.745 de permise de protecție temporară</b> emise pentru copii neînsoțiți și separați (cumulat până la 8.11.2026). Nicio instituție română nu publică această cifră: e încă un exemplu de date care ajung la public prin canalul internațional.</p>', '<p>Unaccompanied minors seeking asylum are <b>not published by any Romanian institution</b>. Eurostat publishes them yearly (migr_asyunaa).</p><p>The data do exist in case records. DGASPC Sector 1 (București) reports acting in 2025 as legal representative for <b>7 unaccompanied Ukrainian children</b> in the temporary protection procedure, and reports monthly on refugee children in special protection. One district does not cover the country, so the basket keeps “not published”.</p><p><b>UNHCR</b>, however, publishes from IGI data <b>1,745 temporary protection permits</b> issued to unaccompanied and separated children (cumulative to 8.11.2026). No Romanian institution publishes this figure: one more example of data reaching the public through the international channel.</p>'),
        s: T('Eurostat migr_asyunaa; DGASPC Sector 1, Raport de activitate 2025, p. 32', 'Eurostat migr_asyunaa; DGASPC Sector 1, 2025 activity report, p. 32'), g: ['metodologie.html#de-ce-decalaj', T('Vezi dovada', 'See the evidence'), '#de-ce-decalaj'] };
    }, [['Ce statistici lipsesc?', 'Which statistics are missing?']]),
    I('cetatenie', ['cetatenie', 'naturaliz', 'citizenship', 'dobandire'], function () {
      return { a: T('<p>Dobândirea cetățeniei de către refugiați e <b>nepublicată</b> național: ANC are seturi doar pentru 2010–2015, fără statutul de refugiat. Eurostat publică dobândirile după cetățenia anterioară (migr_acq), nu după statut.</p>', '<p>Citizenship acquisition by refugees is <b>not published</b> nationally: ANC has datasets only for 2010–2015, without refugee status. Eurostat publishes acquisitions by previous citizenship (migr_acq), not by status.</p>'),
        s: 'ANC, data.gov.ro; Eurostat migr_acq', g: ['explorator.html#cos', T('Vezi coșul', 'See the basket'), '#cos'] };
    }, [['Ce statistici lipsesc?', 'Which statistics are missing?']]),
    I('pt', ['protectie temporara', 'temporara', 'ucrain', 'beneficiari', 'temporary protection', 'ukrain', '226', ' pt '], function (c) {
      return yearAnswer('pt', c.year) || { a: '<p>' + T('La 30 septembrie 2026, România avea <b>' + fmt(226710) + '</b> beneficiari de protecție temporară: ' + fmt(112395) + ' femei și ' + fmt(55435) + ' minori.', 'On 30 September 2026 Romania had <b>' + fmt(226710) + '</b> temporary protection beneficiaries: ' + fmt(112395) + ' women and ' + fmt(55435) + ' minors.') + '</p>' + bars([['IGI, 31.08.2026', 223808, 'n'], ['Eurostat, 31.08.2026', 222825]], 240000) + '<p class="sta-mini">' + T('IGI îi descrie drept „înregistrați de la izbucnirea conflictului”, Eurostat dă stocul.', 'IGI calls them “registered since the start of the war”; Eurostat reports the stock.') + '</p>',
        s: 'Eurostat migr_asytpsm (2026-09); IGI 14.09.2026', g: ['analiza.html#constatari', T('Vezi verificările de coerență', 'See the coherence checks')] };
    }, [['Și în 2024?', 'And in 2024?'], ['Câți sunt în fiecare județ?', 'How many in each county?'], ['Ce e protecția temporară?', 'What is temporary protection?']]),
    I('azil', ['cereri de azil', 'cereri azil', 'solicitant', ' azil', 'asylum', 'applications', 'asylum applications', 'asylum seekers'], function (c) {
      return yearAnswer('azil', c.year) || { a: '<p>' + T('Cererile de azil au scăzut puternic după 2023:', 'Asylum applications fell sharply after 2023:') + '</p>' + bars([['2022', 12360], ['2023', 10100], ['2024', 2400], ['2025', 1185], ['2026*', 935]], 12500) + '<p class="sta-mini">' + T('Eurostat; *ianuarie–august.', 'Eurostat; *January–August.') + '</p><p>' + T('Atenție: foaia „CA” din fișierul lunar IGI numără în majoritatea lunilor <b>doar ucrainenii</b>, fără să scrie asta.', 'Careful: the “CA” sheet in IGI’s monthly file counts <b>Ukrainians only</b> in most months, without saying so.') + '</p>',
        s: 'Eurostat migr_asyappctzm; IGI', g: ['laborator.html#serii', T('Vezi seriile lunare', 'See the monthly series'), '#serii'] };
    }, [['Și în 2025?', 'And in 2025?'], ['De ce foaia CA e greșită?', 'Why is the CA sheet misleading?'], ['Câte decizii pozitive?', 'How many positive decisions?']]),
    I('foaiaca', ['foaia ca', 'doar ucraineni', 'subpopulatie', 'gresit', ' 97%', 'subestim', 'ca sheet', 'misleading', 'igi sheet', 'asylum sheet', 'igi file', 'monthly file', 'ukrainians only', 'only ukrainians', 'undercount', 'wrong with'], function () {
      return { a: '<p>' + T('Foaia „CA” din fișierul lunar IGI se potrivește lună de lună cu cererile <b>ucrainenilor</b> la Eurostat, nu cu totalul:', 'The “CA” sheet in IGI’s monthly file matches <b>Ukrainian</b> applications at Eurostat month by month, not the total:') + '</p>' + table([T('Lună', 'Month'), 'IGI (CA)', T('Eurostat total', 'Eurostat total'), 'Eurostat UA'], [[T('iun. 2026', 'Jun 2026'), '6', '70', '5'], [T('sep. 2026', 'Sep 2026'), '303', '435', '305'], [T('oct. 2026', 'Oct 2026'), '201', '360', '200']]) + '<p>' + T('Fișierul nu spune nicăieri asta. E o problemă de metadate, nu de calitatea datelor.', 'The file never says so. It is a metadata problem, not a data quality one.') + '</p>',
        s: 'IGI, data.gov.ro; Eurostat migr_asyappctzm', g: ['laborator.html#serii', T('Vezi seriile', 'See the series'), '#serii'] };
    }, [['Cereri de azil în 2025', 'Asylum applications in 2025'], ['Ce trebuie să schimbe IGI?', 'What should IGI change?']]),
    I('decizii', ['decizii', 'decizie', 'pozitive', 'statut de refugiat', 'recunoaster', 'decisions', 'first-instance', 'first instance', 'positive decisions', 'recognition'], function (c) {
      return yearAnswer('decizii', c.year) || { a: '<p>' + T('Deciziile apar național doar în <b>Evaluarea IGI pentru 2024</b>: 1.932 de cereri soluționate, <b>724</b> pozitive. Eurostat: 745.', 'Decisions appear nationally only in the <b>IGI 2024 evaluation</b>: 1,932 applications decided, <b>724</b> positive. Eurostat: 745.') + '</p>' + bars([[T('Statut de refugiat', 'Refugee status'), 242], [T('Protecție subsidiară', 'Subsidiary protection'), 482]], 500),
        s: T('IGI, Evaluarea 2024; Eurostat migr_asydcfsta', 'IGI, 2024 evaluation; Eurostat migr_asydcfsta'), g: ['analiza.html#constatari', T('Vezi analiza', 'See the analysis')] };
    }, [['Și în 2023?', 'And in 2023?'], ['Ce e protecția subsidiară?', 'What is subsidiary protection?']]),
    I('apatrizi', ['apatrid', 'stateless', ' 61 ', ' 297 '], function (c) {
      return yearAnswer('apatrizi', c.year) || { a: '<p>' + T('Apatrizii au trei cifre oficiale, fără nicio notă care să le lege:', 'Stateless persons have three official figures, with no note linking them:') + '</p>' + bars([[T('Recensământ 2021', 'Census 2021'), 61, 'n'], ['INS→Eurostat 2022', 297], ['UNHCR 2021', 316]], 330) + '<p>' + T('Recensământul e singura statistică națională pe județe din coș. Unele valori sunt confidențiale („*”).', 'The census is the only national statistic in the basket published by county. Some values are confidential (“*”).') + '</p>',
        s: T('INS, Recensământul 2021, tab. 1.18; Eurostat migr_pop1ctz; UNHCR', 'INS, 2021 Census, table 1.18; Eurostat migr_pop1ctz; UNHCR'), g: ['explorator.html#harta', T('Vezi pe hartă', 'See on the map'), '#harta'] };
    }, [['În ce județe sunt apatrizi?', 'Which counties have stateless persons?'], ['Ce e un apatrid?', 'What is a stateless person?']]),
    I('celule', ['celule mici', 'protectia datelor', 'confidential', 'risc de identificare', 'sub 5', 'poarta', 'small cells', 'privacy'], function () {
      return { a: T('<p>Fișierele IGI publică celule cu <b>1–4 persoane</b>, nerotunjite. În septembrie 2026 apare un singur solicitant de azil de 15–17 ani. Eurostat rotunjește la multipli de 5.</p><p>Semnalul e raportat separat de scor: înainte de orice dezagregare nouă, celulele sub 5 trebuie rotunjite sau ascunse.</p>', '<p>IGI files publish cells with <b>1–4 persons</b>, unrounded. In September 2026 there is a single asylum seeker aged 15–17. Eurostat rounds to multiples of 5.</p><p>This is flagged separately from the score: before any new breakdown, cells under 5 must be rounded or suppressed.</p>'),
        s: 'IGI, data.gov.ro; H5', g: ['explorator.html#protectie', T('Vezi protecția datelor', 'See data protection'), '#protectie'] };
    }, [['Ce e principiul do no harm?', 'What is do no harm?']]),
    I('actual', ['actualitat', 'intarzier', 'cat de repede', 'lunar', 'saptamanal', 'regularitat', 'timeliness', 'cat de des', 'how fast', 'how often', 'delay', 'timely', 'release lag'], function () {
      return { a: '<p>' + T('IGI a trecut de la fișiere semestriale la săptămânale și apoi lunare (din august 2024). Întârzierea mediană:', 'IGI moved from half-yearly to weekly and then monthly files (since August 2024). Median delay:') + '</p>' + bars([['2014–2021', 92], ['2023', 30], ['2025', 9], ['2026', 15]], 100) + '<p class="sta-mini">' + T('Zile de la sfârșitul perioadei până la publicare.', 'Days from the end of the period to release.') + '</p>',
        s: 'API CKAN data.gov.ro', g: ['laborator.html#serii', T('Vezi publicările', 'See the releases'), '#serii'] };
    }, [['De ce D3 e plafonat?', 'Why is D3 capped?']]),
    I('gasire', ['data.gov', 'datagov', 'gasibil', 'portal de date', ' mqa', 'metadate', 'findab', 'fisierele igi', 'metadata', 'open data portal', 'data portal'], function () {
      return { a: T('<ul><li>Pe <b>data.gov.ro</b>, „refugiați” dă 482 de rezultate și niciun set IGI în primele 50.</li><li>Pe <b>data.europa.eu</b>, doar 12% din seturile românești au metadate „bune” (MQA); 301 din 424 sunt ale IGSU, la IGI tot 12%.</li><li>În 142 de documente oficiale analizate, data.gov.ro nu e citat niciodată.</li></ul>', '<ul><li>On <b>data.gov.ro</b>, “refugiați” returns 482 results and no IGI dataset in the top 50.</li><li>On <b>data.europa.eu</b>, only 12% of Romanian datasets have “good” metadata (MQA); 301 of 424 belong to IGSU, IGI is also at 12%.</li><li>In 142 official documents, data.gov.ro is never cited.</li></ul>'),
        s: 'CKAN data.gov.ro; data.europa.eu MQA', g: ['analiza.html#t1', T('Vezi analiza portalurilor', 'See the portal analysis'), '#t1'] };
    }, [['Ce e MQA?', 'What is MQA?']]),
    I('ins', [' ins ', ' tempo ', 'institutul national', 'statistica nationala', 'statistics institute', 'statistics office'], function () {
      return { a: T('<p>Din cele <b>1.939</b> de matrice INS Tempo, niciuna nu e despre refugiați sau azil. Apatrizii apar doar ca o categorie de cetățenie în matricea POP105B (293 în 2025), aceeași serie pe care INS o trimite la Eurostat, fără dată de publicare și fără licență declarată.</p>', '<p>Of the <b>1,939</b> INS Tempo tables, none covers refugees or asylum. Stateless persons appear only as a citizenship category in matrix POP105B (293 in 2025), the same series INS sends to Eurostat, with no release date or licence statement.</p>'),
        s: 'INS Tempo; Eurostat migr_pop1ctz', g: ['explorator.html#scanner', T('Vezi scannerul FAIR', 'See the FAIR scanner'), '#scanner'] };
    }, [['Ce e FAIR?', 'What is FAIR?']]),
    I('centre', ['centre', 'centru', 'cazare', 'locuri', 'unde stau', 'reception', 'centers', 'accommodation'], function () { return centresAnswer(); }, [['Ce se știe despre Timiș?', 'What do we know about Timiș?']]),
    I('anofm', ['anofm', 'munca', 'ocupare', 'angajat', 'loc de munca', 'employment', 'somaj', 'jobs', 'labour market', 'unemploy'], function () { return anofmAnswer(); }, [['Ce se știe despre Constanța?', 'What do we know about Constanța?']]),
    I('educatie', ['elevi ucraineni', 'copii ucraineni', 'ministerul educatiei', 'educatie', 'elevi', 'scoala', 'scoli', 'education', 'gradinit', 'pupils'], function () {
      return { a: '<p>' + T('Ministerul Educației publică elevii <b>cetățeni ucraineni</b> în raportul anual privind starea învățământului preuniversitar (2024–2025, p. 99):', 'The Ministry of Education publishes <b>Ukrainian-citizen</b> pupils in its annual report on pre-university education (2024–2025, p. 99):') + '</p>' + bars([[T('Înmatriculați', 'Enrolled'), 21358], [T('  din care cu frecvență', '  of whom attending'), 19256], [T('Audienți', 'Auditors'), 7247], [T('  din care cu frecvență', '  of whom attending'), 6897]], 21358) + '<p>' + T('E un PDF anual, fără județe, iar populația e definită prin cetățenie, nu prin statutul de protecție. În coș: nota 1.', 'It is an annual PDF, without counties, and the population is defined by citizenship, not protection status. In the basket: score 1.') + '</p>',
        s: T('MEC, Raport privind starea învățământului preuniversitar 2024–2025, p. 99', 'Ministry of Education, report on the state of pre-university education 2024–2025, p. 99'), g: ['explorator.html#cos', T('Vezi coșul', 'See the basket'), '#cos'] };
    }),
    I('fix', ['ce trebuie', 'recomand', 'interventi', 'imbunatat', 'ce sa faca', 'simulator', 'solutie', 'recommend', 'cum creste', 'should igi', 'what should', 'what needs to change', 'improve', 'raise the score', 'increase the score'], function () {
      return { a: '<p>' + T('Câștigul fiecărei intervenții, pornind de la 47,2:', 'Gain of each intervention, starting from 47.2:') + '</p>' + bars([[T('Stoc PT clarificat', 'TP stock clarified'), 9.3], [T('Cereri în curs, lunar', 'Pending cases, monthly'), 7.4], [T('Decizii lunare, date deschise', 'Monthly decisions, open data'), 5.5], [T('Azil, toate cetățeniile', 'Asylum, all citizenships'), 3.9], [T('Link de la IGI către date', 'Link from IGI to the data'), 3.3], [T('Stoc refugiați, date deschise', 'Refugee stock, open data'), 2.5]], 10) + '<p>' + T('Primele 12 propuneri: <b>84,6</b>. Cu 14: <b>92,9</b>. Toate cele 18: <b>100</b>. Scenariu ipotetic, nu o prognoză.', 'First 12 proposals: <b>84.6</b>. With 14: <b>92.9</b>. All 18: <b>100</b>. A hypothetical scenario, not a forecast.') + '</p>',
        s: 'team4-engine-v2.js; rezultate_v2.json', g: ['laborator.html#simulator', T('Încearcă simulatorul', 'Try the simulator'), '#simulator'] };
    }, [['Ce-ar fi dacă IGI publică stocul de refugiați?', 'What if IGI publishes the refugee stock?'], ['Aplică pașii ieftini', 'Apply the cheap steps']]),
    I('reguli', ['reguli', 'regula de numarare', 'numitor', 'numarator', 'dubl', 'calific', 'double count', 'denominator', 'numerator', 'ce se numara', 'counting rules', 'what counts', 'qualifying'], function () {
      return { a: T('<ul><li><b>R1 · Calificare.</b> O statistică intră la numărător dacă e publicată de o instituție publică națională (nu presa), are perioadă de referință, acoperă România și e accesibilă fără cerere.</li><li><b>R2 · Fără dubluri.</b> Fiecare statistică se numără o dată, cu cel mai bun nivel găsit. Aceeași cifră la mai multe instituții nu crește disponibilitatea; cifrele diferite merg la D6 (coerență).</li><li><b>R3 · Identificare.</b> Notăm cum e recunoscută populația: direct, condiționat, prin cetățenie sau țara nașterii, lipsă documente sau necunoscut. Cetățenia nu e tratată drept statut.</li></ul><p>Numitorul: cele 6 statistici de bază EGRISS aplicabile României (scorul: 3 indicatori, componentele D1–D7) și coșul de 13 statistici (diagnosticul de canal C1–C4).</p>', '<ul><li><b>R1 · Qualifying.</b> A statistic counts if a national public institution releases it (not the press), it has a reference period, covers Romania and is accessible without a request.</li><li><b>R2 · No double counting.</b> Each statistic counts once, at the best level found. The same figure at several institutions does not raise availability; different figures go to D6 (coherence).</li><li><b>R3 · Identification.</b> We record how the population is recognised: directly, conditionally, by citizenship or country of birth, lack of documents, or unknown. Citizenship is never treated as status.</li></ul><p>Denominator: the 6 EGRISS core statistics that apply to Romania (the score: 3 indicators, components D1–D7) and the 13-statistic basket (channel diagnostic C1–C4).</p>'),
        s: T('Metodologie, secțiunea „Reguli de numărare”', 'Methodology, “Counting rules”'), g: ['metodologie.html#reguli', T('Vezi regulile', 'See the rules'), '#reguli'] };
    }, [['Pe ce bază e identificată populația?', 'How is the population identified?']]),
    I('identificare', ['identific', 'baza de identificare', 'proxy', 'cetatenie vs statut', 'cetatenia nu e statut', 'country of birth', 'tara nasterii'], function () {
      return { a: '<p>' + T('Cum apare populația în sursele naționale publicate:', 'How the population appears in published national sources:') + '</p>' + table([T('Sursă', 'Source'), T('Identificare', 'Identification')], [
        ['IGI (azil, PT, decizii)', T('direct, prin statut; foaia CA doar pe ucraineni, nedeclarat', 'direct, by status; CA sheet Ukrainians only, undeclared')],
        [T('Recensământul 2021 (apatrizi)', '2021 Census (stateless)'), T('condiționat: cetățenie autodeclarată', 'conditional: self-declared citizenship')],
        ['ANOFM', T('indirect: cetățenie (ucraineni)', 'indirect: citizenship (Ukrainians)')],
        [T('Ministerul Educației', 'Ministry of Education'), T('indirect: cetățenie (ucraineni)', 'indirect: citizenship (Ukrainians)')],
        ['Eurostat, UNHCR', T('direct, prin statut', 'direct, by status')]]) + '<p>' + T('De aceea cifrele ANOFM și MEC nu pot fi citite drept „beneficiari de protecție temporară”.', 'That is why ANOFM and Ministry of Education figures cannot be read as “temporary protection beneficiaries”.') + '</p>',
        s: T('Metodologie, „Baza de identificare”', 'Methodology, “Identification basis”'), g: ['metodologie.html#identificare', T('Vezi tabelul complet', 'See the full table'), '#identificare'] };
    }, [['Ce e bonusul Data Production?', 'What is the Data Production bonus?']]),
    I('bonus', ['data production', 'productie', 'alte dimensiuni', 'bonus', 'identificabilitate', 'other dimensions', 'extindere'], function () {
      return { a: T('<p>Pentru <b>Data Production</b> propunem doi indicatori: <b>P1</b> rata de identificabilitate (surse care pot identifica populația direct sau condiționat) și <b>P2</b> rata de identificare directă (prin statut legal).</p>', '<p>For <b>Data Production</b> we propose two indicators: <b>P1</b> identifiability rate (sources that can identify the population directly or conditionally) and <b>P2</b> direct identification rate (by legal status).</p>') + bars([['P1', 40], ['P2', 20]], 100) + '<p class="sta-mini">' + T('Pilot ilustrativ pe 5 surse: IGI (direct), Recensământul 2021 (condiționat), ANOFM și MEC (cetățenie), INS Tempo (niciuna).', 'Illustrative pilot on 5 sources: IGI (direct), 2021 Census (conditional), ANOFM and Ministry of Education (citizenship), INS Tempo (none).') + '</p>',
        s: T('Metodologie, „Bonus · Data Production”', 'Methodology, “Bonus · Data Production”'), g: ['metodologie.html#extindere', T('Vezi bonusul', 'See the bonus'), '#extindere'] };
    }),
    I('recodare', ['recodare', 'al doilea codor', 'second coder', 'acord intre codori', 'inter-coder', 'validare codare', 'recoding', 'recode', 'intercoder'], function () {
      return { a: T('<p>Codarea canalului național se verifică printr-o <b>recodare independentă</b>: un al doilea om completează <code>recodare/fisa_recodare_D1-D7.csv</code> (24 de rânduri) fără să vadă codarea echipei, apoi <code>node recodare/kappa_recodare.js</code> calculează acordul exact și kappa Cohen.</p><p>Pentru acest formular de 24 de celule, a doua trecere a fost până acum asistată de AI. În laboratorul de validare, însă, doi membri ai echipei au codat orb: acord 71,4% la cele 42 de coduri D1–D7 (κ 0,65), 55,6% la verificările pe statistică (κ 0,50) și 56,0% la codurile Bulgariei și Poloniei (κ 0,49). Toate cele 82 de dezacorduri au fost adjudecate la sursă pe 8 decembrie 2026; scorurile folosesc codurile adjudecate.</p>', '<p>National channel coding is checked by <b>independent recoding</b>: a second person fills in <code>recodare/fisa_recodare_D1-D7.csv</code> (24 rows) without seeing the team’s coding, then <code>node recodare/kappa_recodare.js</code> computes exact agreement and Cohen’s kappa.</p><p>For this 24-cell form, the second pass has so far been AI-assisted. In the validation lab, though, two team members coded blind: 71.4% agreement on the 42 D1–D7 codes (κ 0.65), 55.6% on the per-statistic checks (κ 0.50) and 56.0% on the Bulgaria and Poland codes (κ 0.49). All 82 disagreements were adjudicated at the source on 8 December 2026; the scores use the adjudicated codes.</p>'),
        s: 'recodare/README.md', g: ['recodare.html', T('Deschide formularul de recodare', 'Open the recoding form'), '#rows'] };
    }, [['Ce e kappa?', 'What is kappa?']]),
    I('psn', ['program statistic', 'programul statistic', 'psna', 'calendar', 'de ce trimite', 'prin lege', 'hotarare', 'regulament 862', '862/2007', 'statistical programme', 'release calendar', 'de ce eurostat', 'why eurostat'], function () {
      return { a: T('<p>Răspunsul e în <b>Programul statistic național anual 2025</b> (Hotărâre de Guvern, Monitorul Oficial nr. 982 bis/24.10.2025, p. 281). Fișa IGI „Statistici privind migrația și protecția internațională”:</p><ul><li>obiectiv: obținerea și <b>transmiterea la Eurostat</b> (Regulamentul CE 862/2007);</li><li>termene la Eurostat: L+60, T+60, A+90, A+180;</li><li>difuzare națională: doar <b>comunicat de presă</b>, fără tabel sau calendar.</li></ul><p>Iar calendarul INS pe 2026 nu are nicio publicare despre azil sau protecție. Deci decalajul de canal e o alegere de proiectare, nu o lipsă de date.</p>', '<p>The answer is in the <b>2025 National Statistical Programme</b> (Government Decision, Official Gazette no. 982 bis/24.10.2025, p. 281). The IGI entry “Statistics on migration and international protection”:</p><ul><li>objective: collecting and <b>transmitting to Eurostat</b> (Regulation (EC) 862/2007);</li><li>deadlines to Eurostat: M+60, Q+60, Y+90, Y+180;</li><li>national dissemination: a <b>press release</b> only, no table or calendar.</li></ul><p>And the 2026 INS calendar has no release on asylum or protection. So the channel gap is a design choice, not a lack of data.</p>'),
        s: T('PSNA 2025 (insse.ro); INS, calendarul comunicatelor 2026', 'National Statistical Programme 2025 (insse.ro); INS, 2026 release calendar'), g: ['metodologie.html#de-ce-decalaj', T('Vezi dovezile', 'See the evidence'), '#de-ce-decalaj'] };
    }, [['Câți beneficiari PT numără INS?', 'How many TP holders does INS count?']]),
    I('guvern', ['raportul guvernului', 'raport guvern', 'protectieucraina', 'platforma guvernului', 'seria guvernamentala', 'government report', 'serviciile sociale', 'dgaspc', 'ajpis', 'anpis', 'asistenta sociala', 'social services', 'lacas', 'biseric', 'culte', 'religi', 'places of worship'], function () {
      return { a: T('<p>Am verificat și sursele locale și guvernamentale (27.11.2026):</p><ul><li><b>Raportul Guvernului</b> (protectieucraina.gov.ro): 42 de rapoarte din 2022, cu contractele de muncă ale ucrainenilor pe fiecare județ. Ultimul acoperă perioada până la 30.04.2025; de atunci <b>seria s-a oprit</b>.</li><li><b>DGASPC Sector 1</b>: 7 copii ucraineni neînsoțiți în 2025, plus raportări lunare nepublicate despre copiii refugiați și despre dizabilitate.</li><li><b>AJPIS și ANPIS</b>: nicio defalcare pe cetățenie sau statut.</li><li><b>Lăcașurile de cult</b>: nu au statistici oficiale și nu le folosim. Religia e o categorie sensibilă, iar principiul „do no harm” exclude identificarea persoanelor prin ele.</li></ul><p>Niciuna nu schimbă scorul: sunt locale sau oprite. Toate arată același lucru: datele se colectează, dar nu ajung la public.</p>', '<p>We also checked local and government sources (27.11.2026):</p><ul><li><b>Government report</b> (protectieucraina.gov.ro): 42 reports since 2022, with Ukrainians’ employment contracts by county. The last one covers the period to 30.04.2025; <b>the series has stopped</b> since.</li><li><b>DGASPC Sector 1</b>: 7 unaccompanied Ukrainian children in 2025, plus unpublished monthly reports on refugee children and on disability.</li><li><b>AJPIS and ANPIS</b>: no breakdown by citizenship or status.</li><li><b>Places of worship</b>: no official statistics, and we do not use them. Religion is a sensitive category, and do no harm rules out identifying people through them.</li></ul><p>None changes the score: they are local or discontinued. All show the same thing: data are collected but do not reach the public.</p>'),
        s: T('protectieucraina.gov.ro; DGASPC Sector 1, Raport 2025; registru_surse.md', 'protectieucraina.gov.ro; DGASPC Sector 1, 2025 report; registru_surse.md'), g: ['metodologie.html#de-ce-decalaj', T('Vezi dovezile', 'See the evidence'), '#de-ce-decalaj'] };
    }, [['Ce date are Timiș?', 'What data exist for Timiș?']]),
    I('inspt', ['populatia rezidenta', 'populatie rezidenta', 'resident population', 'numara ins', 'ins numara', 'ins include', 'counts ins', 'does ins count'], function () {
      return { a: T('<p>INS include beneficiarii ucraineni de protecție temporară în <b>populația rezidentă</b> a României, după ghidul Eurostat, cu date de la IGI. Dar <b>nu publică câți sunt</b>: numărul nu apare în nota metodologică, în comunicatul nr. 215 din 29.08.2025 sau în Tempo.</p><p>E un exemplu perfect pentru dimensiunea noastră: statistica e calculată, dar nu ajunge la public. Nu schimbă scorul (nu e o statistică de bază EGRISS).</p>', '<p>INS includes Ukrainian temporary protection holders in Romania’s <b>resident population</b>, following Eurostat guidance and using IGI data. But it <b>does not publish how many</b>: the number is not in the methodological note, in press release no. 215 of 29.08.2025 or in Tempo.</p><p>A perfect example for our dimension: the statistic is computed but does not reach the public. It does not change the score (it is not an EGRISS core statistic).</p>'),
        s: T('INS, Precizări metodologice, populația rezidentă la 1.01.2025', 'INS, methodological notes, resident population at 1.01.2025'), g: ['metodologie.html#de-ce-decalaj', T('Vezi constatarea', 'See the finding'), '#de-ce-decalaj'] };
    }),
    I('intentii', ['intenti', 'se intorc', 'intoarcere', 'intoarce', 'raman', 'ramane', 'return', 'stay', 'dupa protectie', 'tranzitie', 'martie 2027', 'sfarsitul protectiei', 'end of temporary protection'], function () {
      return { a: T('<p>Două surse UNHCR din 2026 dau ordinul de mărime pentru România:</p><ul><li><b>Proiecție</b> (model, nu predicție; presupune încheierea protecției temporare în UE în martie 2027): din 183.516 refugiați, <b>80.504 (44%)</b> ar rămâne în scenariul „pace fragilă cu concesii”.</li><li><b>Ancheta de intenții „Lives on hold #7”:</b> 46% s-ar întoarce probabil dacă se termină războiul, încă 29% doar dacă se încheie și ocupația, 9% sunt nehotărâți, 17% nu s-ar întoarce în niciun scenariu.</li></ul><p>Pentru tranziție statul ar avea nevoie de o statistică lunară a permiselor după tip (protecție temporară, azil, muncă, studii), care azi nu se publică. Atenție: ancheta e ponderată după seria UNHCR „recorded”, care are rupturi nesemnalate în 5 din 6 țări verificate.</p>', '<p>Two 2026 UNHCR sources give the order of magnitude for Romania:</p><ul><li><b>Projection</b> (a model, not a forecast; assumes temporary protection in the EU ends in March 2027): of 183,516 refugees, <b>80,504 (44%)</b> would stay in the “fragile peace with concessions” scenario.</li><li><b>Intentions survey “Lives on hold #7”:</b> 46% would likely return if the war ends, another 29% only if the occupation also ends, 9% are undecided, 17% would not return in any scenario.</li></ul><p>For the transition the state would need a monthly statistic of permits by type (temporary protection, asylum, work, study), which is not published today. Note: the survey is weighted on UNHCR’s “recorded” series, which has unflagged breaks in 5 of the 6 countries checked.</p>'),
        s: T('UNHCR, „Transitioning from temporary protection” (mai 2026, p. 4); „Lives on hold #7” (iulie 2026, p. 21 și 28)', 'UNHCR, “Transitioning from temporary protection” (May 2026, p. 4); “Lives on hold #7” (July 2026, pp. 21 and 28)'), g: ['politici.html', T('Vezi propunerile', 'See the proposals')] };
    }, [['Ce date are ancheta SEIS?', 'What does the SEIS survey show?'], ['Ce propuneri aveți?', 'What do you propose?']]),
    I('microdate', ['microdat', 'microdata library', 'date individuale', 'date anonimizate', 'anonymised data', 'msna', 'mixed movements', 'fluxuri mixte'], function () {
      return { a: T('<p><b>UNHCR Microdata Library</b> listează <b>16 seturi de microdate</b> (date anonimizate, la nivel de persoană sau gospodărie) despre refugiații din România, din anchete făcute în 2022–2024:</p><ul><li><b>5 doar pentru România:</b> monitorizarea protecției (2022), MSNA 2022 și 2023, SEIS 2024, ancheta despre mijloacele de trai (2024).</li><li><b>11 regionale</b>, cu un eșantion din România: intențiile refugiaților din Ucraina, monitorizarea protecției, fluxurile mixte, SEIS 2024, MSNA 2023.</li></ul><p>Toate au <b>acces licențiat</b> (cerere pe portal), iar niciunul nu vine de la o instituție publică română. Și datele de anchetă despre România stau deci în afara țării. Nu intră în scor, care numără doar publicările naționale; noi le-am listat, nu le-am cerut. <a href="https://microdata.unhcr.org/index.php/catalog/EURO/?page=1&country%5B%5D=179&ps=15&repo=EURO" target="_blank" rel="noopener">Catalogul</a>.</p>', '<p>The <b>UNHCR Microdata Library</b> lists <b>16 microdata sets</b> (anonymised person- or household-level data) on refugees in Romania, from surveys run in 2022–2024:</p><ul><li><b>5 Romania only:</b> protection monitoring (2022), MSNA 2022 and 2023, SEIS 2024, the livelihoods survey (2024).</li><li><b>11 regional</b>, with a Romania sample: intentions of refugees from Ukraine, protection monitoring, mixed movements, SEIS 2024, MSNA 2023.</li></ul><p>All have <b>licensed access</b> (a request on the portal), and none comes from a Romanian public body. So the survey data on Romania also sit abroad. They are not in the score, which counts national releases only; we listed them, we did not request them. <a href="https://microdata.unhcr.org/index.php/catalog/EURO/?page=1&country%5B%5D=179&ps=15&repo=EURO" target="_blank" rel="noopener">The catalogue</a>.</p>'),
        s: T('UNHCR Microdata Library, colecția Europa, filtrul România, citit pe 08.12.2026', 'UNHCR Microdata Library, Europe collection, Romania filter, read 08.12.2026'), g: ['metodologie.html#surse-alternative', T('Vezi sursele alternative', 'See the alternative sources'), '#surse-alternative'] };
    }, [['Ce date are ancheta SEIS?', 'What does the SEIS survey show?'], ['Ce propuneri aveți?', 'What do you propose?']]),
    I('seis', ['seis', 'dizabilit', 'disabilit', 'telegram', 'whatsapp', 'canale de informare', 'forta de munca', 'rata de ocupare', 'employment rate', 'ancheta unhcr', 'survey'], function () {
      return { a: T('<p>Ancheta UNHCR <b>SEIS 2025</b> (România, septembrie–octombrie 2025, gospodării, rezultate ponderate) publică ce statul nu publică:</p><ul><li><b>Muncă:</b> 60,8% dintre refugiații de vârstă activă sunt în forța de muncă; dintre ei, 84,2% au un loc de muncă.</li><li><b>Dizabilitate</b> (setul scurt Washington Group): 17% din gospodării au cel puțin un membru cu dizabilitate de nivel 3; 8% din persoane.</li><li><b>Copii:</b> 48% frecventau educația în România în 2024–2025 (vârsta 3–24 în tablou); motivul principal al neînscrierii e școala ucraineană la distanță (64%).</li><li><b>Canale:</b> Telegram 67%, WhatsApp 31%, telefon 31%, site-uri oficiale 12%.</li></ul><p>E o anchetă, nu o statistică administrativă, iar tabloul spune singur că metodologia nu e inclusă. O folosim drept context, nu în scor.</p>', '<p>UNHCR’s <b>SEIS 2025</b> survey (Romania, September–October 2025, households, weighted) publishes what the state does not:</p><ul><li><b>Work:</b> 60.8% of working-age refugees are in the labour force; of these, 84.2% are employed.</li><li><b>Disability</b> (Washington Group short set): 17% of households have at least one member with a level-3 disability; 8% of persons.</li><li><b>Children:</b> 48% attended education in Romania in 2024–2025 (age 3–24 in the dashboard); the main reason for not enrolling is remote Ukrainian school (64%).</li><li><b>Channels:</b> Telegram 67%, WhatsApp 31%, phone 31%, official websites 12%.</li></ul><p>It is a survey, not administrative statistics, and the dashboard itself says the methodology is not included. We use it as context, not in the score.</p>'),
        s: T('UNHCR, tabloul Power BI „SEIS 2025” (România), accesat pe 28.11.2026', 'UNHCR, Power BI dashboard “SEIS 2025” (Romania), accessed 28.11.2026'), g: ['metodologie.html#surse-alternative', T('Vezi sursele alternative', 'See the alternative sources'), '#surse-alternative'] };
    }, [['Există statistici în ucraineană?', 'Are there statistics in Ukrainian?'], ['Ce propuneri aveți?', 'What do you propose?']]),
    I('limba', ['limba', 'limbi', 'ucraineana', 'in ucraineana', 'engleza', 'in engleza', 'language', 'ukrainian language', 'traducere', 'translat', ' c5 ', 'accesibil'], function () {
      return { a: '<p>' + T('<b>Diagnosticul de limbă (C5)</b>, verificat la sursă pe 26.11.2026:', '<b>Language diagnostic (C5)</b>, checked at source on 26.11.2026:') + '</p>' + bars([[T('Național, și în engleză sau ucraineană', 'National, also in English or Ukrainian'), 0], [T('Național, în ucraineană', 'National, in Ukrainian'), 0], [T('Internațional, în engleză', 'International, in English'), 100]], 100) + '<p>' + T('Toate cele 8 statistici naționale sunt doar în română. Ucraineana apare doar pe pagina de informare IGI despre protecția temporară, fără cifre. Limba e partea a doua a diagnosticului și nu intră în scor. Și canalul contează: în ancheta UNHCR SEIS 2025, refugiații preferă Telegram (67%) și WhatsApp (31%); doar 12% aleg site-urile oficiale.', 'All 8 national statistics are in Romanian only. Ukrainian appears only on the IGI information page on temporary protection, without figures. Language is the second part of the diagnostic and is not part of the score. The channel matters too: in UNHCR’s SEIS 2025 survey, refugees prefer Telegram (67%) and WhatsApp (31%); only 12% choose official websites.') + '</p>',
        s: T('Metodologie, „Diagnostic · limba (C5)”', 'Methodology, “Diagnostic · language (C5)”'), g: ['metodologie.html#limba', T('Vezi tabelul', 'See the table'), '#limba'] };
    }, [['Ce faceți pentru participare?', 'What about participation?']]),
    I('participare', ['participare', 'participar', 'participation', 'shared back', 'impartasit', 'implicat', 'comunitat', 'organizatii de refugiati', 'refugee-led', 'feedback'], function () {
      return { a: T('<p><b>Meaningful Participation</b> e o dimensiune IncNav separată, evaluată de altă echipă, deci nu o notăm. Dar EGRISS întreabă și dacă rezultatele sunt „împărtășite înapoi” cu populația, iar asta ține de diseminare. Facem trei lucruri:</p><ol><li><b>măsurăm</b> dacă populația poate citi datele (C5: 0 din 8 în ucraineană);</li><li><b>întoarcem</b> concluziile într-o pagină în ucraineană și engleză;</li><li><b>propunem</b> validarea interpretării cu o organizație de refugiați. Nu e făcută încă și nu raportăm rezultate până nu există.</li></ol>', '<p><b>Meaningful Participation</b> is a separate IncNav dimension assessed by another team, so we do not score it. But EGRISS also asks whether results are “shared back” with the population, which is part of dissemination. We do three things:</p><ol><li><b>measure</b> whether people can read the data (C5: 0 of 8 in Ukrainian);</li><li><b>share back</b> our findings on a page in Ukrainian and English;</li><li><b>propose</b> validating the interpretation with a refugee organisation. Not done yet, and we report no results until they exist.</li></ol>'),
        s: T('Metodologie, „Legătura cu participarea”', 'Methodology, “Link with participation”'), g: ['ua.html', T('Deschide pagina UA · EN', 'Open the UA · EN page'), 'h1'] };
    }),
    I('tari', ['31 de tari', 'alte tari', 'europa', ' ue ', 'comparat', ' tari ', 'countries', 'europe'], function () {
      return { a: T('<p>Pe canalul internațional, cele 31 de țări UE și SEE au scoruri între <b>61 și 69</b>, pentru că Eurostat armonizează datele. Scrie numele unei țări și o deschid în Explorator.</p>', '<p>On the international channel, the 31 EU and EEA countries score between <b>61 and 69</b>, because Eurostat harmonises the data. Type a country name and I will open it in the Explorer.</p>'),
        s: T('Eurostat (10 tabele), UNHCR', 'Eurostat (10 tables), UNHCR'), g: ['explorator.html#ue', T('Compară țările', 'Compare countries'), '#ue'] };
    }, [['Cum stă Polonia?', 'How is Poland doing?']]),
    I('replic', ['replic', 'alta tara', 'aplic metoda', 'codez', 'replicate', 'another country', 'apply the method', 'new country', 'other country'], function () {
      return { a: T('<ol><li>Listezi statisticile de bază EGRISS aplicabile țării.</li><li>Le notezi 0–3 pe canalele naționale, în șablonul de codare.</li><li>Un al doilea codor face la fel; calculezi kappa Cohen.</li><li>Verifici cifrele cu Eurostat sau UNHCR și celulele sub 5.</li><li>Canalul internațional se calculează automat.</li></ol>', '<ol><li>List the EGRISS core statistics that apply.</li><li>Score them 0–3 on the national channels with the coding template.</li><li>A second coder does the same; compute Cohen’s kappa.</li><li>Check the figures against Eurostat or UNHCR, and cells under 5.</li><li>The international channel is computed automatically.</li></ol>'),
        s: 'cod/README.md; TEMPLATE_coding_sheet.csv', g: ['explorator.html#codare', T('Codează o țară', 'Code a country'), '#codare'] };
    }),
    I('reproducere', ['reproducere', 'reproduc', 'cum refac', 'cum verific', 'verific scorul', 'refa calculul', 'refac calculul', 'verifica scorul', 'verificare', 'sha', 'amprent', 'provenient', 'reproduce the score', 'check the score', 'can i check', 'verify the score', 'fara instalare', 'no install', 'how to reproduce', 'reproducible', 'replication'], function () {
      return { a: T('<p>Pagina <b>Reproducere</b> refă calculul direct în browser, fără nicio instalare:</p><ul><li><b>scorul</b>: scorul României (47,2), al Bulgariei (55,0) și al Poloniei (74,1), recalculat din <code>coduri_v2.json</code> și comparat cu rezultatul <code>metodologie_v2.py</code>;</li><li>testul de monotonie: a publica mai mult nu scade scorul;</li><li>amprentele SHA-256 ale fișierelor importate;</li></ul><p>Cu Python: <code>python analysis/v2/metodologie_v2.py</code> (din <code>data/team4/</code>) scrie <code>rezultate_v2.json</code>: România 47,2, interval 90% 31,3–67,6.</p>', '<p>The <b>Reproduction</b> page recomputes the results in the browser, with no installation:</p><ul><li><b>the score</b>: the scores of Romania (47.2), Bulgaria (55.0) and Poland (74.1), recomputed from <code>coduri_v2.json</code> and checked against the <code>metodologie_v2.py</code> output;</li><li>the monotonicity test: publishing more never lowers the score;</li><li>SHA-256 fingerprints of the imported files;</li></ul><p>With Python: <code>python analysis/v2/metodologie_v2.py</code> (from <code>data/team4/</code>) writes <code>rezultate_v2.json</code>: Romania 47.2, 90% interval 31.3–67.6.</p>'),
        s: 'reproducere.html; team4-engine-v2.js; data/team4/analysis/v2/metodologie_v2.py; data/team4/deliverables/4_REPLICATION.md', g: ['reproducere.html', T('Deschide reproducerea', 'Open the reproduction'), '#rpList'] };
    }),
    I('politici', ['politic', 'propuneri', 'propunere', 'ce poate face statul', 'statul roman', 'guvernul ar trebui', 'policy', 'policies', 'what can the state', 'solutii pentru refugiati'], function () {
      return { a: '<p>' + T('Opt propuneri, fiecare cu cine o face și ce decizie permite. Calea, calculată cu motorul aplicației (scenariu ipotetic):', 'Eight proposals, each with who acts and what decision it enables. The path, computed with the app engine (a hypothetical scenario):') + '</p>' + bars([[T('Azi', 'Today'), 47.2], [T('Primele 12 propuneri', 'First 12 proposals'), 84.6], [T('14 propuneri', '14 proposals'), 92.9], [T('Toate cele 18', 'All 18 proposals'), 100]], 100) + T('<ul><li><b>Stocurile</b> trimise deja la Eurostat: dimensionarea integrării.</li><li><b>Protecția temporară pe județe</b>: locuri la școală, medici, servicii sociale acolo unde trăiesc oamenii.</li><li><b>Minorii neînsoțiți</b>, o cifră națională anuală: tutori și locuri de plasament.</li><li><b>O linie în PSNA</b>: oricine știe când apare cifra.</li></ul>', '<ul><li><b>The stocks</b> already sent to Eurostat: sizing integration.</li><li><b>Temporary protection by county</b>: school places, doctors and social services where people live.</li><li><b>Unaccompanied minors</b>, one national yearly figure: guardians and placements.</li><li><b>One line in the statistical programme</b>: anyone knows when the figure appears.</li></ul>'),
        s: 'politici.html; team4-engine-v2.js', g: ['politici.html', T('Vezi toate cele 8 propuneri', 'See all 8 proposals'), '#propuneri'] };
    }, [['Și copiii?', 'What about children?']]),
    I('copii', ['copiii', 'copii in statistici', 'copiii in statistici', 'si copiii', 'unicef', 'children', 'what about children', 'copii refugiati'], function () {
      return { a: T('<p><b>Unul din cinci</b> beneficiari de protecție temporară e copil: 8,4% au 0–6 ani și 12,3% au 7–18 ani (Guvernul, 30.04.2025).</p><ul><li>MEC: 21.358 de elevi ucraineni înmatriculați și 7.247 audienți (2024–2025), fără județe.</li><li>Minorii neînsoțiți: nicio instituție română nu publică cifra; UNHCR publică, din date IGI, 1.745 de permise PT pentru copii neînsoțiți și separați; un singur DGASPC raportează 7.</li><li>Fișierul IGI nerotunjit arată, într-o lună, un singur solicitant de 15–17 ani.</li></ul><p>Propunerile care îi ajută direct: rotunjirea la 5, datele pe județe și o cifră națională pentru minorii neînsoțiți.</p>', '<p><b>One in five</b> temporary protection holders is a child: 8.4% are aged 0–6 and 12.3% are aged 7–18 (Government, 30.04.2025).</p><ul><li>Ministry of Education: 21,358 Ukrainian pupils enrolled and 7,247 auditors (2024–2025), no counties.</li><li>Unaccompanied minors: no Romanian institution publishes the figure; UNHCR publishes, from IGI data, 1,745 TP permits for unaccompanied and separated children; one DGASPC reports 7.</li><li>The unrounded IGI file shows, in one month, a single applicant aged 15–17.</li></ul><p>The proposals that help them directly: rounding to 5, county data and a national figure for unaccompanied minors.</p>'),
        s: T('Guvernul, raport integrare apr. 2025; MEC 2024–2025, p. 99; DGASPC Sector 1, 2025', 'Government integration report, Apr 2025; Ministry of Education 2024–2025, p. 99; DGASPC Sector 1, 2025'), g: ['politici.html#copii', T('Vezi „Copiii în statistici”', 'See “Children in the statistics”'), '#copii'] };
    }),
    I('juriu', ['juriu', 'jurat', 'jury', 'judge', 'grila', 'scoring sheet', 'criterii', 'criteria', 'punctare', 'evaluare juriu'], function () {
      return { a: T('<p>Pagina <b>For the jury</b> ia fiecare întrebare din grila oficială de punctare și dă răspunsul nostru, cu linkul spre dovadă:</p><ul><li>validitate conceptuală (25%);</li><li>robustețe metodologică (35%);</li><li>reproductibilitate (20%);</li><li>claritate (20%);</li><li>bonusul, maximum +5.</li></ul><p>Dimensiunea aleasă e <b>Data Dissemination</b>.</p>', '<p>The <b>For the jury</b> page takes every question of the official scoring sheet and gives our answer with a link to the evidence:</p><ul><li>conceptual validity (25%);</li><li>methodological robustness (35%);</li><li>reproducibility (20%);</li><li>clarity (20%);</li><li>the bonus, up to +5.</li></ul><p>The chosen dimension is <b>Data Dissemination</b>.</p>'),
        s: 'juriu.html; UNHCR Datathon Scoring Sheet', g: ['juriu.html', T('Deschide ghidul pentru juriu', 'Open the jury guide'), 'h1'] };
    }),
    I('idp', [' idp', 'stramutat intern', 'internally displaced'], function () { return { a: T('<p>UNHCR raportează <b>0 IDP</b> pentru România în fiecare an din 2018 până în 2025, deci strămutații interni nu se aplică.</p>', '<p>UNHCR reports <b>0 IDPs</b> for Romania every year from 2018 to 2025, so internal displacement does not apply.</p>'), s: 'UNHCR Population API' }; }),
    I('despre', ['cine a facut', 'echipa', 'statonauts', 'despre proiect', 'about the project', 'about you', 'who are you', 'ce e aplicatia', 'ce face aplicatia', 'datathon', 'who made', 'the team'], function () {
      return { a: T('<p>Proiectul e făcut de echipa <b>Statonauts</b> pentru UNHCR Datathon 2026 „Counted in”, dimensiunea Data Dissemination din IncNav: poate cineva să afle, din surse publice, câți refugiați, solicitanți de azil, beneficiari de protecție temporară și apatrizi sunt în România și cum trăiesc? Toate cifrele sunt verificate la sursă pe 24 noiembrie 2026.</p>', '<p>Built by team <b>Statonauts</b> for the UNHCR Datathon 2026 “Counted in”, IncNav Data Dissemination dimension: can anyone find out, from public sources, how many refugees, asylum seekers, temporary protection beneficiaries and stateless persons live in Romania and how they live? Every figure was checked at source on 24 November 2026.</p>'), s: 'README.md' };
    }, [['Prezintă-mi proiectul', 'Give me the tour']]),
    I('ajutor', ['ajutor', 'help', 'ce pot face', 'cum folosesc', 'ce pot intreba', 'pagina asta', 'aceasta pagina', 'this page', 'what can you do'], function () { return pageHelp(); }, [['Prezintă-mi proiectul', 'Give me the tour'], ['Cât e scorul României?', 'What is Romania’s score?']]),
    I('salut', ['salut', 'buna', 'hello', ' hei ', 'neata', ' hi ', ' hey '], function () { return { a: T('<p>Salut! Sunt <b>Statonaut AI Assistant</b>. Îți explic datele din proiect și te pot purta prin aplicație.</p>', '<p>Hi! I am <b>Statonaut AI Assistant</b>. I explain the project data and can walk you through the app.</p>') }; }, [['Prezintă-mi proiectul', 'Give me the tour']]),
    I('multumesc', ['multumesc', 'mersi', ' ms ', 'thanks', 'thank you'], function () { return { a: T('<p>Cu plăcere!</p>', '<p>You are welcome!</p>') }; })
  ];
  var BYID = {}; INTENTS.forEach(function (it) { BYID[it.id] = it; });

  /* =============================================================== composite answers */
  function L2(x) { return Array.isArray(x) ? T(x[0], x[1]) : x; }
  function yearAnswer(topic, year) {
    var Y = YEARS[topic]; if (!Y || !year) return null;
    var r = Y.rows[year], lab = L2(Y.label);
    if (!r) return { a: '<p>' + T('Pentru ' + esc(lab) + ' în <b>' + year + '</b> nu am o cifră verificată. Am date pentru: ', 'For ' + esc(lab) + ' in <b>' + year + '</b> I have no verified figure. Available years: ') + Object.keys(Y.rows).join(', ') + '.</p>', s: L2(Y.src) };
    var rows = []; if (r[0] != null) rows.push([T('IGI / național', 'IGI / national'), r[0], 'n']); if (r[1] != null) rows.push([T('Eurostat / internațional', 'Eurostat / international'), r[1]]);
    var diff = r[0] != null && r[1] ? Math.round((r[0] - r[1]) / r[1] * 1000) / 10 : null;
    return { a: '<p><b>' + esc(lab.charAt(0).toUpperCase() + lab.slice(1)) + ', ' + year + (r[2] ? ' (' + esc(L2(r[2])) + ')' : '') + '</b></p>' + bars(rows, Math.max(r[0] || 0, r[1] || 0) * 1.08) +
      (diff != null ? '<p class="sta-mini">' + T('Diferență IGI față de Eurostat: ', 'IGI versus Eurostat: ') + (diff > 0 ? '+' : '') + fmt(diff) + '%.</p>' : '') + '<p>' + L2(Y.note) + '</p>', s: L2(Y.src),
      f: Object.keys(Y.rows).filter(function (y) { return +y !== year; }).slice(-2).map(function (y) { return [T('Și în ' + y + '?', 'And in ' + y + '?')]; }) };
  }
  function seatMap() { var m = {}; ((window.ST_KB || {}).SEATS || []).forEach(function (s) { m[norm(s[0])] = s[0]; }); return m; }
  function centresAnswer() {
    var C = (window.ST_KB || {}).CENTRES || {}, seats = seatMap();
    var rows = Object.keys(C).map(function (k) { return [C[k][0] + ' (' + (seats[k] || k) + ')', C[k][1]]; }).sort(function (a, b) { return b[1] - a[1]; });
    return { a: '<p>' + T('IGI are <b>' + rows.length + ' centre regionale</b>, cu ' + fmt(rows.reduce(function (a, r) { return a + r[1]; }, 0)) + ' de locuri în total:', 'IGI runs <b>' + rows.length + ' regional centres</b> with ' + fmt(rows.reduce(function (a, r) { return a + r[1]; }, 0)) + ' places in total:') + '</p>' + bars(rows, rows[0] ? rows[0][1] : 1),
      s: T('INS Tempo TCF0311; Analiza IGI 2025; AIDA RO 2025', 'INS Tempo TCF0311; IGI 2025 analysis; AIDA RO 2025'), g: ['explorator.html#harta', T('Vezi pe hartă', 'See on the map'), '#harta'] };
  }
  function anofmAnswer() {
    var A = (window.ST_KB || {}).ANOFM || {}, seats = seatMap();
    var rows = Object.keys(A).map(function (k) { return [seats[k] || k, A[k]]; }).sort(function (a, b) { return b[1] - a[1]; }).slice(0, 8);
    return { a: '<p>' + T('Între 24.02.2022 și 31.10.2026, <b>' + fmt(25467) + '</b> de cetățeni ucraineni s-au înregistrat la ANOFM. Primele județe:', 'Between 24 Feb 2022 and 31 Oct 2026, <b>' + fmt(25467) + '</b> Ukrainian citizens registered with ANOFM. Top counties:') + '</p>' + bars(rows, rows.length ? rows[0][1] : 1) + '<p class="sta-mini">' + T('Raportul ANOFM dă cifre doar pentru primele 12 județe și doar în PDF; restul apar pe hartă ca „nepublicat”, nu 0. Pentru toate cele 42 de județe există o singură cifră despre muncă: contractele active din raportul Guvernului (6.112 până la 30.04.2025, stratul „Contracte de muncă (Guvern)”), serie oprită după aprilie 2025.', 'The ANOFM report gives figures only for the top 12 counties, as a PDF; the others show as “not published” on the map, not 0. For all 42 counties there is one work figure: active contracts in the Government report (6,112 to 30 Apr 2025, the “Employment contracts (Government)” layer), a series discontinued after April 2025.') + '</p>',
      s: T('ANOFM, 2.11.2026 (PDF); Guvernul României, raport integrare apr. 2025, Tabel 2', 'ANOFM, 2.11.2026 (PDF); Government of Romania, integration report, Apr 2025, Table 2'), g: ['explorator.html#harta', T('Vezi pe hartă', 'See on the map'), '#harta'] };
  }
  function apatriziJudete() {
    var A = (window.ST_KB || {}).CENSUS_AP || {}, seats = seatMap();
    var rows = Object.keys(A).filter(function (k) { return /^\d+$/.test(A[k]); }).map(function (k) { return [seats[k] || k, +A[k]]; }).sort(function (a, b) { return b[1] - a[1]; });
    var conf = Object.keys(A).filter(function (k) { return A[k] === '*'; }).map(function (k) { return seats[k] || k; });
    return { a: '<p>' + T('Apatrizi la Recensământul 2021, pe județe (total: 61):', 'Stateless persons in the 2021 census, by county (total: 61):') + '</p>' + bars(rows, rows.length ? rows[0][1] : 1) + (conf.length ? '<p class="sta-mini">' + T('Confidențiale („*”): ', 'Confidential (“*”): ') + esc(conf.join(', ')) + '.</p>' : ''),
      s: T('INS, Recensământul 2021, tab. 1.18', 'INS, 2021 Census, table 1.18'), g: ['explorator.html#harta', T('Vezi pe hartă', 'See on the map'), '#harta'] };
  }
  function ptJudete() {
    return { a: '<p>' + T('Nicio <b>instituție română</b> nu publică câți beneficiari de protecție temporară sunt în fiecare județ. <b>UNHCR</b> publică însă, din date IGI, permisele emise în toate cele 41 de județe și București (ultima actualizare iunie 2024):', 'No <b>Romanian institution</b> publishes how many temporary protection holders live in each county. <b>UNHCR</b>, however, publishes permits issued in all 41 counties and București, from IGI data (last updated June 2024):') + '</p>' + bars([['București', 52468], ['Constanța', 20107], ['Maramureș', 17541], ['Galați', 13929], ['Suceava', 12617], ['Brașov', 7148]], 52468) + '<p class="sta-mini">' + T('Arată unde s-au emis permisele, nu unde locuiesc oamenii acum. E chiar decalajul nostru de canal: datele IGI pe județe ajung la public prin UNHCR, nu prin IGI.', 'It shows where permits were issued, not where people live now. This is our channel gap: IGI county data reach the public through UNHCR, not through IGI.') + '</p>',
      s: T('UNHCR, Overview of Temporary Protection Directive (date IGI, iun. 2024); Analiza IGI 2025', 'UNHCR, Overview of Temporary Protection Directive (IGI data, Jun 2024); IGI 2025 analysis'), g: ['explorator.html#harta', T('Vezi pe hartă', 'See on the map'), '#harta'] };
  }
  function pageHelp() {
    var H = {
      'index.html': [['pagina de start', 'the home page'], ['Aici vezi pe scurt rezultatul (47,2 și diagnosticul 49 / 66) și constatările principale.', 'Here you see the result at a glance (47.2 and the 49 / 66 diagnostic) and the main findings.']],
      'explorator.html': [['Explorator', 'the Explorer'], ['Harta României pe județe, coșul de 13 statistici, scannerul FAIR, diagnosticul de canal C1–C4, protecția datelor, cele 31 de țări și codarea. Îmi poți cere „arată-mi Clujul pe hartă” sau „deschide Polonia”.', 'The county map of Romania, the 13-statistic basket, the FAIR scanner, the C1–C4 channel diagnostic, data protection, the 31 countries and coding. Ask me “show Cluj on the map” or “open Poland”.']],
      'laborator.html': [['Laborator', 'the Lab'], ['Scorul 47,2 cu cei 3 indicatori și cele 7 componente, seriile lunare și simulatorul. Îmi poți cere „ce-ar fi dacă IGI publică stocul de refugiați” și bifez eu.', 'The 47.2 score with the 3 indicators and 7 components, monthly series and the simulator. Ask me “what if IGI publishes the refugee stock” and I will tick it for you.']],
      'analiza.html': [['Analiza completă', 'the full analysis'], ['32 de module (teste, EDA, ML, NLP, 31 de țări), fiecare cu graficul și valorile exacte.', '32 modules (tests, EDA, ML, NLP, 31 countries), each with its chart and exact values.']],
      'surse.html': [['Surse', 'Sources'], ['Cele 333 de dovezi, cu căutare și filtre.', 'The 333 evidence items, with search and filters.']],
      'metodologie.html': [['Metodologie', 'Methodology'], ['Cei 3 indicatori și componentele lor D1–D7, diagnosticul (canal C1–C4, limbă C5), formulele și limitele.', 'The 3 indicators and their components D1–D7, the diagnostic (channel C1–C4, language C5), formulas and limits.']]
    }[PAGE] || [['această pagină', 'this page'], ['Folosește meniul de sus.', 'Use the top menu.']];
    return { a: '<p>' + T('Ești pe ', 'You are on ') + '<b>' + L2(H[0]) + '</b>. ' + L2(H[1]) + '</p>' };
  }
  // strict: the term must be most of the question ("What is IGI?"), not one word of it ("What is wrong with the IGI sheet?")
  var DEF_WORDS = /\b(what|whats|is|are|does|do|mean|means|meaning|the|a|an|by|define|definition|explain|ce|e|este|inseamna|sunt|explica|definitie|i)\b/g;
  function glossary(q, strict) {
    var best = null, bl = 0;
    Object.keys(GLOSAR).forEach(function (k) { k.split('|').forEach(function (w) { if (q.indexOf(w) >= 0 && w.length > bl) { best = k; bl = w.length; } }); });
    if (!best) return null;
    if (strict) { var rest = strict.replace(DEF_WORDS, ' ').replace(/[\s-]+/g, ''); if (rest.length > bl * 2 + 2) return null; }
    var g = GLOSAR[best];
    return { a: '<div class="sta-def"><span>' + T('Termen', 'Term') + '</span><b>' + esc(T(g[0], g[1])) + '</b><p>' + esc(T(g[2], g[3])) + '</p></div>', s: T('Glosarul proiectului', 'Project glossary'), g: ['metodologie.html', T('Vezi metodologia', 'See the methodology')] };
  }

  /* =============================================================== counties (judete; names stay as proper names) */
  var COUNTIES = null;
  function counties() { if (!COUNTIES) COUNTIES = ((window.ST_KB || {}).SEATS || []).map(function (r) { return { name: r[0], seat: r[1], slug: norm(r[0]) }; }); return COUNTIES; }
  function findCounties(q) {
    var found = [];
    counties().forEach(function (c) {
      var keys = [c.slug, norm(c.seat)]; if (c.slug === 'bucuresti') keys.push('bucharest', 'capitala');
      var pos = -1;
      keys.forEach(function (k) {
        if (!k || k.length < 3) return;
        var m = new RegExp('(^|[^a-z])(' + k.replace(/-/g, '[- ]?') + ')(ul|ului|ei|a)?([^a-z]|$)').exec(q);
        if (m && (pos < 0 || m.index < pos)) pos = m.index;
      });
      if (pos >= 0) found.push({ c: c, pos: pos });
    });
    found.sort(function (a, b) { return a.pos - b.pos; });
    return found.map(function (f) { return f.c; }).filter(function (c, i, a) { return a.findIndex(function (x) { return x.slug === c.slug; }) === i; });
  }
  function countyFacts(c) {
    var kb = window.ST_KB || {}, k = c.slug, cen = kb.CENTRES && kb.CENTRES[k], an = kb.ANOFM && kb.ANOFM[k], pt = kb.PT_SHARE && kb.PT_SHARE[k], ap = kb.CENSUS_AP && kb.CENSUS_AP[k], pu = kb.PUPILS && kb.PUPILS[k];
    var NA = '<span class="sta-na">' + T('nepublicat', 'not published') + '</span>';
    return {
      centru: cen ? esc(cen[0]) + ', ' + fmt(cen[1]) + T(' locuri', ' places') : '<span class="sta-na">' + T('niciunul', 'none') + '</span>',
      anofm: an != null ? fmt(an) : NA,
      pt: pt != null ? fmt(pt) + T('% din cereri', '% of applications') : NA,
      ap: ap == null ? NA : ap === '*' ? '<span class="sta-na">' + T('confidențial („*”)', 'confidential (“*”)') + '</span>' : ap === '-' ? T('„–” la INS', '“–” at INS') : esc(ap),
      elevi: pu ? T('locul ' + pu + ' (presă, 2023)', 'rank ' + pu + ' (press, 2023)') : NA,
      contr: kb.CONTRACTE && kb.CONTRACTE[k] != null ? fmt(kb.CONTRACTE[k]) + T(' (cumulat până la 30.04.2025)', ' (cumulative to 30.04.2025)') : '<span class="sta-na">' + T('nepublicat', 'not published') + '</span>',
      perm: kb.PT_PERMITS && kb.PT_PERMITS[k] != null ? fmt(kb.PT_PERMITS[k]) + T(' (UNHCR, din date IGI, iun. 2024)', ' (UNHCR, from IGI data, Jun 2024)') : NA,
      stoc: NA
    };
  }
  function FACT_ROWS() { return [['centru', T('Centru IGI', 'IGI centre')], ['anofm', T('Ucraineni la ANOFM', 'Ukrainians at ANOFM')], ['pt', T('Cereri de permis PT', 'TP permit applications')], ['perm', T('Permise PT emise', 'TP permits issued')], ['ap', T('Apatrizi, recensământ', 'Stateless, census')], ['elevi', T('Elevi ucraineni', 'Ukrainian pupils')], ['contr', T('Contracte de muncă active (Guvern)', 'Active employment contracts (Government)')], ['stoc', T('Beneficiari PT în județ, de la IGI', 'TP beneficiaries in county, from IGI')]]; }
  var SRC_J = ['Analiza IGI 2025, AIDA RO 2025; ANOFM 2.11.2026; INS, Recensământul 2021, tab. 1.18; Guvernul României, raport integrare apr. 2025; UNHCR, Overview of Temporary Protection Directive (date IGI, iun. 2024)', 'IGI 2025 analysis, AIDA RO 2025; ANOFM 2.11.2026; INS, 2021 Census, table 1.18; Government of Romania, integration report, Apr 2025; UNHCR, Overview of Temporary Protection Directive (IGI data, Jun 2024)'];
  function countyAnswer(list, wantsMap) {
    var FR = FACT_ROWS();
    if (list.length >= 2) {
      var a = list[0], b = list[1], fa = countyFacts(a), fb = countyFacts(b);
      return { a: '<p>' + T('Comparație', 'Comparison:') + ' <b>' + esc(a.name) + '</b> ' + T('și', 'and') + ' <b>' + esc(b.name) + '</b></p>' + table(['', a.name, b.name], FR.map(function (r) { return [r[1], fa[r[0]], fb[r[0]]]; })),
        s: L2(SRC_J), g: ['explorator.html#harta', T('Arată pe hartă', 'Show on the map'), '#harta'], act: wantsMap ? { type: 'county', slug: a.slug, page: 'explorator.html', hash: '#harta', auto: true } : null, mapSlug: a.slug,
        f: [[T('Unde sunt cei mai mulți ucraineni la ANOFM?', 'Where are most Ukrainians at ANOFM?')]] };
    }
    var c = list[0], f = countyFacts(c), known = 1 + ['anofm', 'pt', 'ap', 'stoc'].filter(function (k) { return f[k].indexOf('sta-na') < 0; }).length;
    var other = c.slug === 'bucuresti' ? 'Constanța' : 'București';
    return { a: '<p class="sta-county"><b>' + esc(c.name) + '</b><span>' + T('reședință · ', 'seat · ') + esc(c.seat === 'județul Ilfov' ? T(c.seat, 'Ilfov County') : c.seat) + '</span></p><div class="sta-known"><i style="--w:' + Math.round(known / 5 * 100) + '%"></i><span>' + T('<b>' + known + '</b> din 5 informații oficiale sunt publicate', '<b>' + known + '</b> of 5 official facts are published') + '</span></div>' + table([T('Informație', 'Item'), T('Valoare', 'Value')], FR.map(function (r) { return [r[1], f[r[0]]]; })),
      s: L2(SRC_J), g: ['explorator.html#harta', T('Arată ' + c.name + ' pe hartă', 'Show ' + c.name + ' on the map'), '#harta'], act: wantsMap ? { type: 'county', slug: c.slug, page: 'explorator.html', hash: '#harta', auto: true } : null, mapSlug: c.slug,
      f: [[T('Compară ' + c.name + ' cu ' + other, 'Compare ' + c.name + ' with ' + other)], [T('Ce înseamnă nepublicat?', 'What does not published mean?')]] };
  }

  /* =============================================================== sources */
  var EVID = null;
  function loadEvidence() {
    if (EVID) return Promise.resolve(EVID);
    return fetch(BASE + 'data/team4/analysis/app/evidence.json').then(function (r) { return r.ok ? r.json() : []; }).then(function (d) { EVID = Array.isArray(d) ? d : []; return EVID; }).catch(function () { EVID = []; return EVID; });
  }
  var STOP = { care: 1, este: 1, sunt: 1, pentru: 1, despre: 1, unde: 1, cand: 1, din: 1, ale: 1, sau: 1, mai: 1, cate: 1, cati: 1, romania: 1, date: 1, datele: 1, gasesc: 1, sursa: 1, surse: 1, vreau: 1, poti: 1, spune: 1, arata: 1, the: 1, and: 1, for: 1, where: 1, what: 1, find: 1, data: 1, which: 1, that: 1, this: 1, with: 1, from: 1, have: 1, does: 1, there: 1, about: 1, show: 1, tell: 1, please: 1, source: 1, sources: 1 };
  function searchEvidence(q) {
    var toks = q.split(/[^a-z0-9.]+/).filter(function (t) { return t.length >= 4 && !STOP[t]; });
    if (!toks.length) return Promise.resolve(null);
    var res = toks.map(function (t) { return new RegExp('(^|[^a-z0-9])' + t.replace(/\./g, '\\.')); });
    return loadEvidence().then(function (list) {
      var hits = list.map(function (e) {
        var title = norm(e.product_title + ' ' + e.source_org), hay = norm([e.notes, e.original_format, e.id].join(' ')), inT = 0;
        var sc = res.reduce(function (a, re) { if (re.test(title)) { inT++; return a + 2; } return a + (re.test(hay) ? 1 : 0); }, 0);
        return { e: e, sc: sc, t: inT };
      }).filter(function (h) { return h.t > 0; }).sort(function (a, b) { return b.sc - a.sc; }).slice(0, 4);
      if (!hits.length) return null;
      return { a: '<p>' + T('Am găsit în registrul de dovezi:', 'Found in the evidence register:') + '</p><div class="sta-srcs">' + hits.map(function (h) {
        var e = h.e, link = e.url && /^https?:/.test(e.url), tag = link ? 'a' : 'div';
        return '<' + tag + (link ? ' href="' + esc(e.url) + '" target="_blank" rel="noopener"' : '') + ' class="sta-srcc"><b>' + esc(e.product_title || T('Sursă', 'Source')) + '</b><span>' + esc([e.source_org, e.original_format].filter(Boolean).join(' · ')) + '</span></' + tag + '>';
      }).join('') + '</div>', s: T('Registrul celor 333 de dovezi', 'Register of 333 evidence items'), g: ['surse.html', T('Caută în toate sursele', 'Search all sources')] };
    });
  }

  /* =============================================================== understanding the question */
  var EN_WORDS = /\b(what|why|how|which|where|who|show|open|tell|score|county|counties|stateless|asylum|refugees?|country|countries|the|is|are|does|do|of|me|please|compare|explain|give|versus|with|about|many|much|map|number|figures?|data|happens|if|and|for)\b/g;
  function detectLang(raw) {
    var n = norm(raw), en = (n.match(EN_WORDS) || []).length;
    /* two English words beat diacritics: "What data exist for Timiș?" stays in English */
    if (en >= 2) return 'en';
    if (/[ăâîșțşţ]/i.test(raw)) return 'ro';
    if (/\b(ce|cat|cate|cati|de|si|cum|care|unde|despre|este|sunt|din|pe|cu|sa|arata|deschide|judet|fata|ce-ar|scorul|romaniei)\b/.test(n)) return 'ro';
    if (en >= 1) return 'en';
    return null;
  }
  /* English words get a Romanian synonym appended, so the older Romanian-only rules still match; the original English text is kept */
  var EN2RO = { score: 'scor', county: 'judet', counties: 'judete', stateless: 'apatrizi', asylum: 'azil', refugees: 'refugiati', why: 'de ce', sources: 'surse', centres: 'centre', centers: 'centre', missing: 'lipsesc', map: 'harta', compare: 'compara', versus: 'vs', pending: 'in curs' };
  function clean(raw) { return ' ' + norm(raw).replace(/[?!.,;:()"„”'’]+/g, ' ').replace(/\s+/g, ' ').trim() + ' '; }
  function prep(raw) {
    var q0 = clean(raw), q = q0;
    Object.keys(EN2RO).forEach(function (w) { q = q.replace(new RegExp(' ' + w + ' ', 'g'), ' ' + EN2RO[w] + ' '); });
    return q === q0 ? q0 : q0 + '|' + q;
  }
  function scoreIntent(it, q, toks) {
    var sc = 0;
    it.k.forEach(function (k) {
      if (q.indexOf(k) >= 0) { sc += k.trim().length > 6 ? 3 : 2; return; }
      var kk = k.trim(); if (kk.indexOf(' ') >= 0 || kk.length < 5) return;
      for (var i = 0; i < toks.length; i++) { var t = toks[i]; if (t.length >= 4 && (t.indexOf(kk.slice(0, 5)) === 0 || lev(t, kk) <= (kk.length >= 8 ? 2 : 1))) { sc += 1; break; } }
    });
    return sc;
  }
  var ctx = store.get('sta-ctx') || { topic: null };
  function withTopic(r, t) { ctx.topic = t; ctx.src = r && r.s; store.set('sta-ctx', ctx); return r; }
  function done(r, t) { return Promise.resolve(t ? withTopic(r, t) : r); }

  function answer(raw) {
    var d = detectLang(raw); if (d) LANG = d; else LANG = local.get('sta-lang') || 'en';
    var q0 = clean(raw), q = prep(raw), toks = q.trim().split(' '), nWords = q0.trim().split(' ').length;
    var yearM = q.match(/ (20[12]\d) /), year = yearM ? +yearM[1] : null;
    var wantsMap = /(harta|pe harta|arata|deschide|show|open|zoom|map)/.test(q);

    // tour
    if (scoreIntent(BYID.tur, q, toks) >= 2) return done(BYID.tur.fn({}), 'tur');
    // simulation: "what if…", "apply…", "tick…" (the Romanian forms are matched too)
    if (/(ce-ar fi|ce ar fi|daca igi|daca ins|daca s-ar|simuleaza|aplica|bifeaza|what if|what would happen if|suppose|apply|if igi)/.test(q)) {
      var sim = simulate(q); if (sim) return sim.then(function (r) { return r ? withTopic(r, 'fix') : BYID.fix.fn({}); });
    }
    if (/(in curs|asteptare|nesolutionat)/.test(q)) return done(BYID.asteptare.fn({}), 'asteptare');
    if (/(fiecare judet|pe judete|per judet|in judete|each county|per county|by county|every county)/.test(q) && /(protectie|beneficiar| pt |ucrain|refugia|temporary)/.test(q) && !/(anofm|munca|ocupare)/.test(q)) return done(ptJudete(), 'pt');
    if (/judet/.test(q) && /(cei mai multi|clasament| top |unde sunt|in ce judete|pe judete|care judet|most|which)/.test(q)) {
      if (/apatri/.test(q)) return done(apatriziJudete(), 'apatrizi');
      if (/centr/.test(q)) return done(centresAnswer(), 'centre');
      return done(anofmAnswer(), 'anofm');
    }
    if (/(cei mai multi|unde sunt cei mai|where are most)/.test(q) && /(ucrain|anofm|ukrain)/.test(q)) return done(anofmAnswer(), 'anofm');
    if (/(ce e |ce este|ce inseamna|ce sunt|definit|explica|what is|what are|what does|meaning|define|ce-i )/.test(q)) { var gl = glossary(q, q0); if (gl) return done(gl); }

    var best = null, bs = 0;
    INTENTS.forEach(function (it) { if (it.id === 'tur') return; var s = scoreIntent(it, q, toks); if (s > bs) { bs = s; best = it; } });

    var cs = findCounties(q);
    if (cs.length && (bs <= 3 || cs.length >= 2 || /(compar|despre|judet|ce stii|harta|about|know)/.test(q))) return done(countyAnswer(cs, wantsMap), 'judet');

    for (var name in COUNTRIES) {
      if (new RegExp('(^|[^a-z])' + name + '([^a-z]|$)').test(q)) {
        var cc = COUNTRIES[name], cn = T(CNAME[cc][0], CNAME[cc][1]), pilot = PILOT[cc];
        var intl = T('Pe canalul internațional, cele 31 de țări UE și SEE ies între 61 și 69, pentru că Eurostat armonizează datele.', 'On the international channel, the 31 EU and EEA countries score 61–69, because Eurostat harmonises the data.');
        return done({ a: pilot ? '<p>' + T('<b>' + cn + '</b> a fost codată național în testul de transferabilitate (<b>asistat de AI, apoi verificat orb de doi membri ai echipei</b> și adjudecat):', '<b>' + cn + '</b> was coded nationally in the transferability test (<b>AI-assisted, then checked blind by two team members</b> and adjudicated):') + '</p>' +
            gauge(pilot.s, pilot.s >= 50 ? T('„ridicat”', '“high”') : T('„scăzut”', '“low”'), T('interval 90% ', '90% interval ') + fmt(pilot.mc[0]) + '–' + fmt(pilot.mc[1])) + bars([['I1', pilot.i[0]], ['I2', pilot.i[1]], ['I3', pilot.i[2]], [T('România', 'Romania'), 47.2, 'n']], 100) +
            '<p>' + T(pilot.ro, pilot.en) + ' ' + intl + '</p>'
          : '<p>' + T('<b>' + cn + '</b> e printre cele 31 de țări de pe canalul internațional. ', '<b>' + cn + '</b> is one of the 31 countries on the international channel. ') + intl + T(' Canalul național trebuie codat separat.', ' The national channel must be coded separately.') + '</p>',
          s: pilot ? 'data/team4/analysis/v2/rezultate_v2.json; Eurostat, UNHCR' : T('Eurostat (10 tabele), UNHCR', 'Eurostat (10 tables), UNHCR'), g: ['explorator.html#ue', T('Deschide ' + cn + ' în Explorator', 'Open ' + cn + ' in the Explorer'), '#ue'], act: { type: 'country', code: cc, page: 'explorator.html', hash: '#ue', auto: wantsMap }, f: [[T('Cum aplic metoda pe altă țară?', 'How do I apply the method to another country?')]] }, 'tari');
      }
    }
    if ((!best || bs < 2) && nWords <= 5 && ctx.topic) {
      if (year && YEARS[ctx.topic]) return done(yearAnswer(ctx.topic, year), ctx.topic);
      if (/(de ce|cum asa|explica|explain)/.test(q) && ctx.topic === 'scor') return done(BYID.diagnostic.fn({}), 'diagnostic');
      if (/(sursa|de unde|source)/.test(q) && ctx.src) return done({ a: '<p>' + T('Sursa răspunsului anterior: ', 'Source of the previous answer: ') + '<b>' + esc(ctx.src) + '</b>.</p>' });
    }
    if (best && bs >= 1) { var r = best.fn({ year: year, q: q }); if (r) { r.f = r.f || best.f; return done(r, best.id); } }
    var gl2 = glossary(q); if (gl2) return done(gl2);
    return searchEvidence(q.trim()).then(function (res) {
      return res || { a: T('<p>Nu am o informație verificată despre asta în datele proiectului, așa că prefer să nu ghicesc.</p><p>Pot răspunde despre scor, indicatori, județe, țări, azil, protecție temporară, apatrizi, surse sau termeni ca ODIN, FAIR, EGRISS.</p>', '<p>I have no verified information on that in the project data, so I would rather not guess.</p><p>I can answer about the score, indicators, counties, countries, asylum, temporary protection, stateless persons, sources, or terms such as ODIN, FAIR, EGRISS.</p>'),
        g: ['surse.html', T('Caută în surse', 'Search sources')], f: [[T('Prezintă-mi proiectul', 'Give me the tour')], [T('Cât e scorul României?', 'What is Romania’s score?')]] };
    });
  }

  /* =============================================================== guided tour */
  var TOUR = [
    { page: 'index.html', sel: '.hero-copy', t: ['1 · Problema', '1 · The problem'], d: ['Datele despre refugiați și apatrizi există, dar ajung greu la oameni. Întrebarea proiectului: poate cineva să afle, din surse publice, câți sunt și cum trăiesc?', 'Data on refugees and stateless people exist, but hardly reach people. Our question: can anyone find out, from public sources, how many there are and how they live?'] },
    { page: 'laborator.html', hash: '#profil', sel: '.score-feature', t: ['2 · Scorul: 47,2', '2 · The score: 47.2'], d: ['Metodologia: 3 indicatori (7 componente) pe 6 statistici de bază. România e „scăzut” (interval 90%: 31,3–67,6). Cel mai jos e I3 Actualitate și detaliu (24,4).', 'Methodology: 3 indicators (7 components) on 6 core statistics. Romania is “low” (90% interval 31.3–67.6). The lowest is I3 Timeliness and detail (24.4).'] },
    { page: 'explorator.html', sel: '.overview-chart', t: ['3 · De ce: 49 față de 66', '3 · Why: 49 versus 66'], d: ['Pe aceleași 13 statistici, site-urile românești dau 49, Eurostat și UNHCR dau 66. Datele există, dar acasă sunt publicate fragmentat.', 'On the same 13 statistics, Romanian websites give 49, Eurostat and UNHCR give 66. The data exist, but at home they are published in fragments.'] },
    { page: 'explorator.html', hash: '#harta', sel: '#harta', t: ['4 · Pe județe: aproape nimic', '4 · By county: almost nothing'], d: ['Nicio instituție nu publică câți beneficiari de protecție temporară sunt în fiecare județ. Hașurat = nepublicat, nu zero.', 'No institution publishes how many temporary protection beneficiaries live in each county. Hatched = not published, not zero.'] },
    { page: 'laborator.html', hash: '#serii', sel: '#serii', t: ['5 · O capcană în date', '5 · A trap in the data'], d: ['Fișierul lunar IGI cu cererile de azil numără, în majoritatea lunilor, doar ucrainenii, fără să scrie asta. Citit ca total, subestimează cu peste 90%.', 'IGI’s monthly asylum file counts Ukrainians only in most months, without saying so. Read as a total, it undercounts by over 90%.'] },
    { page: 'laborator.html', hash: '#simulator', sel: '#simulator', t: ['6 · Ce trebuie schimbat', '6 · What should change'], d: ['Primele trei propuneri, toate fără colectare nouă, duc scorul de la 47,2 la 55,0. Publicarea stocului de protecție temporară ca date deschise aduce cel mai mult. Toate cele 18 intervenții: 100.', 'The first three proposals, none needing new collection, take the score from 47.2 to 55.0. Publishing the temporary-protection stock as open data brings the most. All 18 interventions: 100.'], fixes: [0, 4, 9] }
  ];
  var tourEl = null;
  function startTour(i) { store.set('sta-tour', i || 0); showTour(); }
  function endTour() { store.set('sta-tour', null); if (tourEl) { tourEl.remove(); tourEl = null; } document.querySelectorAll('.sta-spot').forEach(function (e) { e.classList.remove('sta-spot'); }); document.documentElement.classList.remove('sta-touring'); }
  function showTour() {
    var i = store.get('sta-tour'); if (i == null) return;
    var s = TOUR[i]; if (!s) return endTour();
    if (s.page !== PAGE) { location.href = s.page + (s.hash || ''); return; }
    LANG = local.get('sta-lang') || LANG;
    if (root.classList.contains('is-open')) close(true);
    document.documentElement.classList.add('sta-touring');
    if (!tourEl) { tourEl = document.createElement('div'); tourEl.className = 'sta-tour'; tourEl.setAttribute('role', 'dialog'); tourEl.setAttribute('aria-live', 'polite'); document.body.appendChild(tourEl); }
    tourEl.innerHTML = '<div class="sta-tour-top">' + face('tiny') + '<span>' + T('Tur ghidat', 'Guided tour') + ' · ' + (i + 1) + '/' + TOUR.length + '</span><button type="button" class="sta-tour-x" aria-label="' + T('Închide turul', 'Close the tour') + '">✕</button></div>' +
      '<h3>' + esc(L2(s.t)) + '</h3><p>' + esc(L2(s.d)) + '</p><div class="sta-tour-dots">' + TOUR.map(function (_, j) { return '<i class="' + (j === i ? 'on' : j < i ? 'past' : '') + '"></i>'; }).join('') + '</div>' +
      '<div class="sta-tour-nav"><button type="button" class="sta-tour-prev"' + (i === 0 ? ' disabled' : '') + '>← ' + T('Înapoi', 'Back') + '</button><button type="button" class="sta-tour-next">' + (i === TOUR.length - 1 ? T('Gata', 'Done') : T('Înainte', 'Next') + ' →') + '</button></div>';
    tourEl.querySelector('.sta-tour-x').onclick = endTour;
    tourEl.querySelector('.sta-tour-prev').onclick = function () { startTour(i - 1); };
    tourEl.querySelector('.sta-tour-next').onclick = function () { if (i === TOUR.length - 1) { endTour(); open(); return; } startTour(i + 1); };
    document.querySelectorAll('.sta-spot').forEach(function (e) { e.classList.remove('sta-spot'); });
    waitFor(s.sel, function (el) {
      el.classList.add('sta-spot');
      var center = function () { var r = el.getBoundingClientRect(), y = window.scrollY + r.top - Math.max(90, (innerHeight - Math.min(r.height, innerHeight - 140)) / 2); window.scrollTo({ top: Math.max(0, y), behavior: reduce ? 'auto' : 'smooth' }); };
      center(); setTimeout(center, 700); // a second time, after the page finishes the anchor jump and the entry animations
      if (s.fixes) waitFor('#fixList [data-fix]', function () { document.querySelectorAll('#fixList [data-fix]').forEach(function (cb) { cb.checked = s.fixes.indexOf(+cb.dataset.fix) >= 0; }); document.querySelector('#fixList').dispatchEvent(new Event('change', { bubbles: true })); });
    });
    if (speakOn) speak(L2(s.t) + '. ' + L2(s.d));
    setTimeout(function () { var b = tourEl && tourEl.querySelector('.sta-tour-next'); if (b) b.focus(); }, 80);
  }

  /* =============================================================== face and icons */
  var faceN = 0;
  function face(cls) {
    var id = 'staF' + (faceN++);
    return '<span class="sta-face ' + (cls || '') + '" aria-hidden="true"><svg viewBox="0 0 48 48"><defs><radialGradient id="' + id + '" cx="35%" cy="28%" r="85%"><stop offset="0" stop-color="#23756c"/><stop offset="1" stop-color="#0c2f2e"/></radialGradient></defs>' +
      '<circle cx="24" cy="24" r="24" fill="url(#' + id + ')"/><circle cx="14" cy="30.5" r="3.1" fill="#4fbf9f" opacity=".4"/><circle cx="34" cy="30.5" r="3.1" fill="#4fbf9f" opacity=".4"/>' +
      '<g><ellipse cx="17.5" cy="21" rx="3.5" ry="4.3" fill="#ecfdf4"/><circle class="sta-pupil" cx="18" cy="21.6" r="1.9" fill="#103c3b"/><circle cx="18.7" cy="20.6" r=".6" fill="#fff"/><rect class="sta-lid" x="13.7" y="16.4" width="7.6" height="9.2" rx="3.8" fill="#185049"/></g>' +
      '<g><ellipse cx="30.5" cy="21" rx="3.5" ry="4.3" fill="#ecfdf4"/><circle class="sta-pupil" cx="31" cy="21.6" r="1.9" fill="#103c3b"/><circle cx="31.7" cy="20.6" r=".6" fill="#fff"/><rect class="sta-lid" x="26.7" y="16.4" width="7.6" height="9.2" rx="3.8" fill="#185049"/></g>' +
      '<path class="sta-mouth" d="M18.5 30.4 Q24 35.2 29.5 30.4" fill="none" stroke="#b8e8cf" stroke-width="2.2" stroke-linecap="round"/><ellipse class="sta-mouth-open" cx="24" cy="32.3" rx="3.2" ry="2.3" fill="#b8e8cf"/>' +
      '<path d="M24 3.8 v4" stroke="#b8e8cf" stroke-width="2" stroke-linecap="round"/><circle class="sta-ant" cx="24" cy="3.3" r="2.1" fill="#b8e8cf"/></svg></span>';
  }
  var ICON = {
    tour: '<svg viewBox="0 0 24 24"><path d="M5 4v16l14-8z" fill="currentColor"/></svg>',
    score: '<svg viewBox="0 0 24 24"><path d="M4 18a8 8 0 1 1 16 0" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M12 18l4-6" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    map: '<svg viewBox="0 0 24 24"><path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2zM9 4v14M15 6v14" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
    fix: '<svg viewBox="0 0 24 24"><path d="M5 19 13.5 10.5M13 4.5a4 4 0 0 0 5.5 5.5l1.5 1.5-3.5 3.5-1.5-1.5a4 4 0 0 0-5.5-5.5z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    src: '<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6" fill="none" stroke="currentColor" stroke-width="2"/><path d="m16 16 4 4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    mic: '<svg viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    spk: '<svg viewBox="0 0 24 24"><path d="M4 9v6h4l5 4V5L8 9z" fill="currentColor"/><path class="sta-wave" d="M16 9a4 4 0 0 1 0 6M18.5 6.5a7.5 7.5 0 0 1 0 11" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
  };
  function TOPICS() { return [['score', T('Scorul României', 'Romania’s score'), T('47,2 și cei 3 indicatori', '47.2 and the 3 indicators'), T('Cât e scorul României?', 'What is Romania’s score?')], ['map', T('Un județ pe hartă', 'A county on the map'), T('ce se publică și ce nu', 'what is and is not published'), T('Arată-mi Clujul pe hartă', 'Show Cluj on the map')], ['fix', T('Simulează o schimbare', 'Simulate a change'), T('bifez eu în simulator', 'I tick it in the simulator'), T('Ce-ar fi dacă IGI publică stocul de refugiați?', 'What if IGI publishes the refugee stock?')], ['src', T('Surse și termeni', 'Sources and terms'), T('333 de dovezi, glosar', '333 items, glossary'), T('De unde e cifra de 61 de apatrizi?', 'Where does the figure of 61 stateless come from?')]]; }
  function SUGGEST() { return [T('De ce 49 față de 66?', 'Why 49 versus 66?'), T('Compară Timiș cu Iași', 'Compare Timiș with Iași'), T('Cereri de azil în 2024', 'Asylum applications in 2024'), T('Deschide Polonia', 'Open Poland'), T('Ce e ODIN?', 'What is ODIN?'), T('Ce pot face pe această pagină?', 'What can I do on this page?')]; }

  /* =============================================================== interface */
  LANG = local.get('sta-lang') || 'en'; // English by default; Romanian is chosen with the RO button or by asking in Romanian
  var root = document.createElement('div');
  root.className = 'sta';
  document.body.appendChild(root);
  function shell() {
    root.innerHTML =
      '<button class="sta-launch" type="button" aria-haspopup="dialog" aria-expanded="false" aria-controls="staPanel" title="' + T('Deschide asistentul (tasta /)', 'Open the assistant (key /)') + '">' + face('') +
      '<span class="sta-online" aria-hidden="true"></span><span class="sta-launch-text"><b>Statonaut AI Assistant</b><span>' + T('Întreabă despre', 'Ask about') + ' <i>' + T('scor', 'the score') + '</i></span></span></button>' +
      '<section class="sta-panel" id="staPanel" role="dialog" aria-label="Statonaut AI Assistant" hidden>' +
      '<header class="sta-head">' + face('big') + '<div class="sta-head-t"><span class="sta-live">' + T('activ · date verificate', 'live · verified data') + '</span><h2>Statonaut AI Assistant</h2></div>' +
      '<div class="sta-lang" role="group" aria-label="' + T('Limba', 'Language') + '"><button type="button" data-l="ro"' + (LANG === 'ro' ? ' class="on"' : '') + '>RO</button><button type="button" data-l="en"' + (LANG === 'en' ? ' class="on"' : '') + '>EN</button></div>' +
      '<button class="sta-ic sta-spk' + (speakOn ? ' on' : '') + '" type="button" aria-pressed="' + speakOn + '" aria-label="' + T('Citește răspunsurile cu voce', 'Read answers aloud') + '" title="' + T('Citește răspunsurile cu voce', 'Read answers aloud') + '">' + ICON.spk + '</button>' +
      '<button class="sta-ic sta-reset" type="button" aria-label="' + T('Conversație nouă', 'New conversation') + '" title="' + T('Conversație nouă', 'New conversation') + '"><svg viewBox="0 0 24 24"><path d="M4 12a8 8 0 1 0 2.4-5.7M4 4v4h4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>' +
      '<button class="sta-ic sta-close" type="button" aria-label="' + T('Închide asistentul', 'Close the assistant') + '" title="' + T('Închide (Esc)', 'Close (Esc)') + '"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button></header>' +
      '<div class="sta-log" aria-live="polite"></div>' +
      '<div class="sta-chips" role="list"></div>' +
      '<form class="sta-form" autocomplete="off"><div class="sta-field"><input type="text" name="q" maxlength="300" placeholder="' + T('Întreabă orice despre date…', 'Ask anything about the data…') + '" aria-label="' + T('Întrebarea ta', 'Your question') + '">' +
      (REC ? '<button class="sta-mic" type="button" aria-pressed="false" aria-label="' + T('Vorbește întrebarea', 'Speak your question') + '" title="' + T('Vorbește întrebarea', 'Speak your question') + '">' + ICON.mic + '<span class="sta-mic-ring"></span></button>' : '') +
      '<button class="sta-send" type="submit" aria-label="' + T('Trimite', 'Send') + '"><svg viewBox="0 0 24 24"><path d="M4 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div></form>' +
      '<div class="sta-foot">' + T('Răspunde doar din datele proiectului · verificate pe 24.11.2026 · <kbd>/</kbd> deschide', 'Answers only from project data · checked 24 Nov 2026 · <kbd>/</kbd> opens') + '</div></section>';
    bind();
  }

  var REC = window.SpeechRecognition || window.webkitSpeechRecognition;
  var speakOn = !!local.get('sta-speak');
  var launch, panel, log, chips, form, input, word, bigFace, micBtn, recog = null;

  function bind() {
    launch = root.querySelector('.sta-launch'); panel = root.querySelector('.sta-panel'); log = root.querySelector('.sta-log'); chips = root.querySelector('.sta-chips');
    form = root.querySelector('.sta-form'); input = form.querySelector('input'); word = root.querySelector('.sta-launch-text i'); bigFace = panel.querySelector('.sta-face'); micBtn = root.querySelector('.sta-mic');
    launch.addEventListener('click', function () { open(); });
    root.querySelector('.sta-close').addEventListener('click', function () { close(); });
    root.querySelector('.sta-reset').addEventListener('click', function () { HIST = []; save(); ctx = { topic: null }; store.set('sta-ctx', ctx); welcome(); input.focus(); });
    root.querySelectorAll('.sta-lang button').forEach(function (b) { b.addEventListener('click', function () { setLang(b.dataset.l); }); });
    root.querySelector('.sta-spk').addEventListener('click', function () { speakOn = !speakOn; local.set('sta-speak', speakOn); this.classList.toggle('on', speakOn); this.setAttribute('aria-pressed', speakOn); if (!speakOn && window.speechSynthesis) speechSynthesis.cancel(); else speak(T('Citirea cu voce e pornită.', 'Read aloud is on.')); });
    form.addEventListener('submit', function (e) { e.preventDefault(); var v = input.value; input.value = ''; ask(v); });
    input.addEventListener('keydown', function (e) { if (e.key === 'ArrowUp' && !input.value) { var last = HIST.filter(function (m) { return m.who === 'user'; }).pop(); if (last) { input.value = last.text; e.preventDefault(); } } });
    if (micBtn) micBtn.addEventListener('click', toggleMic);
    log.addEventListener('click', onLogClick);
    SUGGEST().forEach(function (s) { var b = document.createElement('button'); b.type = 'button'; b.className = 'sta-chip'; b.textContent = s; b.addEventListener('click', function () { ask(s); }); chips.appendChild(b); });
  }
  function setLang(l) {
    if (l === LANG) return; LANG = l; local.set('sta-lang', l);
    var wasOpen = root.classList.contains('is-open'); shell(); restore(); if (wasOpen) open(true);
  }

  // rotating words on the launch button, blinking, eyes that follow the mouse
  var wi = 0;
  setInterval(function () { if (reduce || !word || root.classList.contains('is-open')) return; var W = T('scor|județe|azil|apatrizi|surse|țări|turul', 'the score|counties|asylum|statelessness|sources|countries|the tour').split('|'); wi = (wi + 1) % W.length; var n = word.cloneNode(); n.textContent = W[wi]; word.replaceWith(n); word = n; }, 2200);
  function blink() { root.querySelectorAll('.sta-face').forEach(function (f) { f.classList.add('blink'); setTimeout(function () { f.classList.remove('blink'); }, 140); }); setTimeout(blink, 2600 + Math.random() * 3200); }
  if (!reduce) setTimeout(blink, 1800);
  document.addEventListener('pointermove', function (e) {
    document.querySelectorAll('.sta-face').forEach(function (f) {
      var r = f.getBoundingClientRect(); if (!r.width) return;
      var dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2), d = Math.hypot(dx, dy) || 1, m = Math.min(1.5, d / 110);
      f.querySelectorAll('.sta-pupil').forEach(function (p) { p.setAttribute('transform', 'translate(' + (dx / d * m).toFixed(2) + ' ' + (dy / d * m).toFixed(2) + ')'); });
    });
  }, { passive: true });

  /* ---------- voice: microphone (SpeechRecognition) and read-aloud (speechSynthesis) ---------- */
  function toggleMic() {
    if (!REC) return;
    if (recog) { recog.stop(); return; }
    try { recog = new REC(); } catch (e) { recog = null; return; }
    recog.lang = LANG === 'en' ? 'en-US' : 'ro-RO'; recog.interimResults = true; recog.maxAlternatives = 1;
    var finalText = '';
    micBtn.classList.add('on'); micBtn.setAttribute('aria-pressed', 'true'); input.placeholder = T('Te ascult…', 'Listening…');
    recog.onresult = function (ev) { var t = ''; for (var i = ev.resultIndex; i < ev.results.length; i++) { t += ev.results[i][0].transcript; if (ev.results[i].isFinal) finalText = t; } input.value = finalText || t; };
    recog.onerror = function (ev) { if (ev.error === 'not-allowed' || ev.error === 'service-not-allowed') sysNote(T('Microfonul nu are permisiune. Poți scrie întrebarea.', 'The microphone is not allowed. You can type the question.')); };
    recog.onend = function () { micBtn.classList.remove('on'); micBtn.setAttribute('aria-pressed', 'false'); input.placeholder = T('Întreabă orice despre date…', 'Ask anything about the data…'); recog = null; var v = input.value.trim(); if (v) { input.value = ''; ask(v); } };
    try { recog.start(); } catch (e) { recog = null; micBtn.classList.remove('on'); }
  }
  function speak(text) {
    if (!window.speechSynthesis || !text) return;
    speechSynthesis.cancel();
    var u = new SpeechSynthesisUtterance(String(text).slice(0, 900)), want = LANG === 'en' ? 'en' : 'ro';
    u.lang = want === 'en' ? 'en-GB' : 'ro-RO';
    var v = speechSynthesis.getVoices().filter(function (x) { return x.lang && x.lang.toLowerCase().indexOf(want) === 0; })[0]; if (v) u.voice = v;
    u.rate = 1.02; u.onstart = function () { if (bigFace) bigFace.classList.add('talk'); }; u.onend = function () { if (bigFace) bigFace.classList.remove('talk'); };
    speechSynthesis.speak(u);
  }
  function plain(html) { var d = document.createElement('div'); d.innerHTML = html; d.querySelectorAll('.sta-bars,.sta-duo,.sta-table,.sta-gauge svg,.sta-srcs').forEach(function (x) { x.remove(); }); return d.innerText.replace(/\s+/g, ' ').trim(); }
  function sysNote(t) { var el = document.createElement('div'); el.className = 'sta-note'; el.textContent = t; log.appendChild(el); log.scrollTop = log.scrollHeight; }

  /* ---------- messages and memory across pages ---------- */
  var HIST = store.get('sta-log') || [];
  function save() { store.set('sta-log', HIST.slice(-30)); }
  var ARROW = '<svg viewBox="0 0 24 24"><path d="M7 17 17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var COPY = '<svg viewBox="0 0 24 24"><rect x="8" y="8" width="12" height="12" rx="2.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2" fill="none" stroke="currentColor" stroke-width="2"/></svg>';
  function render(m, animate) {
    var el = document.createElement('div');
    el.className = 'sta-msg ' + m.who + (animate ? '' : ' no-anim');
    if (m.who === 'user') el.innerHTML = '<p>' + esc(m.text) + '</p>';
    else {
      var mapBtn = m.mapSlug ? '<button class="sta-go sta-mapbtn" type="button" data-slug="' + esc(m.mapSlug) + '">' + ICON.map + T('Deschide pe hartă', 'Open on the map') + '</button>' : '';
      var actAttr = m.act ? ' data-act="' + esc(JSON.stringify(m.act)) + '"' : '';
      el.innerHTML = '<div class="sta-msg-body">' + m.html + '</div>' + (m.src ? '<div class="sta-src"><span>' + T('Sursă', 'Source') + '</span>' + esc(m.src) + '</div>' : '') +
        '<div class="sta-acts">' + (mapBtn || (m.go ? '<a class="sta-go" href="' + esc(m.go[0]) + '" data-hl="' + esc(m.go[2] || '') + '"' + actAttr + '>' + esc(m.go[1]) + ARROW + '</a>' : '')) +
        (m.html.length > 80 ? '<button class="sta-copy" type="button" title="' + T('Copiază', 'Copy') + '" aria-label="' + T('Copiază răspunsul', 'Copy the answer') + '">' + COPY + '</button>' : '') +
        (window.speechSynthesis && m.html.length > 40 ? '<button class="sta-copy sta-say" type="button" title="' + T('Citește cu voce', 'Read aloud') + '" aria-label="' + T('Citește cu voce', 'Read aloud') + '">' + ICON.spk + '</button>' : '') + '</div>';
      if (m.f && m.f.length) {
        var fu = document.createElement('div'); fu.className = 'sta-follow';
        m.f.slice(0, 3).forEach(function (t) { var s = L2(t); var b = document.createElement('button'); b.type = 'button'; b.textContent = s; b.addEventListener('click', function () { ask(s); }); fu.appendChild(b); });
        el.appendChild(fu);
      }
    }
    log.appendChild(el); log.scrollTop = log.scrollHeight;
    return el;
  }
  function welcome() {
    log.innerHTML = '';
    var w = document.createElement('div'); w.className = 'sta-welcome';
    w.innerHTML = '<p class="sta-hello"><b>' + T('Salut!', 'Hi!') + '</b>' + T('Te ajut să înțelegi datele și te port prin aplicație. Fiecare cifră vine cu sursa ei.', 'I help you understand the data and can walk you through the app. Every figure comes with its source.') + '</p>' +
      '<button type="button" class="sta-tourbtn"><span class="sta-topic-i">' + ICON.tour + '</span><span><b>' + T('Prezintă-mi proiectul în 2 minute', 'Show me the project in 2 minutes') + '</b><small>' + T('tur ghidat în 6 pași, pe toate paginile', 'a 6-step guided tour across the pages') + '</small></span></button>' +
      '<div class="sta-topics">' + TOPICS().map(function (t, i) { return '<button type="button" class="sta-topic" data-i="' + i + '"><span class="sta-topic-i">' + ICON[t[0]] + '</span><b>' + t[1] + '</b><small>' + t[2] + '</small></button>'; }).join('') + '</div>' +
      (REC ? '<p class="sta-tip">' + ICON.mic + T('Poți și să vorbești: apasă pe microfon.', 'You can also talk: press the microphone.') + '</p>' : '');
    w.querySelector('.sta-tourbtn').addEventListener('click', function () { startTour(0); });
    w.querySelectorAll('.sta-topic').forEach(function (b) { b.addEventListener('click', function () { ask(TOPICS()[+b.dataset.i][3]); }); });
    log.appendChild(w);
  }
  function restore() { if (!HIST.length) { welcome(); return; } log.innerHTML = ''; HIST.forEach(function (m) { render(m, false); }); }

  function ask(text) {
    text = String(text || '').trim(); if (!text) return;
    if (!root.classList.contains('is-open')) open(true);
    var w = log.querySelector('.sta-welcome'); if (w) w.remove();
    var um = { who: 'user', text: text }; HIST.push(um); render(um, true);
    var t = document.createElement('div'); t.className = 'sta-msg bot sta-wait'; t.innerHTML = '<span class="sta-typing" aria-label="…"><i></i><i></i><i></i></span>'; log.appendChild(t); log.scrollTop = log.scrollHeight;
    bigFace.classList.add('talk', 'think');
    var started = Date.now(), prevLang = LANG;
    answer(text).then(function (r) {
      setTimeout(function () {
        t.remove(); bigFace.classList.remove('think');
        if (LANG !== prevLang) { local.set('sta-lang', LANG); root.querySelectorAll('.sta-lang button').forEach(function (b) { b.classList.toggle('on', b.dataset.l === LANG); }); }
        if (r.tour) { var bmT = { who: 'bot', html: r.a }; HIST.push(bmT); save(); render(bmT, true); setTimeout(function () { bigFace.classList.remove('talk'); startTour(0); }, 700); return; }
        var bm = { who: 'bot', html: r.a, src: r.s || '', go: r.g || null, f: r.f || null, mapSlug: r.mapSlug || null, act: r.act && !r.act.auto && r.act.type !== 'county' ? r.act : null };
        HIST.push(bm); save(); render(bm, true);
        if (speakOn) speak(plain(r.a)); else setTimeout(function () { bigFace.classList.remove('talk'); }, 700);
        // the action runs by itself when it was asked for ("show", "open") or when its place is the current page
        if (r.act && (r.act.auto || r.act.page === PAGE)) setTimeout(function () { runAction(r.act); }, 650);
      }, Math.max(0, 480 - (Date.now() - started)));
    });
  }

  /* ---------- open, close, shortcuts ---------- */
  function open(silent) { root.classList.add('is-open'); panel.hidden = false; launch.setAttribute('aria-expanded', 'true'); store.set('sta-open', true); if (!log.childElementCount) restore(); if (!silent || true) setTimeout(function () { input.focus(); }, 60); }
  function close(keepState) { root.classList.remove('is-open'); panel.hidden = true; launch.setAttribute('aria-expanded', 'false'); if (!keepState) store.set('sta-open', false); if (recog) recog.stop(); if (window.speechSynthesis) speechSynthesis.cancel(); }
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { if (tourEl) endTour(); else if (!panel.hidden) { close(); launch.focus(); } }
    if (tourEl && (e.key === 'ArrowRight' || e.key === 'ArrowLeft') && !/INPUT|TEXTAREA|SELECT/.test((e.target && e.target.tagName) || '')) { var i = store.get('sta-tour'); if (e.key === 'ArrowRight') { if (i < TOUR.length - 1) startTour(i + 1); } else if (i > 0) startTour(i - 1); }
    var tag = (e.target && e.target.tagName) || '';
    if (e.key === '/' && panel.hidden && !/INPUT|TEXTAREA|SELECT/.test(tag) && !(e.target && e.target.isContentEditable)) { e.preventDefault(); open(); }
  });

  /* ---------- clicks in the log: copy, read aloud, map, "See in the app" ---------- */
  function onLogClick(e) {
    var say = e.target.closest('.sta-say');
    if (say) { speak(plain(say.closest('.sta-msg').querySelector('.sta-msg-body').innerHTML)); return; }
    var cp = e.target.closest('.sta-copy');
    if (cp) {
      var msg = cp.closest('.sta-msg'), src = msg.querySelector('.sta-src');
      var txt = msg.querySelector('.sta-msg-body').innerText + (src ? '\n' + T('Sursă: ', 'Source: ') + src.innerText.replace(/^(Sursă|Source)/, '').trim() : '');
      (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(function () { cp.classList.add('ok'); setTimeout(function () { cp.classList.remove('ok'); }, 1300); }).catch(function () {});
      return;
    }
    var mb = e.target.closest('.sta-mapbtn');
    if (mb) { if (PAGE !== 'explorator.html') store.set('sta-open', false); runAction({ type: 'county', slug: mb.dataset.slug, page: 'explorator.html', hash: '#harta' }); if (window.innerWidth < 700) close(); return; }
    var go = e.target.closest('.sta-go');
    if (go && go.tagName === 'A' && go.dataset.act) { e.preventDefault(); var a = null; try { a = JSON.parse(go.dataset.act); } catch (x) {} if (a) { if (a.page !== PAGE) store.set('sta-open', false); runAction(a); return; } }
    if (go && go.tagName === 'A') {
      var href = go.getAttribute('href'), hl = go.dataset.hl, target = href.split('#')[0].split('?')[0].toLowerCase();
      if (hl) store.set('sta-hl', hl);
      store.set('sta-open', false);
      if ((!target || target === PAGE) && href.indexOf('?') < 0) { e.preventDefault(); if (href.indexOf('#') >= 0) history.replaceState(null, '', href.slice(href.indexOf('#'))); highlight(); if (window.innerWidth < 700) close(); }
    }
  }
  function highlight() {
    var sel = store.get('sta-hl'); if (!sel) return; store.set('sta-hl', null);
    var tries = 0;
    (function look() {
      var el = null; try { el = document.querySelector(sel); } catch (e) {}
      if (!el || !el.getClientRects().length) { if (++tries < 25) return setTimeout(look, 160); return; }
      el.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
      el.classList.remove('sta-hl'); void el.offsetWidth; el.classList.add('sta-hl');
      setTimeout(function () { el.classList.remove('sta-hl'); }, 2800);
    })();
  }

  /* ---------- start ---------- */
  shell();
  if (window.speechSynthesis) speechSynthesis.getVoices();
  highlight();
  // an action coming from another page runs after the full load (otherwise the browser resets the scroll)
  var pending = store.get(ACT_KEY);
  if (pending && pending.page === PAGE) {
    store.set(ACT_KEY, null);
    if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
    var go = function () { setTimeout(function () { runAction(pending); }, 350); };
    if (document.readyState === 'complete') go(); else window.addEventListener('load', go, { once: true });
  }
  if (store.get('sta-tour') != null) showTour();
  else if (store.get('sta-open') && window.innerWidth >= 700) open(true);

  window.StatonautAssistant = { answer: answer, open: open, close: close, ask: ask, tour: startTour, lang: function () { return LANG; } };
})();
