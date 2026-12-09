/* IncNav Human Validation Lab – interface logic (v1, 28.11.2026).
   Principles: each annotator works blind (no model predictions, no team coding, no answers from the other annotator);
   a submitted answer is locked and cannot be changed; the comparison with the model/team appears only once the whole task is locked;
   saving happens automatically in the browser and, if validare/server.py is running, in validare/adnotari/<annotator>.json.
   Translation note: the stored answer values (and the options in date/itemi_*.json) stay as they were, so that existing
   annotation files and calculeaza_validare.py keep working; only the labels shown on screen are translated (LBL below). */
(function () {
  'use strict';
  const VERSION = 'v1-2026-11-28', GUIDE_VERSION = 'ghid-v1';
  const $ = s => document.querySelector(s), esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  /* labels shown for stored option values */
  const LBL = {
    'necunoscut': 'unknown', 'nu se aplică': 'not applicable', 'dovezi insuficiente': 'insufficient evidence', 'temporar inaccesibil': 'temporarily inaccessible',
    'da (1)': 'yes (1)', 'parțial (0,5)': 'partial (0.5)', 'nu (0)': 'no (0)',
    '0 nepublicat': '0 not published', '1 doar PDF sau pagină web': '1 PDF or web page only', '2 structurat, dar parțial': '2 structured but partial', '3 structurat și complet': '3 structured and complete',
    'da': 'yes', 'nu': 'no', 'nesigur': 'unsure', 'parțial': 'partial', 'niciuna': 'none',
    'coerente (același concept, diferență mică)': 'coherent (same concept, small difference)', 'contradicție (același concept, diferență > 5%)': 'contradiction (same concept, difference > 5%)',
    'conflict de concept (aceeași cifră, etichete diferite)': 'concept conflict (same figure, different labels)', 'subpopulație nedeclarată': 'undeclared subpopulation', 'necomparabile (concepte diferite, documentate)': 'not comparable (different, documented concepts)',
    'da, invizibilă din acest motiv': 'yes, invisible for this reason',
    'verdict corect și scenariu realist': 'correct verdict and realistic scenario', 'verdict corect, scenariu puțin realist': 'correct verdict, scenario not very realistic', 'verdict greșit': 'wrong verdict',
    'produsă (există la Eurostat sau într-o sursă oficială)': 'produced (exists at Eurostat or in an official source)', 'neprodusă': 'not produced',
    'cheia e corectă': 'the key is correct', 'cheia e greșită': 'the key is wrong',
    'da, licență deschisă declarată': 'yes, open licence declared', 'nu, nicio licență deschisă': 'no, no open licence',
    'toată populația statisticii': 'the whole population of the statistic', 'o parte din populație (de ex. doar o cetățenie)': 'part of the population (e.g. only one citizenship)', 'alt concept (de ex. flux în loc de stoc)': 'a different concept (e.g. flow instead of stock)',
    'nicio publicare în fereastră': 'no release in the window', 'toate perioadele': 'all periods', 'cel puțin trei sferturi': 'at least three quarters', 'între un sfert și trei sferturi': 'between a quarter and three quarters', 'sub un sfert': 'under a quarter',
    'da, consultare documentată cu persoane strămutate sau RLO': 'yes, documented consultation with displaced persons or RLOs', 'parțial (doar ONG-uri de servicii sau o mențiune generală)': 'partial (service NGOs only, or a general mention)',
    'confirmată (problemă reală de raportare)': 'confirmed (real reporting problem)', 'revizie sau schimbare legitimă, documentată': 'documented, legitimate revision or change', 'alarmă falsă': 'false alarm',
    // answer options defined in this file
    'Da': 'Yes', 'Nu': 'No', 'Nesigur': 'Unsure',
    'referință legală': 'legal reference', 'responsabilitate administrativă': 'administrative responsibility', 'sumă de bani': 'sum of money', 'țintă de politică fără date observate': 'policy target without observed data', 'dată calendaristică': 'calendar date', 'alt număr (pagină, cod, telefon)': 'other number (page, code, phone)', 'populație nerelevantă': 'irrelevant population',
    'clară': 'clear', 'ambiguă': 'ambiguous',
    'Nicio sursă': 'No source', 'Instituție menționată, sursa neclară': 'Institution mentioned, source unclear', 'Publicație sau set de date identificabil': 'Identifiable publication or dataset', 'Sursă statistică exactă, verificabilă': 'Exact, verifiable statistical source', 'Nu e o afirmație statistică': 'Not a statistical claim',
    'sursa datelor': 'data source', 'instituție responsabilă': 'responsible institution', 'instituție care implementează': 'implementing institution', 'finanțator': 'funder', 'autoritate legală': 'legal authority', 'nicio instituție': 'no institution',
    'descriere de context': 'context description', 'identificarea unei probleme': 'identifying a problem', 'justificarea unei măsuri': 'justifying a measure', 'stabilirea unei ținte': 'setting a target', 'monitorizare': 'monitoring', 'evaluare': 'evaluation', 'altul': 'other',
    'Complet comparabile': 'Fully comparable', 'Comparabile după o transformare documentată': 'Comparable after a documented transformation', 'Necomparabile': 'Not comparable', 'Dovezi insuficiente': 'Insufficient evidence',
    'Am găsit': 'Found it', 'Am găsit parțial': 'Partly found it', 'Nu am găsit': 'Did not find it', 'da, prelucrabil': 'yes, machine-readable', 'da, doar PDF': 'yes, PDF only',
    'stoc (la o dată)': 'stock (at a date)', 'flux (într-o perioadă)': 'flow (over a period)', 'cumulat (de la o dată)': 'cumulative (since a date)', 'rată / procent': 'rate / percentage', 'altul / neclar': 'other / unclear',
    'solicitanți de azil': 'asylum seekers', 'refugiați / protecție internațională': 'refugees / international protection', 'beneficiari de protecție temporară': 'temporary protection beneficiaries', 'apatrizi': 'stateless persons', 'migranți / străini în general': 'migrants / foreigners in general',
    'cetățeni ucraineni (cetățenie, nu statut)': 'Ukrainian citizens (citizenship, not status)', 'populație generală': 'general population', 'altă populație': 'other population', 'neclar': 'unclear',
    'persoane': 'persons', 'cereri': 'applications', 'decizii': 'decisions', 'permise': 'permits', 'gospodării': 'households', 'procent': 'percentage', 'altă unitate': 'other unit',
    // item fields shown as context
    'Audit adversarial · verdictul și realismul': 'Adversarial Audit · verdict and realism', 'Data Production (extensie, separată de Data Dissemination)': 'Data Production (extension, separate from Data Dissemination)',
    'Invizibilitate · statistică × motiv': 'Invisibility · statistic × reason', 'KG · relația dintre două cifre': 'KG · relation between two figures', 'Meaningful Participation (extensie; nu se calculează în scor)': 'Meaningful Participation (extension; not computed in the score)',
    'Observator · starea unei alerte': 'Observatory · state of an alert', 'User Retrieval · cheia de răspuns': 'User-Centric Retrieval · answer key',
    'România': 'Romania', 'Polonia': 'Poland', 'Bulgaria': 'Bulgaria', 'Eurostat (exercițiu)': 'Eurostat (exercise)', 'TABEL SINTETIC (generat, nu sunt date reale)': 'SYNTHETIC TABLE (generated, not real data)'
  };
  const RXL = [[/^≤ (\d+) de zile$/, (m, a) => `≤ ${a} days`], [/^(\d+)–(\d+) de zile$/, (m, a, b) => `${a}–${b} days`], [/^peste (\d+) de zile$/, (m, a) => `over ${a} days`]];
  const L = s => { if (s == null) return s; s = String(s); if (Object.prototype.hasOwnProperty.call(LBL, s)) return LBL[s]; for (const [r, f] of RXL) { const m = s.match(r); if (m) return f(...m); } return s; };
  const ANY = 'Read the question and the context, open the source if needed and choose the option that describes <b>what the evidence shows</b>';
  const ANYEND = '“Insufficient evidence” is a valid answer. The reason is required.';

  const TASKS = {
    E: { t: 'E · D1–D7 coding', sec: 75, prio: 1, why: 'Shows whether two people obtain the same codes for the score components. It is the most important validation: without it, the components rest on a single coding. The score (47.2) is computed from the V codes.',
         guide: 'Open the source (the channel link) and decide <b>only from what you find there</b>. For a statistic on a channel: 0 = not published; 1 = PDF or text on a page only; 2 = structured table (CSV, XLSX, API) but partial (a subpopulation or a period); 3 = structured and complete. For an element (disaggregation, metadata, findability): yes / partial / no. If you cannot check, choose “unknown”; if the page does not open right now, “temporarily inaccessible”. <b>Write the reason</b>.' },
    P: { t: 'P · Checking the Bulgaria–Poland pilot', sec: 75, prio: 1, why: 'Bulgaria and Poland were coded with AI assistance. Two people checked them blind; the disagreements were adjudicated on 8 Dec 2026, and the pilot scores use the adjudicated codes.',
         guide: 'Same rules as task E, for Bulgaria and Poland. Open the <b>archived official file</b> (downloaded on 28.11.2026; the websites may have changed since) or the channel. The sources are in Bulgarian and Polish: use the browser\'s automatic translation. For a statistic on a channel: 0 = not published; 1 = PDF or text only; 2 = structured table, but partial; 3 = structured and complete. For an element: yes / partial / no. <b>The AI-assigned code is hidden until you lock the task.</b>' },
    V: { t: 'V · codes per statistic', sec: 50, prio: 1, why: 'The score is computed from these codes: population coverage, licence, breakdowns and timeliness of each statistic. They were extracted with AI assistance; two people checked them blind, and the disagreements were adjudicated on 8 Dec 2026.',
         guide: 'For <b>one statistic in one country</b>, open the file or the link and answer only from what you find there. <b>Licence</b>: yes only if the page or file declares an open licence (CC-BY, CC0, OGL); a plain “Copyright” means no. <b>Breakdown</b>: does it exist, in any format, for this statistic? Age is “partial” if the groups are not the Eurostat ones; citizenship is “not applicable” for stateless persons. <b>Lag</b>: days from the end of the reference period to the most recent release. <b>Regularity</b>: how many of the required periods (monthly, quarterly, annual) in Nov 2024–Oct 2026 have a national release.' },
    A: { t: 'A · Statistical claims', sec: 20, prio: 2, why: 'Measures whether automatic figure extraction (NLP) finds real claims about the target populations.',
         guide: 'The question: <b>is the sentence a statistical claim about a relevant population</b> (refugees, asylum seekers, temporary protection beneficiaries, stateless persons, migrants, or the general population as a point of comparison)? “Yes” only if it is an observed figure about people or events (not a law, a sum of money, a target or a date). If yes, fill in what you can: the value (click the number), unit, period, population, geography, concept.' },
    R: { t: 'R · Recall: all claims on a page', sec: 120, prio: 2, why: 'Task A starts from sentences the model has already found, so it mainly measures precision. Here you start from a whole page, chosen without looking at the model, and find the claims yourself. This tells us what the extractor misses (recall).',
         guide: 'Read <b>the whole page</b> (the text below or the PDF, from the link). Add one row for <b>each statistical claim about a relevant population</b> (asylum seekers, refugees, temporary protection beneficiaries, stateless persons, migrants): the value, the year, the population and the other fields you can fill in. Same rules as A: no laws, sums of money, targets or calendar dates. If the page has no such claim, tick “none”. What the model extracted appears only after you lock the task.' },
    B: { t: 'B · Source attribution', sec: 30, prio: 3, why: 'Checks the Data Use indicator: do policy documents say where their figures come from?',
         guide: 'The question: <b>does the sentence say where the statistical information comes from</b>? Note: “Responsible: IGI” or “Funding: AMIF” are not statistical sources, they are roles. Also choose the <b>purpose</b> of the figure: context description, identifying a problem, justifying a measure, a target, monitoring, evaluation.' },
    U: { t: 'U · Data Use on new documents', sec: 30, prio: 3, why: 'Tests the Data Use rule out of sample: five public Romanian policy documents it was never tuned on (government explanatory notes on the plan for people displaced from Ukraine, and reports of the Ombudsman). Every sentence that mentions a target population and contains a number is included, so the test shows what the rule misses as well as what it gets wrong.',
         guide: 'Same question as B: <b>is it a statistical claim, and does it say where the figure comes from</b>? Many sentences contain only a law number, a date or a sum of money: choose “Not a statistical claim” for those. “Responsible: IGI” is a role, not a source. Some items are long because the PDF text runs on; judge the whole passage as one unit, as the rule does. What the automatic rule decided appears only after you lock the task.' },
    C: { t: 'C · Value extraction', sec: 55, prio: 4, why: 'Measures the correctness of the extracted values, years and populations, on relevant passages.',
         guide: 'For each statistical claim in the passage, fill in a row: the exact value, the year and reference period (not the document year), population, geography, unit, concept (stock, flow, cumulative) and the cited source. Add as many rows as needed. If the passage contains no statistical claim, tick “none”.' },
    D: { t: 'D · Comparability', sec: 40, prio: 5, why: 'Checks the comparability step of the coherence audit (D6): two figures can be compared numerically only if they measure the same thing.',
         guide: 'Compare the claim in the document with the Eurostat reference, <b>dimension by dimension</b>: population, geography, period, unit, stock or flow, definition, version (revisions). Only then give the overall verdict. Do not judge yet whether the figures match.' },
    G: { t: 'G · Confidentiality screening', sec: 35, prio: 6, why: 'Tests whether the small-cell screening rule is applied the same way by different people. The tables are SYNTHETIC.',
         guide: 'The tables are <b>generated</b>, not real data. Tick what you observe: visible small cells (1–4), suppressed cells (*), rounded values, risk of complementary disclosure (a suppressed cell can be recomputed from the total), suitable aggregation. Do not try to identify anyone: this is only a screening.' },
    K: { t: 'K · Knowledge Graph: the relation between figures', sec: 45, prio: 2, why: 'Checks whether the semantic graph (IncNav-X) classifies the relation between two figures correctly: coherent, contradiction, concept conflict, undeclared subpopulation. Without it, F1 = 0.98 remains a development-set result.', guide: ANY + ', not what you think it should be. ' + ANYEND + ' The automatic code appears only after you lock the task.' },
    I: { t: 'I · Statistical invisibility', sec: 40, prio: 3, why: 'Checks the invisibility map (IncNav-X): is a statistic invisible for the stated reason?', guide: ANY + ', not what you think it should be. ' + ANYEND + ' The automatic code appears only after you lock the task.' },
    O: { t: 'O · Observatory alerts', sec: 60, prio: 3, why: 'An alert is not a confirmed error until a person checks it. Here you decide its state.', guide: ANY + ', not what you think it should be. ' + ANYEND + ' The automatic code appears only after you lock the task.' },
    Q: { t: 'Q · User-test answer key', sec: 40, prio: 2, why: 'The user test is scored automatically against a key written from the evidence with AI assistance. The key must be checked before the first participant.', guide: ANY + ', not what you think it should be. ' + ANYEND + ' The automatic code appears only after you lock the task.' },
    X: { t: 'X · Adversarial Audit: the verdicts', sec: 45, prio: 4, why: 'Checks whether the automatic verdicts of the Adversarial Audit are correct and whether the scenarios are realistic.', guide: ANY + '. ' + ANYEND },
    Z: { t: 'Z · Data Production (extension)', sec: 40, prio: 5, why: 'Separates production from dissemination: is the statistic produced (for example, transmitted to Eurostat), even if it is not published at home?', guide: ANY + '. ' + ANYEND },
    M: { t: 'M · Meaningful Participation (extension)', sec: 120, prio: 6, why: 'The Participation dimension is not computed in the project. This collects the first codes, compared only between annotators.', guide: ANY + '. ' + ANYEND },
    F: { t: 'F · Findability (small pilot)', sec: 240, prio: 7, why: 'Direct, user-centred evidence for D7. It is a small pilot: team members do not represent all users.',
         guide: 'Press <b>Start</b>, search the internet for the requested information like an ordinary user (any search engine), then <b>Stop</b>. Note whether you succeeded, how many clicks, what you searched for, where you ended up, whether you understood the figure correctly and whether it can be downloaded.' }
  };
  const ORDER = ['E', 'V', 'P', 'A', 'R', 'Q', 'K', 'B', 'U', 'C', 'D', 'G', 'F', 'I', 'O', 'X', 'Z', 'M'];
  const WORKLOADS = {
    minim: { t: 'minimum', d: '≈ 60–70 min: E (all 42 D1–D7 items) + A (30 passages)', n: { E: 42, A: 30 }, practice: true, calib: false, chal: false },
    esential: { t: 'essential', d: '≈ 2 h 50: E (42) + V (the per-statistic codes for Romania, 36) + P (the BG and PL pilot, 50) + A (60 passages): the critical validations', n: { E: 42, V: 36, P: 50, A: 60 }, practice: true, calib: true, chal: false },
    recomandat: { t: 'recommended', d: '≈ 6 h 40, over several sessions: E 42, V 108, P 50, A 60, R 30 (whole pages), Q 14, K 35, B 30, U 84, D 20, C 8, G 6, F 6, I 30, O 3, X 20, Z 18, M 6', n: { E: 42, V: 108, P: 50, A: 60, R: 30, Q: 14, K: 35, B: 30, U: 84, C: 8, D: 20, G: 6, F: 6, I: 30, O: 3, X: 20, Z: 18, M: 6 }, practice: true, calib: true, chal: false },
    extins: { t: 'extended', d: '≈ 6 hours: all items, including the challenge set', n: { E: 999, V: 999, P: 999, A: 999, R: 999, Q: 999, K: 999, B: 999, U: 999, C: 999, D: 999, G: 999, F: 999, I: 999, O: 999, X: 999, Z: 999, M: 999 }, practice: true, calib: true, chal: true }
  };
  const wlName = k => (WORKLOADS[k] && WORKLOADS[k].t) || k;
  const ITEMS = {}, REF = {};
  let S = null, curTask = null, curList = [], curIdx = 0, saveTimer = null, fTimer = null;

  /* ---------------- loading data ---------------- */
  async function loadJSON(p) { const r = await fetch(p, { cache: 'no-store' }); if (!r.ok) throw new Error(p); return r.json(); }
  async function loadAll() { for (const t of ORDER) { try { ITEMS[t] = await loadJSON('date/itemi_' + t + '.json'); } catch (e) { ITEMS[t] = []; } } }

  /* ---------------- state and saving ---------------- */
  const key = who => 'incnav-lab-v1:' + who;
  function newState(who, wl) { return { adnotator: who, volum: wl, versiune: VERSION, ghid: GUIDE_VERSION, creat: new Date().toISOString(), raspunsuri: {} }; }
  function persist() {
    S.modificat = new Date().toISOString();
    try { localStorage.setItem(key(S.adnotator), JSON.stringify(S)); } catch (e) { /* storage unavailable: server saving and export remain */ }
    clearTimeout(saveTimer); setSave('saving…', '');
    saveTimer = setTimeout(async () => {
      try { const r = await fetch('/api/save', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ adnotator: S.adnotator, date: S }) });
        if (!r.ok) throw 0; const j = await r.json(); setSave('saved to ' + j.salvat + ' · ' + new Date().toLocaleTimeString('en-GB'), 'ok');
      } catch (e) { setSave('saved in the browser only (start run_annotation.sh for a local file; export from time to time)', 'err'); }
    }, 400);
  }
  function setSave(t, c) { const el = $('#saveState'); el.textContent = t; el.className = 'save ' + c; }
  async function login(who, wl) {
    let local = null; try { local = JSON.parse(localStorage.getItem(key(who)) || 'null'); } catch (e) {}
    let remote = null; try { const r = await fetch('/api/load?adnotator=' + encodeURIComponent(who)); if (r.ok) remote = await r.json(); } catch (e) {}
    const pick = [local, remote].filter(Boolean).sort((a, b) => Object.keys(b.raspunsuri || {}).length - Object.keys(a.raspunsuri || {}).length)[0];
    S = pick || newState(who, wl || 'recomandat');
    if (wl && !pick) S.volum = wl;
    $('#who').textContent = 'Annotator ' + who + ' · workload ' + wlName(S.volum);
    persist(); showTasks();
  }

  /* ---------------- item lists per task ---------------- */
  function listFor(t) {
    const W = WORKLOADS[S.volum], all = ITEMS[t] || [];
    const practice = W.practice ? all.filter(i => i.set === 'antrenament').slice(0, t === 'A' ? 4 : 3) : [];
    const calib = W.calib ? all.filter(i => i.set === 'calibrare').slice(0, 6) : [];
    const fin = all.filter(i => i.set === 'final' || i.set === 'evaluare-mixta').slice(0, W.n[t] || 0);
    const chal = W.chal ? all.filter(i => i.set === 'provocare') : [];
    if (!(W.n[t])) return [];
    return [...practice, ...calib, ...fin, ...chal];
  }
  const isPractice = i => i.set === 'antrenament';
  function taskDone(t) { const L = listFor(t).filter(i => !isPractice(i)); return L.length > 0 && L.every(i => S.raspunsuri[i.id] && (S.raspunsuri[i.id].blocat || S.raspunsuri[i.id].sarit)); }

  function showTasks() {
    $('#start').hidden = true; $('#item').hidden = true; $('#compare').hidden = true; $('#tasks').hidden = false;
    $('#taskList').innerHTML = ORDER.filter(t => listFor(t).length).map(t => {
      const L = listFor(t), done = L.filter(i => S.raspunsuri[i.id] && (S.raspunsuri[i.id].blocat || S.raspunsuri[i.id].sarit)).length;
      const mins = Math.round(L.length * TASKS[t].sec / 60), fin = taskDone(t);
      return `<div class="task ${fin ? 'done' : ''}" data-t="${t}"><b>${TASKS[t].t}</b><small>${L.length} items · ≈ ${mins} min · priority ${TASKS[t].prio}</small><div class="bar"><i style="width:${Math.round(100 * done / L.length)}%"></i></div><small>${done}/${L.length} done${fin ? ' · <a href="#" data-cmp="' + t + '">see the comparison</a>' : ''}</small><p class="note">${TASKS[t].why}</p></div>`;
    }).join('');
  }

  /* ---------------- criterion assessed and option explanations ---------------- */
  const CRIT_V = { cov: 'D1–D4 · population coverage', lic: 'D2 · reuse licence', sex: 'D4 · breakdown by sex', age: 'D4 · age in standard groups', cit: 'D4 · citizenship', loc: 'D4 · subnational location', dis: 'D4 · disability', lag: 'D3 · release lag', reg: 'D3 · release regularity' };
  function crit(i) {
    if (i.sarcina === 'V') return CRIT_V[i.id.split('-').pop()] || '';
    if ('KIOQXZM'.includes(i.sarcina) && i.criteriu) return L(i.criteriu);
    if (i.sarcina === 'E' || i.sarcina === 'P') return i.tip === 'statistica_canal' ? 'D1 and D2 · is the statistic published on this channel, and in what format?' : (i.componenta || '') + ' · ' + (i.element || '');
    return { A: 'NLP · extraction precision (is it a statistical claim?)', R: 'NLP · recall (which claims are on the page?)', B: 'Data Use · source attribution', U: 'Data Use · new documents, out of sample', C: 'NLP · correctness of the extracted values', D: 'D6 · comparability of two figures', G: 'data protection · screening (practice tables)', F: 'D7 · findability, user test' }[i.sarcina] || '';
  }
  const OPT_HELP = {
    '0 nepublicat': 'you cannot find the statistic on this channel (after a careful search)',
    '1 doar PDF sau pagină web': 'the figure exists, but only as text or a table in a PDF or on a page; it cannot be downloaded in a data format',
    '2 structurat, dar parțial': 'a data file (CSV, XLSX, API), but only for part of the population or of the period',
    '3 structurat și complet': 'a data file for the whole population of the statistic and for the reference period',
    'da (1)': 'the element exists and is correct for this statistic',
    'parțial (0,5)': 'it exists, but is incomplete (e.g. age groups that are not the Eurostat ones)',
    'nu (0)': 'the element is missing or wrong',
    'nu se aplică': 'the element makes no sense here (e.g. citizenship for stateless persons)',
    'necunoscut': 'you did not find enough evidence to decide; do not guess',
    'temporar inaccesibil': 'the source did not open (error, page down); note the time and the error',
    'da, licență deschisă declarată': 'the page or file names an open licence (CC BY, CC0, OGL)',
    'nu, nicio licență deschisă': 'no open licence is declared; a plain “Copyright” still means “no”',
    'toată populația statisticii': 'the file covers all the persons the statistic refers to (all citizenships, the whole territory)',
    'o parte din populație (de ex. doar o cetățenie)': 'the file covers only part (e.g. only Ukrainians), even if the title does not say so',
    'alt concept (de ex. flux în loc de stoc)': 'the file counts something other than the statistic requires (e.g. permits issued in the month instead of persons under protection)'
  };
  function optHelp(arr) {
    const rows = (arr || []).filter(o => OPT_HELP[o] || /zile|perioadele|niciuna|publicare/.test(o)).map(o => '<dt>' + esc(L(o)) + '</dt><dd>' + esc(OPT_HELP[o] || 'choose the range that matches the date found at the source') + '</dd>');
    return rows.length ? '<details class="opthelp" open><summary>What each option means</summary><dl>' + rows.join('') + '</dl></details>' : '';
  }
  /* ---------------- item rendering ---------------- */
  const KW = /azil|refugia|protec[țţt]i|apatri|ucrain|solicitan|str[ăa]in|migra|asylum|refugee|stateless|temporary protection|displaced|beneficiar/gi;
  function richText(s) {
    let h = esc(s).replace(/(\d{1,3}(?:[.,\s]\d{3})+|\d+(?:[.,]\d+)?)/g, '<span class="num" data-num="$1">$1</span>');
    return h.replace(KW, m => '<mark>' + m + '</mark>');
  }
  function srcLinks(i) {
    const a = [];
    if (i.fisier_local) a.push(`<a href="../${esc(i.fisier_local)}${i.pagina ? '#page=' + i.pagina : ''}" target="_blank" rel="noopener">${i.pagina ? 'open the local document, page ' + i.pagina : 'open the archived file'}</a>`);
    if (i.url_public) a.push(`<a href="${esc(i.url_public)}" target="_blank" rel="noopener">public source</a>`);
    if (i.url_canal) a.push(`<a href="${esc(i.url_canal)}" target="_blank" rel="noopener">open the channel</a>`);
    return a.join(' · ');
  }
  function evidence(i) {
    const pr = isPractice(i) ? '<span class="practice">PRACTICE · does not count</span>' : i.set === 'calibrare' ? '<span class="practice">CALIBRATION</span>' : '';
    if (i.sarcina === 'E') {
      return i.tip === 'statistica_canal'
        ? `<div class="meta">Statistic ${pr}</div><div class="txt"><b>${esc(i.statistica)}</b> · EGRISS population: ${esc(i.populatie_egriss)}</div><div class="meta">National channel: <b>${esc(i.canal)}</b> · archived evidence file: <code>${esc(i.fisier_dovada)}</code></div><div>${srcLinks(i)}</div>`
        : `<div class="meta">Component ${esc(i.componenta)} ${pr}</div><div class="txt"><b>${esc(i.element)}</b> for the core statistics on the national channel (IGI, data.gov.ro, INS)</div><div>${srcLinks(i)}</div>`;
    }
    if (i.sarcina === 'V') return `<div class="meta">${esc(L(i.tara))} · ${esc(i.statistica)} ${pr}</div><div class="txt"><b>${esc(i.element)}</b></div><div>${srcLinks(i)}</div>`;
    if ('KIOQXZM'.includes(i.sarcina)) return `<div class="meta">IncNav-X ${pr}</div><div class="txt"><b>${esc(i.element)}</b></div>${i.context ? '<div class="ctx">' + esc(i.context) + '</div>' : ''}<div>${srcLinks(i)}</div>`;
    if (i.sarcina === 'P') {
      return i.tip === 'statistica_canal'
        ? `<div class="meta">${esc(L(i.tara))} · statistic ${pr}</div><div class="txt"><b>${esc(i.statistica)}</b></div><div class="meta">National channel: <b>${esc(i.canal)}</b>${i.fisier_local ? ' · archived official file: <code>' + esc(i.fisier_local.split('/').slice(-1)[0]) + '</code>' : ' · no archived file: check the channel directly'}</div><div>${srcLinks(i)}</div>`
        : `<div class="meta">${esc(L(i.tara))} · component ${esc(i.componenta)} ${pr}</div><div class="txt"><b>${esc(i.element)}</b> for the core statistics on the national channels (${esc(i.canale)})</div><div>${srcLinks(i)}</div>`;
    }
    if (i.sarcina === 'D') return `<div class="meta">${esc(i.document)} · p. ${i.pagina} ${pr}</div><div class="txt"><b>Claim 1 (document):</b> ${richText(i.afirmatia_1)}</div><div class="txt"><b>Claim 2 (reference):</b> ${esc(i.afirmatia_2)}, year ${esc(i.an_1)}</div><div>${srcLinks(i)}</div>`;
    if (i.sarcina === 'G') return `<div class="meta">${esc(L(i.eticheta))} ${pr}</div><table class="g"><tr><th></th>${i.coloane.map(c => '<th>' + esc(c) + '</th>').join('')}${i.totaluri_rand_publicate ? '<th>Total</th>' : ''}</tr>${i.randuri.map((r, k) => '<tr><th>' + esc(r) + '</th>' + i.celule[k].map(c => '<td>' + esc(c) + '</td>').join('') + (i.totaluri_rand_publicate ? '<td><b>' + esc(i.totaluri_rand_publicate[k]) + '</b></td>' : '') + '</tr>').join('')}</table>`;
    if (i.sarcina === 'F') return `<div class="txt"><b>${esc(i.sarcina_utilizator)}</b> ${pr}</div><div class="meta">Small usability pilot: search like an ordinary user, without the project's links.</div>`;
    return `<div class="meta">${esc(i.document || '')} · ${esc(i.grup || '')} · p. ${esc(i.pagina || '?')} · language ${esc(i.limba || '?')} ${pr}</div><div class="ctx">${esc(i.context_inainte || '')}</div><div class="txt">${richText(i.text)}</div><div class="ctx">${esc(i.context_dupa || '')}</div><div>${srcLinks(i)}</div>`;
  }
  // stored value = original option (data-v / value); label = translation
  const opt = (k, arr) => `<div class="opts" data-opt="${k}">${arr.map((o, n) => `<button type="button" data-v="${esc(o)}">${n < 9 ? '<kbd>' + (n + 1) + '</kbd> ' : ''}${esc(L(o))}</button>`).join('')}</div>`;
  const sel = (k, arr) => `<select data-k="${k}"><option value=""></option>${arr.map(o => `<option value="${esc(o)}">${esc(L(o))}</option>`).join('')}</select>`;
  const inp = (k, ph) => `<input data-k="${k}" placeholder="${esc(ph || '')}">`;
  const CONCEPT = ['stoc (la o dată)', 'flux (într-o perioadă)', 'cumulat (de la o dată)', 'rată / procent', 'altul / neclar'];
  const POP = ['solicitanți de azil', 'refugiați / protecție internațională', 'beneficiari de protecție temporară', 'apatrizi', 'migranți / străini în general', 'cetățeni ucraineni (cetățenie, nu statut)', 'populație generală', 'altă populație', 'neclar'];
  function claimRow(n) { return `<div class="grid2 claim" data-claim="${n}"><label>value ${inp('valoare')}</label><label>year ${inp('an', 'e.g. 2025')}</label><label>period ${inp('perioada', 'e.g. Jan–Dec 2025, at 31.12')}</label><label>population ${sel('populatie', POP)}</label><label>geography ${inp('geografie', 'e.g. Romania, Galați')}</label><label>unit ${sel('unitate', ['persoane', 'cereri', 'decizii', 'permise', 'gospodării', 'procent', 'altă unitate'])}</label><label>concept ${sel('concept', CONCEPT)}</label><label>cited source ${inp('sursa', 'e.g. IGI, Eurostat, no source')}</label></div>`; }
  const DIM = { populatie: 'population', geografie: 'geography', perioada: 'period', unitate: 'unit', stoc_flux: 'stock / flow', definitie: 'definition', revizuire: 'revision' };
  function form(i) {
    switch (i.sarcina) {
      case 'A': return `<fieldset><legend>Is it a statistical claim about a relevant population?</legend>${opt('raspuns', ['Da', 'Nu', 'Nesigur'])}</fieldset>
        <fieldset data-if="raspuns=Nu"><legend>If not, why?</legend>${sel('motiv_nu', ['referință legală', 'responsabilitate administrativă', 'sumă de bani', 'țintă de politică fără date observate', 'dată calendaristică', 'alt număr (pagină, cod, telefon)', 'populație nerelevantă'])}</fieldset>
        <fieldset data-if="raspuns=Da"><legend>If yes</legend>${claimRow(0)}<label>is it clear enough? ${sel('claritate', ['clară', 'ambiguă'])}</label></fieldset>`;
      case 'B': case 'U': return `<fieldset><legend>Does the sentence say where the statistical information comes from?</legend>${opt('atribuire', ['Nicio sursă', 'Instituție menționată, sursa neclară', 'Publicație sau set de date identificabil', 'Sursă statistică exactă, verificabilă', 'Nesigur', 'Nu e o afirmație statistică'])}</fieldset>
        <fieldset><legend>Role of the institution mentioned</legend>${sel('rol', ['sursa datelor', 'instituție responsabilă', 'instituție care implementează', 'finanțator', 'autoritate legală', 'nicio instituție'])}</fieldset>
        <fieldset><legend>Purpose of the figure</legend>${sel('scop', ['descriere de context', 'identificarea unei probleme', 'justificarea unei măsuri', 'stabilirea unei ținte', 'monitorizare', 'evaluare', 'altul'])}</fieldset>`;
      case 'R':
      case 'C': return `<fieldset><legend>The statistical claims in the ${i.sarcina === 'R' ? 'page' : 'passage'}</legend><label class="inline"><input type="checkbox" data-k="niciuna"> the ${i.sarcina === 'R' ? 'page' : 'passage'} contains no statistical claim</label><div id="claims">${claimRow(0)}</div><button type="button" id="addClaim">+ one more claim</button></fieldset>`;
      case 'D': return `<fieldset><legend>Comparable on each dimension?</legend><div class="grid2">${['populatie', 'geografie', 'perioada', 'unitate', 'stoc_flux', 'definitie', 'revizuire'].map(k => `<label>${DIM[k]} ${sel(k, ['da', 'nu', 'neclar'])}</label>`).join('')}</div></fieldset>
        <fieldset><legend>Overall verdict</legend>${opt('verdict', ['Complet comparabile', 'Comparabile după o transformare documentată', 'Necomparabile', 'Dovezi insuficiente'])}</fieldset><label>reason ${inp('motiv', 'e.g. claim 1 covers only the accelerated procedure')}</label>`;
      case 'K':
      case 'I':
      case 'O':
      case 'Q':
      case 'X':
      case 'Z':
      case 'M':
      case 'V':
      case 'P':
      case 'E': return `<fieldset><legend>Your code</legend>${opt('cod', i.optiuni)}${optHelp(i.optiuni)}</fieldset><label>reason (required) ${inp('motiv', 'what you found at the source')}</label><label>exact link checked ${inp('link_verificat', 'https://…')}</label>`;
      case 'F': return `<fieldset><legend>Timer</legend><button type="button" id="fStart">Start</button> <button type="button" id="fStop">Stop</button> <b id="fClock">0:00</b></fieldset>
        <fieldset><legend>Result</legend>${opt('reusit', ['Am găsit', 'Am găsit parțial', 'Nu am găsit'])}<div class="grid2"><label>clicks ${inp('clicuri', 'number')}</label><label>search terms ${inp('termeni')}</label><label>source I reached ${inp('sursa', 'URL')}</label><label>did I interpret the figure correctly? ${sel('interpretare', ['da', 'nu', 'nesigur'])}</label><label>can it be downloaded? ${sel('descarcabil', ['da, prelucrabil', 'da, doar PDF', 'nu'])}</label></div></fieldset>`;
      case 'G': return `<fieldset><legend>What do you observe?</legend><div class="grid2">${[['celule_mici', 'visible small cells (1–4)'], ['suprimate', 'suppressed cells (*)'], ['rotunjite', 'rounded values'], ['risc_complementar', 'risk of complementary disclosure'], ['agregare_potrivita', 'suitable aggregation']].map(([k, l]) => `<label>${l} ${sel(k, ['da', 'nu', 'nesigur'])}</label>`).join('')}</div></fieldset>`;
    }
    return '';
  }
  function bindForm(i, ans, locked) {
    const f = $('#form');
    f.querySelectorAll('.opts').forEach(o => o.addEventListener('click', e => { const b = e.target.closest('button'); if (!b || locked) return; o.querySelectorAll('button').forEach(x => x.classList.toggle('sel', x === b)); o.dataset.val = b.dataset.v; cond(); }));
    $('#evidence').querySelectorAll('.num').forEach(n => n.addEventListener('click', () => { if (locked) return; const v = f.querySelector('[data-k=valoare]'); if (v) { v.value = n.dataset.num; } }));
    const add = $('#addClaim'); if (add) add.addEventListener('click', () => { const c = $('#claims'); c.insertAdjacentHTML('beforeend', claimRow(c.children.length)); });
    if (i.sarcina === 'F') {
      $('#fStart').addEventListener('click', () => { if (locked) return; f.dataset.t0 = Date.now(); clearInterval(fTimer); fTimer = setInterval(() => { const s = Math.round((Date.now() - f.dataset.t0) / 1000); $('#fClock').textContent = Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }, 500); });
      $('#fStop').addEventListener('click', () => { clearInterval(fTimer); if (f.dataset.t0) f.dataset.sec = Math.round((Date.now() - f.dataset.t0) / 1000); });
    }
    function cond() { f.querySelectorAll('[data-if]').forEach(fs => { const [k, v] = fs.dataset.if.split('='); const o = f.querySelector(`[data-opt=${k}]`); fs.hidden = !(o && o.dataset.val === v); }); }
    // reload an existing answer
    if (ans) {
      Object.entries(ans.v || {}).forEach(([k, v]) => { const o = f.querySelector(`[data-opt=${k}]`); if (o) { o.dataset.val = v; o.querySelectorAll('button').forEach(b => b.classList.toggle('sel', b.dataset.v === v)); } });
      if (ans.v && ans.v.afirmatii) { const c = $('#claims'); if (c) { c.innerHTML = ans.v.afirmatii.map((_, n) => claimRow(n)).join(''); } }
      f.querySelectorAll('[data-k]').forEach(el => { const cl = el.closest('[data-claim]'); let v; if (cl && ans.v && ans.v.afirmatii) v = (ans.v.afirmatii[+cl.dataset.claim] || {})[el.dataset.k]; else if (cl && ans.v) v = ans.v[el.dataset.k]; else v = ans.v ? ans.v[el.dataset.k] : undefined; if (el.type === 'checkbox') el.checked = !!v; else if (v != null) el.value = v; });
      $('#notes').value = ans.note || ''; $('#uncertain').checked = !!ans.nesigur; $('#flagGuide').checked = !!ans.ghid_neclar;
    }
    cond();
    if (locked) { f.querySelectorAll('input,select,button').forEach(el => el.disabled = true); f.classList.add('locked'); }
  }
  function collect(i) {
    const f = $('#form'), v = {};
    f.querySelectorAll('.opts').forEach(o => { if (o.dataset.val) v[o.dataset.opt] = o.dataset.val; });
    if (i.sarcina === 'C' || i.sarcina === 'R') { v.niciuna = !!(f.querySelector('[data-k=niciuna]') || {}).checked; v.afirmatii = [...f.querySelectorAll('[data-claim]')].map(c => { const o = {}; c.querySelectorAll('[data-k]').forEach(el => { if (el.value) o[el.dataset.k] = el.value.trim(); }); return o; }).filter(o => Object.keys(o).length); }
    else f.querySelectorAll('[data-k]').forEach(el => { if (el.type === 'checkbox') v[el.dataset.k] = el.checked; else if (el.value) v[el.dataset.k] = el.value.trim(); });
    if (i.sarcina === 'F' && f.dataset.sec) v.secunde = +f.dataset.sec;
    return v;
  }
  function mainAnswered(i, v) { const m = { A: 'raspuns', B: 'atribuire', U: 'atribuire', D: 'verdict', E: 'cod', F: 'reusit', K: 'cod', I: 'cod', O: 'cod', Q: 'cod', X: 'cod', Z: 'cod', M: 'cod' }[i.sarcina]; if (m) return !!v[m]; if (i.sarcina === 'C' || i.sarcina === 'R') return v.niciuna || (v.afirmatii || []).length > 0; if (i.sarcina === 'G') return ['celule_mici', 'suprimate', 'rotunjite'].every(k => v[k]); return true; }

  function openTask(t, startAt) {
    curTask = t; curList = listFor(t);
    curIdx = startAt != null ? startAt : Math.max(0, curList.findIndex(i => !S.raspunsuri[i.id] || !(S.raspunsuri[i.id].blocat || S.raspunsuri[i.id].sarit)));
    if (curIdx < 0) curIdx = 0;
    $('#tasks').hidden = true; $('#item').hidden = false; render();
  }
  function render() {
    const i = curList[curIdx]; if (!i) return showTasks();
    const ans = S.raspunsuri[i.id], locked = !!(ans && ans.blocat);
    $('#crumb').textContent = TASKS[curTask].t + ' · ' + (curIdx + 1) + ' / ' + curList.length;
    const done = curList.filter(x => S.raspunsuri[x.id] && (S.raspunsuri[x.id].blocat || S.raspunsuri[x.id].sarit)).length;
    $('#progBar').style.width = Math.round(100 * done / curList.length) + '%'; $('#progTxt').textContent = done + ' done · ' + (curList.length - done) + ' left · ≈ ' + Math.max(1, Math.round((curList.length - done) * (TASKS[curTask].sec || 30) / 60)) + ' min';
    $('#guide').innerHTML = TASKS[curTask].guide + (locked ? '<div class="lockmsg">Answer submitted and locked at ' + new Date(ans.t_trimis).toLocaleString('en-GB') + '.</div>' : '');
    $('#evidence').innerHTML = (crit(i) ? '<div class="crit">Assessed: <b>' + esc(crit(i)) + '</b></div>' : '') + evidence(i) + (i.pasaj ? '<blockquote class="pasaj">' + esc(i.pasaj) + '</blockquote>' : '');
    $('#form').innerHTML = form(i); delete $('#form').dataset.t0; delete $('#form').dataset.sec;
    $('#notes').value = ''; $('#uncertain').checked = false; $('#flagGuide').checked = false;
    bindForm(i, ans, locked);
    $('#submit').disabled = locked; $('#notes').disabled = locked; $('#uncertain').disabled = locked; $('#flagGuide').disabled = locked;
    i._t0 = Date.now(); window.scrollTo(0, 0);
  }
  function submit() {
    const i = curList[curIdx]; if (!i || (S.raspunsuri[i.id] && S.raspunsuri[i.id].blocat)) return next();
    const v = collect(i), unc = $('#uncertain').checked;
    if (!mainAnswered(i, v) && !unc) { alert('Choose the main answer or tick “unsure”.'); return; }
    if ((i.sarcina === 'E' || 'KIOQXZM'.includes(i.sarcina)) && !v.motiv) { alert('The reason is required for this task.'); return; }
    S.raspunsuri[i.id] = { sarcina: i.sarcina, set: i.set, v, nesigur: unc, ghid_neclar: $('#flagGuide').checked, note: $('#notes').value.trim(), blocat: true,
                           t_trimis: new Date().toISOString(), secunde_pe_item: Math.round((Date.now() - (i._t0 || Date.now())) / 1000), versiune_ghid: GUIDE_VERSION };
    persist();
    if (isPractice(i) && i.raspuns_exercitiu) alert('Practice item (does not count). The correct answer: ' + L(i.raspuns_exercitiu) + '.\n' + (i.explicatie_exercitiu || ''));
    next();
  }
  function skip() { const i = curList[curIdx]; if (!i) return; if (!(S.raspunsuri[i.id] && S.raspunsuri[i.id].blocat)) { S.raspunsuri[i.id] = { sarcina: i.sarcina, set: i.set, sarit: true, t_sarit: new Date().toISOString() }; persist(); } next(); }
  function next() { if (curIdx < curList.length - 1) { curIdx++; render(); } else showTasks(); }
  function prev() { if (curIdx > 0) { curIdx--; render(); } }
  // jump straight to the next unanswered item (after going back or checking), without stepping through the items already done
  function nextOpen() { const open = i => !(S.raspunsuri[i.id] && (S.raspunsuri[i.id].blocat || S.raspunsuri[i.id].sarit)); let j = curList.findIndex((i, k) => k > curIdx && open(i)); if (j < 0) j = curList.findIndex(open); if (j < 0) return showTasks(); curIdx = j; render(); }

  /* ---------------- comparison after locking ---------------- */
  async function compare(t) {
    if (!taskDone(t)) return;
    let ref = null; try { ref = await loadJSON('date/referinta_' + t + '.json'); } catch (e) {}
    const L = listFor(t).filter(i => !isPractice(i));
    let rows = '', diff = 0;
    for (const i of L) {
      const a = S.raspunsuri[i.id] || {}, r = ref ? ((ref.celule && ref.celule[i.id]) || (ref.elemente_cod && ref.elemente_cod[i.id]) || ref[i.id] || null) : null;
      let mine = a.sarit ? '(skipped)' : JSON.stringify(a.v || {}).slice(0, 140), theirs = r ? JSON.stringify(r).slice(0, 160) : '–';
      let isDiff = false;
      if (t === 'E' && r && a.v && a.v.cod) isDiff = r.nivel_echipa != null ? String(a.v.cod)[0] !== String(r.nivel_echipa) : a.v.cod !== r.cod_echipa;
      if ((t === 'V' || 'KIOQXZM'.includes(t)) && r && a.v && a.v.cod) isDiff = a.v.cod !== r.cod_ai;
      if (t === 'P' && r && a.v && a.v.cod) isDiff = r.nivel_ai != null ? String(a.v.cod)[0] !== String(r.nivel_ai) : a.v.cod !== r.cod_ai;
      if (t === 'A' && r && a.v) isDiff = (a.v.raspuns === 'Da') !== !!r.model_a_extras_afirmatie;
      if (t === 'U' && r && a.v && a.v.atribuire && a.v.atribuire !== 'Nesigur') { const hs = a.v.atribuire !== 'Nu e o afirmație statistică'; isDiff = hs !== !!r.regula_statistica || (hs && ['Publicație sau set de date identificabil', 'Sursă statistică exactă, verificabilă'].includes(a.v.atribuire) !== !!r.regula_atribuita); }
      if (isDiff) diff++;
      rows += `<tr><td>${esc(i.id)}</td><td>${esc(mine)}</td><td>${esc(theirs)}</td><td class="${isDiff ? 'diff' : ''}">${isDiff ? 'different' : ''}</td></tr>`;
    }
    $('#tasks').hidden = true; $('#compare').hidden = false;
    $('#compareBody').innerHTML = `<p>${ref ? 'Reference: ' + (t === 'E' ? 'the team coding' : t === 'P' || t === 'V' ? 'the AI-assisted coding (before adjudication)' : t === 'A' || t === 'R' ? 'the automatic extraction (nlp.py)' : t === 'U' ? 'the Data Use rule (data_use_rules.py)' : 'the automatic classification') : 'There is no automatic reference for this task; the result is compared only between annotators.'} · obvious differences: <b>${diff}</b>. The full statistics are computed with <code>calculeaza_validare.py</code>. Stored values are shown in their original (Romanian) form.</p><table class="cmp"><tr><th>item</th><th>your answer</th><th>reference</th><th></th></tr>${rows}</table>`;
  }

  /* ---------------- export / import ---------------- */
  function download(name, text, type) { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type })); a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000); }
  function exportJSON() { download(`adnotari_${S.adnotator}_${new Date().toISOString().slice(0, 10)}.json`, JSON.stringify(S, null, 1), 'application/json'); }
  function exportCSV() {
    const rows = [['adnotator', 'item', 'sarcina', 'set', 'camp', 'valoare', 'nesigur', 'blocat', 't_trimis', 'secunde', 'note']];
    Object.entries(S.raspunsuri).forEach(([id, a]) => { const flat = Object.entries(a.v || {}).flatMap(([k, v]) => Array.isArray(v) ? v.flatMap((o, n) => Object.entries(o).map(([kk, vv]) => [`${k}[${n}].${kk}`, vv])) : [[k, v]]); (flat.length ? flat : [['', a.sarit ? 'sărit' : '']]).forEach(([k, v]) => rows.push([S.adnotator, id, a.sarcina, a.set, k, v, a.nesigur, a.blocat, a.t_trimis, a.secunde_pe_item, a.note])); });
    download(`adnotari_${S.adnotator}.csv`, rows.map(r => r.map(x => '"' + String(x == null ? '' : x).replace(/"/g, '""') + '"').join(',')).join('\n'), 'text/csv');
  }
  function importJSON(file) {
    const fr = new FileReader(); fr.onload = () => { try { const o = JSON.parse(fr.result); if (o.adnotator !== S.adnotator) { alert('This file belongs to annotator ' + o.adnotator + '.'); return; }
      let n = 0; Object.entries(o.raspunsuri || {}).forEach(([id, a]) => { if (!(S.raspunsuri[id] && S.raspunsuri[id].blocat)) { S.raspunsuri[id] = a; n++; } }); persist(); showTasks(); alert('Imported ' + n + ' answers (those already locked were not touched).'); } catch (e) { alert('Invalid file.'); } }; fr.readAsText(file);
  }

  /* ---------------- events ---------------- */
  async function init() {
    await loadAll();
    $('#workloads').innerHTML = Object.entries(WORKLOADS).map(([k, w]) => `<button class="${k === 'esential' ? 'sel' : ''}" data-wl="${k}"><b>${w.t}</b><br><small>${w.d}</small></button>`).join('');
    let wl = 'esential';
    $('#workloads').addEventListener('click', e => { const b = e.target.closest('[data-wl]'); if (!b) return; wl = b.dataset.wl; $('#workloads').querySelectorAll('button').forEach(x => x.classList.toggle('sel', x === b)); });
    document.querySelectorAll('[data-who]').forEach(b => b.addEventListener('click', () => login(b.dataset.who, wl)));
    $('#otherGo').addEventListener('click', () => { const v = $('#otherWho').value.trim(); if (/^[A-Za-z0-9_-]{1,20}$/.test(v)) login(v, wl); });
    $('#taskList').addEventListener('click', e => { const c = e.target.closest('[data-cmp]'); if (c) { e.preventDefault(); compare(c.dataset.cmp); return; } const t = e.target.closest('[data-t]'); if (t) openTask(t.dataset.t); });
    $('#backTasks').addEventListener('click', showTasks); $('#compareBack').addEventListener('click', showTasks);
    $('#submit').addEventListener('click', submit); $('#skip').addEventListener('click', skip); if ($('#nextOpen')) $('#nextOpen').addEventListener('click', nextOpen); $('#prev').addEventListener('click', prev);
    $('#exportBtn').addEventListener('click', exportJSON); $('#exportCsv').addEventListener('click', exportCSV);
    $('#importFile').addEventListener('change', e => e.target.files[0] && importJSON(e.target.files[0]));
    $('#switchWho').addEventListener('click', () => { S = null; $('#tasks').hidden = true; $('#start').hidden = false; $('#who').textContent = ''; });
    document.addEventListener('keydown', e => {
      if ($('#item').hidden) return;
      const typing = /INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName);
      if (e.altKey && e.key === 'ArrowLeft') { e.preventDefault(); prev(); return; }
      if (e.altKey && e.key === 'ArrowRight') { e.preventDefault(); next(); return; }
      if (typing) { if (e.key === 'Enter' && document.activeElement.tagName === 'INPUT') { e.preventDefault(); submit(); } return; }
      if (e.key === 'Enter') { e.preventDefault(); submit(); }
      else if (e.key === 's' || e.key === 'S') skip();
      else if (e.key === 'n' || e.key === 'N') nextOpen();
      else if (e.key === 'u' || e.key === 'U') $('#uncertain').checked = !$('#uncertain').checked;
      else if (/^[1-9]$/.test(e.key)) { const o = $('#form .opts'); const b = o && o.querySelectorAll('button')[+e.key - 1]; if (b) b.click(); }
    });
    window.addEventListener('beforeunload', () => { if (S) try { localStorage.setItem(key(S.adnotator), JSON.stringify(S)); } catch (e) {} });
  }
  init();
})();
