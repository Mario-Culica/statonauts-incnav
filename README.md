# Statonauts – IncNav Data Dissemination

Team **Statonauts** (Team 4), UNHCR Datathon 2026 “Counted in”. IncNav dimension: **Data Dissemination**. Pilot country: Romania.

**Jury: start with [`JURY_START.md`](JURY_START.md)** (the five deliverables, how to check the score in two minutes, where each hard question is answered). The deliverables named for submission (Statonauts_DeliverableName) are in [`submission/`](submission/README.md).

**The question:** can someone find out, from public sources, how many refugees, asylum seekers, beneficiaries of temporary protection and stateless persons live in a country, and do those statistics reach the public at home?

## The result

**Romania scores 47.2 out of 100: “low”.**
- 90% interval: 31.3–67.6.
- The score reaches 50 or more in 38% of 20,000 simulations (P(≥ 50) = 0.38).
- The 3 indicators: I1 Availability and findability **77.5**, I2 Open, documented format **39.6**, I3 Timeliness and detail **24.4**.
- The same method applied to two more countries (AI-assisted coding, checked blind by two people and adjudicated at the source by two professors from the University of Bucharest): Bulgaria **55.0**, Poland **74.1**.
- The policy path for Romania: 47.2 → 84.6 after 12 proposals → 92.9 after 14 → 100 after 18. These are simulated scenarios on the real codes, not forecasts.

**Why the score is low:** the data exist, but they reach the public mostly through international channels. A diagnostic outside the score compares the channels on the same 13 statistics: **49** for the national channel, **66** for the international one (Eurostat, UNHCR).


The source of truth for every v2.2 figure is `data/team4/analysis/v2/rezultate_v2.json`.

**About the data:**
- All source data are real and public. They were collected and checked at source on 24 November 2026.
- Where a source publishes nothing, we write “unpublished”, not 0.
- Some material is not empirical. It is labelled as such: AI-assisted codes, simulated interventions, synthetic test countries, hypothetical costs. See “Limits” below.

**Where to start:**
- Taking over the project: read [`docs/echipa/FOR_COLLEAGUE_EN.md`](docs/echipa/FOR_COLLEAGUE_EN.md) (Romanian: [`docs/echipa/PENTRU_COLEG.md`](docs/echipa/PENTRU_COLEG.md)).
- Human validation: [`docs/echipa/HUMAN_TASKS_START_HERE_EN.md`](docs/echipa/HUMAN_TASKS_START_HERE_EN.md) and [`docs/echipa/START_HERE_HUMAN_VALIDATION_EN.md`](docs/echipa/START_HERE_HUMAN_VALIDATION_EN.md). The annotation lab starts with `bash run_annotation.sh`.
- For the jury: [`6_BIBLIOGRAPHY.md`](data/team4/deliverables/6_BIBLIOGRAPHY.md) (every source cited), [`CODEBOOK.md`](data/team4/deliverables/CODEBOOK.md), [`FINAL_SCORING_MATRIX.md`](data/team4/deliverables/FINAL_SCORING_MATRIX.md), [`JURY_DEFENCE.md`](data/team4/deliverables/JURY_DEFENCE.md), [`POINT_LOSS_REGISTER.md`](data/team4/deliverables/POINT_LOSS_REGISTER.md), [`REPRODUCIBILITY_REPORT.md`](data/team4/deliverables/REPRODUCIBILITY_REPORT.md).
- International pilot (Bulgaria, Poland): [`pages/pilot.html`](pages/pilot.html) and [`PILOT_INTERNATIONAL.md`](data/team4/deliverables/PILOT_INTERNATIONAL.md).

## Running the app

The pages read JSON files, so they need a local server. From the repository root:

```sh
python -m http.server 8765 --bind 127.0.0.1
```

Then open http://127.0.0.1:8765/. No other dependencies are needed. Fonts load from Google Fonts, so the full look needs an internet connection.

