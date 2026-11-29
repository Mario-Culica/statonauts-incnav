/* Adapted from the supplied app (archive IncNav_Team4_complet.zip). Same rules and interventions, plus one Statonauts correction: D3 is capped at D1 (ODIN rule). */
function createTeam4Engine(D){
  const STATS = [["S1", "Asylum applications (flow)"], ["S2", "First-instance decisions"], ["S3", "Pending applications (stock)"], ["S4", "Refugees & intl. protection beneficiaries (stock)"], ["S5", "Temporary protection or similar (stock)"], ["S6", "Stateless persons (stock)"], ["S7", "Internally displaced persons (stock)"]];
  const DIMS = [["sex", "Sex"], ["age", "Age, standard classes"], ["cit", "Citizenship / country of origin"], ["loc", "Sub-national location"], ["dis", "Disability (e.g. Washington Group)"]];
  const META = [["pop", "Definition of the population covered"], ["concept", "Statistical concept & unit (flow or stock)"], ["period", "Reference period"], ["producer", "Producer"], ["date", "Release date"], ["licence", "Open licence"], ["method", "Methodology, notes or contact"]];
  const FIND = [["link", "Producer's statistics page links to the datasets"], ["portal", "Datasets listed on the national open-data portal"], ["nso", "National statistics office publishes these statistics"], ["calendar", "Release calendar announced in advance"], ["stable_site", "Producer website reachable on repeated checks"], ["stable_portal", "Open-data portal reachable on repeated checks"]];
  /* 3 indicatori, fiecare cu componentele lui. I1 și I2 urmează cei doi indicatori ilustrativi din Background paper IncNav; I3 răspunde la întrebările „cât de des” și „cât de detaliat” din Task Outline. */
  const GROUPS = [
    { code: "I1", ro: "Disponibilitate și găsire", en: "Availability and findability", parts: ["D1", "D7"], q_ro: "Statisticile există pe canalul național și pot fi găsite?", q_en: "Do the statistics exist on the national channel and can they be found?" },
    { code: "I2", ro: "Format deschis și documentat", en: "Open, documented format", parts: ["D2", "D5", "D6"], q_ro: "Se pot descărca într-un format deschis, cu definiții, și se potrivesc cu referința?", q_en: "Can they be downloaded in an open format, with definitions, and do they match the reference?" },
    { code: "I3", ro: "Actualitate și detaliu", en: "Timeliness and detail", parts: ["D3", "D4"], q_ro: "Sunt la zi și defalcate pe sex, vârstă, cetățenie, loc, dizabilitate?", q_en: "Are they up to date and broken down by sex, age, citizenship, location, disability?" }
  ];
  /* Statonauts (codebook L2): „protected” = defalcare publicată, cu celule suprimate după o regulă documentată; contează ca „yes”, ca protecția să nu fie penalizată. */
  const TRI = { yes: 1, protected: 1, partial: 0.5, no: 0 };
  const KEY = "incnav-dissemination-tool-v2";
  const cohType = { "coerent": "aligned", "diferență minoră (2–5%)": "aligned", "diferență neexplicată (>5%)": "aligned", "coerent doar cu o definiție nepublicată": "undocumented", "conflict de concept": "different", "concepte diferite": "different" };
  const cohEN = { C01: "Asylum applications 2022", C02: "Asylum applications 2023", C03: "Asylum applications 2024", C04: "Asylum applications 2025 (press release)", C05: "Asylum applications Jan–Aug 2026", C06: "Asylum applications 2025 (open-data files)", C07: "Asylum applications Oct 2026 (open-data file)", C08: "Temporary protection, end 2023", C09: "Temporary protection, 2024", C10: "Temporary protection, 2025", C11: "Temporary protection, Sep 2026", C12: "Stateless persons 2021 (Census vs UNHCR)", C13: "Stateless persons (INS Census vs INS→Eurostat)" };

  function romania() {
    const core = {};
    STATS.forEach(([k]) => { core[k] = k === "S7" ? { applies: false, a: 0, b: 0, c: 0 } : { applies: true, a: Math.max(D.matrix[k].INS_TEMPO, D.matrix[k].INS_census), b: D.matrix[k].IGI_web, c: D.matrix[k].IGI_opendata }; });
    return {
      country: "Romania (pilot example)", ch: ["INS · TEMPO & Census", "IGI · website", "IGI · data.gov.ro"], core,
      lag: D.timeliness.monthly_median_lag_last12, exp: 24, pub: Math.round(D.timeliness.regularity_24m * 24),
      dims: { sex: "yes", age: "partial", cit: "no", loc: "no", dis: "no" }, cells: "no",
      meta: { pop: "no", concept: "partial", period: "yes", producer: "yes", date: "yes", licence: "yes", method: "no" },
      coh: D.coherence.map(c => ({ label: cohEN[c.id] || c.comparatie, nat: c.valoare_nationala, ref: c.valoare_eurostat, type: cohType[c.verdict] || "aligned" })),
      find: { link: "no", portal: "yes", nso: "partial", calendar: "no", stable_site: "partial", stable_portal: "yes" },
    };
  }
  const lagScore = d => d <= 30 ? 1 : d <= 60 ? 2 / 3 : d <= 90 ? 1 / 3 : 0;
  const cohPts = c => {
    const n = Number(c.nat), r = Number(c.ref);
    if (c.type === "undocumented") return 0.25;
    if (c.type === "different") return 0;
    if (!r || isNaN(n)) return null;
    const d = Math.abs((n - r) / r * 100);
    return d <= 2 ? 1 : d <= 5 ? 0.5 : 0;
  };
  function score(st) {
    const app = STATS.filter(([k]) => st.core[k].applies);
    const best = k => Math.max(+st.core[k].a, +st.core[k].b, +st.core[k].c);
    const n = app.length || 1;
    const d1 = 100 * app.filter(([k]) => best(k) >= 1).length / n;
    const d2 = 100 * app.reduce((a, [k]) => a + ({ 0: 0, 1: 0, 2: .5, 3: 1 })[best(k)], 0) / n;
    const hasStruct = app.some(([k]) => best(k) >= 2);
    const reg = st.exp > 0 ? Math.min(1, st.pub / st.exp) : 0;
    const d3raw = hasStruct ? 100 * (0.5 * lagScore(+st.lag) + 0.5 * reg) : 0;
    // Statonauts: regula ODIN (fișa ODD 17.18.1) – un element de calitate nu poate depăși acoperirea.
    // Actualitatea se măsoară doar pe seriile care există, deci e plafonată la disponibilitate (D1).
    const d3 = Math.min(d3raw, d1);
    const d4 = 100 * DIMS.reduce((a, [k]) => a + TRI[st.dims[k]], 0) / DIMS.length;
    const d5 = 100 * META.reduce((a, [k]) => a + TRI[st.meta[k]], 0) / META.length;
    const pts = st.coh.map(cohPts).filter(v => v != null);
    const d6 = pts.length ? 100 * pts.reduce((a, b) => a + b, 0) / pts.length : null;
    const d7 = 100 * FIND.reduce((a, [k]) => a + TRI[st.find[k]], 0) / FIND.length;
    const r1 = x => x == null ? null : Math.round(x * 10) / 10;  // same rounding as analysis/pipeline.py
    const v = { D1: r1(d1), D2: r1(d2), D3: r1(d3), D4: r1(d4), D5: r1(d5), D6: r1(d6), D7: r1(d7) };
    const vals = Object.values(v).filter(x => x != null);
    // Statonauts: cele 7 componente sunt grupate în 3 indicatori (I1–I3). Scorul rămâne media celor 7 componente.
    const grp = {};
    GROUPS.forEach(g => { const xs = g.parts.map(p => v[p]).filter(x => x != null); grp[g.code] = xs.length ? r1(xs.reduce((a, b) => a + b, 0) / xs.length) : null; });
    return { ind: v, groups: grp, dim: vals.reduce((a, b) => a + b, 0) / vals.length, hasStruct, d3raw: r1(d3raw) };
  }
  const E = {score,romania};
  const base = E.romania(), b0 = E.score(base).dim;
  const ci = lbl => base.coh.findIndex(c => c.label.startsWith(lbl));
  const align = (st, lbl) => { const i = ci(lbl); if (i >= 0) { st.coh[i].type = "aligned"; st.coh[i].nat = st.coh[i].ref; } };
  const FIX = [
    ["IGI", "Add a definitions sheet to every monthly open-data file: who is covered, flow or stock, rounding", "D5 · D6", st => { st.meta.pop = "yes"; st.meta.concept = "yes"; align(st, "Asylum applications 2025 (open-data"); align(st, "Asylum applications Oct 2026"); }],
    ["IGI", "Publish asylum applications for all citizenships as open data, by citizenship, sex and standard age classes", "D2 · D4", st => { st.core.S1.c = 3; st.dims.cit = "yes"; st.dims.age = "yes"; }],
    ["IGI", "Publish the stock of refugees and beneficiaries of international protection as open data", "D1 · D2", st => { st.core.S4.c = 3; }],
    ["IGI", "Publish pending asylum cases (stock) as monthly open data", "D1 · D2", st => { st.core.S3.c = 3; }],
    ["IGI + Eurostat", "Publish the temporary-protection stock, state whether it is a stock or a cumulative count, and reconcile the 2024 gap", "D2 · D6", st => { st.core.S5.c = 3; align(st, "Temporary protection, 2024"); align(st, "Temporary protection, 2025"); align(st, "Temporary protection, Sep 2026"); }],
    ["IGI", "Link the data.gov.ro datasets from igi.mai.gov.ro/statistici and cite them in bulletins and reports", "D7", st => { st.find.link = "yes"; }],
    ["IGI", "Announce a release calendar for the monthly files", "D7", st => { st.find.calendar = "yes"; }],
    ["IGI", "Add a methodology and contact note to each dataset", "D5", st => { st.meta.method = "yes"; }],
    ["IGI", "Add a county or region breakdown", "D4", st => { st.dims.loc = "yes"; }],
    ["INS", "Publish in TEMPO the annual stateless count it already sends to Eurostat; explain how it differs from the census figure (61 vs 297)", "D2 · D6 · D7", st => { st.find.nso = "yes"; st.core.S6.a = 3; align(st, "Stateless persons 2021"); align(st, "Stateless persons (INS"); }],
    ["IGI / MAI", "Keep the statistics pages reliably reachable (intermittent 502 errors during collection)", "D7", st => { st.find.stable_site = "yes"; }],
    ["IGI + INS", "Collect and publish a disability breakdown (Washington Group short set)", "D4", st => { st.dims.dis = "yes"; }],
    // Statonauts, 28.11.2026: cele două goluri rămase după primele 12 intervenții (D2 83,3 și D6 96,2). Ambele sunt doar publicare.
    ["IGI", "Publish first-instance asylum decisions monthly as open data, by decision type and citizenship (today only in the annual evaluation PDF)", "D2", st => { st.core.S2.c = 3; }],
    ["IGI + Eurostat", "Reconcile the annual asylum totals with Eurostat and publish the explanation (Dublin cases, revisions)", "D6", st => { st.coh.forEach(c => { if (c.label.startsWith("Asylum applications 20")) { c.type = "aligned"; c.nat = c.ref; } }); }],
  ];

return {score,romania,fixes:FIX,groups:GROUPS};
}
if(typeof module!=="undefined")module.exports={createTeam4Engine};
