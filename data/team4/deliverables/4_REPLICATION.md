# Replication documentation: reproducing the Romania pilot and applying the indicators to another country
**UNHCR Datathon 2026 · Statonauts (Team 4) · IncNav – Data Dissemination**

**Summary.** This guide is for an analyst who wants to do one of two things: reproduce every number of the Romania pilot, or apply the same indicators to another country. Part A explains how to rebuild the Romania results from the public inputs and how to check that the reproduction worked. Part B walks through a new country step by step, from finding the national sources to computing the score and its uncertainty, with the Romania codes as a worked example at every step. Parts C and D describe how to refresh the data later and which statistical tests the Romania analysis used, and Part E lists the known limits. Every input we used is public. A first coding of a new country takes one coder about 2.5–4 hours; the blind second coding and the adjudication come on top.

## How the indicators fit together

We code **6 core statistics** about forcibly displaced and stateless people: S1 asylum applications, S2 first-instance asylum decisions, S3 pending asylum cases, S4 people with international protection, S5 people with temporary protection and S6 stateless persons. A seventh, S7 internally displaced persons, is added only where a country has them.

Each statistic is checked on **7 components**, which ask whether it is available (D1), open in format and licence (D2), on time (D3), broken down by sex, age and other characteristics (D4), described correctly (D5), consistent with Eurostat (D6) and easy to find (D7). The components are grouped into **3 indicators**: I1 Availability and findability is the mean of D1 and D7; I2 Open, documented format is the mean of D2, D5 and D6; I3 Timeliness and detail is the mean of D3 and D4. **The dimension score is the mean of the 3 indicators**, from 0 to 100.

Next to the score we report a diagnostic (channel C1–C4, language C5), which explains where the gaps are, and a do-no-harm flag beside D4, which warns when published tables could identify people. Neither enters the score.

All the work for a country goes into one **coding sheet**, a CSV table with one row per thing to check and a column for the evidence behind each code; a script turns it into the score. Abbreviations, column names and statistical terms are explained in the glossary at the end (§F).

### The process at a glance

![How a country is scored, start to finish: six phases (scope, collect, code, score, test, report), each step marked by who does it](img/process_flow.svg)

*Figure 1. The six phases for one country. Colours show who does each step: a person, the AI assistant (whose codes are always re-coded blind by two people and adjudicated at source), or a script. The dashed line is the refresh for a later edition. Drawn by `scripts/build_process_diagram.py`.*

Phases 1–2 fix what is assessed and save the evidence; phase 3 turns the evidence into codes and checks them by people; phases 4–5 are computed by scripts from the adjudicated coding sheet; phase 6 reports the result with its uncertainty. Parts A and B below follow the same order.

## What you need