The app is in English. The navigation shows English page names, but the file names are unchanged (for example, “Explorer” is `pages/explorator.html`):

| Name in the nav | File | What it shows |
|---|---|---|
| Home | `pages/index.html` | the project and quick access to the analyses |
| Explorer | `pages/explorator.html` | the channel diagnostic C1–C4, maps, the 31-country comparison, filters, CSV export |
| (all pages) | `assets/js/lang.js`, `assets/js/palette.js` | EN / RO / UA switch in the header (full translation of Home, Key figures, Score a country, Observatory) and a quick search (Ctrl+K or "/") |
| Key figures | `pages/cifre.html` | the figures people ask for most, each with its source, definition, a reading warning, a permanent link, a ready citation and a draft message to the producer (IGI or INS) |
| Daily observatory | `pages/observator.html` | a GitHub job (`.github/workflows/observatory.yml`, daily) asks IGI's catalogue, Eurostat and UNHCR whether anything changed and publishes the changes, with an RSS feed (`observator/feed.xml`) |
| Score a country | `pages/evaluare.html` | the coding sheet as a form: fill it in or load a CSV, and D1–D7, I1–I3, the category and the bounds are computed as you type; download the sheet or the result |
| Country sheet | `pages/fisa.html?tara=RO` (BG, PL) | a one-page printable sheet per country, read from the result files |
| Statonauts Lab | `pages/laborator.html` | the dimension score, the 3 indicators and their components, monthly series, the intervention simulator |
| Analysis | `pages/analiza.html` | the full analysis: coding sheet, sensitivity, coherence checks, tests with Holm correction, recommendations, withdrawn conclusions, limits, the embedded notebook |
| Information loss and privacy | `pages/informatie.html` | how much of what is produced about asylum applicants reaches people, in bits (Shannon entropy); what each form of publication loses (rounding, grouping, delay); the privacy-utility frontier over 72 publishing policies |
| Sources | `pages/surse.html` | search and filters over the 333 records of the evidence inventory |
| Methodology | `pages/metodologie.html` | the indicators, formulas, the diagnostic (channel C1–C4, language C5) and the limits |
| Proposals | `pages/politici.html` | the policy proposals and who acts on each |
| IncNav-X | `pages/incnavx.html` | the research prototype (see below); offline demo: `pages/incnavx_offline.html` |
| International pilot | `pages/pilot.html` | Bulgaria and Poland, coded with the same codebook |
| Reproduction | `pages/reproducere.html` | recomputes the scores in the browser and checks them against the Python outputs and SHA-256 fingerprints |
| For the jury | `pages/juriu.html` | each question of the official scoring sheet, with the answer and a link to the evidence |
| UA · EN | `pages/ua.html` | the findings in Ukrainian and English, shared back with the people concerned, as EGRISS recommends |

Other pages:
- `pages/audit.html`: the scientific audit, run in the browser.
- `pages/recodare.html`: the form for the second human coder, with Cohen's kappa computed in the page.
- `validare/`: the Human Validation Lab.
- `submission/Statonauts_Pitch_interactive.html`: the same pitch as one file (18.5 MB, with the animations and the demo video) that opens with a double-click, without a server; send this one. Rebuild it with `python scripts/build_pitch_offline.py`. Only the web fonts and the live-app windows (key D) need the internet.
- `deck/pitch-10min/index.html`: the final pitch (10 minutes, 22 slides), with speaker notes; script `deck/pitch-10min/SPEECH_EN.md`, Romanian speaking guide `deck/pitch-10min/CUM_SA_VORBESTI.md`. Its figures come from `deck/pitch-10min/data.js`, generated by `python scripts/build_wow_data.py`.

## Reproducing the results

