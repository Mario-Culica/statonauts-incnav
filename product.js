/* Statonauts · product layer on every page: "On this page" contents for long pages, back to top,
   and keyboard shortcuts (? shows them all). Texts follow the language chosen with lang.js. */
(function () {
  'use strict';
  var LG = window.STA_LANG || localStorage.getItem('sta-lang') || 'en';
  var T = {
    en: { toc: 'On this page', top: 'Back to top', keys: 'Keyboard shortcuts', close: 'Close', k: [['Ctrl K', 'Search pages, figures and tools'], ['/', 'Search'], ['T', 'Switch light / dark theme'], ['G then H', 'Go to the home page'], ['G then F', 'Go to the key figures'], ['G then L', 'Go to the Lab'], ['J / K', 'Next / previous section'], ['?', 'Show this list'], ['Esc', 'Close']] },
    ro: { toc: 'Pe această pagină', top: 'Înapoi sus', keys: 'Scurtături de tastatură', close: 'Închide', k: [['Ctrl K', 'Caută pagini, cifre și instrumente'], ['/', 'Caută'], ['T', 'Temă luminoasă / întunecată'], ['G apoi H', 'Mergi la pagina de start'], ['G apoi F', 'Mergi la cifrele-cheie'], ['G apoi L', 'Mergi la Laborator'], ['J / K', 'Secțiunea următoare / anterioară'], ['?', 'Arată această listă'], ['Esc', 'Închide']] },
    uk: { toc: 'На цій сторінці', top: 'Нагору', keys: 'Клавіатурні скорочення', close: 'Закрити', k: [['Ctrl K', 'Пошук сторінок, цифр та інструментів'], ['/', 'Пошук'], ['T', 'Світла / темна тема'], ['G потім H', 'На головну'], ['G потім F', 'До ключових цифр'], ['G потім L', 'До лабораторії'], ['J / K', 'Наступний / попередній розділ'], ['?', 'Показати цей список'], ['Esc', 'Закрити']] }
  }[LG] || null;
  var U = T;
  var base = (document.currentScript && document.currentScript.src) ? document.currentScript.src.replace(/product\.js.*$/, '') : '';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var slug = function (s) { return String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 48) || 'section'; };
  function start() {
    var main = document.querySelector('main'); if (!main) return;
    // 1. sections
    var heads = Array.prototype.slice.call(main.querySelectorAll('h2')).filter(function (h) { return h.offsetParent !== null && !h.closest('.page-intro,.kf-card,.ix-card,aside,details,.report-sidebar,.lab-rings'); });
    var secs = heads.map(function (h) { var host = h.closest('section[id]') || h; if (!host.id) { var id = slug(h.textContent), n = 2; while (document.getElementById(id)) id = slug(h.textContent) + '-' + n++; host.id = id; } return { el: host, h: h, t: h.textContent.replace(/\s+/g, ' ').replace(/\s*(max \+5|\d+%)\s*$/, '').trim() }; });
    var hasSide = document.querySelector('.report-sidebar,.sidebar,.app-sidebar');
    if (secs.length >= 4 && !hasSide) {
      var toc = document.createElement('nav'); toc.className = 'sta-toc'; toc.setAttribute('aria-label', U.toc);
      toc.innerHTML = '<button type="button" class="sta-toc-btn" aria-expanded="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h10M4 18h13"/></svg><span>' + U.toc + '</span></button><ol>' + secs.map(function (s) { return '<li><a href="#' + s.el.id + '">' + s.t.replace(/[<>&]/g, '') + '</a></li>'; }).join('') + '</ol>';
      document.body.appendChild(toc);
      var btn = toc.querySelector('.sta-toc-btn');
      btn.addEventListener('click', function () { var o = toc.classList.toggle('open'); btn.setAttribute('aria-expanded', o ? 'true' : 'false'); });
      toc.addEventListener('click', function (e) { if (e.target.closest('a')) { toc.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); } });
      document.addEventListener('click', function (e) { if (!toc.contains(e.target)) { toc.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); } });
      var links = toc.querySelectorAll('a');
      var mark = function () { var y = 220, cur = 0; secs.forEach(function (s, i) { if (s.el.getBoundingClientRect().top < y) cur = i; }); links.forEach(function (a, i) { a.classList.toggle('on', i === cur); }); toc.classList.toggle('show', scrollY > innerHeight * .6); };
      addEventListener('scroll', mark, { passive: true }); mark();
    }
    // 2. back to top
    var up = document.createElement('button'); up.type = 'button'; up.className = 'sta-top'; up.setAttribute('aria-label', U.top); up.title = U.top;
    up.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>';
    up.addEventListener('click', function () { scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });
    document.body.appendChild(up);
    addEventListener('scroll', function () { up.classList.toggle('show', scrollY > innerHeight * 1.5); }, { passive: true });
    // 3. shortcuts
    var dlg = document.createElement('div'); dlg.className = 'sta-keys'; dlg.hidden = true; dlg.setAttribute('role', 'dialog'); dlg.setAttribute('aria-modal', 'true'); dlg.setAttribute('aria-label', U.keys);
    dlg.innerHTML = '<div class="sta-keys-in"><div class="sta-keys-h"><b>' + U.keys + '</b><button type="button" aria-label="' + U.close + '">×</button></div><dl>' + U.k.map(function (k) { return '<div><dt>' + k[0].split(' ').map(function (p) { return /^(then|apoi|потім)$/.test(p) ? '<span>' + p + '</span>' : '<kbd>' + p + '</kbd>'; }).join(' ') + '</dt><dd>' + k[1] + '</dd></div>'; }).join('') + '</dl></div>';
    document.body.appendChild(dlg);
    var closeK = function () { dlg.hidden = true; };
    dlg.addEventListener('click', function (e) { if (e.target === dlg || e.target.closest('.sta-keys-h button')) closeK(); });
    var go = null, goT;
    document.addEventListener('keydown', function (e) {
      var tag = (e.target && e.target.nodeName) || '';
      if (/^(INPUT|TEXTAREA|SELECT)$/.test(tag) || e.target.isContentEditable || e.ctrlKey || e.metaKey || e.altKey) return;
      var k = e.key;
      if (k === 'Escape') { closeK(); return; }
      if (k === '?') { dlg.hidden = !dlg.hidden; e.preventDefault(); return; }
      if (go === 'g') { go = null; clearTimeout(goT); var dest = { h: 'index.html', f: 'cifre.html', l: 'laborator.html' }[k.toLowerCase()]; if (dest) { location.href = base + dest; e.preventDefault(); } return; }
      if (k === 'g' || k === 'G') { go = 'g'; goT = setTimeout(function () { go = null; }, 1200); return; }
      if (k === 't' || k === 'T') { var tb = document.querySelector('.sta-theme'); if (tb) { tb.click(); e.preventDefault(); } return; }
      if ((k === 'j' || k === 'k') && secs.length) {
        var tops = secs.map(function (s) { return s.el.getBoundingClientRect().top; }), t = -1, n;
        if (k === 'j') { for (n = 0; n < tops.length; n++) if (tops[n] > 230) { t = n; break; } }
        else { for (n = tops.length - 1; n >= 0; n--) if (tops[n] < 70) { t = n; break; } }
        if (t < 0) return;
        secs[t].el.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); e.preventDefault();
      }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
