# Documentația de replicare · IncNav Data Dissemination · Statonauts (Team 4)

Ghidul acesta permite unui alt analist (a) să reproducă fiecare cifră pentru România și (b) să aplice indicatorii în altă țară. Toate intrările sunt publice.

**Structura.** Scorul are 3 indicatori, fiecare media componentelor lui: I1 Disponibilitate și găsire (D1, D7), I2 Format deschis și documentat (D2, D5, D6), I3 Actualitate și detaliu (D3, D4).
- **Metodologia curentă, v2.2:** scorul dimensiunii e media celor 3 indicatori, iar fiecare publicare e creditată pentru partea din populație pe care o acoperă (secțiunea B, pasul 9).
- **Baseline-ul v1:** scorul era media cu ponderi egale a celor 7 componente.
- **Diagnosticul** are două părți: canalul (C1–C4) și limba (C5).

## A. Reproducerea pilotului României

Intrările brute (549 de fișiere, circa 970 MB) nu sunt în repository. `data/team4/DATE_BRUTE.md` explică de unde vine fiecare grup, iar `DATE_BRUTE_manifest.csv` listează fiecare fișier cu mărimea, SHA-256 și URL-ul public. Din `data/team4/`:

```bash
unzip statonauts_date_brute_2026-11-24.zip   # pachetul de date deschise, publicat separat
bash descarca_surse.sh                       # PDF-urile și paginile publice, verificate față de manifest
bash run_all.sh                              # reface fiecare cifră, tabel, figură și aplicația
```

**Cerințe:**
- Python 3.12, singura versiune testată (3.9 nu e testat, vezi AUD-22).
- Prima rulare creează `analysis/.venv` cu pachetele fixate din `analysis/requirements.txt`: numpy 2.0.2, scipy 1.13.1, statsmodels 0.14.6, matplotlib 3.9.4, PyMuPDF 1.26.5.
- Semințele aleatoare sunt fixate (2026).

| Pas | Script | Rezultat |
|---|---|---|
| 1 | `_evidenta/build_inventar.py` | `_evidenta/inventar_dovezi.csv`: un rând pe sursă (URL, data accesării, status HTTP, format, cum a fost salvată, starea dovezii) |
| 2 | `analysis/pipeline.py` | `analysis/out/indicator_scores.csv`, `coherence_checks.csv`, `igi_opendata_releases.csv`, `igi_regularity_24m.csv`, `igi_bulletins_timeline.csv`, `results.json` |
| 3 | `analysis/statistica.py` | `analysis/statistica/*.csv`, `*.png`, `rezultate.json`, `teste_primare_holm.csv` |
| 4 | `analysis/build_app.py` | `analysis/app/index.html` (aplicația interactivă) |
| 5 | `analysis/v2/metodologie_v2.py` | `analysis/v2/rezultate_v2.json`, `coduri_v2.json` (metodologia v2.2) |
| 6 | `analysis/incnav_x/integrate.py` | `analysis/incnav_x/results/` (IncNav-X; cu `--colectare` interoghează și sursele live) |

Intrările brute sunt deja în dosar:
- extrasele Eurostat SDMX-CSV;
- PDF-urile și XLSX-urile IGI;
- catalogul data.gov.ro (JSON);
- metadatele INS TEMPO;
- extrasele din API-ul UNHCR;
- documentele EGRISS, ODIN și SPI.

Fiecare element e listat cu URL-ul sursei în `SURSE.md`. Pentru actualizare, se repetă apelurile de mai jos. Rezultatele se vor schimba dacă sursele au fost revizuite.

### Apelurile de acces la date folosite

