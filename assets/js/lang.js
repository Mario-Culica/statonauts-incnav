/* Statonauts · language switch EN / RO / UA.
   The pages are written in English; data/lang/ro.json and data/lang/uk.json map each English text to its translation.
   Fully translated pages: Home, Key figures, Score a country, Daily observatory (and the menu and footer everywhere);
   the recoding form (recodare.html) also in Romanian, with its own text in the page.
   Other pages keep their English body and say so. The choice is remembered (localStorage) and can be set with ?lang=ro|uk|en. */
(function () {
  'use strict';
  // theme: applied before anything is drawn; the explorer keeps its own switch
  var THEME = localStorage.getItem('sta-theme') || 'light';
  if (!document.getElementById('themeToggle') && THEME === 'dark') document.documentElement.setAttribute('data-theme', 'dark');
  var LANGS = [['en', 'EN', 'English'], ['ro', 'RO', 'Română'], ['uk', 'UA', 'Українська']];
  var FULL = ['', 'index.html', 'cifre.html', 'evaluare.html', 'observator.html', 'ua.html', 'harta3d.html', 'scenarii.html', 'compara.html', 'raport.html', 'downloads.html'];
  var page = (location.pathname.split('/').pop() || '').toLowerCase();
  var q = new URLSearchParams(location.search).get('lang');
  var cur = (q && /^(en|ro|uk)$/.test(q)) ? q : (localStorage.getItem('sta-lang') || 'en');
  if (q) localStorage.setItem('sta-lang', cur);
  window.STA_LANG = cur;
  var base = (document.currentScript && document.currentScript.src) ? document.currentScript.src.replace(/assets\/js\/lang\.js.*$/, '') : '';
  var NOTE = {
    ro: 'Această pagină e disponibilă doar în engleză. Sunt traduse meniul și paginile Acasă, Cifre-cheie, Evaluează o țară, Observatorul zilnic, România în 3D, Studioul de scenarii, Compară, Constructorul de raport și Descărcări.',
    uk: 'Ця сторінка доступна лише англійською. Перекладено меню та сторінки «Головна», «Ключові цифри», «Оцінити країну», «Щоденна обсерваторія», «Румунія в 3D», «Студія сценаріїв», «Порівняння», «Конструктор звіту» та «Завантаження».'
  };

  function switcher() {
    var box = document.createElement('div');
    box.className = 'lang-switch'; box.setAttribute('role', 'group'); box.setAttribute('aria-label', 'Language');
    box.innerHTML = LANGS.map(function (l) { return '<button type="button" lang="' + l[0] + '" data-lang="' + l[0] + '" title="' + l[2] + '"' + (l[0] === cur ? ' aria-pressed="true"' : ' aria-pressed="false"') + '>' + l[1] + '</button>'; }).join('');
    box.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b || b.dataset.lang === cur) return; localStorage.setItem('sta-lang', b.dataset.lang); var u = new URL(location.href); u.searchParams.delete('lang'); location.replace(u.href); });
    var header = document.querySelector('.site-header') || document.querySelector('.top-actions');
    var tools = document.createElement('div'); tools.className = 'sta-tools'; tools.appendChild(box);
    if (header) header.appendChild(tools); else { tools.classList.add('floating'); document.body.appendChild(tools); }
    if (!document.getElementById('themeToggle')) {
      var TL = { en: ['Dark theme', 'Light theme'], ro: ['Temă întunecată', 'Temă luminoasă'], uk: ['Темна тема', 'Світла тема'] }[cur] || ['Dark theme', 'Light theme'];
      var tb = document.createElement('button'); tb.type = 'button'; tb.className = 'sta-theme';
      var lab = function () { var d = document.documentElement.getAttribute('data-theme') === 'dark'; tb.setAttribute('aria-label', d ? TL[1] : TL[0]); tb.title = d ? TL[1] : TL[0]; tb.setAttribute('aria-pressed', d ? 'true' : 'false'); };
      tb.innerHTML = '<svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
      tb.addEventListener('click', function () { var root = document.documentElement, d = root.getAttribute('data-theme') !== 'dark'; root.classList.add('sta-theme-anim'); if (d) root.setAttribute('data-theme', 'dark'); else root.removeAttribute('data-theme'); localStorage.setItem('sta-theme', d ? 'dark' : 'light'); lab(); setTimeout(function () { root.classList.remove('sta-theme-anim'); }, 400); });
      lab(); tools.appendChild(tb);
      if (!document.querySelector('link[href$="theme.css"]')) { var lk = document.createElement('link'); lk.rel = 'stylesheet'; lk.href = base + 'assets/css/theme.css'; document.head.appendChild(lk); }
    }
    var st = document.createElement('style');
    st.textContent = '.sta-tools{display:inline-flex;gap:8px;align-items:center;margin-left:10px;flex-shrink:0}.sta-tools.floating{position:fixed;left:14px;bottom:14px;z-index:60}.lang-switch{display:inline-flex;gap:2px;padding:3px;border:1px solid var(--line,#d3dee1);border-radius:99px;background:#fff;flex-shrink:0}.lang-switch button{border:0;background:transparent;font:700 11.5px/1 inherit;letter-spacing:.5px;padding:6px 8px;border-radius:99px;cursor:pointer;color:#4f656c}.lang-switch button[aria-pressed="true"]{background:#103c3b;color:#fff}.lang-note{max-width:1230px;margin:14px auto 0;padding:10px 14px;border-radius:8px;background:#eef6f2;font-size:13.5px;color:#10242a;width:calc(100% - 12%)}';
    document.head.appendChild(st);
  }

  function translate(D) {
    var tr = function (s) { var k = s.replace(/\s+/g, ' ').trim(); return k && Object.prototype.hasOwnProperty.call(D, k) ? s.replace(/\S[\s\S]*\S|\S/, D[k]) : null; };
    var walk = function (root) {
      var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: function (n) { var p = n.parentNode; return p && /^(SCRIPT|STYLE|CODE|TEXTAREA)$/.test(p.nodeName) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; } });
      var n, list = []; while ((n = w.nextNode())) list.push(n);
      list.forEach(function (t) { if (t.__sta) return; var x = tr(t.nodeValue); if (x !== null) { t.nodeValue = x; t.__sta = 1; } });
      (root.querySelectorAll ? root.querySelectorAll('[placeholder],[aria-label],[title]') : []).forEach(function (el) {
        ['placeholder', 'aria-label', 'title'].forEach(function (a) { var v = el.getAttribute(a); if (v && D[v.trim()]) el.setAttribute(a, D[v.trim()]); });
      });
    };
    walk(document.body);
    if (D[document.title]) document.title = D[document.title];
    var pending = false;
    new MutationObserver(function (ms) {
      if (pending) return; pending = true;
      requestAnimationFrame(function () { pending = false; ms.forEach(function (m) { m.addedNodes.forEach(function (n) { if (n.nodeType === 1) walk(n); else if (n.nodeType === 3 && n.parentNode) walk(n.parentNode); }); }); });
    }).observe(document.body, { childList: true, subtree: true });
  }

  function start() {
    switcher();
    if (cur === 'en') return;
    document.documentElement.lang = cur;
    if (FULL.indexOf(page) < 0 && !(cur === 'ro' && page === 'recodare.html')) {
      var note = document.createElement('p'); note.className = 'lang-note'; note.lang = cur; note.textContent = NOTE[cur];
      var main = document.querySelector('main') || document.body; main.insertBefore(note, main.firstChild);
    }
    fetch(base + 'data/lang/' + cur + '.json').then(function (r) { return r.json(); }).then(translate).catch(function () { /* stays in English */ });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
