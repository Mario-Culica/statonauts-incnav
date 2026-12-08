'use strict';
/* Key figures: one card per figure, with source, definition, reading warning, permanent link, citation, an embed code
   and a draft message to the producer. Texts follow the language chosen with lang.js (EN / RO / UA). */
(async function () {
  var $ = function (s) { return document.querySelector(s); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var LG = window.STA_LANG || 'en';
  var LOC = { en: 'en-GB', ro: 'ro-RO', uk: 'uk-UA' }[LG] || 'en-GB';
  var fmt = function (n) { return Number(n).toLocaleString(LOC); };
  var UI = {
    en: { level: { caution: 'Read with care', 'wrong-if-misread': 'Easy to misread', conflict: 'Sources disagree', 'missing-nationally': 'Not published in Romania', protection: 'Protection risk' }, source: 'Source', src: 'source', def: 'Definition.', scored: 'Scored in', producer: 'producer', checked: 'checked', link: 'Copy link', cite: 'Copy citation', embed: 'Embed', report: 'Report to', draft: function (p) { return 'A draft message to ' + p + ', in Romanian, with the evidence and a concrete request. Send it through the producer\'s official contact channel; you can edit it first.'; }, subject: 'Subject', mail: 'Open in my email app', copymsg: 'Copy the message', of: function (n, t) { return n + ' of ' + t + ' figures'; }, copied: { link: 'Link copied', cite: 'Citation copied', msg: 'Message copied', embed: 'Embed code copied' }, embedHelp: 'Paste this code into any web page to show the figure with its warning and source:', self: 'This figure', all: 'All', jump: 'The 8 figures at a glance', png: 'Image (PNG)', pngDone: 'Image downloaded', follow: 'Follow', following: 'Following', fOn: 'You will be told when the source of this figure changes', fOff: 'No longer following', report: 'Add to report', inReport: 'In the report', rAdded: 'Added to the report builder' },
    ro: { level: { caution: 'Citește cu atenție', 'wrong-if-misread': 'Ușor de citit greșit', conflict: 'Sursele nu se potrivesc', 'missing-nationally': 'Nepublicat în România', protection: 'Risc de identificare' }, source: 'Sursa', src: 'sursa', def: 'Definiție.', scored: 'Notat în', producer: 'producător', checked: 'verificat', link: 'Copiază linkul', cite: 'Copiază citarea', embed: 'Integrează', report: 'Raportează la', draft: function (p) { return 'O ciornă de mesaj către ' + p + ', cu dovada și o cerere concretă. Trimite-o prin canalul oficial de contact al producătorului; o poți modifica înainte.'; }, subject: 'Subiect', mail: 'Deschide în aplicația de email', copymsg: 'Copiază mesajul', of: function (n, t) { return n + ' din ' + t + ' cifre'; }, copied: { link: 'Link copiat', cite: 'Citare copiată', msg: 'Mesaj copiat', embed: 'Cod de integrare copiat' }, embedHelp: 'Lipește acest cod în orice pagină web ca să arăți cifra cu avertismentul și sursa ei:', self: 'Această cifră', all: 'Toate', jump: 'Cele 8 cifre dintr-o privire', png: 'Imagine (PNG)', pngDone: 'Imagine descărcată', follow: 'Urmărește', following: 'Urmărești', fOn: 'Vei fi anunțat când se schimbă sursa acestei cifre', fOff: 'Nu mai urmărești cifra', report: 'Adaugă în raport', inReport: 'În raport', rAdded: 'Adăugată în constructorul de raport' },
    uk: { level: { caution: 'Читайте уважно', 'wrong-if-misread': 'Легко неправильно прочитати', conflict: 'Джерела не збігаються', 'missing-nationally': 'Не опубліковано в Румунії', protection: 'Ризик ідентифікації' }, source: 'Джерело', src: 'джерело', def: 'Визначення.', scored: 'Враховано в', producer: 'виробник', checked: 'перевірено', link: 'Копіювати посилання', cite: 'Копіювати цитування', embed: 'Вбудувати', report: 'Повідомити', draft: function (p) { return 'Чернетка повідомлення для ' + p + ' румунською мовою, з доказами та конкретним проханням. Надішліть її через офіційний канал зв\'язку виробника; її можна відредагувати.'; }, subject: 'Тема', mail: 'Відкрити в поштовій програмі', copymsg: 'Копіювати повідомлення', of: function (n, t) { return n + ' з ' + t + ' цифр'; }, copied: { link: 'Посилання скопійовано', cite: 'Цитування скопійовано', msg: 'Повідомлення скопійовано', embed: 'Код вбудовування скопійовано' }, embedHelp: 'Вставте цей код на будь-яку вебсторінку, щоб показати цифру з попередженням і джерелом:', self: 'Ця цифра', all: 'Усі', jump: '8 цифр одним поглядом', png: 'Зображення (PNG)', pngDone: 'Зображення завантажено', follow: 'Стежити', following: 'Ви стежите', fOn: 'Ви отримаєте сповіщення, коли джерело цієї цифри зміниться', fOff: 'Ви більше не стежите', report: 'Додати до звіту', inReport: 'У звіті', rAdded: 'Додано до конструктора звіту' }
  }[LG] || null;
  var U = UI || {};
  var ICON = { caution: '<path d="M12 3 2 20h20L12 3z"/><path d="M12 10v4M12 17h.01"/>', 'wrong-if-misread': '<circle cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.5h.01"/>', conflict: '<path d="M7 7h10M7 7l3-3M7 7l3 3M17 17H7M17 17l-3-3M17 17l-3 3"/>', 'missing-nationally': '<circle cx="12" cy="12" r="9"/><path d="M8 8l8 8"/>', protection: '<path d="M12 3 4 6v6c0 4.5 3.4 8 8 9 4.6-1 8-4.5 8-9V6l-8-3z"/>' };
  var icon = function (lv) { return '<svg class="kf-ico" viewBox="0 0 24 24" aria-hidden="true">' + (ICON[lv] || ICON.caution) + '</svg>'; };
  var t = function (f, k) { return (f.i18n && f.i18n[LG] && f.i18n[LG][k]) || f[k]; };
  var toast = function (m) { var el = $('#kfToast'); el.textContent = m; el.classList.add('on'); setTimeout(function () { el.classList.remove('on'); }, 1800); };
  var copy = function (txt, msg) { (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(function () { toast(msg); }, function () { window.prompt('Copy:', txt); }); };
  var D;
  try { D = await (await fetch('../data/cifre.json')).json(); } catch (e) { $('#kfList').textContent = 'The figures could not be loaded (open the site through the local server).'; return; }
  var here = location.href.split('#')[0].split('?')[0];
  var site = here.replace(/cifre\.html$/, '');
  var cite = function (f) { return 'Statonauts (Team 4) (2026). ' + f.title + ': ' + Number(f.value).toLocaleString('en-GB') + ' ' + f.unit + ', ' + f.period + '. Source: ' + f.source.name + ' (' + f.source.url + '). Accessed ' + D.accessed + '. ' + here + '#' + f.id; };
  var embedCode = function (f) { return '<iframe src="' + site + 'cifra-embed.html?id=' + f.id + (LG !== 'en' ? '&lang=' + LG : '') + '" title="' + esc(t(f, 'title')) + '" width="420" height="300" style="border:0;max-width:100%" loading="lazy"></iframe>'; };
  function card(f) {
    var bars = f.level !== 'protection' && (f.compare || []).length > 0;
    var mx = Math.max.apply(null, [f.value].concat((f.compare || []).map(function (c) { return c.value; })));
    var bar = function (v, cls) { return bars ? '<i class="kf-bar' + (cls || '') + '" style="--w:' + (100 * v / mx).toFixed(1) + '%"></i>' : ''; };
    var cmp = (f.compare || []).map(function (c) { return '<div' + (bars ? ' class="has-bar"' : '') + '><b>' + fmt(c.value) + '</b><span>' + esc(c.label) + ' · ' + esc(c.period) + ' · <a href="' + esc(c.url) + '" target="_blank" rel="noopener noreferrer">' + U.src + '</a></span>' + bar(c.value) + '</div>'; }).join('');
    if (bars) cmp = '<div class="has-bar is-self"><b>' + fmt(f.value) + '</b><span>' + esc(U.self) + ' · ' + esc(f.period) + '</span>' + bar(f.value, ' self') + '</div>' + cmp;
    return '<article class="kf-card" id="' + esc(f.id) + '" data-level="' + esc(f.level) + '" data-text="' + esc((t(f, 'title') + ' ' + t(f, 'question') + ' ' + t(f, 'definition') + ' ' + t(f, 'warning') + ' ' + f.title).toLowerCase()) + '">' +
      '<div class="kf-q">' + esc(t(f, 'question')) + '</div><h2>' + esc(t(f, 'title')) + '</h2>' +
      '<div class="kf-main"><div class="kf-num">' + fmt(f.value) + '</div><div class="kf-unit">' + esc(t(f, 'unit')) + ' · <b>' + esc(f.period) + '</b><br><span class="kf-src">' + U.source + ': <a href="' + esc(f.source.url) + '" target="_blank" rel="noopener noreferrer">' + esc(f.source.name) + '</a></span></div></div>' +
      (cmp ? '<div class="kf-cmp">' + cmp + '</div>' : '') +
      '<div class="kf-warn ' + esc(f.level) + '"><b>' + icon(f.level) + esc(U.level[f.level] || 'Note') + '</b>' + esc(t(f, 'warning')) + '</div>' +
      '<p class="kf-def"><b>' + U.def + '</b> ' + esc(t(f, 'definition')) + '</p>' +
      '<div class="kf-meta">' + U.scored + ': ' + esc(f.component) + ' · ' + U.producer + ': ' + esc(f.producer) + ' · ' + U.checked + ' ' + esc(D.accessed) + '</div>' +
      '<div class="kf-actions"><button class="button secondary small" data-link="' + esc(f.id) + '">' + U.link + '</button><button class="button secondary small" data-cite="' + esc(f.id) + '">' + U.cite + '</button><button class="button secondary small" data-embed="' + esc(f.id) + '">' + U.embed + '</button><button class="button secondary small" data-png="' + esc(f.id) + '">' + U.png + '</button><button class="button secondary small kf-follow" data-follow="' + esc(f.id) + '" aria-pressed="false">' + U.follow + '</button><button class="button secondary small" data-addrep="' + esc(f.id) + '" aria-pressed="false">' + U.report + '</button><button class="button small" data-report="' + esc(f.id) + '">' + U.report + ' ' + esc(f.producer) + '</button></div>' +
      '<div class="kf-report" id="emb-' + esc(f.id) + '"><p class="kf-def">' + U.embedHelp + '</p><textarea readonly style="min-height:90px">' + esc(embedCode(f)) + '</textarea></div>' +
      '<div class="kf-report" id="rep-' + esc(f.id) + '"><p class="kf-def">' + esc(U.draft(f.producer)) + '</p>' +
      '<label class="kf-def">' + U.subject + '<input type="text" lang="ro" value="' + esc(f.report.subject) + '"></label><textarea lang="ro">' + esc(f.report.body) + '</textarea>' +
      '<div class="kf-actions"><button class="button small" data-mail="' + esc(f.id) + '">' + U.mail + '</button><button class="button secondary small" data-copymsg="' + esc(f.id) + '">' + U.copymsg + '</button></div></div></article>';
  }
  /* a shareable 1200 × 675 image of one figure: question, title, number, period, warning, source */
  function png(f) {
    var W = 1200, H = 675, c = document.createElement('canvas'); c.width = W; c.height = H; var x = c.getContext('2d');
    var C = { bg: '#f7f9fa', ink: '#193738', mut: '#5b7074', green: '#0b6f60', line: '#d9e3e3' }, LV = { caution: '#c27c1a', 'wrong-if-misread': '#b4361b', conflict: '#b4361b', 'missing-nationally': '#5b6f8c', protection: '#6d3fa0' };
    var font = function (w, sz, fam) { return w + ' ' + sz + 'px ' + (fam || "'Public Sans', system-ui, sans-serif"); };
    var wrap = function (txt, maxW, lh, y, max) { var words = String(txt).split(' '), line = '', n = 0; for (var i = 0; i < words.length; i++) { var tt = line ? line + ' ' + words[i] : words[i]; if (x.measureText(tt).width > maxW && line) { x.fillText(line, 72, y); y += lh; line = words[i]; if (++n >= max - 1) { var rest = words.slice(i).join(' '), cut = false; while (x.measureText(rest + '…').width > maxW && rest.length) { rest = rest.slice(0, -1); cut = true; } x.fillText(rest + (cut ? '…' : ''), 72, y); return y + lh; } } else line = tt; } x.fillText(line, 72, y); return y + lh; };
    x.fillStyle = C.bg; x.fillRect(0, 0, W, H);
    x.fillStyle = LV[f.level] || C.green; x.fillRect(0, 0, 12, H);
    x.fillStyle = C.mut; x.font = font(700, 20); x.fillText(t(f, 'question').toUpperCase().slice(0, 80), 72, 92);
    x.fillStyle = C.ink; x.font = font(800, 38, 'Archivo, system-ui, sans-serif'); wrap(t(f, 'title'), W - 144, 46, 146, 2);
    x.fillStyle = C.green; x.font = font(800, 150, 'Archivo, system-ui, sans-serif'); x.fillText(fmt(f.value), 66, 350);
    var nw = x.measureText(fmt(f.value)).width; x.fillStyle = C.mut; x.font = font(500, 26); x.fillText(t(f, 'unit') + ' · ' + f.period, 90 + nw, 340);
    x.fillStyle = LV[f.level] || C.green; x.font = font(700, 20); x.fillText((U.level[f.level] || '').toUpperCase(), 72, 418);
    x.fillStyle = C.ink; x.font = font(400, 24); wrap(t(f, 'warning'), W - 144, 34, 454, 3);
    x.strokeStyle = C.line; x.beginPath(); x.moveTo(72, 588); x.lineTo(W - 72, 588); x.stroke();
    x.fillStyle = C.mut; x.font = font(500, 19); x.fillText((U.source + ': ' + f.source.name).slice(0, 90), 72, 626);
    x.fillStyle = C.ink; x.font = font(800, 24, 'Archivo, system-ui, sans-serif'); var brand = 'statonauts'; x.fillText(brand, W - 72 - x.measureText(brand).width, 628);
    c.toBlob(function (bl) { var a = document.createElement('a'); a.href = URL.createObjectURL(bl); a.download = 'statonauts_' + f.id + (LG !== 'en' ? '_' + LG : '') + '.png'; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000); toast(U.pngDone); }, 'image/png');
  }
  var getF = function () { try { return JSON.parse(localStorage.getItem('sta-follow') || '{}'); } catch (e) { return {}; } };
  var getR = function () { try { return JSON.parse(localStorage.getItem('sta-report') || '[]'); } catch (e) { return []; } };
  function marks() {
    var F = getF(), Rr = getR();
    document.querySelectorAll('[data-follow]').forEach(function (b) { var on = !!F[b.dataset.follow]; b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.textContent = on ? '🔔 ' + U.following : U.follow; });
    document.querySelectorAll('[data-addrep]').forEach(function (b) { var on = Rr.indexOf('fig:' + b.dataset.addrep) >= 0; b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.textContent = on ? '✓ ' + U.inReport : U.report; });
  }
  $('#kfList').innerHTML = D.figures.map(card).join('');
  marks();
  var byId = {}; D.figures.forEach(function (f) { byId[f.id] = f; });
  var lvl = '';
  var levels = []; D.figures.forEach(function (f) { if (levels.indexOf(f.level) < 0) levels.push(f.level); });
  var chips = document.createElement('div'); chips.className = 'kf-chips'; chips.setAttribute('role', 'group');
  chips.innerHTML = '<button type="button" aria-pressed="true" data-lvl="">' + esc(U.all) + ' <small>' + D.figures.length + '</small></button>' + levels.map(function (lv) { return '<button type="button" aria-pressed="false" data-lvl="' + esc(lv) + '" class="lv-' + esc(lv) + '">' + icon(lv) + esc(U.level[lv] || lv) + ' <small>' + D.figures.filter(function (f) { return f.level === lv; }).length + '</small></button>'; }).join('');
  $('.kf-filter').after(chips);
  chips.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; lvl = b.dataset.lvl; chips.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }); filter(); });
  var intro = document.querySelector('.page-intro');
  if (intro) {
    var idx = document.createElement('nav'); idx.className = 'kf-index'; idx.setAttribute('aria-label', U.jump);
    idx.innerHTML = '<div class="kf-index-h">' + esc(U.jump) + '</div>' + D.figures.map(function (f) { return '<a href="#' + esc(f.id) + '" class="lv-' + esc(f.level) + '"><b>' + fmt(f.value) + '</b><span>' + esc(t(f, 'title')) + '</span></a>'; }).join('');
    intro.classList.add('has-side'); intro.appendChild(idx);
  }
  var filter = function () {
    var q = $('#kfSearch').value.trim().toLowerCase(), n = 0;
    document.querySelectorAll('.kf-card').forEach(function (c) { var show = (!q || c.dataset.text.indexOf(q) >= 0) && (!lvl || c.dataset.level === lvl); c.hidden = !show; if (show) n++; });
    $('#kfCount').textContent = U.of(n, D.figures.length);
  };
  $('#kfSearch').addEventListener('input', filter); filter();
  document.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    if (b.dataset.follow) { var F = getF(), id0 = b.dataset.follow; if (F[id0]) { delete F[id0]; toast(U.fOff); } else { F[id0] = new Date().toISOString(); toast(U.fOn); if (window.Notification && Notification.permission === 'default') Notification.requestPermission(); } localStorage.setItem('sta-follow', JSON.stringify(F)); marks(); }
    else if (b.dataset.addrep) { var Rr = getR(), id1 = b.dataset.addrep, k1 = Rr.indexOf('fig:' + id1); if (k1 >= 0) Rr.splice(k1, 1); else { Rr.push('fig:' + id1); toast(U.rAdded); } localStorage.setItem('sta-report', JSON.stringify(Rr)); marks(); }
    else if (b.dataset.png) { png(byId[b.dataset.png]); }
    else if (b.dataset.link) copy(here + '#' + b.dataset.link, U.copied.link);
    else if (b.dataset.cite) copy(cite(byId[b.dataset.cite]), U.copied.cite);
    else if (b.dataset.embed) { var eb = $('#emb-' + b.dataset.embed); eb.classList.toggle('open'); if (eb.classList.contains('open')) copy(embedCode(byId[b.dataset.embed]), U.copied.embed); }
    else if (b.dataset.report) { var box = $('#rep-' + b.dataset.report); box.classList.toggle('open'); if (box.classList.contains('open')) box.querySelector('textarea').focus(); }
    else if (b.dataset.mail || b.dataset.copymsg) {
      var id = b.dataset.mail || b.dataset.copymsg, box2 = $('#rep-' + id), subj = box2.querySelector('input').value, body = box2.querySelector('textarea').value + '\n\n' + here + '#' + id;
      if (b.dataset.mail) location.href = 'mailto:?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(body);
      else copy(subj + '\n\n' + body, U.copied.msg);
    }
  });
  if (location.hash) { var el = document.getElementById(location.hash.slice(1)); if (el) setTimeout(function () { el.scrollIntoView({ behavior: 'instant', block: 'start' }); }, 80); }
})();
