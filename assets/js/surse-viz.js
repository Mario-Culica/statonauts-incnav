/* Sources · composition of the evidence register beside the title. A click on a status filters the list below. */
(async function () {
  'use strict';
  var E; try { E = await (await fetch('../data/team4/analysis/app/evidence.json')).json(); } catch (e) { return; }
  var intro = document.querySelector('.page-intro'); if (!intro) return;
  var NAMES = { VERIFIED_FILE: 'Verified file', METADATA_ONLY: 'Metadata only', PAGE_ONLY: 'Page only', RECEIVED_FROM_TEAM: 'Received from the team', NOT_OBTAINED: 'Not obtained' };
  var COL = { VERIFIED_FILE: '#0b6f60', RECEIVED_FROM_TEAM: '#3fa58c', METADATA_ONLY: '#9cc9b8', PAGE_ONLY: '#c27c1a', NOT_OBTAINED: '#b4361b' };
  var by = {}, org = {}; E.forEach(function (e) { by[e.evidence_status] = (by[e.evidence_status] || 0) + 1; org[e.source_org] = (org[e.source_org] || 0) + 1; });
  var st = Object.keys(NAMES).filter(function (k) { return by[k]; });
  var orgs = Object.keys(org).sort(function (a, b) { return org[b] - org[a]; }).slice(0, 5), omx = org[orgs[0]];
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var box = document.createElement('div'); box.className = 'sv-board';
  box.innerHTML = '<div class="sv-h"><b>' + E.length + '</b><span>evidence records</span></div>' +
    '<div class="sv-stack" aria-hidden="true">' + st.map(function (k) { return '<i style="flex:' + by[k] + ';background:' + COL[k] + '"></i>'; }).join('') + '</div>' +
    '<div class="sv-legend">' + st.map(function (k) { return '<button type="button" data-st="' + k + '"><i style="background:' + COL[k] + '"></i>' + NAMES[k] + ' <small>' + by[k] + '</small></button>'; }).join('') + '</div>' +
    '<div class="sv-sub">Most records come from</div>' +
    orgs.map(function (o) { return '<div class="sv-org"><span title="' + esc(o) + '">' + esc(o.replace(' (prin ', ' (via ')) + '</span><i style="--w:' + (100 * org[o] / omx).toFixed(1) + '%"></i><small>' + org[o] + '</small></div>'; }).join('');
  intro.classList.add('has-side'); intro.appendChild(box);
  box.addEventListener('click', function (e) {
    var b = e.target.closest('button[data-st]'); if (!b) return; var sel = document.getElementById('evidenceStatus'); if (!sel) return;
    sel.value = sel.value === b.dataset.st ? '' : b.dataset.st; sel.dispatchEvent(new Event('change', { bubbles: true })); sel.dispatchEvent(new Event('input', { bubbles: true }));
    box.querySelectorAll('button[data-st]').forEach(function (x) { x.setAttribute('aria-pressed', x.dataset.st === sel.value ? 'true' : 'false'); });
    sel.scrollIntoView({ behavior: 'smooth', block: 'center' });
  });
})();
