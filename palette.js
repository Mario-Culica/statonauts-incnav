/* Statonauts · quick search across the site (Ctrl+K or ⌘K, or "/"): pages, key figures and tools, in EN / RO / UA. */
(function () {
  'use strict';
  var LG = window.STA_LANG || localStorage.getItem('sta-lang') || 'en';
  var base = (document.currentScript && document.currentScript.src) ? document.currentScript.src.replace(/palette\.js.*$/, '') : '';
  var T = {
    en: { ph: 'Go to a page, a figure or a tool…', hint: 'Ctrl K', empty: 'Nothing found', page: 'Page', fig: 'Figure', tool: 'Tool' },
    ro: { ph: 'Mergi la o pagină, o cifră sau un instrument…', hint: 'Ctrl K', empty: 'Nimic găsit', page: 'Pagină', fig: 'Cifră', tool: 'Instrument' },
    uk: { ph: 'Перейти до сторінки, цифри чи інструменту…', hint: 'Ctrl K', empty: 'Нічого не знайдено', page: 'Сторінка', fig: 'Цифра', tool: 'Інструмент' }
  }[LG] || null;
  var U = T;
  var PAGES = [
    ['index.html', 'Home', 'Acasă', 'Головна', 'start overview score'],
    ['cifre.html', 'Key figures', 'Cifre-cheie', 'Ключові цифри', 'numbers asylum refugees stateless temporary protection'],
    ['laborator.html', 'Statonauts Lab: the score, the 3 indicators, the simulator', 'Laboratorul: scorul, cei 3 indicatori, simulatorul', 'Лабораторія: оцінка, 3 індикатори, симулятор', 'score indicators simulator weights'],
    ['laborator.html#instrumente', 'Move the indicator weights', 'Mută ponderile indicatorilor', 'Змінити ваги індикаторів', 'weights sliders uncertainty sobol'],
    ['laborator.html#instrumente', 'Is there newer data? Live Eurostat check', 'Există date mai noi? Verificare live Eurostat', 'Чи є новіші дані? Перевірка Eurostat', 'live eurostat fresh update'],
    ['evaluare.html', 'Score a country', 'Evaluează o țară', 'Оцінити країну', 'coding sheet csv replicate new country'],
    ['fisa.html?tara=RO', 'Printable country sheet: Romania', 'Fișă de țară de printat: România', 'Картка країни для друку: Румунія', 'print pdf romania'],
    ['fisa.html?tara=BG', 'Printable country sheet: Bulgaria', 'Fișă de țară de printat: Bulgaria', 'Картка країни для друку: Болгарія', 'print pdf bulgaria'],
    ['fisa.html?tara=PL', 'Printable country sheet: Poland', 'Fișă de țară de printat: Polonia', 'Картка країни для друку: Польща', 'print pdf poland'],
    ['explorator.html', 'Explorer: maps, channels, 31 countries', 'Explorator: hărți, canale, 31 de țări', 'Оглядач: карти, канали, 31 країна', 'map counties europe channel'],
    ['analiza.html', 'Full analysis: tests, EDA, ML, NLP', 'Analiza completă: teste, EDA, ML, NLP', 'Повний аналіз: тести, EDA, ML, NLP', 'statistics tests holm charts'],
    ['politici.html', 'Proposals: who acts, what changes', 'Propuneri: cine acționează, ce se schimbă', 'Пропозиції: хто діє, що змінюється', 'recommendations shapley policy'],
    ['observator.html', 'Daily observatory and RSS', 'Observatorul zilnic și RSS', 'Щоденна обсерваторія та RSS', 'monitor changes rss daily'],
    ['metodologie.html', 'Methodology', 'Metodologie', 'Методологія', 'definitions formulas rules'],
    ['surse.html', 'Evidence library (333 sources)', 'Biblioteca de dovezi (333 de surse)', 'Бібліотека доказів (333 джерела)', 'sources evidence register'],
    ['reproducere.html', 'Reproduce the results in the browser', 'Reprodu rezultatele în browser', 'Відтворити результати в браузері', 'reproduce check sha'],
    ['juriu.html', 'For the jury', 'Pentru juriu', 'Для журі', 'jury scoring criteria'],
    ['pilot.html', 'International pilot: Bulgaria and Poland', 'Pilotul internațional: Bulgaria și Polonia', 'Міжнародний пілот: Болгарія та Польща', 'bulgaria poland compare'],
    ['incnavx.html', 'IncNav-X research prototype', 'Prototipul de cercetare IncNav-X', 'Дослідницький прототип IncNav-X', 'knowledge graph twin invisibility'],
    ['ua.html', 'Findings in Ukrainian and English', 'Constatările în ucraineană și engleză', 'Висновки українською та англійською', 'ukrainian'],
    ['validare/', 'Human Validation Lab', 'Laboratorul de validare umană', 'Лабораторія перевірки людьми', 'annotation kappa coder']
  ];
  var idx = { en: 1, ro: 2, uk: 3 }[LG] || 1;
  var items = PAGES.map(function (p) { return { href: base + p[0], label: p[idx], kind: p[0].indexOf('#') > 0 || /fisa|evaluare/.test(p[0]) ? U.tool : U.page, text: (p[1] + ' ' + p[2] + ' ' + p[3] + ' ' + p[4]).toLowerCase() }; });
  fetch(base + 'data/cifre.json').then(function (r) { return r.json(); }).then(function (D) {
    D.figures.forEach(function (f) { var tt = (f.i18n && f.i18n[LG] && f.i18n[LG].title) || f.title; items.push({ href: base + 'cifre.html#' + f.id, label: tt + ' · ' + Number(f.value).toLocaleString(), kind: U.fig, text: (tt + ' ' + f.title + ' ' + f.question).toLowerCase() }); });
  }).catch(function () {});
  var norm = function (s) { return String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); };
  var box, input, list, sel = 0, shown = [];
  function build() {
    box = document.createElement('div'); box.className = 'pal'; box.hidden = true; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', U.ph);
    box.innerHTML = '<div class="pal-in"><input type="search" aria-label="' + U.ph + '" placeholder="' + U.ph + '"><ul role="listbox"></ul></div>';
    document.body.appendChild(box); input = box.querySelector('input'); list = box.querySelector('ul');
    var st = document.createElement('style');
    st.textContent = '.pal{position:fixed;inset:0;background:rgba(16,36,42,.45);z-index:200;display:flex;justify-content:center;align-items:flex-start;padding-top:12vh}.pal[hidden]{display:none}.pal-in{width:min(620px,92vw);background:#fff;border-radius:14px;box-shadow:0 20px 60px rgba(0,0,0,.25);overflow:hidden}.pal-in input{width:100%;border:0;border-bottom:1px solid #d3dee1;padding:16px 18px;font-size:16px;outline:none}.pal-in ul{list-style:none;margin:0;padding:6px;max-height:55vh;overflow:auto}.pal-in li{display:flex;justify-content:space-between;gap:10px;padding:9px 12px;border-radius:8px;cursor:pointer;font-size:14px}.pal-in li[aria-selected="true"]{background:#e6f4ec}.pal-in li small{color:#4f656c;white-space:nowrap}.pal-btn{border:1px solid var(--line,#d3dee1);background:#fff;border-radius:99px;padding:6px 10px;font:600 11.5px inherit;color:#4f656c;cursor:pointer;flex-shrink:0}@media (max-width:760px),(pointer:coarse){.pal-k{display:none}}';
    document.head.appendChild(st);
    input.addEventListener('input', render);
    input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { sel = Math.min(sel + 1, shown.length - 1); paint(); e.preventDefault(); }
      else if (e.key === 'ArrowUp') { sel = Math.max(sel - 1, 0); paint(); e.preventDefault(); }
      else if (e.key === 'Enter' && shown[sel]) { location.href = shown[sel].href; close(); }
      else if (e.key === 'Escape') close();
    });
    box.addEventListener('click', function (e) { if (e.target === box) close(); var li = e.target.closest('li[data-i]'); if (li) { location.href = shown[+li.dataset.i].href; close(); } });
    var host = document.querySelector('.sta-tools') || document.querySelector('.site-header');
    if (host) { var b = document.createElement('button'); b.type = 'button'; b.className = 'pal-btn'; b.title = U.ph; b.setAttribute('aria-label', U.ph); b.innerHTML = '⌕<span class="pal-k"> ' + U.hint + '</span>'; b.addEventListener('click', open); host.appendChild(b); }
  }
  function render() {
    var q = norm(input.value.trim());
    shown = items.filter(function (it) { return !q || q.split(/\s+/).every(function (w) { return norm(it.text + ' ' + it.label).indexOf(w) >= 0; }); }).slice(0, 12);
    sel = 0;
    list.innerHTML = shown.length ? shown.map(function (it, i) { return '<li role="option" data-i="' + i + '"><span>' + it.label.replace(/[<>&]/g, '') + '</span><small>' + it.kind + '</small></li>'; }).join('') : '<li>' + U.empty + '</li>';
    paint();
  }
  function paint() { list.querySelectorAll('li[data-i]').forEach(function (li, i) { li.setAttribute('aria-selected', i === sel ? 'true' : 'false'); if (i === sel) li.scrollIntoView({ block: 'nearest' }); }); }
  function open() { box.hidden = false; input.value = ''; render(); input.focus(); }
  function close() { box.hidden = true; }
  function start() {
    build();
    document.addEventListener('click', function (e) { document.querySelectorAll('details.nav-group[open]').forEach(function (d) { if (!d.contains(e.target)) d.removeAttribute('open'); }); });
    document.querySelectorAll('details.nav-group').forEach(function (d) { d.addEventListener('toggle', function () { if (d.open) document.querySelectorAll('details.nav-group[open]').forEach(function (o) { if (o !== d) o.removeAttribute('open'); }); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') document.querySelectorAll('details.nav-group[open]').forEach(function (d) { d.removeAttribute('open'); }); });
    document.addEventListener('keydown', function (e) {
      var typing = /^(INPUT|TEXTAREA|SELECT)$/.test((e.target || {}).nodeName || '');
      if ((e.key === 'k' || e.key === 'K') && (e.ctrlKey || e.metaKey)) { e.preventDefault(); box.hidden ? open() : close(); }
      else if (e.key === '/' && !typing && box.hidden) { e.preventDefault(); open(); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