| Sursa | Apelul |
|---|---|
| Eurostat (SDMX 2.1) | `https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/MIGR_ASYAPPCTZM/M......RO?format=SDMX-CSV&startPeriod=2022-01` (și MIGR_ASYTPSM, MIGR_ASYPENCTZM cu 5 puncte, MIGR_ASYDCFSTQ cu `Q......RO`). Extrasele mari intră în coadă: se repetă apelul după circa un minut |
| Eurostat, serii suplimentare pentru România | `.../data/MIGR_RESVALID/A...PER.TOTAL.RO` (motivele RFG, SPROT), `.../data/MIGR_POP1CTZ/A.STLS+TOTAL+UA.TOTAL.NR.T.RO`, `.../data/MIGR_ASYUNAA/A.TOTAL.T.PER.TOTAL.RO` (toate `?format=SDMX-CSV`) |
| UNHCR, demografie | `https://api.unhcr.org/population/v1/demographics/?coa=ROM&yearFrom=2022&yearTo=2026` |
| Eurostat, toate țările (H2) | `.../data/MIGR_ASYTPSM/M.PER.TOTAL.T.TOTAL.?format=SDMX-CSV&startPeriod=2022-03` și la fel pentru MIGR_ASYTPFM |
| portalul național de date deschise (CKAN) | `https://data.gov.ro/api/3/action/package_search?fq=organization:inspectoratul-general-pentru-imigrari&rows=200` |
| UNHCR Refugee Data Finder | `https://api.unhcr.org/population/v1/population/?yearFrom=2016&yearTo=2026&coa=ROM` (codul UNHCR **ROM**, nu codul ISO ROU); și `asylum-applications/`, `asylum-decisions/` cu `coo_all=true`. Observatorul IncNav-X folosește `coa_all=true` și filtrează după `coa_iso` |
| recensământul INS 2021 | `https://www.recensamantromania.ro/wp-content/uploads/2023/05/Tabel-1.18.xls` (populația rezidentă după cetățenie; coloana „Apatrid” = apatrizi) |
| portalul european de date (între țări) | `https://data.europa.eu/api/hub/search/search?q=asylum OR refugee OR refugees OR "temporary protection" OR stateless OR "international protection" OR "displaced"&filter=dataset&limit=100&page=N` (întoarce scorul oficial MQA pe fiecare set) |
| SPI al Băncii Mondiale (verificarea validității) | `https://api.worldbank.org/v2/country/AUT;BEL;…/indicator/IQ.SPI.PIL2?format=json&date=2019:2025` (și IQ.SPI.OVRL, PIL1–PIL5), salvat în `comparatie_tari/worldbank_SPI_31_tari_accesat_2026-11-24.csv` |
| INS TEMPO | `http://statistici.insse.ro:8077/tempo-ins/matrix/matrices?lang=ro` (lista tabelelor) și `.../matrix/<COD>` (metadatele). Interfața web funcționează doar la `http://statistici.insse.ro:8077/tempo-online/` |

## B. Aplicarea în altă țară

### Pasul 1: lista statisticilor de bază
Se folosește lista EGRISS de mai jos și se marchează cele care nu se aplică (de exemplu IDP în cele mai multe țări UE).

| ID | Statistica | Populația EGRISS |
|---|---|---|
| S1 | cereri de azil (flux) | solicitanți de azil (IRRS) |
| S2 | decizii în primă instanță | solicitanți de azil / refugiați (IRRS) |
| S3 | cereri în curs (stoc) | solicitanți de azil (IRRS) |
| S4 | refugiați și beneficiari de protecție internațională (stoc) | refugiați (IRRS) |
| S5 | protecție temporară sau similară (stoc) | situații asemănătoare refugiaților (IRRS) |
| S6 | apatrizi (stoc) | apatrizi (IROSS) |
| S7 | persoane strămutate intern (stoc) | IDP (IRIS), unde e cazul: numitorul devine 7, iar scorul pe nucleul de 6 se raportează separat |

### Pasul 2: canalele naționale
Cel mult trei:
- baza de date a institutului național de statistică;
- site-ul ministerului sau al agenției producătoare;
- portalul național de date deschise.

Republicatorii internaționali (Eurostat, UNHCR) sunt surse de referință, nu canale naționale.

### Pasul 3: codarea fiecărei statistici pe canal (codebook)

| Nivel | Cod când… | Exemplu (România) |
|---|---|---|
| 0 | nicio cifră publică găsită pentru ultimele 24 de luni | INS TEMPO: niciun tabel despre azil |
| 1 | cifra e publicată doar în text, PDF, comunicat sau imagine | raportul anual IGI: deciziile din 2024 |
| 2 | structurat (CSV, XLSX, API), dar parțial: o subpopulație, alt concept (flux în loc de stoc) sau un domeniu nedocumentat | XLSX-ul IGI: foaia de azil acoperă doar ucrainenii |
| 3 | structurat, toată populația, conceptul declarat | Eurostat SDMX (doar ca referință) |

