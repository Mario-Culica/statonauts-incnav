/* Statonauts · home page: live pulse of the sources.
   One click asks the public APIs of Eurostat and data.gov.ro, straight from the visitor's browser, for the newest figure
   of four statistics, and shows next to each what the same statistic looks like at home (from our coding, coduri_v2.json).
   Nothing passes through us. A source that does not answer within 20 seconds falls back to the daily observatory's
   last reading (observator/latest.json), and the row says so. */
(function () {
  'use strict';
  var box = document.getElementById('lpRows'), btn = document.getElementById('lpGo'), stamp = document.getElementById('lpStamp');
  if (!box || !btn) return;
  var LANG = window.STA_LANG || 'en';
  var EU = 'https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/';
  var CKAN = 'https://data.gov.ro/api/3/action/package_search?fq=organization:inspectoratul-general-pentru-imigrari&rows=1&sort=metadata_modified%20desc';
  var DICT = {
    en: { ask: 'Ask the sources now', again: 'Ask again', asking: 'Asking…', lux: 'Eurostat (Luxembourg)', home: 'At home, in Romania',
      upd: 'updated', ago: function (d) { return d === 0 ? 'today' : d === 1 ? 'yesterday' : d + ' days ago'; },
      fb: 'no answer now · last daily reading', at: 'Asked live from this browser at ', igi: 'IGI’s newest file on data.gov.ro',
      people: 'people', apps: 'applications', dec: 'decisions', pend: 'pending',
      ckanNo: 'data.gov.ro did not answer this browser: its API sends the access header twice (“*, *”), so every browser blocks it. Eurostat answered.' },
    ro: { ask: 'Întreabă sursele acum', again: 'Întreabă din nou', asking: 'Se întreabă…', lux: 'Eurostat (Luxemburg)', home: 'Acasă, în România',
      upd: 'actualizat', ago: function (d) { return d === 0 ? 'azi' : d === 1 ? 'ieri' : 'acum ' + d + ' zile'; },
      fb: 'niciun răspuns acum · ultima citire zilnică', at: 'Întrebat live din acest browser la ', igi: 'cel mai nou fișier IGI pe data.gov.ro',
      people: 'persoane', apps: 'cereri', dec: 'decizii', pend: 'în așteptare',
      ckanNo: 'data.gov.ro nu a răspuns acestui browser: API-ul lui trimite antetul de acces de două ori („*, *”), așa că orice browser îl blochează. Eurostat a răspuns.' },
    uk: { ask: 'Запитати джерела зараз', again: 'Запитати ще раз', asking: 'Запит…', lux: 'Євростат (Люксембург)', home: 'Удома, в Румунії',
      upd: 'оновлено', ago: function (d) { return d === 0 ? 'сьогодні' : d === 1 ? 'вчора' : d + ' дн. тому'; },
      fb: 'немає відповіді · останнє щоденне зчитування', at: 'Запитано наживо з цього браузера о ', igi: 'найновіший файл IGI на data.gov.ro',
      people: 'осіб', apps: 'заяв', dec: 'рішень', pend: 'на розгляді',
      ckanNo: 'data.gov.ro не відповів цьому браузеру: його API надсилає заголовок доступу двічі («*, *»), тож будь-який браузер його блокує. Євростат відповів.' }
  };
  var D = DICT[LANG] || DICT.en;

  // The four statistics. "home" is our coded finding for Romania (data/team4/analysis/v2/coduri_v2.json), not live.
  var ROWS = [
    { id: 'eurostat-asy-RO', code: 'S1', unit: 'apps', q: 'migr_asyappctzm?geo=RO&citizen=TOTAL&sex=T&age=TOTAL&applicant=FRST&unit=PER&sinceTimePeriod=2026-01',
      name: { en: 'Asylum applications', ro: 'Cereri de azil', uk: 'Заяви про притулок' },
      home: { en: 'A monthly open file, but it counts only Ukrainian applicants: 38.5% of the total.', ro: 'Un fișier deschis lunar, dar numără doar solicitanții ucraineni: 38,5% din total.', uk: 'Щомісячний відкритий файл, але він рахує лише українських заявників: 38,5% від усіх.' }, ckan: true },
    { id: 'eurostat-tp-RO', code: 'S5', unit: 'people', q: 'migr_asytpsm?geo=RO&citizen=TOTAL&sex=T&age=TOTAL&unit=PER&sinceTimePeriod=2026-01',
      name: { en: 'Temporary protection (stock)', ro: 'Protecție temporară (stoc)', uk: 'Тимчасовий захист (кількість)' },
      home: { en: 'Permits issued each month, not how many people hold protection now.', ro: 'Permisele emise în fiecare lună, nu câți oameni au protecție acum.', uk: 'Дозволи, видані щомісяця, а не скільки людей мають захист зараз.' } },
    { id: 'eurostat-pending-RO', code: 'S3', unit: 'pend', q: 'migr_asypenctzm?geo=RO&citizen=TOTAL&sex=T&age=TOTAL&unit=PER&sinceTimePeriod=2026-01',
      name: { en: 'Applications still pending', ro: 'Cereri în curs de soluționare', uk: 'Заяви, що ще розглядаються' },
      home: { en: 'Never published.', ro: 'Nepublicat niciodată.', uk: 'Ніколи не публікувалося.' }, never: true },
    { id: 'eurostat-decisions-RO', code: 'S2', unit: 'dec', q: 'migr_asydcfstq?geo=RO&citizen=TOTAL&sex=T&age=TOTAL&decision=TOTAL&unit=PER&sinceTimePeriod=2025-Q1',
      name: { en: 'First-instance decisions', ro: 'Decizii în primă instanță', uk: 'Рішення першої інстанції' },
      home: { en: 'One PDF a year, about 105 days after the year ends.', ro: 'Un PDF pe an, la circa 105 zile după încheierea anului.', uk: 'Один PDF на рік, приблизно через 105 днів після кінця року.' } }
  ];
  var nf = new Intl.NumberFormat(LANG === 'ro' ? 'ro-RO' : LANG === 'uk' ? 'uk-UA' : 'en-GB');
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var days = function (iso) { var d = new Date(iso); return isNaN(d) ? null : Math.max(0, Math.floor((Date.now() - d.getTime()) / 864e5)); };
  var dmy = function (iso) { var d = new Date(iso); return isNaN(d) ? '' : d.toLocaleDateString(LANG === 'ro' ? 'ro-RO' : LANG === 'uk' ? 'uk-UA' : 'en-GB', { day: 'numeric', month: 'short', year: 'numeric' }); };

  function timed(url, ms) {
    var ctl = window.AbortController ? new AbortController() : null;
    var to = setTimeout(function () { if (ctl) ctl.abort(); }, ms);
    return fetch(url, ctl ? { signal: ctl.signal, cache: 'no-store' } : { cache: 'no-store' })
      .then(function (r) { clearTimeout(to); if (!r.ok) throw new Error(r.status); return r.json(); });
  }
  function lastValue(js) { // JSON-stat 2.0, one series: the latest period that has a value
    var idx = js.dimension.time.category.index, inv = {}, best = -1;
    Object.keys(idx).forEach(function (k) { inv[idx[k]] = k; });
    Object.keys(js.value || {}).forEach(function (k) { if (+k > best) best = +k; });
    return best < 0 ? null : { period: inv[best], value: js.value[best], updated: js.updated };
  }
  var OBS = null;
  function observatory() { return OBS || (OBS = timed('../observator/latest.json', 8000).catch(function () { return null; })); }

  function skeleton() {
    box.innerHTML = ROWS.map(function (r) {
      return '<div class="lp-row" data-id="' + r.id + '"><div class="lp-stat"><span class="lp-code">' + r.code + '</span><b>' + esc(r.name[LANG] || r.name.en) + '</b></div>' +
        '<div class="lp-lux"><span class="lp-k">' + esc(D.lux) + '</span><div class="lp-v">—</div><small class="lp-u"></small></div>' +
        '<div class="lp-home' + (r.never ? ' is-never' : '') + '"><span class="lp-k">' + esc(D.home) + '</span><p>' + esc(r.home[LANG] || r.home.en) + '</p><small class="lp-ckan"></small></div></div>';
    }).join('');
  }
  function fill(row, v, fallback) {
    var el = box.querySelector('[data-id="' + row.id + '"]');
    if (!el) return;
    var d = days(v.updated);
    el.querySelector('.lp-v').innerHTML = '<b>' + nf.format(v.value) + '</b> <span>' + esc(D[row.unit]) + ' · ' + esc(v.period) + '</span>';
    el.querySelector('.lp-u').innerHTML = fallback ? '<i class="lp-fb">' + esc(D.fb) + '</i>' :
      '<i class="lp-beat" aria-hidden="true"></i>' + esc(D.upd) + ' ' + esc(d == null ? '' : D.ago(d));
    el.classList.add('is-in');
  }
  function fromObservatory(row) {
    return observatory().then(function (o) {
      var s = o && o.sources && o.sources[row.id];
      if (!s || !s.latest_periods) return null;
      return { period: s.latest_periods[s.latest_periods.length - 1], value: null, updated: s.updated };
    });
  }
  function ask() {
    btn.disabled = true; btn.textContent = D.asking;
    box.querySelectorAll('.lp-row').forEach(function (r) { r.classList.remove('is-in'); r.querySelector('.lp-v').textContent = '…'; r.querySelector('.lp-u').textContent = ''; });
    var jobs = ROWS.map(function (row) {
      return timed(EU + row.q, 20000).then(lastValue).then(function (v) { if (!v) throw 0; fill(row, v, false); })
        .catch(function () {
          return fromObservatory(row).then(function (v) {
            var el = box.querySelector('[data-id="' + row.id + '"]');
            if (v && el) { el.querySelector('.lp-v').innerHTML = '<span>' + esc(v.period) + '</span>'; el.querySelector('.lp-u').innerHTML = '<i class="lp-fb">' + esc(D.fb) + ' · ' + esc(dmy(v.updated)) + '</i>'; el.classList.add('is-in'); }
            else if (el) el.querySelector('.lp-v').textContent = '—';
          });
        });
    });
    jobs.push(timed(CKAN, 12000).then(function (j) {
      var p = j && j.result && j.result.results && j.result.results[0];
      if (!p) return;
      var el = box.querySelector('[data-id="eurostat-asy-RO"] .lp-ckan'), d = days(p.metadata_modified);
      if (el) el.innerHTML = '<i class="lp-beat" aria-hidden="true"></i>' + esc(D.igi) + ': “' + esc(p.title) + '”, ' + esc(D.ago(d));
    }).catch(function () {
      var el = box.querySelector('[data-id="eurostat-asy-RO"] .lp-ckan');
      if (el) el.innerHTML = '<i class="lp-no" aria-hidden="true"></i>' + esc(D.ckanNo);
    }));
    Promise.all(jobs).then(function () {
      btn.disabled = false; btn.textContent = D.again;
      if (stamp) stamp.textContent = D.at + new Date().toLocaleTimeString(LANG === 'ro' ? 'ro-RO' : LANG === 'uk' ? 'uk-UA' : 'en-GB', { hour: '2-digit', minute: '2-digit' }) + '.';
    });
  }
  skeleton();
  btn.textContent = D.ask;
  btn.addEventListener('click', ask);
})();
