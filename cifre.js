'use strict';
/* Key figures: one card per figure, with source, definition, reading warning, permanent link, citation and a draft message to the producer. */
(async function () {
  var $ = function (s) { return document.querySelector(s); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var fmt = function (n) { return Number(n).toLocaleString('en-GB'); };
  var LEVEL = { caution: 'Read with care', 'wrong-if-misread': 'Easy to misread', conflict: 'Sources disagree', 'missing-nationally': 'Not published in Romania', protection: 'Protection risk' };
  var toast = function (t) { var el = $('#kfToast'); el.textContent = t; el.classList.add('on'); setTimeout(function () { el.classList.remove('on'); }, 1800); };
  var copy = function (t, msg) { (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () { toast(msg); }, function () { window.prompt('Copy:', t); }); };
  var D;
  try { D = await (await fetch('data/cifre.json')).json(); } catch (e) { $('#kfList').textContent = 'The figures could not be loaded (open the site through the local server).'; return; }
  var here = location.href.split('#')[0];
  var cite = function (f) { return 'Statonauts (Team 4) (2026). ' + f.title + ': ' + fmt(f.value) + ' ' + f.unit + ', ' + f.period + '. Source: ' + f.source.name + ' (' + f.source.url + '). Accessed ' + D.accessed + '. ' + here + '#' + f.id; };
  function card(f) {
    var cmp = (f.compare || []).map(function (c) { return '<div><b>' + fmt(c.value) + '</b><span>' + esc(c.label) + ' · ' + esc(c.period) + ' · <a href="' + esc(c.url) + '" target="_blank" rel="noopener noreferrer">source</a></span></div>'; }).join('');
    return '<article class="kf-card" id="' + esc(f.id) + '" data-text="' + esc((f.title + ' ' + f.question + ' ' + f.definition + ' ' + f.warning).toLowerCase()) + '">' +
      '<div class="kf-q">' + esc(f.question) + '</div><h2>' + esc(f.title) + '</h2>' +
      '<div class="kf-main"><div class="kf-num">' + fmt(f.value) + '</div><div class="kf-unit">' + esc(f.unit) + ' · <b>' + esc(f.period) + '</b><br><span class="kf-src">Source: <a href="' + esc(f.source.url) + '" target="_blank" rel="noopener noreferrer">' + esc(f.source.name) + '</a></span></div></div>' +
      (cmp ? '<div class="kf-cmp">' + cmp + '</div>' : '') +
      '<div class="kf-warn ' + esc(f.level) + '"><b>' + esc(LEVEL[f.level] || 'Note') + '</b>' + esc(f.warning) + '</div>' +
      '<p class="kf-def"><b>Definition.</b> ' + esc(f.definition) + '</p>' +
      '<div class="kf-meta">Scored in: ' + esc(f.component) + ' · producer: ' + esc(f.producer) + ' · checked ' + esc(D.accessed) + '</div>' +
      '<div class="kf-actions"><button class="button secondary small" data-link="' + esc(f.id) + '">Copy link</button><button class="button secondary small" data-cite="' + esc(f.id) + '">Copy citation</button><button class="button small" data-report="' + esc(f.id) + '">Report to ' + esc(f.producer) + '</button></div>' +
      '<div class="kf-report" id="rep-' + esc(f.id) + '"><p class="kf-def">A draft message to ' + esc(f.producer) + ', in Romanian, with the evidence and a concrete request. Send it through the producer\'s official contact channel; you can edit it first.</p>' +
      '<label class="kf-def">Subject<input type="text" lang="ro" value="' + esc(f.report.subject) + '"></label><textarea lang="ro">' + esc(f.report.body) + '</textarea>' +
      '<div class="kf-actions"><button class="button small" data-mail="' + esc(f.id) + '">Open in my email app</button><button class="button secondary small" data-copymsg="' + esc(f.id) + '">Copy the message</button></div></div></article>';
  }
  $('#kfList').innerHTML = D.figures.map(card).join('');
  var byId = {}; D.figures.forEach(function (f) { byId[f.id] = f; });
  var filter = function () {
    var q = $('#kfSearch').value.trim().toLowerCase(), n = 0;
    document.querySelectorAll('.kf-card').forEach(function (c) { var show = !q || c.dataset.text.indexOf(q) >= 0; c.hidden = !show; if (show) n++; });
    $('#kfCount').textContent = n + ' of ' + D.figures.length + ' figures';
  };
  $('#kfSearch').addEventListener('input', filter); filter();
  document.addEventListener('click', function (e) {
    var t = e.target.closest('button'); if (!t) return;
    if (t.dataset.link) copy(here + '#' + t.dataset.link, 'Link copied');
    else if (t.dataset.cite) copy(cite(byId[t.dataset.cite]), 'Citation copied');
    else if (t.dataset.report) { var box = $('#rep-' + t.dataset.report); box.classList.toggle('open'); if (box.classList.contains('open')) box.querySelector('textarea').focus(); }
    else if (t.dataset.mail || t.dataset.copymsg) {
      var id = t.dataset.mail || t.dataset.copymsg, box2 = $('#rep-' + id), subj = box2.querySelector('input').value, body = box2.querySelector('textarea').value + '\n\n' + here + '#' + id;
      if (t.dataset.mail) location.href = 'mailto:?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(body);
      else copy(subj + '\n\n' + body, 'Message copied');
    }
  });
  if (location.hash) { var el = document.getElementById(location.hash.slice(1)); if (el) setTimeout(function () { el.scrollIntoView({ behavior: 'instant', block: 'start' }); }, 80); }
})();
