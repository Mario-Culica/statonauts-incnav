/* Statonaut AI Assistant · v3
 * Răspunde doar din datele verificate ale proiectului, în română sau engleză, și acționează în aplicație:
 *  - deschide harta cu județul ales și schimbă țara în Explorator;
 *  - bifează intervenții în simulator și calculează scorul nou cu motorul de scor;
 *  - prezintă proiectul într-un tur ghidat de 2 minute, pe mai multe pagini;
 *  - ascultă întrebarea cu microfonul și citește răspunsul cu voce (API-urile din browser, fără server).
 * Nu folosește chei API și nu trimite întrebările nicăieri.
 */
(function () {
  'use strict';
  if (window.__staLoaded) return; window.__staLoaded = true;

  /* =============================================================== utilitare */
  var BASE = (function () { var s = document.currentScript && document.currentScript.src; return s ? s.replace(/assistant\.js.*$/, '') : ''; })();
  var PAGE = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
  var norm = function (s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var LANG = 'ro';
  var fmt = function (n) { return Number(n).toLocaleString(LANG === 'en' ? 'en-GB' : 'ro-RO', { maximumFractionDigits: 1 }); };
  var T = function (ro, en) { return LANG === 'en' && en != null ? en : ro; };
  var store = { get: function (k) { try { return JSON.parse(sessionStorage.getItem(k)); } catch (e) { return null; } }, set: function (k, v) { try { sessionStorage.setItem(k, JSON.stringify(v)); } catch (e) {} } };
  var local = { get: function (k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }, set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} } };
  function lev(a, b) { if (Math.abs(a.length - b.length) > 2) return 9; var d = [], i, j; for (i = 0; i <= a.length; i++) d[i] = [i]; for (j = 1; j <= b.length; j++) d[0][j] = j; for (i = 1; i <= a.length; i++) for (j = 1; j <= b.length; j++) d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); return d[a.length][b.length]; }
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* =============================================================== mini grafice */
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

  /* =============================================================== date verificate */
  function IND() { return [[T('D1 Disponibilitate', 'D1 Availability'), 66.7], [T('D2 Format deschis', 'D2 Open format'), 25], [T('D3 Actualitate', 'D3 Timeliness'), 66.7], [T('D4 Dezagregare', 'D4 Disaggregation'), 30], [T('D5 Metadate', 'D5 Metadata'), 64.3], [T('D6 Coerență', 'D6 Coherence'), 46.2], [T('D7 Găsibilitate', 'D7 Findability'), 50]]; }
  var YEARS = {
    azil: { label: ['cereri de azil', 'asylum applications'], rows: { 2022: [12369, 12360], 2023: [10157, 10100], 2024: [2467, 2400], 2025: [1200, 1185], 2026: [935, 935, ['ianuarie–august', 'January–August']] },
      src: 'IGI (analize anuale, Evaluarea 2024, comunicate); Eurostat migr_asyappctzm', note: ['Fișierul lunar IGI de pe data.gov.ro numără în majoritatea lunilor doar ucrainenii; cifrele de aici sunt totalurile din rapoarte și comunicate.', 'The monthly IGI file on data.gov.ro counts Ukrainians only in most months; these are the totals from reports and press releases.'] },
    pt: { label: ['beneficiari de protecție temporară', 'temporary protection beneficiaries'], rows: { 2023: [146020, 145850], 2024: [162147, 179735], 2025: [201890, 201890], 2026: [223808, 222825, ['august', 'August']] },
      src: 'IGI (Analiza 2023, Evaluarea 2024, Analiza 2025, comunicat 14.09.2026); Eurostat migr_asytpsm', note: ['Pentru 2024, IGI e cu 9,8% sub Eurostat și nicio sursă nu explică de ce. Pentru 2025 cifra e identică, dar IGI o descrie drept cumulat de la începutul conflictului.', 'For 2024 IGI is 9.8% below Eurostat and no source explains why. For 2025 the figure is identical, but IGI describes it as cumulative since the start of the war.'] },
    apatrizi: { label: ['apatrizi', 'stateless persons'], rows: { 2021: [61, 316, ['Recensământ vs UNHCR', 'Census vs UNHCR']], 2022: [null, 297, ['INS→Eurostat, 1 ianuarie', 'INS→Eurostat, 1 January']], 2025: [null, 293, ['Eurostat; UNHCR: 257', 'Eurostat; UNHCR: 257']] },
      src: 'INS, Recensământul 2021, tabelul 1.18; Eurostat migr_pop1ctz (STLS); UNHCR Population API', note: ['INS produce anual cifra trimisă la Eurostat, dar nu o publică în Tempo.', 'INS produces the yearly figure sent to Eurostat but does not publish it in Tempo.'] },
    decizii: { label: ['decizii pozitive de azil', 'positive asylum decisions'], rows: { 2023: [933, 965], 2024: [724, 745] },
      src: 'IGI, Evaluarea pentru 2024 (PDF); Eurostat migr_asydcfsta', note: ['Analiza IGI pentru 2025 nu mai publică deciziile.', 'The IGI 2025 analysis no longer publishes decisions.'] }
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
    'nepublicat|not published': ['Nepublicat', 'Not published', 'Nicio instituție nu dă cifra, deci nu știm câte persoane sunt. Nu e același lucru cu 0, care apare doar când o sursă a publicat chiar zero.', 'No institution releases the figure, so we do not know how many people there are. It is not the same as 0, which appears only when a source actually published zero.']
  };

  /* =============================================================== acțiuni în aplicație */
  var ACT_KEY = 'sta-act';
  function runAction(a) {
    if (!a) return;
    // pe altă pagină: mergem acolo, panoul rămâne închis ca rezultatul să se vadă; conversația se păstrează
    if (a.page && a.page !== PAGE) { store.set(ACT_KEY, a); store.set('sta-open', false); location.href = a.page + (a.hash || ''); return; }
    // derulare în doi pași: lin, apoi o corecție instantanee dacă pagina încă se așază (fonturi, date încărcate târziu)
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

  // motorul de scor: încărcat la cerere, pe orice pagină
  var ENGINE = null;
  function engine() {
    if (ENGINE) return ENGINE;
    ENGINE = new Promise(function (res) {
      function go() { fetch(BASE + 'data/team4/analysis/out/results.json').then(function (r) { return r.json(); }).then(function (D) { res(window.createTeam4Engine(D)); }).catch(function () { res(null); }); }
      if (window.createTeam4Engine) return go();
      var s = document.createElement('script'); s.src = BASE + 'team4-engine.js'; s.onload = go; s.onerror = function () { res(null); }; document.head.appendChild(s);
    });
    return ENGINE;
  }
  var FIXMAP = [ // indicele din team4-engine.js → cuvinte cheie, etichete
    [0, /(definiti|definitie|metadate in fisier|foaie de definit)/, ['Definiții în fiecare fișier lunar', 'Definitions in every monthly file']],
    [1, /(toate cetateniile|azil pentru toti|cereri pentru toate|all citizenship)/, ['Cereri de azil pentru toate cetățeniile', 'Asylum applications for all citizenships']],
    [2, /(stoc(ul)? de refugiati|stocul refugiat|refugiati si beneficiari|protectie internationala|refugee stock)/, ['Stocul de refugiați ca date deschise', 'Refugee stock as open data']],
    [3, /(in curs|asteptare|pending)/, ['Cererile în curs, lunar', 'Pending applications, monthly']],
    [4, /(stoc(ul)? (de )?(protectie temporara|pt)|clarific|reconcilia)/, ['Stocul de protecție temporară clarificat', 'Temporary protection stock clarified']],
    [5, /(link|leaga|citeaz)/, ['Link de la IGI către date', 'Link from IGI to the data']],
    [6, /calendar/, ['Calendar de publicare', 'Release calendar']],
    [7, /(metodolog|contact)/, ['Notă de metodologie și contact', 'Methodology and contact note']],
    [8, /(pe judete|judet|regiun|county)/, ['Dezagregare pe județe', 'County breakdown']],
    [9, /(apatrizi in tempo|apatrizi|tempo|stateless)/, ['Apatrizii publicați în Tempo', 'Stateless figure in Tempo']],
    [10, /(accesibil|stabil|502|disponibil)/, ['Pagini accesibile stabil', 'Stable pages']],
    [11, /(dizabilit|disabilit|washington)/, ['Dezagregare după dizabilitate', 'Disability breakdown']]
  ];
  function simulate(q) {
    var ids = [];
    if (/(toate|all of them|toti pasii|toate interventiile)/.test(q)) ids = FIXMAP.map(function (f) { return f[0]; });
    else if (/(ieftin|fara colectare|cheap|usor)/.test(q)) ids = [0, 9, 5];
    else FIXMAP.forEach(function (f) { if (f[1].test(q)) ids.push(f[0]); });
    if (!ids.length) return null;
    return engine().then(function (E) {
      if (!E) return null;
      var st = E.romania(), base = E.score(st).dim; ids.forEach(function (i) { E.fixes[i][3](st); });
      var r = E.score(st), lab = ids.map(function (i) { var f = FIXMAP.filter(function (x) { return x[0] === i; })[0]; return '<li>' + esc(T(f[2][0], f[2][1])) + '</li>'; }).join('');
      var cat = r.dim >= 75 ? T('foarte ridicat', 'very high') : r.dim >= 50 ? T('ridicat', 'high') : T('scăzut', 'low');
      return { a: '<p>' + T('Am aplicat în simulator:', 'I applied in the simulator:') + '</p><ul>' + lab + '</ul>' + gauge(r.dim, cat, '+' + fmt(r.dim - base) + T(' puncte față de 49,8', ' points from 49.8')) + bars(Object.keys(r.ind).map(function (k) { return [k, r.ind[k]]; }), 100),
        s: T('Calculat acum cu motorul de scor (team4-engine.js), cu D3 plafonat la D1', 'Computed now with the scoring engine (team4-engine.js), D3 capped at D1'),
        g: ['laborator.html#simulator', T('Vezi în simulator', 'Open in the simulator'), '#simulator'], act: { type: 'fixes', ids: ids, page: 'laborator.html', hash: '#simulator', hl: '#simulator' },
        f: [T('Ce-ar fi dacă se fac toate intervențiile?', 'What if all interventions are made?'), T('Ce trebuie să schimbe IGI?', 'What should IGI change?')] };
    });
  }

  /* =============================================================== intenții */
  function I(id, keys, fn, follow) { return { id: id, k: keys, fn: fn, f: follow || [] }; }
  var INTENTS = [
    I('tur', ['tur ', 'turul', 'prezinta', 'prezentare', 'tour', 'present the project', 'walk me', 'ghideaza', 'arata-mi proiectul', 'show me around'], function () { return { a: '<p>' + T('Pornesc turul: 6 pași, cam 2 minute. Poți merge înainte sau înapoi cu butoanele de jos, sau îl închizi oricând.', 'Starting the tour: 6 steps, about 2 minutes. Use the buttons at the bottom to move, or close it any time.') + '</p>', tour: true }; }),
    I('scor', ['scor', 'scorul', 'nota', 'rezultat', 'punctaj', 'cat a luat', 'cat obtine', 'evaluare', ' 49 '], function () {
      return { a: gauge(49.8, T('„scăzut”, la limită', '“low”, on the threshold'), T('interval 39,7–58,8', 'range 39.7–58.8')) + T('<p>România obține <b>49,8 din 100</b> la Data Dissemination: „scăzut”, chiar sub pragul de 50 pentru „ridicat”.</p><p>Cam jumătate din cele 20.000 de scenarii de sensibilitate îl pun „ridicat”, jumătate „scăzut”, deci e la limită.</p>', '<p>Romania scores <b>49.8 out of 100</b> on Data Dissemination: “low”, just under the 50 threshold for “high”.</p><p>About half of the 20,000 sensitivity scenarios put it “high” and half “low”, so it sits on the threshold.</p>'),
        s: T('Media celor 7 indicatori D1–D7, cu D3 plafonat la D1 (regula ODIN)', 'Mean of the 7 indicators D1–D7, with D3 capped at D1 (ODIN rule)'), g: ['laborator.html#profil', T('Vezi profilul României', 'See Romania’s profile'), '.score-feature'] };
    }, [['Ce înseamnă fiecare indicator?', 'What does each indicator mean?'], ['De ce D3 e plafonat?', 'Why is D3 capped?'], ['De ce 43 față de 66?', 'Why 43 versus 66?']]),
    I('indicatori', ['indicator', ' d1 ', ' d4 ', ' d5 ', ' d6 ', ' d7 ', 'sapte', 'ce masoara', 'profil', 'd1-d7', 'd1 d7'], function () {
      return { a: '<p>' + T('Cei 7 indicatori, calculați pe cele 6 statistici de bază EGRISS:', 'The 7 indicators, computed on the 6 EGRISS core statistics:') + '</p>' + bars(IND(), 100) + '<p>' + T('Punctele slabe sunt <b>formatul deschis</b> (25) și <b>dezagregarea</b> (30).', 'The weak points are <b>open format</b> (25) and <b>disaggregation</b> (30).') + '</p>',
        s: 'data/team4/analysis/out/indicator_scores.csv', g: ['laborator.html#profil', T('Vezi fiecare indicator', 'See each indicator'), '#teamIndicators'] };
    }, [['De ce D2 e doar 25?', 'Why is D2 only 25?'], ['De ce D3 e plafonat?', 'Why is D3 capped?'], ['Ce trebuie să schimbe IGI?', 'What should IGI change?']]),
    I('d2', [' d2 ', 'format deschis', 'open format', 'prelucrabil', ' csv ', 'xlsx', 'machine readable'], function () {
      return { a: T('<p><b>D2 = 25.</b> Din 6 statistici de bază, una singură e completă și prelucrabilă: protecția temporară acordată, în XLSX-ul lunar IGI. Două sunt parțiale: foaia de azil (doar ucraineni) și recensământul pentru apatrizi. Restul apar doar în PDF-uri sau deloc.</p>', '<p><b>D2 = 25.</b> Of the 6 core statistics only one is complete and machine-readable: temporary protection granted, in IGI’s monthly XLSX. Two are partial: the asylum sheet (Ukrainians only) and the census for stateless persons. The rest appear only in PDFs or not at all.</p>'),
        s: T('Foaia de codare a statisticilor de bază', 'Coding sheet of the core statistics'), g: ['laborator.html#profil', T('Vezi D2', 'See D2'), '#teamIndicators'] };
    }, [['Ce statistici lipsesc?', 'Which statistics are missing?'], ['Ce trebuie să schimbe IGI?', 'What should IGI change?']]),
    I('plafon', ['plafon', 'odin', 'de ce d3', ' d3 ', 'de ce nu 100', ' 54 ', 'capped', ' cap '], function () {
      return { a: T('<p>D3 (actualitatea) se măsoară doar pe seriile care există. IGI publică repede, dar doar 4 din 6 statistici de bază, așa că D3 ar ieși <b>100</b>.</p><p>Regula ODIN (fișa ODD 17.18.1) spune că un element de calitate nu poate depăși acoperirea. Acoperirea (D1) e 66,7, deci D3 intră cu <b>66,7</b>. Fără plafon, scorul ar fi 54,6, „ridicat” pe nedrept.</p>', '<p>D3 (timeliness) is measured only on the series that exist. IGI publishes fast, but only 4 of 6 core statistics, so D3 would be <b>100</b>.</p><p>The ODIN rule (SDG 17.18.1 metadata) says a quality element cannot exceed coverage. Coverage (D1) is 66.7, so D3 enters at <b>66.7</b>. Without the cap the score would be 54.6, “high” for the wrong reason.</p>'),
        s: T('Fișa de metadate ODD 17.18.1 (ODIN); team4-engine.js', 'SDG 17.18.1 metadata (ODIN); team4-engine.js'), g: ['metodologie.html', T('Vezi metodologia', 'See the methodology')] };
    }, [['Cât e scorul României?', 'What is Romania’s score?'], ['Ce e ODIN?', 'What is ODIN?']]),
    I('canal', [' 43 ', ' 66 ', 'decalaj', 'canal', 'national', 'international', 'acasa', ' gap ', 'channel', ' c1 ', ' c2 ', ' c3 ', ' c4 '], function () {
      return { a: '<p>' + T('Pe aceleași 13 statistici: <b>43</b> pe site-urile românești, <b>66</b> pe Eurostat și UNHCR. Decalajul de <b>24 de puncte</b> rămâne între 23 și 41 în toate scenariile.', 'On the same 13 statistics: <b>43</b> on Romanian websites, <b>66</b> on Eurostat and UNHCR. The <b>24-point</b> gap stays between 23 and 41 in every scenario.') + '</p>' +
        duo([[T('C1 Disponibilitate', 'C1 Availability'), 46, 69], [T('C2 Format și metadate', 'C2 Format and metadata'), 54, 100], [T('C3 Actualitate', 'C3 Timeliness'), 58, 69], [T('C4 Dezagregare', 'C4 Disaggregation'), 32, 58]]) +
        '<p>' + T('Datele există, România le trimite la Eurostat, dar acasă le publică fragmentat. Se rezolvă prin publicare, nu prin colectare nouă.', 'The data exist and Romania sends them to Eurostat, but at home it publishes them in fragments. The fix is publication, not new collection.') + '</p>',
        s: T('Indicii de canal C1–C4 (Explorator)', 'Channel indices C1–C4 (Explorer)'), g: ['explorator.html', T('Vezi comparația canalelor', 'See the channel comparison'), '.overview-chart'] };
    }, [['Ce statistici lipsesc?', 'Which statistics are missing?'], ['Cum stă Polonia?', 'How is Poland doing?'], ['Ce trebuie să schimbe IGI?', 'What should IGI change?']]),
    I('lipsa', ['lipsesc', 'ce nu se publica', 'ce lipseste', 'missing', 'cosul', ' cos ', '13 statistici', 'ce nu stim', 'basket'], function () {
      return { a: T('<p>Din cele 13 statistici ale coșului, 6 sunt publicate național, majoritatea în PDF. Complet <b>nepublicate</b> la nivel național:</p><ul><li>stocul de refugiați și beneficiari de protecție internațională;</li><li>cererile de azil în așteptare;</li><li>minorii neînsoțiți;</li><li>dobândirea cetățeniei;</li><li>apatrizii care cer azil;</li><li>educația și protecția socială.</li></ul><p>Cu excepția integrării, toate există la Eurostat.</p>', '<p>Of the 13 basket statistics, 6 are published nationally, mostly as PDFs. <b>Not published</b> at all nationally:</p><ul><li>the stock of refugees and international protection beneficiaries;</li><li>pending asylum applications;</li><li>unaccompanied minors;</li><li>acquisition of citizenship;</li><li>stateless asylum seekers;</li><li>education and social protection.</li></ul><p>Except integration, all of them exist at Eurostat.</p>'),
        s: T('Coșul de 13 statistici, codarea canalului național', 'Basket of 13 statistics, national channel coding'), g: ['explorator.html#cos', T('Vezi coșul', 'See the basket'), '#cos'] };
    }, [['Ce trebuie să schimbe IGI?', 'What should IGI change?'], ['De ce 43 față de 66?', 'Why 43 versus 66?']]),
    I('refugiati', ['cati refugiati', 'cate persoane', 'how many refugees', 'numar de refugiati', 'refugiati sunt', 'refugees are', 'cati sunt'], function () {
      return { a: '<p>' + T('Depinde ce numeri. Cifrele verificate pentru România:', 'It depends what you count. Verified figures for Romania:') + '</p>' + bars([[T('Protecție temporară (sep. 2026)', 'Temporary protection (Sep 2026)'), 226710], [T('Permise statut de refugiat (2025)', 'Refugee status permits (2025)'), 2248], [T('Permise protecție subsidiară (2025)', 'Subsidiary protection permits (2025)'), 2346], [T('Cereri de azil (2025)', 'Asylum applications (2025)'), 1185], [T('Apatrizi (2022, INS→Eurostat)', 'Stateless (2022, INS→Eurostat)'), 297]], 226710) +
        '<p>' + T('Stocul de refugiați și beneficiari de protecție internațională <b>nu e publicat național</b>; cifrele de permise vin de la Eurostat (migr_resvalid).', 'The stock of refugees and international protection beneficiaries is <b>not published nationally</b>; the permit figures come from Eurostat (migr_resvalid).') + '</p>',
        s: 'Eurostat migr_asytpsm, migr_resvalid, migr_asyappctzm, migr_pop1ctz', g: ['explorator.html#cos', T('Vezi coșul de statistici', 'See the basket'), '#cos'] };
    }, [['Și în fiecare județ?', 'And in each county?'], ['Ce statistici lipsesc?', 'Which statistics are missing?']]),
    I('asteptare', ['asteptare', 'in curs', 'pending', 'nesolutionat', 'backlog'], function () {
      return { a: T('<p>Cererile de azil <b>în așteptare</b> sunt <b>nepublicate</b> la nivel național: Analiza IGI pentru 2025 le menționează, dar fără cifră.</p><p>Eurostat le publică lunar, pe cetățenie, sex și vârstă (migr_asypenctzm).</p>', '<p><b>Pending</b> asylum applications are <b>not published</b> nationally: the IGI 2025 analysis mentions them without a number.</p><p>Eurostat publishes them monthly by citizenship, sex and age (migr_asypenctzm).</p>'),
        s: 'Analiza IGI 2025; Eurostat migr_asypenctzm', g: ['explorator.html#cos', T('Vezi coșul', 'See the basket'), '#cos'] };
    }, [['Ce statistici lipsesc?', 'Which statistics are missing?']]),
    I('minori', ['minori neinsotiti', 'neinsotit', 'unaccompanied', 'copii singuri'], function () {
      return { a: T('<p>Minorii neînsoțiți care cer azil sunt <b>nepublicați</b> la nivel național. Eurostat îi publică anual (migr_asyunaa).</p>', '<p>Unaccompanied minors seeking asylum are <b>not published</b> nationally. Eurostat publishes them yearly (migr_asyunaa).</p>'),
        s: 'Eurostat migr_asyunaa; IGI, data.gov.ro', g: ['explorator.html#cos', T('Vezi coșul', 'See the basket'), '#cos'] };
    }, [['Ce statistici lipsesc?', 'Which statistics are missing?']]),
    I('cetatenie', ['cetatenie', 'naturaliz', 'citizenship', 'dobandire'], function () {
      return { a: T('<p>Dobândirea cetățeniei de către refugiați e <b>nepublicată</b> național: ANC are seturi doar pentru 2010–2015, fără statutul de refugiat. Eurostat publică dobândirile după cetățenia anterioară (migr_acq), nu după statut.</p>', '<p>Citizenship acquisition by refugees is <b>not published</b> nationally: ANC has datasets only for 2010–2015, without refugee status. Eurostat publishes acquisitions by previous citizenship (migr_acq), not by status.</p>'),
        s: 'ANC, data.gov.ro; Eurostat migr_acq', g: ['explorator.html#cos', T('Vezi coșul', 'See the basket'), '#cos'] };
    }, [['Ce statistici lipsesc?', 'Which statistics are missing?']]),
    I('pt', ['protectie temporara', 'temporara', 'ucrain', 'beneficiari', 'temporary protection', 'ukrain', '226', ' pt '], function (c) {
      return yearAnswer('pt', c.year) || { a: '<p>' + T('La 30 septembrie 2026, România avea <b>' + fmt(226710) + '</b> beneficiari de protecție temporară: ' + fmt(112395) + ' femei și ' + fmt(55435) + ' minori.', 'On 30 September 2026 Romania had <b>' + fmt(226710) + '</b> temporary protection beneficiaries: ' + fmt(112395) + ' women and ' + fmt(55435) + ' minors.') + '</p>' + bars([['IGI, 31.08.2026', 223808, 'n'], ['Eurostat, 31.08.2026', 222825]], 240000) + '<p class="sta-mini">' + T('IGI îi descrie drept „înregistrați de la izbucnirea conflictului”, Eurostat dă stocul.', 'IGI calls them “registered since the start of the war”; Eurostat reports the stock.') + '</p>',
        s: 'Eurostat migr_asytpsm (2026-09); IGI 14.09.2026', g: ['analiza.html#constatari', T('Vezi verificările de coerență', 'See the coherence checks')] };
    }, [['Și în 2024?', 'And in 2024?'], ['Câți sunt în fiecare județ?', 'How many in each county?'], ['Ce e protecția temporară?', 'What is temporary protection?']]),
    I('azil', ['cereri de azil', 'cereri azil', 'solicitant', ' azil', 'asylum', 'applications'], function (c) {
      return yearAnswer('azil', c.year) || { a: '<p>' + T('Cererile de azil au scăzut puternic după 2023:', 'Asylum applications fell sharply after 2023:') + '</p>' + bars([['2022', 12360], ['2023', 10100], ['2024', 2400], ['2025', 1185], ['2026*', 935]], 12500) + '<p class="sta-mini">' + T('Eurostat; *ianuarie–august.', 'Eurostat; *January–August.') + '</p><p>' + T('Atenție: foaia „CA” din fișierul lunar IGI numără în majoritatea lunilor <b>doar ucrainenii</b>, fără să scrie asta.', 'Careful: the “CA” sheet in IGI’s monthly file counts <b>Ukrainians only</b> in most months, without saying so.') + '</p>',
        s: 'Eurostat migr_asyappctzm; IGI', g: ['laborator.html#serii', T('Vezi seriile lunare', 'See the monthly series'), '#serii'] };
    }, [['Și în 2025?', 'And in 2025?'], ['De ce foaia CA e greșită?', 'Why is the CA sheet misleading?'], ['Câte decizii pozitive?', 'How many positive decisions?']]),
    I('foaiaca', ['foaia ca', 'doar ucraineni', 'subpopulatie', 'gresit', ' 97%', 'subestim', 'ca sheet', 'misleading'], function () {
      return { a: '<p>' + T('Foaia „CA” din fișierul lunar IGI se potrivește lună de lună cu cererile <b>ucrainenilor</b> la Eurostat, nu cu totalul:', 'The “CA” sheet in IGI’s monthly file matches <b>Ukrainian</b> applications at Eurostat month by month, not the total:') + '</p>' + table([T('Lună', 'Month'), 'IGI (CA)', T('Eurostat total', 'Eurostat total'), 'Eurostat UA'], [[T('iun. 2026', 'Jun 2026'), '6', '70', '5'], [T('sep. 2026', 'Sep 2026'), '303', '435', '305'], [T('oct. 2026', 'Oct 2026'), '201', '360', '200']]) + '<p>' + T('Fișierul nu spune nicăieri asta. E o problemă de metadate, nu de calitatea datelor.', 'The file never says so. It is a metadata problem, not a data quality one.') + '</p>',
        s: 'IGI, data.gov.ro; Eurostat migr_asyappctzm', g: ['laborator.html#serii', T('Vezi seriile', 'See the series'), '#serii'] };
    }, [['Cereri de azil în 2025', 'Asylum applications in 2025'], ['Ce trebuie să schimbe IGI?', 'What should IGI change?']]),
    I('decizii', ['decizii', 'decizie', 'pozitive', 'statut de refugiat', 'recunoaster', 'decisions'], function (c) {
      return yearAnswer('decizii', c.year) || { a: '<p>' + T('Deciziile apar național doar în <b>Evaluarea IGI pentru 2024</b>: 1.932 de cereri soluționate, <b>724</b> pozitive. Eurostat: 745.', 'Decisions appear nationally only in the <b>IGI 2024 evaluation</b>: 1,932 applications decided, <b>724</b> positive. Eurostat: 745.') + '</p>' + bars([[T('Statut de refugiat', 'Refugee status'), 242], [T('Protecție subsidiară', 'Subsidiary protection'), 482]], 500),
        s: 'IGI, Evaluarea 2024; Eurostat migr_asydcfsta', g: ['analiza.html#constatari', T('Vezi analiza', 'See the analysis')] };
    }, [['Și în 2023?', 'And in 2023?'], ['Ce e protecția subsidiară?', 'What is subsidiary protection?']]),
    I('apatrizi', ['apatrid', 'stateless', ' 61 ', ' 297 '], function (c) {
      return yearAnswer('apatrizi', c.year) || { a: '<p>' + T('Apatrizii au trei cifre oficiale, fără nicio notă care să le lege:', 'Stateless persons have three official figures, with no note linking them:') + '</p>' + bars([[T('Recensământ 2021', 'Census 2021'), 61, 'n'], ['INS→Eurostat 2022', 297], ['UNHCR 2021', 316]], 330) + '<p>' + T('Recensământul e singura statistică națională pe județe din coș. Unele valori sunt confidențiale („*”).', 'The census is the only national statistic in the basket published by county. Some values are confidential (“*”).') + '</p>',
        s: 'INS, Recensământul 2021, tab. 1.18; Eurostat migr_pop1ctz; UNHCR', g: ['explorator.html#harta', T('Vezi pe hartă', 'See on the map'), '#harta'] };
    }, [['În ce județe sunt apatrizi?', 'Which counties have stateless persons?'], ['Ce e un apatrid?', 'What is a stateless person?']]),
    I('celule', ['celule mici', 'protectia datelor', 'confidential', 'identifica', 'sub 5', 'poarta', 'small cells', 'privacy'], function () {
      return { a: T('<p>Fișierele IGI publică celule cu <b>1–4 persoane</b>, nerotunjite. În septembrie 2026 apare un singur solicitant de azil de 15–17 ani. Eurostat rotunjește la multipli de 5.</p><p>Semnalul e raportat separat de scor: înainte de orice dezagregare nouă, celulele sub 5 trebuie rotunjite sau ascunse.</p>', '<p>IGI files publish cells with <b>1–4 persons</b>, unrounded. In September 2026 there is a single asylum seeker aged 15–17. Eurostat rounds to multiples of 5.</p><p>This is flagged separately from the score: before any new breakdown, cells under 5 must be rounded or suppressed.</p>'),
        s: 'IGI, data.gov.ro; H5', g: ['explorator.html#protectie', T('Vezi protecția datelor', 'See data protection'), '#protectie'] };
    }, [['Ce e principiul do no harm?', 'What is do no harm?']]),
    I('actual', ['actualitat', 'intarzier', 'cat de repede', 'lunar', 'saptamanal', 'regularitat', 'timeliness', 'cat de des', 'how fast'], function () {
      return { a: '<p>' + T('IGI a trecut de la fișiere semestriale la săptămânale și apoi lunare (din august 2024). Întârzierea mediană:', 'IGI moved from half-yearly to weekly and then monthly files (since August 2024). Median delay:') + '</p>' + bars([['2014–2021', 92], ['2023', 30], ['2025', 9], ['2026', 15]], 100) + '<p class="sta-mini">' + T('Zile de la sfârșitul perioadei până la publicare.', 'Days from the end of the period to release.') + '</p>',
        s: 'API CKAN data.gov.ro', g: ['laborator.html#serii', T('Vezi publicările', 'See the releases'), '#serii'] };
    }, [['De ce D3 e plafonat?', 'Why is D3 capped?']]),
    I('gasire', ['data.gov', 'datagov', 'gasibil', 'portal de date', ' mqa', 'metadate', 'findab', 'fisierele igi'], function () {
      return { a: T('<ul><li>Pe <b>data.gov.ro</b>, „refugiați” dă 482 de rezultate și niciun set IGI în primele 50.</li><li>Pe <b>data.europa.eu</b>, doar 12% din seturile românești au metadate „bune” (MQA); 301 din 424 sunt ale IGSU, la IGI tot 12%.</li><li>În 142 de documente oficiale analizate, data.gov.ro nu e citat niciodată.</li></ul>', '<ul><li>On <b>data.gov.ro</b>, “refugiați” returns 482 results and no IGI dataset in the top 50.</li><li>On <b>data.europa.eu</b>, only 12% of Romanian datasets have “good” metadata (MQA); 301 of 424 belong to IGSU, IGI is also at 12%.</li><li>In 142 official documents, data.gov.ro is never cited.</li></ul>'),
        s: 'CKAN data.gov.ro; data.europa.eu MQA', g: ['analiza.html#t1', T('Vezi analiza portalurilor', 'See the portal analysis'), '#t1'] };
    }, [['Ce e MQA?', 'What is MQA?']]),
    I('ins', [' ins ', ' tempo ', 'institutul national', 'statistica nationala'], function () {
      return { a: T('<p>Din cele <b>1.939</b> de matrice INS Tempo, niciuna nu e despre refugiați, azil sau apatrizi. INS trimite anual la Eurostat numărul de apatrizi (297 în 2022), dar nu îl publică în Tempo.</p>', '<p>Of the <b>1,939</b> INS Tempo tables, none covers refugees, asylum or statelessness. INS sends the yearly stateless count to Eurostat (297 in 2022) but does not publish it in Tempo.</p>'),
        s: 'INS Tempo; Eurostat migr_pop1ctz', g: ['explorator.html#scanner', T('Vezi scannerul FAIR', 'See the FAIR scanner'), '#scanner'] };
    }, [['Ce e FAIR?', 'What is FAIR?']]),
    I('centre', ['centre', 'centru', 'cazare', 'locuri', 'unde stau', 'reception'], function () { return centresAnswer(); }, [['Ce se știe despre Timiș?', 'What do we know about Timiș?']]),
    I('anofm', ['anofm', 'munca', 'ocupare', 'angajat', 'loc de munca', 'employment', 'somaj'], function () { return anofmAnswer(); }, [['Ce se știe despre Constanța?', 'What do we know about Constanța?']]),
    I('educatie', ['educatie', 'elevi', 'scoala', 'scoli', 'education', 'gradinit', 'pupils'], function () {
      return { a: T('<p>Nu există o statistică oficială publicată despre elevii ucraineni din România. Ultima cifră (noiembrie 2023) apare doar în presă. În coș, educația e <b>„nepublicat”</b>.</p>', '<p>There is no published official statistic on Ukrainian pupils in Romania. The latest figure (November 2023) appears only in the press. In the basket, education is <b>“not published”</b>.</p>'),
        s: 'Edupedu, 26.11.2023', g: ['explorator.html#cos', T('Vezi coșul', 'See the basket'), '#cos'] };
    }),
    I('fix', ['ce trebuie', 'recomand', 'interventi', 'imbunatat', 'ce sa faca', 'simulator', 'solutie', 'recommend', 'cum creste', 'should igi'], function () {
      return { a: '<p>' + T('Câștigul fiecărei intervenții, pornind de la 49,8:', 'Gain of each intervention, starting from 49.8:') + '</p>' + bars([[T('Stoc refugiați, date deschise', 'Refugee stock, open data'), 7.1], [T('Cereri în curs, lunar', 'Pending cases, monthly'), 7.1], [T('Azil, toate cetățeniile', 'Asylum, all citizenships'), 5.5], [T('Definiții în fiecare fișier', 'Definitions in every file'), 4.7], [T('Apatrizi în Tempo', 'Stateless in Tempo'), 4.6], [T('Stoc PT clarificat', 'TP stock clarified'), 4.5]], 8) + '<p>' + T('Trei pași fără colectare nouă duc scorul la <b>61,5</b>. Toți pașii: <b>97,1</b>.', 'Three steps with no new collection take the score to <b>61.5</b>. All steps: <b>97.1</b>.') + '</p>',
        s: 'team4-engine.js', g: ['laborator.html#simulator', T('Încearcă simulatorul', 'Try the simulator'), '#simulator'] };
    }, [['Ce-ar fi dacă IGI publică stocul de refugiați?', 'What if IGI publishes the refugee stock?'], ['Aplică pașii ieftini', 'Apply the cheap steps']]),
    I('tari', ['31 de tari', 'alte tari', 'europa', ' ue ', 'comparat', ' tari ', 'countries', 'europe'], function () {
      return { a: T('<p>Pe canalul internațional, cele 31 de țări UE și SEE au scoruri între <b>61 și 69</b>, pentru că Eurostat armonizează datele. Scrie numele unei țări și o deschid în Explorator.</p>', '<p>On the international channel, the 31 EU and EEA countries score between <b>61 and 69</b>, because Eurostat harmonises the data. Type a country name and I will open it in the Explorer.</p>'),
        s: 'Eurostat (10 tabele), UNHCR', g: ['explorator.html#ue', T('Compară țările', 'Compare countries'), '#ue'] };
    }, [['Cum stă Polonia?', 'How is Poland doing?']]),
    I('replic', ['replic', 'alta tara', 'aplic metoda', 'cum refac', 'reproduc', 'codez', 'replicate', 'another country'], function () {
      return { a: T('<ol><li>Listezi statisticile de bază EGRISS aplicabile țării.</li><li>Le notezi 0–3 pe canalele naționale, în șablonul de codare.</li><li>Un al doilea codor face la fel; calculezi kappa Cohen.</li><li>Verifici cifrele cu Eurostat sau UNHCR și celulele sub 5.</li><li>Canalul internațional se calculează automat.</li></ol>', '<ol><li>List the EGRISS core statistics that apply.</li><li>Score them 0–3 on the national channels with the coding template.</li><li>A second coder does the same; compute Cohen’s kappa.</li><li>Check the figures against Eurostat or UNHCR, and cells under 5.</li><li>The international channel is computed automatically.</li></ol>'),
        s: 'cod/README.md; TEMPLATE_coding_sheet.csv', g: ['explorator.html#codare', T('Codează o țară', 'Code a country'), '#codare'] };
    }),
    I('idp', [' idp', 'stramutat intern', 'internally displaced'], function () { return { a: T('<p>UNHCR raportează <b>0 IDP</b> pentru România în fiecare an din 2018 până în 2025, deci strămutații interni nu se aplică.</p>', '<p>UNHCR reports <b>0 IDPs</b> for Romania every year from 2018 to 2025, so internal displacement does not apply.</p>'), s: 'UNHCR Population API' }; }),
    I('despre', ['cine a facut', 'echipa', 'statonauts', 'despre proiect', 'about', 'ce e aplicatia', 'ce face aplicatia', 'datathon', 'who made'], function () {
      return { a: T('<p>Proiectul e făcut de echipa <b>Statonauts</b> pentru UNHCR Datathon 2026 „Counted in”, dimensiunea Data Dissemination din IncNav: poate cineva să afle, din surse publice, câți refugiați, solicitanți de azil, beneficiari de protecție temporară și apatrizi sunt în România și cum trăiesc? Toate cifrele sunt verificate la sursă pe 24 noiembrie 2026.</p>', '<p>Built by team <b>Statonauts</b> for the UNHCR Datathon 2026 “Counted in”, IncNav Data Dissemination dimension: can anyone find out, from public sources, how many refugees, asylum seekers, temporary protection beneficiaries and stateless persons live in Romania and how they live? Every figure was checked at source on 24 November 2026.</p>'), s: 'README.md' };
    }, [['Prezintă-mi proiectul', 'Give me the tour']]),
    I('ajutor', ['ajutor', 'help', 'ce pot face', 'cum folosesc', 'ce pot intreba', 'pagina asta', 'aceasta pagina', 'this page', 'what can you do'], function () { return pageHelp(); }, [['Prezintă-mi proiectul', 'Give me the tour'], ['Cât e scorul României?', 'What is Romania’s score?']]),
    I('salut', ['salut', 'buna', 'hello', ' hei ', 'neata', ' hi ', ' hey '], function () { return { a: T('<p>Salut! Sunt <b>Statonaut AI Assistant</b>. Îți explic datele din proiect și te pot purta prin aplicație.</p>', '<p>Hi! I am <b>Statonaut AI Assistant</b>. I explain the project data and can walk you through the app.</p>') }; }, [['Prezintă-mi proiectul', 'Give me the tour']]),
    I('multumesc', ['multumesc', 'mersi', ' ms ', 'thanks', 'thank you'], function () { return { a: T('<p>Cu plăcere!</p>', '<p>You are welcome!</p>') }; })
  ];
  var BYID = {}; INTENTS.forEach(function (it) { BYID[it.id] = it; });

  /* =============================================================== răspunsuri compuse */
  function L2(x) { return Array.isArray(x) ? T(x[0], x[1]) : x; }
  function yearAnswer(topic, year) {
    var Y = YEARS[topic]; if (!Y || !year) return null;
    var r = Y.rows[year], lab = L2(Y.label);
    if (!r) return { a: '<p>' + T('Pentru ' + esc(lab) + ' în <b>' + year + '</b> nu am o cifră verificată. Am date pentru: ', 'For ' + esc(lab) + ' in <b>' + year + '</b> I have no verified figure. Available years: ') + Object.keys(Y.rows).join(', ') + '.</p>', s: Y.src };
    var rows = []; if (r[0] != null) rows.push([T('IGI / național', 'IGI / national'), r[0], 'n']); if (r[1] != null) rows.push([T('Eurostat / internațional', 'Eurostat / international'), r[1]]);
    var diff = r[0] != null && r[1] ? Math.round((r[0] - r[1]) / r[1] * 1000) / 10 : null;
    return { a: '<p><b>' + esc(lab.charAt(0).toUpperCase() + lab.slice(1)) + ', ' + year + (r[2] ? ' (' + esc(L2(r[2])) + ')' : '') + '</b></p>' + bars(rows, Math.max(r[0] || 0, r[1] || 0) * 1.08) +
      (diff != null ? '<p class="sta-mini">' + T('Diferență IGI față de Eurostat: ', 'IGI versus Eurostat: ') + (diff > 0 ? '+' : '') + fmt(diff) + '%.</p>' : '') + '<p>' + L2(Y.note) + '</p>', s: Y.src,
      f: Object.keys(Y.rows).filter(function (y) { return +y !== year; }).slice(-2).map(function (y) { return [T('Și în ' + y + '?', 'And in ' + y + '?')]; }) };
  }
  function seatMap() { var m = {}; ((window.ST_KB || {}).SEATS || []).forEach(function (s) { m[norm(s[0])] = s[0]; }); return m; }
  function centresAnswer() {
    var C = (window.ST_KB || {}).CENTRES || {}, seats = seatMap();
    var rows = Object.keys(C).map(function (k) { return [C[k][0] + ' (' + (seats[k] || k) + ')', C[k][1]]; }).sort(function (a, b) { return b[1] - a[1]; });
    return { a: '<p>' + T('IGI are <b>' + rows.length + ' centre regionale</b>, cu ' + fmt(rows.reduce(function (a, r) { return a + r[1]; }, 0)) + ' de locuri în total:', 'IGI runs <b>' + rows.length + ' regional centres</b> with ' + fmt(rows.reduce(function (a, r) { return a + r[1]; }, 0)) + ' places in total:') + '</p>' + bars(rows, rows[0] ? rows[0][1] : 1),
      s: 'INS Tempo TCF0311; Analiza IGI 2025; AIDA RO 2025', g: ['explorator.html#harta', T('Vezi pe hartă', 'See on the map'), '#harta'] };
  }
  function anofmAnswer() {
    var A = (window.ST_KB || {}).ANOFM || {}, seats = seatMap();
    var rows = Object.keys(A).map(function (k) { return [seats[k] || k, A[k]]; }).sort(function (a, b) { return b[1] - a[1]; }).slice(0, 8);
    return { a: '<p>' + T('Între 24.02.2022 și 31.08.2026, <b>' + fmt(25347) + '</b> de cetățeni ucraineni s-au înregistrat la ANOFM. Primele județe:', 'Between 24 Feb 2022 and 31 Aug 2026, <b>' + fmt(25347) + '</b> Ukrainian citizens registered with ANOFM. Top counties:') + '</p>' + bars(rows, rows.length ? rows[0][1] : 1) + '<p class="sta-mini">' + T('Raportul dă cifre doar pentru 12 județe și doar în PDF.', 'The report covers only 12 counties, as a PDF.') + '</p>',
      s: 'ANOFM, 1.09.2026 (PDF)', g: ['explorator.html#harta', T('Vezi pe hartă', 'See on the map'), '#harta'] };
  }
  function apatriziJudete() {
    var A = (window.ST_KB || {}).CENSUS_AP || {}, seats = seatMap();
    var rows = Object.keys(A).filter(function (k) { return /^\d+$/.test(A[k]); }).map(function (k) { return [seats[k] || k, +A[k]]; }).sort(function (a, b) { return b[1] - a[1]; });
    var conf = Object.keys(A).filter(function (k) { return A[k] === '*'; }).map(function (k) { return seats[k] || k; });
    return { a: '<p>' + T('Apatrizi la Recensământul 2021, pe județe (total: 61):', 'Stateless persons in the 2021 census, by county (total: 61):') + '</p>' + bars(rows, rows.length ? rows[0][1] : 1) + (conf.length ? '<p class="sta-mini">' + T('Confidențiale („*”): ', 'Confidential (“*”): ') + esc(conf.join(', ')) + '.</p>' : ''),
      s: 'INS, Recensământul 2021, tab. 1.18', g: ['explorator.html#harta', T('Vezi pe hartă', 'See on the map'), '#harta'] };
  }
  function ptJudete() {
    return { a: '<p>' + T('Câți beneficiari de protecție temporară sunt în fiecare județ <b>nu publică nicio instituție</b>. Singurul indiciu: ponderea cererilor de permis pe structurile IGI, cumulat 2022–2025.', 'No institution publishes how many temporary protection beneficiaries live in each county. The only hint: the share of permit applications by IGI office, 2022–2025.') + '</p>' + bars([['București', 29.3], ['Constanța', 13.0], ['Suceava', 12.7], ['Maramureș', 8.2]], 30),
      s: 'Analiza IGI 2025', g: ['explorator.html#harta', T('Vezi pe hartă', 'See on the map'), '#harta'] };
  }
  function pageHelp() {
    var H = {
      'index.html': [['pagina de start', 'the home page'], ['Aici vezi pe scurt rezultatul (49,8 și 43 / 66) și constatările principale.', 'Here you see the result at a glance (49.8 and 43 / 66) and the main findings.']],
      'explorator.html': [['Explorator', 'the Explorer'], ['Harta României pe județe, coșul de 13 statistici, scannerul FAIR, indicii C1–C4, protecția datelor, cele 31 de țări și codarea. Îmi poți cere „arată-mi Clujul pe hartă” sau „deschide Polonia”.', 'The county map of Romania, the 13-statistic basket, the FAIR scanner, the C1–C4 indices, data protection, the 31 countries and coding. Ask me “show Cluj on the map” or “open Poland”.']],
      'laborator.html': [['Laborator', 'the Lab'], ['Scorul 49,8 cu cei 7 indicatori, seriile lunare și simulatorul. Îmi poți cere „ce-ar fi dacă IGI publică stocul de refugiați” și bifez eu.', 'The 49.8 score with the 7 indicators, monthly series and the simulator. Ask me “what if IGI publishes the refugee stock” and I will tick it for you.']],
      'analiza.html': [['Analiza completă', 'the full analysis'], ['32 de module (teste, EDA, ML, NLP, 31 de țări), fiecare cu graficul și valorile exacte.', '32 modules (tests, EDA, ML, NLP, 31 countries), each with its chart and exact values.']],
      'surse.html': [['Surse', 'Sources'], ['Cele 333 de dovezi, cu căutare și filtre.', 'The 333 evidence items, with search and filters.']],
      'metodologie.html': [['Metodologie', 'Methodology'], ['Definițiile D1–D7 și C1–C4, formulele și limitele.', 'Definitions of D1–D7 and C1–C4, formulas and limits.']]
    }[PAGE] || [['această pagină', 'this page'], ['Folosește meniul de sus.', 'Use the top menu.']];
    return { a: '<p>' + T('Ești pe ', 'You are on ') + '<b>' + L2(H[0]) + '</b>. ' + L2(H[1]) + '</p>' };
  }
  function glossary(q) {
    var best = null, bl = 0;
    Object.keys(GLOSAR).forEach(function (k) { k.split('|').forEach(function (w) { if (q.indexOf(w) >= 0 && w.length > bl) { best = k; bl = w.length; } }); });
    if (!best) return null;
    var g = GLOSAR[best];
    return { a: '<div class="sta-def"><span>' + T('Termen', 'Term') + '</span><b>' + esc(T(g[0], g[1])) + '</b><p>' + esc(T(g[2], g[3])) + '</p></div>', s: T('Glosarul proiectului', 'Project glossary'), g: ['metodologie.html', T('Vezi metodologia', 'See the methodology')] };
  }

  /* =============================================================== județe */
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
      stoc: NA
    };
  }
  function FACT_ROWS() { return [['centru', T('Centru IGI', 'IGI centre')], ['anofm', T('Ucraineni la ANOFM', 'Ukrainians at ANOFM')], ['pt', T('Cereri de permis PT', 'TP permit applications')], ['ap', T('Apatrizi, recensământ', 'Stateless, census')], ['elevi', T('Elevi ucraineni', 'Ukrainian pupils')], ['stoc', T('Beneficiari PT în județ', 'TP beneficiaries in county')]]; }
  var SRC_J = 'Analiza IGI 2025, AIDA RO 2025; ANOFM 1.09.2026; INS, Recensământul 2021, tab. 1.18';
  function countyAnswer(list, wantsMap) {
    var FR = FACT_ROWS();
    if (list.length >= 2) {
      var a = list[0], b = list[1], fa = countyFacts(a), fb = countyFacts(b);
      return { a: '<p>' + T('Comparație', 'Comparison:') + ' <b>' + esc(a.name) + '</b> ' + T('și', 'and') + ' <b>' + esc(b.name) + '</b></p>' + table(['', a.name, b.name], FR.map(function (r) { return [r[1], fa[r[0]], fb[r[0]]]; })),
        s: SRC_J, g: ['explorator.html#harta', T('Arată pe hartă', 'Show on the map'), '#harta'], act: wantsMap ? { type: 'county', slug: a.slug, page: 'explorator.html', hash: '#harta', auto: true } : null, mapSlug: a.slug,
        f: [[T('Unde sunt cei mai mulți ucraineni la ANOFM?', 'Where are most Ukrainians at ANOFM?')]] };
    }
    var c = list[0], f = countyFacts(c), known = 1 + ['anofm', 'pt', 'ap', 'stoc'].filter(function (k) { return f[k].indexOf('sta-na') < 0; }).length;
    var other = c.slug === 'bucuresti' ? 'Constanța' : 'București';
    return { a: '<p class="sta-county"><b>' + esc(c.name) + '</b><span>' + T('reședință · ', 'seat · ') + esc(c.seat) + '</span></p><div class="sta-known"><i style="--w:' + Math.round(known / 5 * 100) + '%"></i><span>' + T('<b>' + known + '</b> din 5 informații oficiale sunt publicate', '<b>' + known + '</b> of 5 official facts are published') + '</span></div>' + table([T('Informație', 'Item'), T('Valoare', 'Value')], FR.map(function (r) { return [r[1], f[r[0]]]; })),
      s: SRC_J, g: ['explorator.html#harta', T('Arată ' + c.name + ' pe hartă', 'Show ' + c.name + ' on the map'), '#harta'], act: wantsMap ? { type: 'county', slug: c.slug, page: 'explorator.html', hash: '#harta', auto: true } : null, mapSlug: c.slug,
      f: [[T('Compară ' + c.name + ' cu ' + other, 'Compare ' + c.name + ' with ' + other)], [T('Ce înseamnă nepublicat?', 'What does not published mean?')]] };
  }

  /* =============================================================== surse */
  var EVID = null;
  function loadEvidence() {
    if (EVID) return Promise.resolve(EVID);
    return fetch(BASE + 'data/team4/analysis/app/evidence.json').then(function (r) { return r.ok ? r.json() : []; }).then(function (d) { EVID = Array.isArray(d) ? d : []; return EVID; }).catch(function () { EVID = []; return EVID; });
  }
  var STOP = { care: 1, este: 1, sunt: 1, pentru: 1, despre: 1, unde: 1, cand: 1, din: 1, ale: 1, sau: 1, mai: 1, cate: 1, cati: 1, romania: 1, date: 1, datele: 1, gasesc: 1, sursa: 1, surse: 1, vreau: 1, poti: 1, spune: 1, arata: 1, the: 1, and: 1, for: 1, where: 1, what: 1, find: 1, data: 1 };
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
        return '<' + tag + (link ? ' href="' + esc(e.url) + '" target="_blank" rel="noopener"' : '') + ' class="sta-srcc"><b>' + esc(e.product_title || 'Sursă') + '</b><span>' + esc([e.source_org, e.original_format].filter(Boolean).join(' · ')) + '</span></' + tag + '>';
      }).join('') + '</div>', s: T('Registrul celor 333 de dovezi', 'Register of 333 evidence items'), g: ['surse.html', T('Caută în toate sursele', 'Search all sources')] };
    });
  }

  /* =============================================================== înțelegere */
  var EN_WORDS = /\b(what|why|how|which|where|who|show|open|tell|score|county|counties|stateless|asylum|refugees?|country|countries|the|is|are|does|do|of|me|please|compare|explain|give|versus|with|about|many|much|map|number|figures?|data|happens|if|and|for)\b/g;
  function detectLang(raw) {
    var n = norm(raw), en = (n.match(EN_WORDS) || []).length, words = n.split(/\s+/).filter(Boolean).length;
    if (/[ăâîșțşţ]/i.test(raw)) return 'ro';
    if (en >= 2 || (en >= 1 && !/\b(ce|cat|cate|cati|de|si|cum|care|unde|despre|este|sunt|din|pe|la|cu|sa|arata|deschide|judet|fata|ce-ar)\b/.test(n))) return 'en';
    return null;
  }
  var EN2RO = { score: 'scor', county: 'judet', counties: 'judete', stateless: 'apatrizi', asylum: 'azil', refugees: 'refugiati', why: 'de ce', sources: 'surse', centres: 'centre', centers: 'centre', missing: 'lipsesc', map: 'harta', compare: 'compara', versus: 'vs', pending: 'in curs' };
  function prep(raw) {
    var q = ' ' + norm(raw).replace(/[?!.,;:()"„”'’]+/g, ' ').replace(/\s+/g, ' ') + ' ';
    Object.keys(EN2RO).forEach(function (w) { q = q.replace(new RegExp(' ' + w + ' ', 'g'), ' ' + EN2RO[w] + ' '); });
    return q;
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
    var d = detectLang(raw); if (d) LANG = d; else LANG = local.get('sta-lang') || 'ro';
    var q = prep(raw), toks = q.trim().split(' ');
    var yearM = q.match(/ (20[12]\d) /), year = yearM ? +yearM[1] : null;
    var wantsMap = /(harta|pe harta|arata|deschide|show|open|zoom|map)/.test(q);

    // tur
    if (scoreIntent(BYID.tur, q, toks) >= 2) return done(BYID.tur.fn({}), 'tur');
    // simulare: „ce-ar fi dacă…”, „aplică…”, „bifează…”
    if (/(ce-ar fi|ce ar fi|daca igi|daca ins|daca s-ar|simuleaza|aplica|bifeaza|what if|apply|if igi)/.test(q)) {
      var sim = simulate(q); if (sim) return sim.then(function (r) { return r ? withTopic(r, 'fix') : BYID.fix.fn({}); });
    }
    if (/(in curs|asteptare|nesolutionat)/.test(q)) return done(BYID.asteptare.fn({}), 'asteptare');
    if (/(fiecare judet|pe judete|per judet|in judete|each county|per county)/.test(q) && /(protectie|beneficiar| pt |ucrain|refugia|temporary)/.test(q) && !/(anofm|munca|ocupare)/.test(q)) return done(ptJudete(), 'pt');
    if (/judet/.test(q) && /(cei mai multi|clasament| top |unde sunt|in ce judete|pe judete|care judet|most|which)/.test(q)) {
      if (/apatri/.test(q)) return done(apatriziJudete(), 'apatrizi');
      if (/centr/.test(q)) return done(centresAnswer(), 'centre');
      return done(anofmAnswer(), 'anofm');
    }
    if (/(cei mai multi|unde sunt cei mai|where are most)/.test(q) && /(ucrain|anofm|ukrain)/.test(q)) return done(anofmAnswer(), 'anofm');
    if (/(ce e |ce este|ce inseamna|ce sunt|definit|explica|what is|what are|what does|meaning|ce-i )/.test(q)) { var gl = glossary(q); if (gl) return done(gl); }

    var best = null, bs = 0;
    INTENTS.forEach(function (it) { if (it.id === 'tur') return; var s = scoreIntent(it, q, toks); if (s > bs) { bs = s; best = it; } });

    var cs = findCounties(q);
    if (cs.length && (bs <= 3 || cs.length >= 2 || /(compar|despre|judet|ce stii|harta)/.test(q))) return done(countyAnswer(cs, wantsMap), 'judet');

    for (var name in COUNTRIES) {
      if (new RegExp('(^|[^a-z])' + name + '([^a-z]|$)').test(q)) {
        var cc = COUNTRIES[name], cn = T(CNAME[cc][0], CNAME[cc][1]);
        return done({ a: T('<p><b>' + cn + '</b> e printre cele 31 de țări de pe canalul internațional. Pe acest canal țările ies între 61 și 69, pentru că Eurostat armonizează datele; canalul național trebuie codat separat.</p></p>', '<p><b>' + cn + '</b> is one of the 31 countries on the international channel. Countries score 61–69 there because Eurostat harmonises the data; the national channel must be coded separately.</p>'),
          s: 'Eurostat (10 tabele), UNHCR', g: ['explorator.html#ue', T('Deschide ' + cn + ' în Explorator', 'Open ' + cn + ' in the Explorer'), '#ue'], act: { type: 'country', code: cc, page: 'explorator.html', hash: '#ue', auto: wantsMap }, f: [[T('Cum aplic metoda pe altă țară?', 'How do I apply the method to another country?')]] }, 'tari');
      }
    }
    if ((!best || bs < 2) && toks.length <= 5 && ctx.topic) {
      if (year && YEARS[ctx.topic]) return done(yearAnswer(ctx.topic, year), ctx.topic);
      if (/(de ce|cum asa|explica)/.test(q) && ctx.topic === 'scor') return done(BYID.plafon.fn({}), 'plafon');
      if (/(sursa|de unde|source)/.test(q) && ctx.src) return done({ a: '<p>' + T('Sursa răspunsului anterior: ', 'Source of the previous answer: ') + '<b>' + esc(ctx.src) + '</b>.</p>' });
    }
    if (best && bs >= 1) { var r = best.fn({ year: year, q: q }); if (r) { r.f = r.f || best.f; return done(r, best.id); } }
    var gl2 = glossary(q); if (gl2) return done(gl2);
    return searchEvidence(q.trim()).then(function (res) {
      return res || { a: T('<p>Nu am o informație verificată despre asta în datele proiectului, așa că prefer să nu ghicesc.</p><p>Pot răspunde despre scor, indicatori, județe, țări, azil, protecție temporară, apatrizi, surse sau termeni ca ODIN, FAIR, EGRISS.</p>', '<p>I have no verified information on that in the project data, so I would rather not guess.</p><p>I can answer about the score, indicators, counties, countries, asylum, temporary protection, stateless persons, sources, or terms such as ODIN, FAIR, EGRISS.</p>'),
        g: ['surse.html', T('Caută în surse', 'Search sources')], f: [[T('Prezintă-mi proiectul', 'Give me the tour')], [T('Cât e scorul României?', 'What is Romania’s score?')]] };
    });
  }

  /* =============================================================== turul ghidat */
  var TOUR = [
    { page: 'index.html', sel: '.hero-copy', t: ['1 · Problema', '1 · The problem'], d: ['Datele despre refugiați și apatrizi există, dar ajung greu la oameni. Întrebarea proiectului: poate cineva să afle, din surse publice, câți sunt și cum trăiesc?', 'Data on refugees and stateless people exist, but hardly reach people. Our question: can anyone find out, from public sources, how many there are and how they live?'] },
    { page: 'laborator.html', hash: '#profil', sel: '.score-feature', t: ['2 · Scorul: 49,8', '2 · The score: 49.8'], d: ['Șapte indicatori pe 6 statistici de bază EGRISS. România e „scăzut”, chiar la limita cu „ridicat”. D3 e plafonat la D1 după regula ODIN.', 'Seven indicators on 6 EGRISS core statistics. Romania is “low”, right on the edge of “high”. D3 is capped at D1 under the ODIN rule.'] },
    { page: 'explorator.html', sel: '.overview-chart', t: ['3 · De ce: 43 față de 66', '3 · Why: 43 versus 66'], d: ['Pe aceleași 13 statistici, site-urile românești dau 43, Eurostat și UNHCR dau 66. Datele există, dar acasă sunt publicate fragmentat.', 'On the same 13 statistics, Romanian websites give 43, Eurostat and UNHCR give 66. The data exist, but at home they are published in fragments.'] },
    { page: 'explorator.html', hash: '#harta', sel: '#harta', t: ['4 · Pe județe: aproape nimic', '4 · By county: almost nothing'], d: ['Nicio instituție nu publică câți beneficiari de protecție temporară sunt în fiecare județ. Hașurat = nepublicat, nu zero.', 'No institution publishes how many temporary protection beneficiaries live in each county. Hatched = not published, not zero.'] },
    { page: 'laborator.html', hash: '#serii', sel: '#serii', t: ['5 · O capcană în date', '5 · A trap in the data'], d: ['Fișierul lunar IGI cu cererile de azil numără, în majoritatea lunilor, doar ucrainenii, fără să scrie asta. Citit ca total, subestimează cu peste 90%.', 'IGI’s monthly asylum file counts Ukrainians only in most months, without saying so. Read as a total, it undercounts by over 90%.'] },
    { page: 'laborator.html', hash: '#simulator', sel: '#simulator', t: ['6 · Ce trebuie schimbat', '6 · What should change'], d: ['Trei pași fără colectare nouă duc scorul de la 49,8 la 61,5. Publicarea stocurilor aduce cel mai mult. Toate intervențiile: 97,1.', 'Three steps with no new collection take the score from 49.8 to 61.5. Publishing the stocks brings the most. All interventions: 97.1.'], fixes: [0, 9, 5] }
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
      center(); setTimeout(center, 700); // a doua oară, după ce pagina termină saltul la ancoră și animațiile de apariție
      if (s.fixes) waitFor('#fixList [data-fix]', function () { document.querySelectorAll('#fixList [data-fix]').forEach(function (cb) { cb.checked = s.fixes.indexOf(+cb.dataset.fix) >= 0; }); document.querySelector('#fixList').dispatchEvent(new Event('change', { bubbles: true })); });
    });
    if (speakOn) speak(L2(s.t) + '. ' + L2(s.d));
    setTimeout(function () { var b = tourEl && tourEl.querySelector('.sta-tour-next'); if (b) b.focus(); }, 80);
  }

  /* =============================================================== fața și iconițe */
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
  function TOPICS() { return [['score', T('Scorul României', 'Romania’s score'), T('49,8 și cei 7 indicatori', '49.8 and the 7 indicators'), T('Cât e scorul României?', 'What is Romania’s score?')], ['map', T('Un județ pe hartă', 'A county on the map'), T('ce se publică și ce nu', 'what is and is not published'), T('Arată-mi Clujul pe hartă', 'Show Cluj on the map')], ['fix', T('Simulează o schimbare', 'Simulate a change'), T('bifez eu în simulator', 'I tick it in the simulator'), T('Ce-ar fi dacă IGI publică stocul de refugiați?', 'What if IGI publishes the refugee stock?')], ['src', T('Surse și termeni', 'Sources and terms'), T('333 de dovezi, glosar', '333 items, glossary'), T('De unde e cifra de 61 de apatrizi?', 'Where does the figure of 61 stateless come from?')]]; }
  function SUGGEST() { return [T('De ce 43 față de 66?', 'Why 43 versus 66?'), T('Compară Timiș cu Iași', 'Compare Timiș with Iași'), T('Cereri de azil în 2024', 'Asylum applications in 2024'), T('Deschide Polonia', 'Open Poland'), T('Ce e ODIN?', 'What is ODIN?'), T('Ce pot face pe această pagină?', 'What can I do on this page?')]; }

  /* =============================================================== interfață */
  LANG = local.get('sta-lang') || 'ro'; // site-ul e în română; engleza se alege din buton sau din întrebare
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

  // cuvinte care se schimbă pe buton, clipit, ochi care urmăresc mouse-ul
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

  /* ---------- voce: microfon (SpeechRecognition) și citire (speechSynthesis) ---------- */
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

  /* ---------- mesaje și memorie între pagini ---------- */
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
        // acțiunea rulează singură când a fost cerută („arată”, „deschide”) sau când locul ei e chiar pagina curentă
        if (r.act && (r.act.auto || r.act.page === PAGE)) setTimeout(function () { runAction(r.act); }, 650);
      }, Math.max(0, 480 - (Date.now() - started)));
    });
  }

  /* ---------- deschidere, închidere, scurtături ---------- */
  function open(silent) { root.classList.add('is-open'); panel.hidden = false; launch.setAttribute('aria-expanded', 'true'); store.set('sta-open', true); if (!log.childElementCount) restore(); if (!silent || true) setTimeout(function () { input.focus(); }, 60); }
  function close(keepState) { root.classList.remove('is-open'); panel.hidden = true; launch.setAttribute('aria-expanded', 'false'); if (!keepState) store.set('sta-open', false); if (recog) recog.stop(); if (window.speechSynthesis) speechSynthesis.cancel(); }
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { if (tourEl) endTour(); else if (!panel.hidden) { close(); launch.focus(); } }
    if (tourEl && (e.key === 'ArrowRight' || e.key === 'ArrowLeft') && !/INPUT|TEXTAREA|SELECT/.test((e.target && e.target.tagName) || '')) { var i = store.get('sta-tour'); if (e.key === 'ArrowRight') { if (i < TOUR.length - 1) startTour(i + 1); } else if (i > 0) startTour(i - 1); }
    var tag = (e.target && e.target.tagName) || '';
    if (e.key === '/' && panel.hidden && !/INPUT|TEXTAREA|SELECT/.test(tag) && !(e.target && e.target.isContentEditable)) { e.preventDefault(); open(); }
  });

  /* ---------- clicuri în jurnal: copiere, citire, hartă, „Vezi în aplicație” ---------- */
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

  /* ---------- pornire ---------- */
  shell();
  if (window.speechSynthesis) speechSynthesis.getVoices();
  highlight();
  // acțiunea venită de pe altă pagină rulează după încărcarea completă (altfel browserul resetează derularea)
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
