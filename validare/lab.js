/* IncNav Human Validation Lab – logica interfeței (v1, 28.11.2026).
   Principii: fiecare adnotator lucrează orb (fără predicțiile modelului, fără codarea echipei, fără răspunsurile celuilalt);
   un răspuns trimis se blochează și nu mai poate fi modificat; comparația cu modelul/echipa apare doar după ce toată sarcina e blocată;
   salvarea se face automat în browser și, dacă rulează validare/server.py, în validare/adnotari/<adnotator>.json. */
(function () {
  'use strict';
  const VERSION = 'v1-2026-11-28', GUIDE_VERSION = 'ghid-v1';
  const $ = s => document.querySelector(s), esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  const TASKS = {
    E: { t: 'E · Codarea D1–D7', sec: 75, prio: 1, why: 'Arată dacă două persoane obțin aceleași coduri pentru componentele scorului. E cea mai importantă validare: fără ea, scorul de 49,8 se bazează pe o singură codare.',
         guide: 'Deschide sursa (linkul canalului) și decide <b>doar din ce găsești acolo</b>. Pentru o statistică pe un canal: 0 = nepublicat; 1 = doar PDF sau text pe o pagină; 2 = tabel structurat (CSV, XLSX, API) dar parțial (o subpopulație sau o perioadă); 3 = structurat și complet. Pentru un element (dezagregare, metadate, găsibilitate): da / parțial / nu. Dacă nu poți verifica, alege „necunoscut”; dacă pagina nu se deschide acum, „temporar inaccesibil”. <b>Scrie motivul</b>.' },
    A: { t: 'A · Afirmații statistice', sec: 20, prio: 2, why: 'Măsoară dacă extragerea automată de cifre (NLP) găsește afirmații reale despre populațiile vizate.',
         guide: 'Întrebarea: <b>este propoziția o afirmație statistică despre o populație relevantă</b> (refugiați, solicitanți de azil, beneficiari de protecție temporară, apatrizi, migranți, sau populația generală ca termen de comparație)? „Da” doar dacă e o cifră observată despre oameni sau fenomene (nu o lege, o sumă de bani, o țintă sau o dată). Dacă da, completează ce poți: valoarea (clic pe număr), unitatea, perioada, populația, geografia, conceptul.' },
    B: { t: 'B · Atribuirea sursei', sec: 30, prio: 3, why: 'Verifică indicatorul de utilizare a datelor (Data Use): documentele de politici spun de unde vin cifrele?',
         guide: 'Întrebarea: <b>spune propoziția de unde vine informația statistică</b>? Atenție: „Responsabil: IGI” sau „Finanțare: AMIF” nu sunt surse statistice, sunt roluri. Alege și <b>scopul</b> cifrei: descriere de context, identificarea unei probleme, justificarea unei măsuri, o țintă, monitorizare, evaluare.' },
    C: { t: 'C · Extragerea valorilor', sec: 55, prio: 4, why: 'Măsoară corectitudinea valorilor, anilor și populațiilor extrase, pe pasaje relevante.',
         guide: 'Pentru fiecare afirmație statistică din pasaj, completează un rând: valoarea exactă, anul și perioada de referință (nu anul documentului), populația, geografia, unitatea, conceptul (stoc, flux, cumulat) și sursa citată. Adaugă câte rânduri e nevoie. Dacă pasajul nu conține nicio afirmație statistică, bifează „niciuna”.' },
    D: { t: 'D · Comparabilitate', sec: 40, prio: 5, why: 'Verifică etapa de comparabilitate a auditului de coerență (D6): două cifre se pot compara numeric doar dacă măsoară același lucru.',
         guide: 'Compară afirmația din document cu referința Eurostat, <b>dimensiune cu dimensiune</b>: populație, geografie, perioadă, unitate, stoc sau flux, definiție, versiune (revizuiri). Abia apoi dă verdictul general. Nu evalua acum dacă cifrele se potrivesc.' },
    G: { t: 'G · Triere de confidențialitate', sec: 35, prio: 6, why: 'Testează dacă regula de triere a celulelor mici e aplicată la fel de oameni diferiți. Tabelele sunt SINTETICE.',
         guide: 'Tabelele sunt <b>generate</b>, nu date reale. Bifează ce observi: celule mici vizibile (1–4), celule suprimate (*), valori rotunjite, risc de dezvăluire complementară (o celulă suprimată se poate recalcula din total), agregare potrivită. Nu încerca să identifici persoane: e doar o triere.' },
    F: { t: 'F · Găsibilitate (pilot mic)', sec: 240, prio: 7, why: 'Dovadă directă, centrată pe utilizator, pentru D7. E un pilot mic: membrii echipei nu reprezintă toți utilizatorii.',
         guide: 'Apasă <b>Start</b>, caută informația cerută pe internet ca un utilizator obișnuit (orice motor de căutare), apoi <b>Stop</b>. Notează dacă ai reușit, câte clicuri, ce ai căutat, unde ai ajuns, dacă ai înțeles corect cifra și dacă se poate descărca.' }
  };
  const ORDER = ['E', 'A', 'B', 'C', 'D', 'G', 'F'];
  const WORKLOADS = {
    minim: { t: 'minim', d: '≈ 35–45 min: E (24 de celule statistică × canal) + A (20 de pasaje)', n: { E: 24, A: 20 }, practice: true, calib: false, chal: false },
    recomandat: { t: 'recomandat', d: '≈ 80–95 min: E complet (42), A 30, B 15, C 8, D 10, G 6', n: { E: 42, A: 30, B: 15, C: 8, D: 10, G: 6 }, practice: true, calib: true, chal: false },
    extins: { t: 'extins', d: '≈ 3 ore: toate itemii, inclusiv setul de provocare și F (6 căutări)', n: { E: 999, A: 999, B: 999, C: 999, D: 999, G: 999, F: 999 }, practice: true, calib: true, chal: true }
  };
  const ITEMS = {}, REF = {};
  let S = null, curTask = null, curList = [], curIdx = 0, saveTimer = null, fTimer = null;

  /* ---------------- încărcare date ---------------- */
  async function loadJSON(p) { const r = await fetch(p, { cache: 'no-store' }); if (!r.ok) throw new Error(p); return r.json(); }
  async function loadAll() { for (const t of ORDER) { try { ITEMS[t] = await loadJSON('date/itemi_' + t + '.json'); } catch (e) { ITEMS[t] = []; } } }

  /* ---------------- stare și salvare ---------------- */
  const key = who => 'incnav-lab-v1:' + who;
  function newState(who, wl) { return { adnotator: who, volum: wl, versiune: VERSION, ghid: GUIDE_VERSION, creat: new Date().toISOString(), raspunsuri: {} }; }
  function persist() {
    S.modificat = new Date().toISOString();
    try { localStorage.setItem(key(S.adnotator), JSON.stringify(S)); } catch (e) { /* stocare indisponibilă: rămâne salvarea pe server și exportul */ }
    clearTimeout(saveTimer); setSave('se salvează…', '');
    saveTimer = setTimeout(async () => {
      try { const r = await fetch('/api/save', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ adnotator: S.adnotator, date: S }) });
        if (!r.ok) throw 0; const j = await r.json(); setSave('salvat în ' + j.salvat + ' · ' + new Date().toLocaleTimeString('ro-RO'), 'ok');
      } catch (e) { setSave('salvat doar în browser (pornește run_annotation.sh pentru fișier local; exportă din când în când)', 'err'); }
    }, 400);
  }
  function setSave(t, c) { const el = $('#saveState'); el.textContent = t; el.className = 'save ' + c; }
  async function login(who, wl) {
    let local = null; try { local = JSON.parse(localStorage.getItem(key(who)) || 'null'); } catch (e) {}
    let remote = null; try { const r = await fetch('/api/load?adnotator=' + encodeURIComponent(who)); if (r.ok) remote = await r.json(); } catch (e) {}
    const pick = [local, remote].filter(Boolean).sort((a, b) => Object.keys(b.raspunsuri || {}).length - Object.keys(a.raspunsuri || {}).length)[0];
    S = pick || newState(who, wl || 'recomandat');
    if (wl && !pick) S.volum = wl;
    $('#who').textContent = 'Adnotator ' + who + ' · volum ' + S.volum;
    persist(); showTasks();
  }

  /* ---------------- liste de itemi pe sarcină ---------------- */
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
      return `<div class="task ${fin ? 'done' : ''}" data-t="${t}"><b>${TASKS[t].t}</b><small>${L.length} itemi · ≈ ${mins} min · prioritate ${TASKS[t].prio}</small><div class="bar"><i style="width:${Math.round(100 * done / L.length)}%"></i></div><small>${done}/${L.length} făcute${fin ? ' · <a href="#" data-cmp="' + t + '">vezi comparația</a>' : ''}</small><p class="note">${TASKS[t].why}</p></div>`;
    }).join('');
  }

  /* ---------------- randare item ---------------- */
  const KW = /azil|refugia|protec[țţt]i|apatri|ucrain|solicitan|str[ăa]in|migra|asylum|refugee|stateless|temporary protection|displaced|beneficiar/gi;
  function richText(s) {
    let h = esc(s).replace(/(\d{1,3}(?:[.,\s]\d{3})+|\d+(?:[.,]\d+)?)/g, '<span class="num" data-num="$1">$1</span>');
    return h.replace(KW, m => '<mark>' + m + '</mark>');
  }
  function srcLinks(i) {
    const a = [];
    if (i.fisier_local) a.push(`<a href="../${esc(i.fisier_local)}#page=${i.pagina || 1}" target="_blank" rel="noopener">deschide documentul local (p. ${i.pagina || '?'})</a>`);
    if (i.url_public) a.push(`<a href="${esc(i.url_public)}" target="_blank" rel="noopener">sursa publică</a>`);
    if (i.url_canal) a.push(`<a href="${esc(i.url_canal)}" target="_blank" rel="noopener">deschide canalul</a>`);
    return a.join(' · ');
  }
  function evidence(i) {
    const pr = isPractice(i) ? '<span class="practice">EXERCIȚIU · nu se numără</span>' : i.set === 'calibrare' ? '<span class="practice">CALIBRARE</span>' : '';
    if (i.sarcina === 'E') {
      return i.tip === 'statistica_canal'
        ? `<div class="meta">Statistica ${pr}</div><div class="txt"><b>${esc(i.statistica)}</b> · populația EGRISS: ${esc(i.populatie_egriss)}</div><div class="meta">Canal național: <b>${esc(i.canal)}</b> · fișier de dovadă arhivat: <code>${esc(i.fisier_dovada)}</code></div><div>${srcLinks(i)}</div>`
        : `<div class="meta">Componenta ${esc(i.componenta)} ${pr}</div><div class="txt"><b>${esc(i.element)}</b> pentru statisticile de bază pe canalul național (IGI, data.gov.ro, INS)</div><div>${srcLinks(i)}</div>`;
    }
    if (i.sarcina === 'D') return `<div class="meta">${esc(i.document)} · p. ${i.pagina} ${pr}</div><div class="txt"><b>Afirmația 1 (document):</b> ${richText(i.afirmatia_1)}</div><div class="txt"><b>Afirmația 2 (referință):</b> ${esc(i.afirmatia_2)}, anul ${esc(i.an_1)}</div><div>${srcLinks(i)}</div>`;
    if (i.sarcina === 'G') return `<div class="meta">${esc(i.eticheta)} ${pr}</div><table class="g"><tr><th></th>${i.coloane.map(c => '<th>' + esc(c) + '</th>').join('')}${i.totaluri_rand_publicate ? '<th>Total</th>' : ''}</tr>${i.randuri.map((r, k) => '<tr><th>' + esc(r) + '</th>' + i.celule[k].map(c => '<td>' + esc(c) + '</td>').join('') + (i.totaluri_rand_publicate ? '<td><b>' + esc(i.totaluri_rand_publicate[k]) + '</b></td>' : '') + '</tr>').join('')}</table>`;
    if (i.sarcina === 'F') return `<div class="txt"><b>${esc(i.sarcina_utilizator)}</b> ${pr}</div><div class="meta">Pilot mic de utilizabilitate: caută ca un utilizator obișnuit, fără linkurile din proiect.</div>`;
    return `<div class="meta">${esc(i.document || '')} · ${esc(i.grup || '')} · p. ${esc(i.pagina || '?')} · limba ${esc(i.limba || '?')} ${pr}</div><div class="ctx">${esc(i.context_inainte || '')}</div><div class="txt">${richText(i.text)}</div><div class="ctx">${esc(i.context_dupa || '')}</div><div>${srcLinks(i)}</div>`;
  }
  const opt = (k, arr) => `<div class="opts" data-opt="${k}">${arr.map((o, n) => `<button type="button" data-v="${esc(o)}">${n < 9 ? '<kbd>' + (n + 1) + '</kbd> ' : ''}${esc(o)}</button>`).join('')}</div>`;
  const sel = (k, arr) => `<select data-k="${k}"><option value=""></option>${arr.map(o => `<option>${esc(o)}</option>`).join('')}</select>`;
  const inp = (k, ph) => `<input data-k="${k}" placeholder="${esc(ph || '')}">`;
  const CONCEPT = ['stoc (la o dată)', 'flux (într-o perioadă)', 'cumulat (de la o dată)', 'rată / procent', 'altul / neclar'];
  const POP = ['solicitanți de azil', 'refugiați / protecție internațională', 'beneficiari de protecție temporară', 'apatrizi', 'migranți / străini în general', 'cetățeni ucraineni (cetățenie, nu statut)', 'populație generală', 'altă populație', 'neclar'];
  function claimRow(n) { return `<div class="grid2 claim" data-claim="${n}"><label>valoare ${inp('valoare')}</label><label>an ${inp('an', 'ex. 2025')}</label><label>perioada ${inp('perioada', 'ex. ian.–dec. 2025, la 31.12')}</label><label>populația ${sel('populatie', POP)}</label><label>geografia ${inp('geografie', 'ex. România, Galați')}</label><label>unitatea ${sel('unitate', ['persoane', 'cereri', 'decizii', 'permise', 'gospodării', 'procent', 'altă unitate'])}</label><label>conceptul ${sel('concept', CONCEPT)}</label><label>sursa citată ${inp('sursa', 'ex. IGI, Eurostat, nicio sursă')}</label></div>`; }
  function form(i) {
    switch (i.sarcina) {
      case 'A': return `<fieldset><legend>Este o afirmație statistică despre o populație relevantă?</legend>${opt('raspuns', ['Da', 'Nu', 'Nesigur'])}</fieldset>
        <fieldset data-if="raspuns=Nu"><legend>Dacă nu, de ce?</legend>${sel('motiv_nu', ['referință legală', 'responsabilitate administrativă', 'sumă de bani', 'țintă de politică fără date observate', 'dată calendaristică', 'alt număr (pagină, cod, telefon)', 'populație nerelevantă'])}</fieldset>
        <fieldset data-if="raspuns=Da"><legend>Dacă da</legend>${claimRow(0)}<label>e suficient de clară? ${sel('claritate', ['clară', 'ambiguă'])}</label></fieldset>`;
      case 'B': return `<fieldset><legend>Spune propoziția de unde vine informația statistică?</legend>${opt('atribuire', ['Nicio sursă', 'Instituție menționată, sursa neclară', 'Publicație sau set de date identificabil', 'Sursă statistică exactă, verificabilă', 'Nesigur', 'Nu e o afirmație statistică'])}</fieldset>
        <fieldset><legend>Rolul instituției menționate</legend>${sel('rol', ['sursa datelor', 'instituție responsabilă', 'instituție care implementează', 'finanțator', 'autoritate legală', 'nicio instituție'])}</fieldset>
        <fieldset><legend>Scopul cifrei</legend>${sel('scop', ['descriere de context', 'identificarea unei probleme', 'justificarea unei măsuri', 'stabilirea unei ținte', 'monitorizare', 'evaluare', 'altul'])}</fieldset>`;
      case 'C': return `<fieldset><legend>Afirmațiile statistice din pasaj</legend><label class="inline"><input type="checkbox" data-k="niciuna"> pasajul nu conține nicio afirmație statistică</label><div id="claims">${claimRow(0)}</div><button type="button" id="addClaim">+ încă o afirmație</button></fieldset>`;
      case 'D': return `<fieldset><legend>Comparabil pe fiecare dimensiune?</legend><div class="grid2">${['populatie', 'geografie', 'perioada', 'unitate', 'stoc_flux', 'definitie', 'revizuire'].map(k => `<label>${k.replace('_', ' / ')} ${sel(k, ['da', 'nu', 'neclar'])}</label>`).join('')}</div></fieldset>
        <fieldset><legend>Verdict general</legend>${opt('verdict', ['Complet comparabile', 'Comparabile după o transformare documentată', 'Necomparabile', 'Dovezi insuficiente'])}</fieldset><label>motivul ${inp('motiv', 'ex. afirmația 1 e doar procedura accelerată')}</label>`;
      case 'E': return `<fieldset><legend>Codul tău</legend>${opt('cod', i.optiuni)}</fieldset><label>motivul (obligatoriu) ${inp('motiv', 'ce ai găsit la sursă')}</label><label>linkul exact verificat ${inp('link_verificat', 'https://…')}</label>`;
      case 'F': return `<fieldset><legend>Cronometru</legend><button type="button" id="fStart">Start</button> <button type="button" id="fStop">Stop</button> <b id="fClock">0:00</b></fieldset>
        <fieldset><legend>Rezultat</legend>${opt('reusit', ['Am găsit', 'Am găsit parțial', 'Nu am găsit'])}<div class="grid2"><label>clicuri ${inp('clicuri', 'număr')}</label><label>termeni căutați ${inp('termeni')}</label><label>sursa la care am ajuns ${inp('sursa', 'URL')}</label><label>am interpretat corect cifra? ${sel('interpretare', ['da', 'nu', 'nesigur'])}</label><label>se poate descărca? ${sel('descarcabil', ['da, prelucrabil', 'da, doar PDF', 'nu'])}</label></div></fieldset>`;
      case 'G': return `<fieldset><legend>Ce observi?</legend><div class="grid2">${[['celule_mici', 'celule mici vizibile (1–4)'], ['suprimate', 'celule suprimate (*)'], ['rotunjite', 'valori rotunjite'], ['risc_complementar', 'risc de dezvăluire complementară'], ['agregare_potrivita', 'agregare potrivită']].map(([k, l]) => `<label>${l} ${sel(k, ['da', 'nu', 'nesigur'])}</label>`).join('')}</div></fieldset>`;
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
    // reîncărcare răspuns existent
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
    if (i.sarcina === 'C') { v.niciuna = !!(f.querySelector('[data-k=niciuna]') || {}).checked; v.afirmatii = [...f.querySelectorAll('[data-claim]')].map(c => { const o = {}; c.querySelectorAll('[data-k]').forEach(el => { if (el.value) o[el.dataset.k] = el.value.trim(); }); return o; }).filter(o => Object.keys(o).length); }
    else f.querySelectorAll('[data-k]').forEach(el => { if (el.type === 'checkbox') v[el.dataset.k] = el.checked; else if (el.value) v[el.dataset.k] = el.value.trim(); });
    if (i.sarcina === 'F' && f.dataset.sec) v.secunde = +f.dataset.sec;
    return v;
  }
  function mainAnswered(i, v) { const m = { A: 'raspuns', B: 'atribuire', D: 'verdict', E: 'cod', F: 'reusit' }[i.sarcina]; if (m) return !!v[m]; if (i.sarcina === 'C') return v.niciuna || (v.afirmatii || []).length > 0; if (i.sarcina === 'G') return ['celule_mici', 'suprimate', 'rotunjite'].every(k => v[k]); return true; }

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
    $('#progBar').style.width = Math.round(100 * done / curList.length) + '%'; $('#progTxt').textContent = done + ' făcute';
    $('#guide').innerHTML = TASKS[curTask].guide + (locked ? '<div class="lockmsg">Răspuns trimis și blocat la ' + new Date(ans.t_trimis).toLocaleString('ro-RO') + '.</div>' : '');
    $('#evidence').innerHTML = evidence(i);
    $('#form').innerHTML = form(i); delete $('#form').dataset.t0; delete $('#form').dataset.sec;
    $('#notes').value = ''; $('#uncertain').checked = false; $('#flagGuide').checked = false;
    bindForm(i, ans, locked);
    $('#submit').disabled = locked; $('#notes').disabled = locked; $('#uncertain').disabled = locked; $('#flagGuide').disabled = locked;
    i._t0 = Date.now(); window.scrollTo(0, 0);
  }
  function submit() {
    const i = curList[curIdx]; if (!i || (S.raspunsuri[i.id] && S.raspunsuri[i.id].blocat)) return next();
    const v = collect(i), unc = $('#uncertain').checked;
    if (!mainAnswered(i, v) && !unc) { alert('Alege răspunsul principal sau bifează „nesigur”.'); return; }
    if (i.sarcina === 'E' && !v.motiv) { alert('La codarea D1–D7, motivul e obligatoriu.'); return; }
    S.raspunsuri[i.id] = { sarcina: i.sarcina, set: i.set, v, nesigur: unc, ghid_neclar: $('#flagGuide').checked, note: $('#notes').value.trim(), blocat: true,
                           t_trimis: new Date().toISOString(), secunde_pe_item: Math.round((Date.now() - (i._t0 || Date.now())) / 1000), versiune_ghid: GUIDE_VERSION };
    persist(); next();
  }
  function skip() { const i = curList[curIdx]; if (!i) return; if (!(S.raspunsuri[i.id] && S.raspunsuri[i.id].blocat)) { S.raspunsuri[i.id] = { sarcina: i.sarcina, set: i.set, sarit: true, t_sarit: new Date().toISOString() }; persist(); } next(); }
  function next() { if (curIdx < curList.length - 1) { curIdx++; render(); } else showTasks(); }
  function prev() { if (curIdx > 0) { curIdx--; render(); } }

  /* ---------------- comparație după blocare ---------------- */
  async function compare(t) {
    if (!taskDone(t)) return;
    let ref = null; try { ref = await loadJSON('date/referinta_' + t + '.json'); } catch (e) {}
    const L = listFor(t).filter(i => !isPractice(i));
    let rows = '', diff = 0;
    for (const i of L) {
      const a = S.raspunsuri[i.id] || {}, r = ref ? (ref.celule ? ref.celule[i.id] : ref[i.id]) : null;
      let mine = a.sarit ? '(sărit)' : JSON.stringify(a.v || {}).slice(0, 140), theirs = r ? JSON.stringify(r).slice(0, 160) : '–';
      let isDiff = false;
      if (t === 'E' && r && a.v && a.v.cod) isDiff = String(a.v.cod)[0] !== String(r.nivel_echipa);
      if (t === 'A' && r && a.v) isDiff = (a.v.raspuns === 'Da') !== !!r.model_a_extras_afirmatie;
      if (isDiff) diff++;
      rows += `<tr><td>${esc(i.id)}</td><td>${esc(mine)}</td><td>${esc(theirs)}</td><td class="${isDiff ? 'diff' : ''}">${isDiff ? 'diferit' : ''}</td></tr>`;
    }
    $('#tasks').hidden = true; $('#compare').hidden = false;
    $('#compareBody').innerHTML = `<p>${ref ? 'Referința: ' + (t === 'E' ? 'codarea echipei' : t === 'A' ? 'extragerea automată (nlp.py)' : 'clasificarea automată') : 'Nu există referință automată pentru această sarcină; rezultatul se compară doar între adnotatori.'} · diferențe evidente: <b>${diff}</b>. Statisticile complete se calculează cu <code>calculeaza_validare.py</code>.</p><table class="cmp"><tr><th>item</th><th>răspunsul tău</th><th>referința</th><th></th></tr>${rows}</table>`;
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
    const fr = new FileReader(); fr.onload = () => { try { const o = JSON.parse(fr.result); if (o.adnotator !== S.adnotator) { alert('Fișierul e al adnotatorului ' + o.adnotator + '.'); return; }
      let n = 0; Object.entries(o.raspunsuri || {}).forEach(([id, a]) => { if (!(S.raspunsuri[id] && S.raspunsuri[id].blocat)) { S.raspunsuri[id] = a; n++; } }); persist(); showTasks(); alert('Importate ' + n + ' răspunsuri (cele deja blocate nu au fost atinse).'); } catch (e) { alert('Fișier invalid.'); } }; fr.readAsText(file);
  }

  /* ---------------- evenimente ---------------- */
  async function init() {
    await loadAll();
    $('#workloads').innerHTML = Object.entries(WORKLOADS).map(([k, w]) => `<button class="${k === 'recomandat' ? 'sel' : ''}" data-wl="${k}"><b>${w.t}</b><br><small>${w.d}</small></button>`).join('');
    let wl = 'recomandat';
    $('#workloads').addEventListener('click', e => { const b = e.target.closest('[data-wl]'); if (!b) return; wl = b.dataset.wl; $('#workloads').querySelectorAll('button').forEach(x => x.classList.toggle('sel', x === b)); });
    document.querySelectorAll('[data-who]').forEach(b => b.addEventListener('click', () => login(b.dataset.who, wl)));
    $('#otherGo').addEventListener('click', () => { const v = $('#otherWho').value.trim(); if (/^[A-Za-z0-9_-]{1,20}$/.test(v)) login(v, wl); });
    $('#taskList').addEventListener('click', e => { const c = e.target.closest('[data-cmp]'); if (c) { e.preventDefault(); compare(c.dataset.cmp); return; } const t = e.target.closest('[data-t]'); if (t) openTask(t.dataset.t); });
    $('#backTasks').addEventListener('click', showTasks); $('#compareBack').addEventListener('click', showTasks);
    $('#submit').addEventListener('click', submit); $('#skip').addEventListener('click', skip); $('#prev').addEventListener('click', prev);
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
      else if (e.key === 'u' || e.key === 'U') $('#uncertain').checked = !$('#uncertain').checked;
      else if (/^[1-9]$/.test(e.key)) { const o = $('#form .opts'); const b = o && o.querySelectorAll('button')[+e.key - 1]; if (b) b.click(); }
    });
    window.addEventListener('beforeunload', () => { if (S) try { localStorage.setItem(key(S.adnotator), JSON.stringify(S)); } catch (e) {} });
  }
  init();
})();
