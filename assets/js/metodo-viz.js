/* Methodology · the structure of the score beside the title: score → 3 indicators → 7 components, with Romania's values from rezultate_v2.json. */
(async function () {
  'use strict';
  var R; try { R = await (await fetch('../data/team4/analysis/v2/rezultate_v2.json')).json(); } catch (e) { return; }
  var ro = R.tari.RO, f1 = function (x) { return Number(x).toFixed(1); }, intro = document.querySelector('.page-intro'); if (!intro) return;
  var G = [['I1', 'Availability and findability', [['D1', 'Availability'], ['D7', 'Findability']]], ['I2', 'Open, documented format', [['D2', 'Format and licence'], ['D5', 'Metadata'], ['D6', 'Coherence']]], ['I3', 'Timeliness and detail', [['D3', 'Timeliness'], ['D4', 'Disaggregation']]]];
  var box = document.createElement('div'); box.className = 'mv-tree'; box.setAttribute('aria-label', 'How the score is built');
  box.innerHTML = '<div class="mv-root"><span>Score · Romania</span><b>' + f1(ro.scor) + '</b><small>mean of the 3 indicators</small></div><div class="mv-ind">' +
    G.map(function (g) { return '<div class="mv-col"><div class="mv-i"><small>' + g[0] + '</small><span>' + g[1] + '</span><b>' + f1(ro.indicatori[g[0]]) + '</b></div>' + g[2].map(function (d) { var v = ro.componente[d[0]]; return '<div class="mv-d"><small>' + d[0] + '</small><span>' + d[1] + '</span><b>' + f1(v) + '</b><i style="--w:' + v + '%"></i></div>'; }).join('') + '</div>'; }).join('') + '</div>';
  intro.classList.add('has-side'); intro.appendChild(box);
})();