The raw data are not in git. The 207 open-data files (63.7 MB) are published as a GitHub Release, [`date-brute-2026-11-24`](https://github.com/razvanalecse/statonauts-incnav/releases/tag/date-brute-2026-11-24); [`data/team4/DATE_BRUTE.md`](data/team4/DATE_BRUTE.md) gives the download and unzip commands, and `data/team4/descarca_surse.sh` downloads the institutions' PDFs from their official URLs.

1. **The evidence pipeline:** `bash data/team4/run_all.sh`. It rebuilds the evidence inventory, the D1–D7 components, the statistical tests, EDA, ML, NLP, the 31-country comparison, the app data and the notebook. It needs Python ≥ 3.9 and `data/team4/analysis/requirements.txt`. It was tested on Windows 11 with Python 3.12.10.
2. **The score:** from `data/team4/`, run `python analysis/v2/metodologie_v2.py`. It writes `analysis/v2/rezultate_v2.json`. Expected: Romania 47.2, Bulgaria 55.0, Poland 74.1.
3. **IncNav-X:** `python data/team4/analysis/incnav_x/integrate.py`, then `python tests/test_incnavx.py` (35 of 35 tests pass). The end-to-end test, `python scripts/e2e_incnavx.py`, copies the inputs to a clean, short temporary path, reruns `integrate.py` and the tests, and compares the results. Its last result is in `data/team4/analysis/incnav_x/results/e2e.json`: exit 0, identical results for RO, BG and PL.
4. **Other checks:**
   - `node --test tests/team4.test.cjs`: the app engines and the SHA-256 register.
   - `python tests/test_v2_proprietati.py`: 17 property tests on synthetic test countries (needs the local server on port 8770).
   - `python scripts/verify_app_figures.py`: checks the figures shown in every app page against the result files. It reports v2.2 headline values that do not match `rezultate_v2.json`, older values shown without a version label, and leftover Romanian text. It needs the local server on port 8770 (`python validare/server.py`) and Playwright; Edge by default, or `VERIFY_BROWSER=chrome` / `chromium` on macOS and Linux (also for `check_pages_errors.py` and `tests/test_v2_proprietati.py`). The exit code is 1 if it finds a problem.
   - `python tests/test_score_coding_sheet_v2.py`: the coding-sheet scorer reproduces Romania, Bulgaria and Poland exactly.
   - The coding sheet `data/team4/analysis/v2/coding_sheet_v2_RO_BG_PL_ai_assisted.csv` is the authority for the v2.2 codes: `metodologie_v2.py` applies any code edited there and prints the change.
5. **Continuous integration:** `.github/workflows/checks.yml` runs all of the above that needs no raw data on every push and pull request (Linux, Python 3.9 and 3.12, Node, Chromium).
6. **Rebuilding the pages:** `python scripts/build_analysis.py` rebuilds `pages/analiza.html`. `python scripts/build_wow_data.py` regenerates the pitch data (`deck/pitch-10min/data.js`) from the result files.

## Structure

| Path | Contents |
|---|---|
| `index.html` | opens the app (redirects to `pages/index.html`, so the GitHub Pages address stays the same) |
| `pages/` | the pages of the web app (`pages/index.html` is the home page) |
| `assets/js/` | the app's scripts, including the scoring engines `team4-engine.js` (v1 baseline) and `team4-engine-v2.js` (v2.2) |
| `assets/css/` | the app's stylesheets |
| `assets/img/` | images used by the pages |
| `data/team4/` | data, analyses, results and deliverables |
| `data/team4/analysis/` | the Python analyses; `v2/` holds the scoring method, `incnav_x/` the IncNav-X prototype |
| `data/team4/deliverables/` | the deliverables in English (dimension card, rationale, analysis, replication, codebook, audit, jury material) |
| `data/team4/deliverables/ro/` | the Romanian versions of the deliverables |
| `data/team4/_evidenta/` | the evidence inventory (333 records) and its build script |
| `cod/` | PowerShell scripts, the team coding, the recoding sheet, data snapshots, the source register (`registru_surse.md`) |
| `recodare/` | the independent recoding sheet and `kappa_recodare.js` |
| `validare/` | the Human Validation Lab (do not edit `validare/adnotari/` by hand) |
| `deck/` | the final pitch `pitch-10min/` (10 minutes, 22 slides) with its script and Romanian speaking guide; `SIMULARE_JURIU.md`, a mock jury Q&A drill |
| `docs/` | background documents (RO and EN) |
| `docs/echipa/` | team guides: human tasks, the validation lab, the handover for a colleague (RO and EN) |
| `media/` | the project video, the poster, the QR code, screenshots (`preview/`) and video subtitles (`video/`) |
| `mentor/` | notes from the mentor meetings |
| `observator/` | the daily observatory feed (written by the scheduled GitHub workflow) |
| `scripts/` | build and check scripts, including `verify_app_figures.py` (figures shown against the results) and `check_pages_errors.py` (JavaScript errors, console errors and failed requests on every page) |
| `tests/` | the automated tests and their result files |
| `_legacy/app_ro_2026-12-01/` | a backup of the Romanian app, before the English translation |

## Documents and languages

- The deliverables and the hand-over notes are in English.
- Files with the suffix `_EN.md` are English translations of a Romanian original with the same base name. Examples: `INCNAVX_EN.md`, `CHANGELOG_EN.md`, `docs/echipa/HUMAN_TASKS_START_HERE_EN.md`, `docs/echipa/START_HERE_HUMAN_VALIDATION_EN.md`, `docs/echipa/FOR_COLLEAGUE_EN.md`. The IncNav-X API reference `data/team4/analysis/incnav_x/API.md` is generated in English directly from the docstrings.
- The Romanian versions of the deliverables are in `data/team4/deliverables/ro/`.
- A Romanian backup of the app is in `_legacy/app_ro_2026-12-01/`.
- Changes are logged in `data/team4/deliverables/CHANGELOG_EN.md`. Scores in older entries are historical.

## The method in brief

- **6 core statistics** (S1–S6): asylum applications, first-instance decisions, pending cases, the international protection stock, temporary protection, stateless persons. This is an operational selection informed by EGRISS IRRS and IROSS, not an official EGRISS list. IDPs (S7) count where they exist; not in Romania.
- **7 components, 3 indicators:**
  - I1 Availability and findability = mean of D1 Availability and D7 Findability.
  - I2 Open, documented format = mean of D2 Format and licence, D5 Metadata and D6 Coherence.
  - I3 Timeliness and detail = mean of D3 Timeliness and D4 Disaggregation.
- **The score** is the mean of the 3 indicators.
- **Rules:**
  - One defect is scored in one component only.
  - The denominator is always the 6 statistics, so publishing more never lowers the score.
  - Each release is credited by the share of the population it covers.
  - “Unknown” is not 0: it takes 0.5, and the bounds are reported (Romania 42.1–55.4).
- **The diagnostic** (outside the score): channel C1–C4 (national vs international, on 13 statistics) and language C5. It explains the gaps and is not added to the score.
- **Do no harm:** small cells are a separate flag, not part of the score.

Full definitions: `pages/metodologie.html`, `CODEBOOK.md` and `METHODOLOGY_AUDIT_V2.md`.

## IncNav-X (research prototype, 1 December 2026)

IncNav-X extends the Data Dissemination dimension with six modules: Knowledge Graph, Invisibility Index, Adversarial Audit, User-Centric Retrieval, Digital Twin and Continuous Observatory. It runs on Romania's real data.
- The app: `pages/incnavx.html`.
- The code: `data/team4/analysis/incnav_x/`.
- The documentation: `data/team4/deliverables/INCNAVX_EN.md`.
- The headline score stays the published one (Romania 47.2). IncNav-X does not replace it.
- The user-centred measure U is a model. It is not calibrated, and no user data have been collected yet.

## Limits

- **AI-assisted coding:** the code and the documents were written with AI assistance. The per-statistic codes were extracted from the archived files with AI assistance. The Bulgaria and Poland codes are AI-assisted, checked blind by two people and adjudicated.
- **Human validation:** two blind coders are done and their disagreements were adjudicated at source on 8–9 Dec 2026. On 6 Dec 2026 one team member re-coded blind the 42 D1–D7 codes for Romania (lab task E): 71% agreement, κ 0.63; after adjudication at source the AI-assisted codes were right on 39 of 42 and one error was corrected (42.5 → 45.8); see `validare/rezultate/E_A_vs_model.json`. A second team member then coded the same tasks blind; agreement between the two people: task E 71.4% (κ 0.65), task V 55.6% (κ 0.50), task P 56.0% (κ 0.49); see `validare/rezultate/RAPORT_VALIDARE.md`. The 82 disagreements were adjudicated at source on 8–9 Dec 2026 by two professors from the University of Bucharest (Marian Necula and Viorel Mihăilă); Marian Necula worked at the National Institute of Statistics, Viorel Mihăilă teaches social research methods and works on migration. The adjudication moved Romania from 45.8 to 47.2, Bulgaria from 43.0 to 55.0 and Poland from 68.3 to 74.1 (`validare/rezultate/adjudecare_rezultat.json`). The same professors coded a fresh Data Use sample blind (lab task A): no false detections, recall 2 of 18, so the Data Use counts are lower bounds. Still pending: the NLP extraction check and a second independent coder on task A. The tasks are listed in `OUTSTANDING_VALIDATION.md` and in the Human Validation Lab.
- **Annotation:** the codes were checked by two team members and two University of Bucharest professors; ideally UNHCR or EGRISS specialists would annotate them.
- **Access to sources:** during collection the IGI website returned HTTP 502 for about 15 minutes, the official INS TEMPO address did not respond (the database answered only at port 8077, read by hand), and eight context sources refused automated access. A failed access is never coded 0; it is why two S6 codes stay unknown.
- **Reproducible, but restrictive:** the same coding sheet always gives the same score, but only for an archived snapshot coded by hand. Automating the coding for many countries would make the codes probabilistic, to be reported with error rates.
- **Uncalibrated U model:** the IncNav-X user measure U is a model with no user data yet.
- **Not an official assessment:** the Romania result is an exploratory test of the method, not an official IncNav assessment or a ranking.
- **Simulated and synthetic material:** the intervention path is simulated on the real codes. Costs and durations are hypothetical. The test countries are synthetic.
- **Point in time:** the figures are valid for the evidence of 24 November–1 December 2026.
- **Tested environment:** the full pipeline with raw data on Windows 11 with Python 3.12.10. Everything that needs no raw data (scores, all tests, every page) runs in CI on Linux with Python 3.9 and 3.12, Node and Chromium (`.github/workflows/checks.yml`), and was also run on macOS with Python 3.9.

## Data sources and licences

- Eurostat (CC BY 4.0).
- UNHCR Refugee Data Finder (CC BY 4.0).
- IGI on data.gov.ro (CC BY 4.0 / OGL-ROU-1.0).
- INS Tempo and the 2021 Census. The INS licence has not been verified.
- ANOFM.
- Eurostat GISCO (NUTS boundaries) and Wikidata (coordinates).

The full list, figure by figure, is in `cod/registru_surse.md`. The inventory of sources is in [`data/team4/SURSE.md`](data/team4/SURSE.md).

**What is not redistributed:**
- The raw data (about 1 GB) are not in the repository. See `data/team4/DATE_BRUTE.md`.
- PDFs of other institutions are not redistributed. The manifest gives the official URL of each one.
- The organisers' internal materials are not published.
- The figure `N5_topicuri_ro.png` is withheld, and topic T7 in `nlp_rezultate.json` is redacted, because both contained personal names.

**Provenance:** the team files were imported from the team archive (`IncNav_Team4_complet.zip`) into `data/team4/`. `data/provenance.json` records the 93 files, their SHA-256 hashes and the match with the archive. Each file that differs from the archive (66 of the 93) has a note describing the change.