Reguli:
- Se codează **cel mai bun** canal pentru fiecare statistică.
- Se notează fișierul de dovadă și o notă de un rând în `analysis/input/coding_sheet_core_statistics.csv`. Un șablon gol e în `analysis/input/TEMPLATE_coding_sheet.csv`.
- Doi codori lucrează independent, iar dezacordurile se rezolvă prin discuție. Se raportează κ Cohen.
- **În v2.2** se codează și acoperirea (`coverage_share`) și publicarea completă separată, dacă există (fișa `analysis/v2/coding_sheet_v2_blank.csv`).

### Pasul 4: actualitatea (D3)
Datele de publicare se iau din API-ul portalului (`metadata_created`). Apoi se calculează:
- **întârzierea** = data publicării − sfârșitul perioadei de referință;
- **regularitatea** = perioade publicate ÷ perioade așteptate în ultimele 24 de luni.

**Scorul în v2.2:** 0,5 × scorul întârzierii + 0,5 × regularitatea. Scorul întârzierii e 1 până la D zile, ⅔ până la 2D, ⅓ până la 3D, apoi 0, unde D = 30 pentru datele lunare, 45 pentru cele trimestriale și 90 pentru cele anuale.

**În v1** pragurile erau 30/60/90 pentru toate statisticile, cu plafonul ODIN D3 = min(D3, D1). Actualitatea nu putea depăși disponibilitatea, pentru ca o țară care publică repede o singură statistică să nu pară la zi în ansamblu. Pentru România, D3 era calculat 100 și plafonat la 66,7. v2 renunță la plafon, pentru că D3 e acum măsurat pe fiecare statistică.

### Pasul 5: dezagregarea (D4) și semnalul de protecție
În cel mai bun set național structurat se verifică cinci defalcări: cele patru din IRRS, plus dizabilitatea, pe care Task Outline o numește.

| Defalcare | Da (1) | Parțial (0,5) | Nu (0) |
|---|---|---|---|
| sex | M/F (+ necunoscut) | – | lipsește |
| vârstă | clase compatibile IRRS/Eurostat (< 14, 14–17, 18–34, 35–64, 65+) | alte clase | lipsește |
| cetățenie / țara de origine | lista completă | doar primele N | lipsește |
| localizare subnațională | NUTS 2/3 sau echivalent | câteva regiuni sau instituții | lipsește |
| dizabilitate | setul scurt Washington Group sau echivalent | orice altă variabilă de dizabilitate | lipsește |

**Semnalul de protecție:** e un risc contextual, nu un prag universal. Se ridică atunci când celulele nenule mici sunt publicate fără rotunjire, suprimare sau agregare. Se ține cont de granularitate, de combinațiile sensibile și de posibilitatea de diferențiere (`AUDIT_METODOLOGIC_V2.md` §2.5).

### Pasul 6: metadatele (D5)
Pentru fiecare publicare se verifică șase elemente: populația acoperită, conceptul și unitatea (flux sau stoc), perioada de referință, producătorul, data publicării, metodologia, notele și contactul. Fiecare element trebuie să fie prezent **și corect**: da = 1, parțial = 0,5, nu sau greșit = 0. În v1 erau șapte elemente, cu licența; în v2, licența a trecut la D2.

### Pasul 7: coerența (D6)
**În v2.2,** se folosesc 6 locuri fixe (S1, S2, S5 × ultimii doi ani), comparate cu o sursă de referință pentru aceeași perioadă: Eurostat în UE și AELS, UNHCR RDF în rest.

| Situație | Puncte |
|---|---|
| același concept, diferență ≤ 2% | 1 |
| același concept, diferență 2–5% | 0,5 |
| cifra națională nepublicată sau concept necomparabil | 0 |
| loc neverificat de noi | necunoscut (0,5, cu limite) |

Ca să se separe o diferență reală de rotunjire: cu valori lunare întregi rotunjite la cel mai apropiat multiplu de 5, fiecare lună diferă cu cel mult 2, deci o sumă anuală cu cel mult ±24 (σ = 5 și ±30 în aproximarea continuă). O diferență peste 24 nu poate fi rotunjire; e o limită aritmetică, nu un test.

