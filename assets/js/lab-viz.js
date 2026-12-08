/* Statonauts Lab · visual layer: three indicator rings beside the title and the score scale in the dark panel.
   Everything is read from data/team4/analysis/v2/rezultate_v2.json; no figure is typed here. */
(async function () {
  'use strict';
  var R;
  try { R = await (await fetch('../data/team4/analysis/v2/rezultate_v2.json')).json(); } catch (e) { return; }
  var ro = R.tari.RO, f1 = function (x) { return Number(x).toFixed(1); };
  var NAMES = { I1: 'Availability and findability', I2: 'Open, documented format', I3: 'Timeliness and detail' };
  // 1. rings
  var intro = document.querySelector('.page-intro');
  if (intro) {
    var box = document.createElement('div'); box.className = 'lab-rings'; box.setAttribute('aria-label', 'The three indicators for Romania');
    box.innerHTML = Object.keys(ro.indicatori).map(function (k) {
      var v = ro.indicatori[k];
      return '<a class="lab-ring" href="#profil" style="--v:' + v + '"><span class="ring" aria-hidden="true"><svg viewBox="0 0 36 36"><circle class="tr" cx="18" cy="18" r="15.9"/><circle class="fg" cx="18" cy="18" r="15.9" pathLength="100"/></svg><b>' + f1(v) + '</b></span><span class="lbl"><small>' + k + '</small>' + NAMES[k] + '</span></a>';
    }).join('') + '<div class="lab-rings-total">Score <b>' + f1(ro.scor) + '</b> = mean of the three</div>';
    intro.classList.add('has-side'); intro.appendChild(box);
    requestAnimationFrame(function () { requestAnimationFrame(function () { box.classList.add('is-on'); }); });
  }
  // 2. score scale in the dark panel
  var sf = document.querySelector('.score-feature');
  if (sf) {
    var lo = ro.monte_carlo_90[0], hi = ro.monte_carlo_90[1];
    var sc = document.createElement('div'); sc.className = 'score-scale dark'; sc.setAttribute('aria-hidden', 'true');
    sc.innerHTML = '<div class="ss-track"><i class="ss-band" style="left:' + lo + '%;width:' + (hi - lo) + '%"></i><i class="ss-mark" style="left:' + ro.scor + '%"></i></div><div class="ss-zones"><span>very low</span><span>low</span><span>high</span><span>very high</span></div><div class="ss-ticks"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>';
    var pill = sf.querySelector('.status-pill'); (pill || sf.firstChild).after(sc);
  }
})();
