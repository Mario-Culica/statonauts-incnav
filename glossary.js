/* Statonauts · glossary: technical terms on the English pages get a short definition on hover, focus or tap.
   Only the first mention in each section is marked, so the text stays calm. Nothing is changed in the wording. */
(function () {
  'use strict';
  var G = {
    D1: 'Availability: the share of the 6 core statistics with any national public release.',
    D2: 'Format and licence: structured format (CSV, XLSX, API) and an open licence, weighted by the share of the population each release covers.',
    D3: 'Timeliness: lag and regularity of each statistic; the lag threshold is 30, 45 or 90 days depending on how often the statistic is due.',
    D4: 'Disaggregation: breakdowns by sex, age, citizenship, location and disability, per statistic.',
    D5: 'Metadata: 6 elements (population, concept, period, producer, release date, method), each present and correct.',
    D6: 'Coherence: national figures compared with Eurostat on 6 fixed slots (≤ 2% difference = 1, ≤ 5% = 0.5).',
    D7: 'Findability: links from the producer, the open-data portal, a release calendar and stable access.',
    I1: 'Indicator 1, availability and findability: the mean of D1 and D7.',
    I2: 'Indicator 2, open and documented format: the mean of D2, D5 and D6.',
    I3: 'Indicator 3, timeliness and detail: the mean of D3 and D4.',
    C5: 'Language: how many national statistics are available in Ukrainian or English (part of the diagnostic, not of the score).',
    Shapley: 'Shapley value: the average contribution of one intervention to the score, over every order in which the interventions could be adopted.',
    Sobol: 'Sobol index: the share of the score’s variance that comes from one methodological choice (weights, thresholds, codes).',
    'Monte Carlo': 'Monte Carlo: the score recomputed many times with random weights, thresholds and codes, to see how much it moves.',
    EGRISS: 'Expert Group on Refugee, IDP and Statelessness Statistics, which writes the international recommendations (IRRS, IRIS, IROSS).',
    IRRS: 'International Recommendations on Refugee Statistics (EGRISS, 2018).',
    IROSS: 'International Recommendations on Statelessness Statistics (EGRISS, 2023).',
    ODIN: 'Open Data Inventory (Open Data Watch): an index of how open official statistics are; its rule that openness cannot exceed coverage is used here.',
    IGI: 'Romania’s General Inspectorate for Immigration, which produces the asylum and temporary-protection data.',
    INS: 'Romania’s National Institute of Statistics.',
    PSNA: 'Romania’s annual National Statistical Programme, which lists what official statistics are produced and when.'
  };
  var page = (location.pathname.split('/').pop() || '').toLowerCase();
  var FULL = ['', 'index.html', 'cifre.html', 'evaluare.html', 'observator.html', 'ua.html', 'harta3d.html', 'scenarii.html', 'compara.html', 'raport.html', 'downloads.html'];
  var lg = window.STA_LANG || localStorage.getItem('sta-lang') || 'en';
  if (lg !== 'en' && FULL.indexOf(page) >= 0) return;
  if (/explorator|incnavx|cifra-embed|fisa/.test(page)) return;
  var keys = Object.keys(G).sort(function (a, b) { return b.length - a.length; });
  var RE = new RegExp('(^|[^A-Za-z0-9_])(' + keys.map(function (k) { return k.replace(/ /g, '\\s'); }).join('|') + ')(?![A-Za-z0-9_])');
  var tip, cur;
  function show(el) {
    if (!tip) { tip = document.createElement('div'); tip.className = 'gl-tip'; tip.setAttribute('role', 'tooltip'); tip.id = 'gl-tip'; document.body.appendChild(tip); }
    tip.textContent = G[el.dataset.gl]; tip.classList.add('on'); cur = el; el.setAttribute('aria-describedby', 'gl-tip');
    var r = el.getBoundingClientRect(), w = Math.min(320, innerWidth - 24); tip.style.width = w + 'px';
    var left = Math.max(12, Math.min(innerWidth - w - 12, r.left + r.width / 2 - w / 2)), th = tip.offsetHeight;
    var top = r.top - th - 10 < 70 ? r.bottom + 10 : r.top - th - 10;
    tip.style.left = left + 'px'; tip.style.top = top + 'px';
  }
  function hide() { if (tip) tip.classList.remove('on'); if (cur) cur.removeAttribute('aria-describedby'); cur = null; }
  function run() {
    var main = document.querySelector('main'); if (!main) return;
    var seen = new Map();
    var w = document.createTreeWalker(main, NodeFilter.SHOW_TEXT, { acceptNode: function (n) { var p = n.parentNode; if (!p || p.closest('a,button,code,h1,h2,h3,label,select,option,textarea,script,style,.gl,.lang-note,.sta-toc,.kf-index,.lab-rings,.mv-tree,.pl-board,.jv-board,.sv-board,.ob-board,svg,summary,.chapter-heading,.overline,.card-tag,th')) return NodeFilter.FILTER_REJECT; return RE.test(n.nodeValue) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_SKIP; } });
    var list = [], n; while ((n = w.nextNode())) list.push(n);
    list.forEach(function (t) {
      var sec = t.parentNode.closest('section,article,.jg-row,.analysis-card') || main; var done = seen.get(sec) || {}; seen.set(sec, done);
      var m = RE.exec(t.nodeValue); if (!m || t.nodeValue.trim().length <= m[2].length + 1) return; // a bare code label stays as it is
      var term = m[2].replace(/\s+/g, ' '); if (done[term]) return; done[term] = 1;
      var start = m.index + m[1].length, mid = t.splitText(start); mid.splitText(m[2].length);
      var span = document.createElement('span'); span.className = 'gl'; span.tabIndex = 0; span.dataset.gl = term; span.textContent = mid.nodeValue;
      mid.parentNode.replaceChild(span, mid);
    });
  }
  document.addEventListener('mouseover', function (e) { var g = e.target.closest && e.target.closest('.gl'); if (g) show(g); });
  document.addEventListener('mouseout', function (e) { var g = e.target.closest && e.target.closest('.gl'); if (g) hide(); });
  document.addEventListener('focusin', function (e) { if (e.target.classList && e.target.classList.contains('gl')) show(e.target); });
  document.addEventListener('focusout', function (e) { if (e.target.classList && e.target.classList.contains('gl')) hide(); });
  document.addEventListener('click', function (e) { var g = e.target.closest && e.target.closest('.gl'); if (g) { cur === g ? hide() : show(g); } else hide(); });
  addEventListener('scroll', hide, { passive: true });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') hide(); });
  var go = function () { setTimeout(run, 900); };
  if (document.readyState === 'complete') go(); else addEventListener('load', go);
})();