### Pasul 8: găsibilitatea și accesul (D7)
Cinci verificări (în v2, neutre instituțional):
- pagina de statistici a producătorului trimite la seturi;
- seturile sunt listate pe portalul național de date deschise;
- există un calendar de publicare anunțat;
- site-ul producătorului e accesibil la verificări repetate;
- portalul e accesibil la verificări repetate.

Pentru fiecare acces eșuat se notează statusul HTTP și ora.

### Pasul 9: scorul și testarea
- **v2.2 (principal):**
  - comanda: `python analysis/v2/metodologie_v2.py` → `analysis/v2/rezultate_v2.json`;
  - rezultatele așteptate: România **42,5** (interval 90%: 29,2–58,6, P(≥ 50) = 0,21; necunoscutele limitate la 40,6–44,3), Bulgaria 43,0, Polonia 68,3;
  - calea de politici: 87,0 după 12 propuneri, 93,4 după 14 și 100 după 18;
  - `reproducere.html` recalculează v2.2 în browser din `analysis/v2/coduri_v2.json` și o compară cu rezultatul Python.
- **Fișele de codare v2.2:** `analysis/v2/coding_sheet_v2_blank.csv` (pentru orice țară nouă), `coding_sheet_v2_RO_BG_PL_ai_assisted.csv` (completată; asistată de AI, preliminară) și `coding_sheet_v2_instructions.txt`. Se regenerează cu `python analysis/v2/export_fisa_codare_v2.py analysis/v2/coduri_v2.json analysis/v2`.
- **Monte Carlo:** ponderi Dirichlet, praguri ±5, coduri parțiale ±0,25. Se raportează P(categorie) în locul unei singure categorii ori de câte ori probabilitatea e sub 0,8.
- **Baseline-ul v1:** România **49,8** (interval 90%: 39,7–58,8, P(ridicat sau mai bine) ≈ 0,50); fără plafon ar fi 54,6.
- **Verificare fără Python:**
  - `node scripts/sensibilitate_plafon_odin.js` rulează aceeași simulare Monte Carlo v1, cu și fără plafon;
  - `node tests/team4.test.cjs` verifică motorul v1 al aplicației (49,8; 100 cu toate cele 14 corecturi și 97,1 cu primele 12; D3 ≤ D1 în toate cele 16.384 de combinații).
- **IncNav-X:** `python analysis/incnav_x/integrate.py`, apoi `python tests/test_incnavx.py` (35 de teste).

Aplicația interactivă (secțiunea *Evaluează o țară*) implementează pașii 3–9 pentru introducerea manuală și exportă JSON/CSV.

## C. Testele statistice (analiza României)

| Ipoteza | Testul | De ce acest test |
|---|---|---|
| H1 subpopulație | McNemar exact, Wilcoxon cu ranguri cu semn, CCC Lin (IC bootstrap), Bland–Altman | date lunare pereche, n = 22, nenormale |
| H2 stoc vs cumul | binomial pe scăderile lunare, OLS ΔStoc ~ acordări, percentila între țări | testează semnătura unui cumul (intercept = 0, pantă = 1) |
| H3 actualitate | Mann–Whitney U, Hodges–Lehmann cu IC bootstrap, δ Cliff, Fisher exact, τ Kendall, Theil–Sen | întârzieri asimetrice, grupuri inegale |
| H4 coerență | limita deterministă de rotunjire (testul z într-un model de rotunjire uniformă, păstrat ca istoric) | separă rotunjirea de diferențele reale |
| H5 celule mici | Wilson IC, descriptiv (binomialul față de 0 nu are sens) | proporții cu n mic |
| H6 utilizarea datelor | regula v2 (`analysis/data_use_rules.py`); validare cu κ Cohen pe un eșantion codat manual | v1 retrasă (κ = 0); v2 de validat pe un eșantion nou |
| H7 sensibilitate | Monte Carlo Dirichlet, Spearman ρ | sensibilitatea globală la ponderi |

Corecția Holm se aplică pe familia de 8 teste (H1 e post-hoc): `analysis/statistica/teste_primare_holm.csv`.

## D. Limite cunoscute pentru replicare

- Eurostat revizuiește datele, deci valorile pot diferi de ale noastre după 24.11.2026.
- Unele site-uri naționale blochează accesul automat (403/502). Fiecare eșec se notează cu ora, iar accesul se reîncearcă dintr-un browser.
- Codarea nivelurilor 1 și 2 cere judecată. Se folosesc doi codori.