- **The repository**, with the code, the outputs and the documents produced by the team.
- **The raw inputs**, if you want to reproduce the full Romania analysis. They are too large for the repository (549 files, about 970 MB) and are published separately: the open-data package (207 files, 63.7 MB) is a GitHub Release of the repository ([download](https://github.com/razvanalecse/statonauts-incnav/releases/download/date-brute-2026-11-24/statonauts_date_brute_2026-11-24.zip); public mirror: [download](https://github.com/Mario-Culica/statonauts-incnav/releases/download/date-brute-2026-11-24/statonauts_date_brute_2026-11-24.zip)), and the public PDFs are downloaded from their sources; `data/team4/DATE_BRUTE.md` explains where each group of files comes from, and `DATE_BRUTE_manifest.csv` lists every file with its size, SHA-256 and public URL. To score a new country you do not need them.
- **Python 3.9–3.12 for the full pipeline.** The pinned packages (`analysis/requirements.txt`, e.g. scipy 1.13.1) have no ready-made builds for Python 3.13, so `run_all.sh` stops with a message on 3.13 or newer; point it to an older Python with `PYBOOT=python3.12 bash run_all.sh`. We tested the full pipeline with Python 3.12.10 on Windows 11 (`analysis/requirements-lock-py312-windows.txt`) and on Linux with Python 3.12. The scoring script needs only numpy, and the coding-sheet scorer needs only the Python standard library, so both also run on newer Python.
- **A second person** for the blind check of the codes, if the result is to be reported.

## A. Reproduce the Romania pilot

### A.1 Run the pipeline

From `data/team4/`, five commands rebuild everything:

```bash
curl -LO https://github.com/razvanalecse/statonauts-incnav/releases/download/date-brute-2026-11-24/statonauts_date_brute_2026-11-24.zip
unzip -o statonauts_date_brute_2026-11-24.zip -x DATE_BRUTE_manifest.csv
# open-data package (GitHub Release); -x keeps the repository's newer manifest
bash descarca_surse.sh                       # public PDFs and pages, checked against the manifest
python analysis/v2/metodologie_v2.py         # scores, Monte Carlo, Sobol, diagnostics, policy path
bash run_all.sh                              # tests, EDA, ML, NLP, 31 countries, validity, app data, notebook
```

If the institutions' sites cannot be reached, skip `descarca_surse.sh`: `run_all.sh` then runs in data-only mode. It keeps the saved outputs of the three steps that read only the PDFs (evidence inventory, corpus NLP, PDF accessibility) and recomputes everything else; `DATE_BRUTE.md` gives the details.

The first command unpacks the open-data files we archived on 24 November 2026. The second downloads the public PDFs and web pages and checks each against its fingerprint in the manifest, so you know you have exactly the files we used. The third computes the scores, and the fourth runs every other analysis.

The first run of `run_all.sh` creates `analysis/.venv` with the pinned packages in `analysis/requirements.txt` (numpy 2.0.2, scipy 1.13.1, statsmodels 0.14.6, matplotlib 3.9.4, PyMuPDF 1.26.5). Random seeds are fixed (2026), so two runs give identical values.

### A.2 What you should get

In `analysis/v2/rezultate_v2.json` you should find Romania **47.2** (90% interval 31.3–67.6, P(≥ 50) = 0.38; unknowns bounded 42.1–55.4), Bulgaria 55.0 and Poland 74.1. The policy path reaches 84.6 after 12 proposals, 92.9 after 14 and 100 after 18.

The scripts run in this order, and each writes its results to its own folder:

| Step | Script | Output |
|---|---|---|
| 1 | `_evidenta/build_inventar.py` | `_evidenta/inventar_dovezi.csv`: one row per source (URL, access date, HTTP status, format, how it was saved, evidence status) |
| 2 | `analysis/v2/metodologie_v2.py` | `analysis/v2/rezultate_v2.json` (scores, bounds, Monte Carlo, Sobol, aggregation variants, diagnostics, interventions), `coduri_v2.json` |
| 3 | `analysis/pipeline.py` | `analysis/out/` (coherence checks, IGI release timelines) |
| 4 | `analysis/statistica.py` | `analysis/statistica/` (tests H1–H7, `teste_primare_holm.csv`) |
| 5 | `analysis/eda.py`, `analysis/ml.py`, `analysis/nlp.py` | `analysis/eda/`, `analysis/ml/`, `analysis/nlp/` |
| 6 | `analysis/comparatie_tari.py`, `analysis/validitate.py`, `analysis/accesibilitate.py` | `analysis/tari/`, `analysis/validitate/`, `analysis/accesibilitate/` |
| 7 | `analysis/incnav_x/integrate.py` | `analysis/incnav_x/results/` (including `twin.json`, the Shapley values of the proposals) |

### A.3 Check that the reproduction worked

Two checks tell you whether you have the same results as we do. From the repository root, `python tests/test_score_coding_sheet_v2.py` confirms that the coding-sheet scorer reproduces Romania, Bulgaria and Poland exactly, and gives 100 to a perfect country and 0 to an empty one. In the browser, `pages/reproducere.html` recomputes the scores from `analysis/v2/coduri_v2.json` and compares them with the Python output.

### A.4 Where the inputs come from

The raw inputs are Eurostat SDMX-CSV extracts, IGI PDFs and XLSX files, the data.gov.ro catalogue (JSON), INS TEMPO metadata, UNHCR API extracts and the EGRISS, ODIN and SPI documents. Each item is listed with its source URL in `SURSE.md` and `cod/registru_surse.md`. To refresh them, re-run the calls below; if the sources have been revised since, the results will change.

| Source | Call |
|---|---|
| Eurostat (SDMX 2.1) | `https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/MIGR_ASYAPPCTZM/M......RO?format=SDMX-CSV&startPeriod=2022-01` (also MIGR_ASYTPSM, MIGR_ASYPENCTZM with 5 dots, MIGR_ASYDCFSTQ with `Q......RO`). Large extracts are queued: repeat the call after ~1 minute |
| Eurostat, extra Romania series | `.../data/MIGR_RESVALID/A...PER.TOTAL.RO` (reasons RFG, SPROT), `.../data/MIGR_POP1CTZ/A.STLS+TOTAL+UA.TOTAL.NR.T.RO`, `.../data/MIGR_ASYUNAA/A.TOTAL.T.PER.TOTAL.RO` (all `?format=SDMX-CSV`) |
| UNHCR demographics | `https://api.unhcr.org/population/v1/demographics/?coa=ROM&yearFrom=2022&yearTo=2026` |
| Eurostat, all countries (H2) | `.../data/MIGR_ASYTPSM/M.PER.TOTAL.T.TOTAL.?format=SDMX-CSV&startPeriod=2022-03` and the same for MIGR_ASYTPFM |
| National open-data portal (CKAN) | `https://data.gov.ro/api/3/action/package_search?fq=organization:inspectoratul-general-pentru-imigrari&rows=200` |
| UNHCR Operational Data Portal (context) | `https://data.unhcr.org/en/situations/ukraine/location/10782` (Romania page; links the temporary-protection dashboard, with permits by county, and the SEIS 2025 dashboard). Not scored |
| UNHCR Microdata Library (context) | `https://microdata.unhcr.org/index.php/catalog/EURO/?page=1&country%5B%5D=179&ps=15&repo=EURO` (country filter Romania: 16 survey datasets, 2022–2024, licensed access; record the list, the access type and who produced each). Not scored; it feeds the channel diagnostic |
| UNHCR Refugee Data Finder | `https://api.unhcr.org/population/v1/population/?yearFrom=2016&yearTo=2026&coa=ROM` (UNHCR code **ROM**, not the ISO code ROU); also `asylum-applications/`, `asylum-decisions/` with `coo_all=true` |
| INS Census 2021 | `https://www.recensamantromania.ro/wp-content/uploads/2023/05/Tabel-1.18.xls` (resident population by citizenship; column “Apatrid” = stateless persons) |
| European data portal (cross-country) | `https://data.europa.eu/api/hub/search/search?q=asylum OR refugee OR refugees OR "temporary protection" OR stateless OR "international protection" OR "displaced"&filter=dataset&limit=100&page=N` (returns the official MQA score per dataset) |
| World Bank SPI (validity check) | `https://api.worldbank.org/v2/country/AUT;BEL;…/indicator/IQ.SPI.PIL2?format=json&date=2019:2025` (also IQ.SPI.OVRL, PIL1–PIL5), saved in `comparatie_tari/worldbank_SPI_31_tari_accesat_2026-11-24.csv` |
| INS TEMPO | `http://statistici.insse.ro:8077/tempo-ins/matrix/matrices?lang=ro` (table list) and `.../matrix/<CODE>` (metadata). The web interface works only at `http://statistici.insse.ro:8077/tempo-online/` |

## B. Apply the indicators to another country

For a new country you fill in one coding sheet and run one script. Copy `analysis/v2/coding_sheet_v2_blank.csv`; the instructions for every column are in `coding_sheet_v2_instructions.txt`, and a filled example for Romania, Bulgaria and Poland is `coding_sheet_v2_RO_BG_PL_ai_assisted.csv`. Replace `<country>` with the ISO code and follow the steps below. This is the procedure we used for the Bulgaria and Poland pilots (`ONBOARDING_NEW_COUNTRY.md`), and the times are those it took one coder; add more time for a language you do not read.

### Step 1: list the core statistics (one `statistic` row each)

Start by adding one row for each statistic. The list is fixed, so that countries can be compared.

| ID | Statistic | EGRISS population | Required periodicity (EU) |
|---|---|---|---|
| S1 | Asylum applications (flow) | Asylum-seekers (IRRS) | monthly |
| S2 | First-instance decisions | Asylum-seekers / refugees (IRRS) | quarterly |
| S3 | Pending applications (stock) | Asylum-seekers (IRRS) | monthly |
| S4 | Refugees & international protection beneficiaries (stock) | Refugees (IRRS) | annual |
| S5 | Temporary protection or similar (stock) | Refugee-like (IRRS) | monthly |
| S6 | Stateless persons (stock) | Stateless (IROSS) | annual |
| S7 | Internally displaced persons (stock) | IDPs (IRIS) | annual; add the row only where the country has IDPs (UNHCR or IDMC) |

The periodicities follow Reg. 862/2007, as amended by 2020/851. Outside the EU, use the national statistical programme, and if it sets none, assume annual. The denominator is always 6 (7 with S7), so publishing more can never lower the score. Citizenship is never used as a proxy for protection status: a table of Ukrainian citizens is not a table of people under temporary protection.

### Step 2: map the national channels (30–45 minutes)

A country has up to three national channels: the national statistics office (its database and the census), the ministry or agency that produces the data, and the national open-data portal. Eurostat and UNHCR are used as references, not as national channels, because the question is what a country releases itself.

| Channel | Romania | Bulgaria | Poland |
|---|---|---|---|
| Statistics office | INS (TEMPO, census) | NSI (census) | GUS (census) |
| Asylum or migration authority | IGI website | ДАБ website | UdSC on gov.pl and migracje.gov.pl |
| Open-data portal | data.gov.ro | data.egov.bg | dane.gov.pl |

To find the releases, look at the authority's “statistics”, “current information” or “reports” page, search the portal API for the authority as publisher (`/institutions` or `organization`), and check the census annex tables for stateless persons.

### Step 3: download and fingerprint the evidence (20 minutes)

Save every file that holds one of the statistics, and record its SHA-256 fingerprint in `manifest_dovezi.csv`. The fingerprint lets anyone check later that a file has not changed. Never overwrite an older snapshot: if a source changes, save the new version beside the old one. This is what makes every code traceable to a file.

### Step 4: availability and coverage (D1)

For each statistic, set `status` (published, produced_not_published, not_produced, …) and set `published` = 1 if any national public release exists in the last 24 months. A statistic that is sent to Eurostat but not released nationally is `produced_not_published`, with `published` = 0; in Romania this is S3.

Then set `coverage_share`, the share of the statistic's population that the structured release covers: 1 if it covers everyone, a share such as 0.4 if the release states that it covers only part of the population, `unknown` if it does not say whom it covers (as for Romania S1: the open file holds 1,122 of 2,915 applications, Ukrainians only, but does not state it; code what the release establishes, not your own estimate), and 0 if it counts a different concept (Romania S5 counts permits issued, not the stock). If a separate release covers the full population, such as a PDF report or a press release, add a `full_release` row for it; in Romania, the asylum total appears in an IGI press release. Put the file and a one-line reason in `evidence`.

**D1** = 100 × Σ max(coverage_share, 1 if a full release exists) / 6. Romania: 5 of 6 statistics have a release, but the coverage of S2 stayed unknown (0.5), so D1 = 4.5 / 6 = 75.0.

### Step 5: format and licence (D2)

Code `structured` = 1 for CSV, XLSX, JSON or an API, and 0 for PDF or web text, because only the first can be read by software. Code `open_licence` = 1 for a declared open licence (CC BY, CC0, OGL) and 0 for none ("Copyright" counts as 0). Leave it blank if the licence cannot be established; a blank is scored 0.5, with bounds. In Romania the INS TEMPO licence could not be established, so it is blank.

**D2** = 100 × Σ credit((structured + open_licence) / 2) / 6, where **credit(q) = max(coverage_share × q(statistic row), q(full_release row))**. The credit rule takes the better of the main release, weighted by the share of the population it covers, and a separate full release. D3 and D4 use the same rule. Romania: D2 = 18.8.

Steps 4 and 5 together take 30–60 minutes.

### Step 6: timeliness and regularity (D3, 15 minutes)

`lag_days` is the number of days from the end of the reference period to the latest release. Take the date from the portal's `metadata_created`, from the publication date on the site, or from the HTTP Last-Modified header, and say which one you used. `regularity_share` is the number of periods with a national release divided by the number of periods required in the last 24 months.

Timeliness = 0.5 × lag score + 0.5 × regularity. The lag score is 1 up to D days, ⅔ up to 2D, ⅓ up to 3D and 0 beyond, with **D = 30 (monthly), 45 (quarterly), 90 (annual)**. The base delay grows with the periodicity because an annual statistic cannot reasonably be expected within a month. A statistic with no release in the window (lag blank, regularity 0) scores 0. **D3** = 100 × Σ credit(timeliness) / 6.

Romania example: decisions (S2, quarterly) appeared about 105 days after the year, which is within 3 × 45 days, so the lag score is ⅓; they appeared in 1 of 8 quarters, so regularity is 0.125, and timeliness would be 0.5 × ⅓ + 0.5 × 0.125 = 0.229 (after the human adjudication, the lag, regularity and coverage of S2 stayed unknown, so S2 counts 0.5 × 0.5 = 0.25). Romania's D3 is 33.7.

### Step 7: disaggregation (D4) and the do-no-harm flag

For each published statistic, code the five breakdowns: `yes` or `protected` = 1, `partial` = 0.5, `no` = 0, and `n/a` is left out (for example citizenship for stateless persons).

| Breakdown | yes | partial | no |
|---|---|---|---|
| Sex | M/F (+ unknown) | – | absent |
| Age | classes compatible with IRRS/Eurostat (<14, 14–17, 18–34, 35–64, 65+) | other classes | absent |
| Citizenship / country of origin | full list | top-N only | absent |
| Sub-national location | NUTS 2/3 or equivalent | some regions or institutions | absent |
| Disability | Washington Group short set or equivalent | any other disability variable | absent |

**D4** = 100 × Σ credit(mean of the applicable breakdowns) / 6. Romania example: the asylum file has sex (1), age in non-standard classes (0.5) and nothing else, so its mean is 0.3, and because its coverage is coded unknown (0.5) it earns 0.3 × 0.5 = 0.15. Romania's D4 is 15.0.

The **do-no-harm flag** stays outside the score: raise it if any published non-zero cell has 1–4 persons without rounding, suppression or aggregation, and note it. A breakdown withheld for confidentiality is coded `protected` and is never penalised, so a country is never pushed to publish risky tables. In Romania 81% of the non-zero cells in the asylum file hold 1–4 persons, so the flag is raised.

### Step 8: metadata and findability (D5, D7)

Fill six `metadata` rows: population covered, concept (flow or stock), reference period, producer, release date and method. Each is `yes` only if it is present **and correct**, `partial`, or `no` if it is missing or wrong. Checking correctness needs a reference: in Romania both the population element and the concept are "partial" after the human adjudication: the open file silently covers Ukrainians only, and a cumulative count is presented as the number of beneficiaries. **D5** = 100 × mean of the 6 codes. Romania: 66.7.

Then fill five `findability` rows: the producer's statistics page links to the datasets; the datasets are listed on the national portal; a release calendar is announced; the producer's site is reachable on repeated checks; and the portal is reachable on repeated checks. Log the HTTP status and a timestamp for every failed access. **D7** = 100 × mean of the 5 codes. Romania: 80.0, because the IGI page links to its datasets, they are listed on the portal and both sites answered on repeated checks (the IGI site after a retry), but there is no release calendar.

Steps 7 and 8 together take about 20 minutes.

### Step 9: coherence (D6, 30 minutes)

Fill six fixed `d6_slot` rows: S1, S2 and S5 for each of the last two complete years. For each slot, enter the national annual total and the reference total for the **same concept** (Eurostat in the EU and EFTA, the UNHCR Refugee Data Finder elsewhere) with `status` = checked. You can pull the Eurostat references with `analysis/pilot/descarca_eurostat.py <ISO2>`, and the UNHCR API for stateless persons. If a comparison is not possible, use `not_published` (0), `not_comparable` (0, for example a cumulative count against a stock) or `not_checked` (unknown, 0.5). Align the concepts first: Eurostat first-instance decisions exclude discontinued procedures, and Eurostat counts persons, not applications.

A difference of at most 2% earns 1 point, at most 5% earns 0.5, and anything larger earns 0. **D6** = 100 × points / 6. To tell a real difference from rounding, remember that with monthly values rounded to the nearest 5, each month is off by at most 2, so an annual sum is off by at most ±24; a larger gap cannot be rounding. Romania example: asylum applications 2024 differ by +2.8% (0.5) and 2025 by +1.3% (1), decisions 2024 by −2.8% (0.5), temporary protection 2024 by −9.8% (0); decisions 2025 were not published and temporary protection 2025 is not comparable. D6 = 2 / 6 = 33.3.

### Step 10: score and bounds (10 minutes)

```bash
python analysis/v2/score_coding_sheet_v2.py <your_sheet>.csv
```

The script prints D1–D7, I1–I3, the score, the category, and the bounds you get by setting every unknown to 0 or to 1. It also writes `<your_sheet>_scores.json`. The categories are the IncNav bands, used as conventions: very high ≥ 75 and D4 ≥ 25 (a score of 75 or more with D4 below 25 is capped at high: the disaggregation floor), high 50–74.9, low 25–49.9, very low < 25. Components are rounded to one decimal (half up) before the indicators are computed. From unrounded components Romania's I3 would be 24.3 and the score 47.1 (I1 and I2 stay 77.5 and 39.6).

**The coding sheet is the authority for the codes.** `metodologie_v2.py` reads `coding_sheet_v2_RO_BG_PL_ai_assisted.csv`, and where a code there differs from the value embedded in the script (for example after the human check), it uses the sheet and prints the change. To correct a code, edit the sheet and run the script again. To show the country in `pages/pilot.html`, add its block to `analysis/pilot/pilot_tari.json` and to the page's list.

### Step 11: uncertainty and the second coder

A single score hides how much it depends on our choices. For the uncertainty analysis, add the country's block to `analysis/v2/metodologie_v2.py` (`TARI`) and its rows to the sheet, then run it. It draws 20,000 Monte Carlo scenarios (Dirichlet weights, lag thresholds, D6 tolerance, partial codes 0.25–0.75, unknowns 0–1) and computes Sobol indices, which say which choice drives the uncertainty. Whenever P(score ≥ 50) is between 0.2 and 0.8, report it instead of a single category, because the category is then not settled.

Before the result is reported, a second person should code the same cells blind (`recodare/`, Human Validation Lab task E), and you should report Cohen's κ, the agreement between the two coders beyond chance. Codes where the two disagree are discussed and the decision is noted. For Romania this was first done for the D1–D7 codes on 6 Dec 2026 with one person against the AI-assisted codes: 42 items, 71% agreement, κ 0.63, 12 disagreements adjudicated at source (`validare/rezultate/E_A_vs_model.json`). A second team member then coded the same tasks blind, and two University of Bucharest professors adjudicated every disagreement on 8–9 Dec 2026. Also run `python validare/verificare_automata_D7.py`: it reads the producer's statistics page (rendered, if it builds its lists with scripts) and proposes the D7 link code; any disagreement with the sheet goes to a person.

### The diagnostic (outside the score)

The diagnostic has two parts. The **channel** part (C1–C4) asks the same questions about 13 statistics twice, once for the national channel and once for the international one, to show whether a user learns more from national or from international sources; it is computed in `pages/explorator.html` (Romania: 49 against 66; `analysis/v2/diagnostic_channel_RO.json`). Also note whether survey microdata on the country sit only with an international body (for Romania: 16 datasets in the UNHCR Microdata Library, none from a Romanian public body). The **language** part (C5) counts how many nationally published statistics are available in the languages of the main displaced groups (Romania: 0 of 8 in Ukrainian or English).

## C. Refreshing the data for a later edition

The indicators are meant to be repeated. To produce a new edition for the same country:

1. Download the same sources again (`cod/registru_surse.md` lists every URL) into a new dated snapshot, without overwriting the old one.
2. Run `_evidenta/build_inventar.py` to rebuild the evidence inventory and the fingerprints.
3. Re-code the cells that changed in the blank sheet in `recodare/`, with two coders.
4. Run `bash run_all.sh` and `python data/team4/analysis/v2/metodologie_v2.py`, compare with the previous run, and record every changed value in `CHANGELOG_EN.md`.
5. Keep unknown evidence as “unpublished / unknown”, never 0 by default before a retry.

## D. Statistical tests (Romania analysis)

The Romania analysis used the following tests. Each was chosen for the kind of data it had to handle, as the last column explains.

| Hypothesis | Test | Why this test |
|---|---|---|
| H1 subpopulation | McNemar exact, Wilcoxon signed-rank, Lin's CCC (bootstrap CI), Bland–Altman | Paired monthly data, n = 22, non-normal |
| H2 stock vs cumulative | Binomial and beta-binomial on monthly decreases, OLS ΔStock ~ grants with HAC errors, cross-country percentile | Tests the cumulative-count signature (intercept = 0, slope = 1) |
| H3 timeliness | Mann–Whitney U, Hodges–Lehmann with batch-bootstrap CI, Cliff's δ, Fisher exact, Kendall τ, Theil–Sen | Skewed delays, unequal groups |
| H4 coherence | Deterministic rounding bound (±24 a year); the earlier z-test under a uniform rounding model is kept as historical | Separates rounding from real differences without a probability model |
| H5 small cells | Wilson CI, Fisher exact | Proportions with small n |
| H6 data use | Corrected rule (`analysis/data_use_rules.py`); Cohen's κ on a hand-coded sample | initial rule withdrawn (κ = 0); validate the corrected rule on a fresh sample |
| H7 sensitivity | Monte Carlo (20,000 draws), Sobol indices (Saltelli 2010, Jansen 1999) | Attributes the uncertainty to weights, thresholds, codes and the choice of statistics |

Because eight tests were run, the Holm correction is applied across the whole family (H1 is post-hoc, because it was formulated after looking at the data): `analysis/statistica/teste_primare_holm.csv`.

## E. Known limits for replication

### Outside the EU

The method has been piloted only inside the EU (Romania, Bulgaria, Poland); outside it, only portal searches were run (`analysis/incnav_x/results/cautare_non_UE/`, Serbia and Ukraine). What changes for a country without Eurostat:

| Part | In the EU | Outside the EU | What is lost |
|---|---|---|---|
| Core statistics S1–S6 (S7 where IDPs exist) | same | same; S7 applies more often | nothing |
| D1, D2, D4, D5, D7 | national channels | the same national channels | nothing: none of them uses Eurostat |
| D3 lag thresholds and periodicity | Reg. 862/2007 periodicities (monthly S1, S3, S5; quarterly S2; annual S4, S6) | the periodicity the producer declares, or annual by default (90 days), written in `periodicity` | comparability of timeliness between countries |
| D6 reference | Eurostat | UNHCR Refugee Data Finder (annual, end-year stocks and yearly flows) | monthly checks; slots without a UNHCR figure are coded `not_checked` (unknown, with bounds) |
| Diagnostic C1–C4 | Eurostat and UNHCR | UNHCR only | the second international channel |

Without an external reference, our internal checks give false alarms (full analysis §7), so for D6 use UNHCR's own country figures, not the national series checked against itself. A full non-EU pilot is the next step; until then, these rows are design choices, not tested results.


Eurostat revises its data, so values may differ from ours after 24.11.2026. Some national websites block automated access (403/502); log each failure with a timestamp and retry from a browser. Partial codes and the correctness of metadata need judgement, so use two coders and report κ; ideally one of them is a UNHCR or national-statistics specialist.

**Reproducible, but restrictive.** The score is reproducible because the rules are deterministic and the evidence is archived: the same coding sheet always gives the same score. That holds for one snapshot coded by hand. If you automate the coding for many countries or frequent refreshes (scraping, an AI model), the codes become probabilistic: measure the error rate on a human-coded sample and report it with the score.

The full pipeline with raw data was tested on Windows 11 with Python 3.12, and on 10 December 2026 it was rerun on Linux (Python 3.12) from a fresh clone with only the public data package (the institutions' PDFs were not downloaded; the pipeline reused their saved counts, as it says when it runs): `results.json`, the EDA and the ML outputs came out numerically identical to the committed ones. That rerun was AI-assisted (Claude), not done by a person outside the team. Everything that needs no raw data runs in CI on Linux (Python 3.9 and 3.12, Node, Chromium) and was also run on macOS (Python 3.9); see `REPRODUCIBILITY_REPORT.md`.

## F. Glossary

| Term | Meaning |
|---|---|
| S1–S6 (S7) | The core statistics (Step 1); S7 internally displaced persons, only where a country has them |
| D1–D7, I1–I3 | The 7 components and the 3 indicators built from them; the score is the mean of I1–I3 |
| C1–C5 | The diagnostic outside the score: national against international channel (C1–C4), languages (C5) |
| H1–H7 | The hypotheses tested in the Romania analysis (§D) |
| IGI, INS, TEMPO | Romania's General Inspectorate for Immigration; its National Institute of Statistics; the online database of INS |
| NSI, ДАБ, GUS, UdSC | Bulgaria's statistics institute and State Agency for Refugees; Poland's statistics office and Office for Foreigners |
| data.gov.ro, CKAN, data.europa.eu | Romania's open-data portal; the software it runs on; the European data portal |
| Eurostat, UNHCR, UNHCR RDF | The EU statistical office; the UN Refugee Agency; its Refugee Data Finder database |
| EGRISS: IRRS, IROSS, IRIS | The UN expert group on refugee, IDP and statelessness statistics, and its recommendations for refugees, stateless persons and internally displaced persons (IDPs) |
| ODIN, SPI | Open Data Inventory; the World Bank's Statistical Performance Indicators |
| Reg. 862/2007 | The EU regulation on migration and international protection statistics, which sets their periodicity |
| SDMX, SDMX-CSV | A standard format for exchanging statistics, and its table version |
| Coding sheet | The CSV file in which a coder records every code, with its evidence |
| `coverage_share` | The share of a statistic's population that a release covers (1 = everyone) |
| credit(q) | The points a statistic earns: the best of its main release weighted by coverage and a separate full release |
| Lag, regularity | Days from the end of the period to publication; share of required releases that appeared |
| NUTS 2/3 | The EU's regions and counties |
| Washington Group short set | Six standard questions used to identify people with disabilities |
| Do-no-harm flag | A warning that published cells of 1–4 persons could identify people; outside the score |
| Unknown, bounds | A code that could not be established, scored 0.5; the scores with all unknowns set to 0 and to 1 |
| Monte Carlo, Sobol | Recomputing the score many times with varied choices; splitting its variation among those choices |
| P(score ≥ 50) | The share of simulated runs in which the score reaches the “high” band |
| Cohen's κ | Agreement between two coders beyond chance (1 = perfect, 0 = chance) |
| Holm correction, post-hoc | A stricter reading of p-values when several tests are run; a hypothesis formed after seeing the data |
| SHA-256 | A digital fingerprint that shows a file has not changed |
| CI | Continuous integration: the tests run automatically on every change |
