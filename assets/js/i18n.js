/* English display text for Romanian data strings.
   The data files stay Romanian (they are fingerprinted and read by other code); data/i18n_en.json maps each
   exact Romanian string to English. window.trData(s) returns the English text, or s itself if it is not listed.
   Pages wait for window.trDataReady before writing data strings to the DOM. */
(function () {
  'use strict';
  var D = {};
  var base = (document.currentScript && document.currentScript.src) || location.href;
  window.trDataReady = fetch(new URL(document.currentScript ? '../../data/i18n_en.json' : 'data/i18n_en.json', base).href)
    .then(function (r) { return r.ok ? r.json() : {}; })
    .then(function (d) { D = d || {}; return D; })
    .catch(function () { return D; });
  window.trData = function (s) {
    if (s == null) return s;
    return Object.prototype.hasOwnProperty.call(D, s) ? D[s] : s;
  };
})();
