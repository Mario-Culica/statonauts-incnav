# Replication documentation · IncNav Data Dissemination · Statonauts (Team 4)

This guide lets another analyst (a) reproduce every Romania number and (b) apply the indicators to another country. All inputs are public. Methodology: **v2.2** (1 Dec 2026).

**Structure.** 6 core statistics (S1–S6; S7 where IDPs exist) are coded on 7 components (D1–D7). The components form 3 indicators: I1 Availability and findability = mean(D1, D7); I2 Open, documented format = mean(D2, D5, D6); I3 Timeliness and detail = mean(D3, D4). **The dimension score is the mean of the 3 indicators.** A diagnostic outside the score (channel C1–C4, language C5) explains the gaps, and a do-no-harm flag sits beside D4.

## A. Reproduce the Romania pilot

The raw inputs (549 files, about 970 MB) are not in the repository. `data/team4/DATE_BRUTE.md` explains where each group comes from, and `DATE_BRUTE_manifest.csv` lists every file with its size, SHA-256 and public URL. From `data/team4/`:

```bash
unzip statonauts_date_brute_2026-11-24.zip   # open-data package, published separately
bash descarca_surse.sh                       # public PDFs and pages, checked against the manifest
python analysis/v2/metodologie_v2.py         # v2.2 scores, Monte Carlo, Sobol, diagnostics, policy path
bash run_all.sh                              # tests, EDA, ML, NLP, 31 countries, validity, app data, notebook
```

**Expected v2.2 result** (`analysis/v2/rezultate_v2.json`): Romania **35.5** (90% interval 19.2–51.4, P(≥ 50) = 0.07; unknowns bounded 35.1–36.0), Bulgaria 43.0, Poland 68.3; policy path 86.3 after 12 proposals, 92.7 after 14, 100 after 18. `run_all.sh` also rebuilds the v1 baseline (49.8), kept for comparison.

Tested with Python 3.12.10 on Windows 11 (`analysis/requirements-lock-py312-windows.txt`); Python ≥ 3.9 required. The first run of `run_all.sh` creates `analysis/.venv` with the pinned packages in `analysis/requirements.txt` (numpy 2.0.2, scipy 1.13.1, statsmodels 0.14.6, matplotlib 3.9.4, PyMuPDF 1.26.5). Random seeds are fixed (2026). `metodologie_v2.py` needs only numpy; the coding-sheet scorer needs only the Python standard library.

| Step | Script | Output |
|---|---|---|
| 1 | `_evidenta/build_inventar.py` | `_evidenta/inventar_dovezi.csv`: one row per source (URL, access date, HTTP status, format, how it was saved, evidence status) |
| 2 | `analysis/v2/metodologie_v2.py` | `analysis/v2/rezultate_v2.json` (scores, bounds, Monte Carlo, Sobol, aggregation variants, diagnostics, interventions), `coduri_v2.json` |
| 3 | `analysis/pipeline.py` | `analysis/out/` (v1 baseline D1–D7, coherence checks, IGI release timelines) |
| 4 | `analysis/statistica.py` | `analysis/statistica/` (tests H1–H7, `teste_primare_holm.csv`) |
| 5 | `analysis/eda.py`, `analysis/ml.py`, `analysis/nlp.py` | `analysis/eda/`, `analysis/ml/`, `analysis/nlp/` |
| 6 | `analysis/comparatie_tari.py`, `analysis/validitate.py`, `analysis/accesibilitate.py` | `analysis/tari/`, `analysis/validitate/`, `analysis/accesibilitate/` |
| 7 | `analysis/incnav_x/integrate.py` | `analysis/incnav_x/results/` (including `twin.json`, the Shapley values of the proposals) |

**Checks.**
- `python tests/test_score_coding_sheet_v2.py` (repository root): the coding-sheet scorer reproduces Romania, Bulgaria and Poland exactly, and gives 100 to a perfect and 0 to an empty country.
- `reproducere.html` recomputes the v2.2 scores in the browser from `analysis/v2/coduri_v2.json` and checks them against the Python output.
- `node tests/team4.test.cjs` checks the v1 app engine; `node scripts/sensibilitate_plafon_odin.js` runs the v1 Monte Carlo without Python.

Raw inputs are Eurostat SDMX-CSV extracts, IGI PDFs and XLSX, the data.gov.ro catalogue (JSON), INS TEMPO metadata, UNHCR API extracts and EGRISS/ODIN/SPI documents. Each item is listed with its source URL in `SURSE.md` and `cod/registru_surse.md`. To refresh them, re-run the calls below; results change if the sources have been revised.

### Data access calls used

| Source | Call |
|---|---|
| Eurostat (SDMX 2.1) | `https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/MIGR_ASYAPPCTZM/M......RO?format=SDMX-CSV&startPeriod=2022-01` (also MIGR_ASYTPSM, MIGR_ASYPENCTZM with 5 dots, MIGR_ASYDCFSTQ with `Q......RO`). Large extracts are queued: repeat the call after ~1 minute |
| Eurostat, extra Romania series | `.../data/MIGR_RESVALID/A...PER.TOTAL.RO` (reasons RFG, SPROT), `.../data/MIGR_POP1CTZ/A.STLS+TOTAL+UA.TOTAL.NR.T.RO`, `.../data/MIGR_ASYUNAA/A.TOTAL.T.PER.TOTAL.RO` (all `?format=SDMX-CSV`) |
| UNHCR demographics | `https://api.unhcr.org/population/v1/demographics/?coa=ROM&yearFrom=2022&yearTo=2026` |
| Eurostat, all countries (H2) | `.../data/MIGR_ASYTPSM/M.PER.TOTAL.T.TOTAL.?format=SDMX-CSV&startPeriod=2022-03` and the same for MIGR_ASYTPFM |
| National open-data portal (CKAN) | `https://data.gov.ro/api/3/action/package_search?fq=organization:inspectoratul-general-pentru-imigrari&rows=200` |
| UNHCR Refugee Data Finder | `https://api.unhcr.org/population/v1/population/?yearFrom=2016&yearTo=2026&coa=ROM` (UNHCR code **ROM**, not the ISO code ROU); also `asylum-applications/`, `asylum-decisions/` with `coo_all=true` |
| INS Census 2021 | `https://www.recensamantromania.ro/wp-content/uploads/2023/05/Tabel-1.18.xls` (resident population by citizenship; column “Apatrid” = stateless persons) |
| European data portal (cross-country) | `https://data.europa.eu/api/hub/search/search?q=asylum OR refugee OR refugees OR "temporary protection" OR stateless OR "international protection" OR "displaced"&filter=dataset&limit=100&page=N` (returns the official MQA score per dataset) |
| World Bank SPI (validity check) | `https://api.worldbank.org/v2/country/AUT;BEL;…/indicator/IQ.SPI.PIL2?format=json&date=2019:2025` (also IQ.SPI.OVRL, PIL1–PIL5), saved in `comparatie_tari/worldbank_SPI_31_tari_accesat_2026-11-24.csv` |
| INS TEMPO | `http://statistici.insse.ro:8077/tempo-ins/matrix/matrices?lang=ro` (table list) and `.../matrix/<CODE>` (metadata). The web interface works only at `http://statistici.insse.ro:8077/tempo-online/` |

## B. Apply to another country

You fill one coding sheet and run one script. Copy `analysis/v2/coding_sheet_v2_blank.csv` (instructions in `coding_sheet_v2_instructions.txt`; a filled example for Romania, Bulgaria and Poland is `coding_sheet_v2_RO_BG_PL_ai_assisted.csv`), replace `<country>` with the ISO code, and follow steps 1–8. Step 9 scores it. One coder needs about 2.5–4 hours per country (`ONBOARDING_NEW_COUNTRY.md`).

### Step 1: the core statistics (one `statistic` row each)

| ID | Statistic | EGRISS population | Required periodicity (EU) |
|---|---|---|---|
| S1 | Asylum applications (flow) | Asylum-seekers (IRRS) | monthly |
| S2 | First-instance decisions | Asylum-seekers / refugees (IRRS) | quarterly |
| S3 | Pending applications (stock) | Asylum-seekers (IRRS) | monthly |
| S4 | Refugees & international protection beneficiaries (stock) | Refugees (IRRS) | annual |
| S5 | Temporary protection or similar (stock) | Refugee-like (IRRS) | monthly |
| S6 | Stateless persons (stock) | Stateless (IROSS) | annual |
| S7 | Internally displaced persons (stock) | IDPs (IRIS) | annual; add the row only where the country has IDPs (UNHCR or IDMC) |

Periodicities follow Reg. 862/2007 (amended by 2020/851). Outside the EU, use the national statistical programme; if it sets none, annual. The denominator is always 6 (7 with S7), so publishing more can never lower the score. Citizenship is never used as a proxy for protection status.

### Step 2: map the national channels
Up to three: the national statistics office (database and census), the producing ministry or agency, and the national open-data portal. Eurostat and UNHCR are reference sources, not national channels. Look on the authority's "statistics" or "reports" page, in the portal API (search by publisher), and in the census annex tables for stateless persons.

### Step 3: availability and coverage (D1)
For each statistic set `status` (published, produced_not_published, not_produced, …) and `published` = 1 if any national public release exists in the last 24 months. Set `coverage_share` = the share of the statistic's population that the structured release covers: 1 for all, 0.385 if the file covers only one citizenship (Romania S1), 0 if it counts another concept (Romania S5 counts permits issued, not the stock). If a separate release covers the full population (a PDF report, a press release), add a `full_release` row for it.

**D1** = 100 × Σ max(coverage_share, 1 if a full release exists) / 6.

### Step 4: format and licence (D2)
`structured` = 1 for CSV, XLSX, JSON or an API (0 for PDF or web text); `open_licence` = 1 for a declared open licence (CC BY, CC0, OGL), 0 for none ("Copyright" = 0), blank if it cannot be established (scored 0.5, with bounds).

**D2** = 100 × Σ credit((structured + open_licence) / 2) / 6, where **credit(q) = max(coverage_share × q(statistic row), q(full_release row))**. The same credit rule is used in D3 and D4.

### Step 5: timeliness and regularity (D3)
`lag_days` = days from the end of the reference period to the latest release (portal `metadata_created`, the site's publication date, or HTTP Last-Modified; say which). `regularity_share` = periods with a national release ÷ periods required in the last 24 months.

Timeliness = 0.5 × lag score + 0.5 × regularity. The lag score is 1 up to D days, ⅔ up to 2D, ⅓ up to 3D and 0 above, with **D = 30 (monthly), 45 (quarterly), 90 (annual)**. No release in the window (lag blank, regularity 0) = 0. **D3** = 100 × Σ credit(timeliness) / 6.

### Step 6: disaggregation (D4) and the do-no-harm flag
For each published statistic, code the five breakdowns: `yes` or `protected` = 1, `partial` = 0.5, `no` = 0, `n/a` excluded (for example citizenship for stateless persons).

| Breakdown | yes | partial | no |
|---|---|---|---|
| Sex | M/F (+ unknown) | – | absent |
| Age | classes compatible with IRRS/Eurostat (<14, 14–17, 18–34, 35–64, 65+) | other classes | absent |
| Citizenship / country of origin | full list | top-N only | absent |
| Sub-national location | NUTS 2/3 or equivalent | some regions or institutions | absent |
| Disability | Washington Group short set or equivalent | any other disability variable | absent |

**D4** = 100 × Σ credit(mean of the applicable breakdowns) / 6. **Do-no-harm flag** (outside the score): raise it if any published non-zero cell has 1–4 persons without rounding, suppression or aggregation. A breakdown withheld for confidentiality is coded `protected` and is never penalised.

### Step 7: metadata and findability (D5, D7)
Six `metadata` rows, each `yes` only if present **and correct**, `partial`, or `no` (missing or wrong): population covered, concept (flow or stock), reference period, producer, release date, method. Correctness needs a reference: Romania's population element is "no" because the open file silently covers Ukrainians only. **D5** = 100 × mean of the 6 codes.

Five `findability` rows: the producer's statistics page links to the datasets; the datasets are listed on the national portal; a release calendar is announced; the producer's site is reachable on repeated checks; the portal is reachable on repeated checks. Log the HTTP status and a timestamp for every failed access. **D7** = 100 × mean of the 5 codes.

### Step 8: coherence (D6)
Six fixed `d6_slot` rows: S1, S2 and S5 × the last two complete years. For each, enter the national annual total and the reference total for the **same concept** (Eurostat in the EU and EFTA, UNHCR RDF elsewhere) with `status` = checked; or `not_published` (0), `not_comparable` (0, for example a cumulative count against a stock) or `not_checked` (unknown, 0.5). Align concepts first: Eurostat first-instance decisions exclude discontinued procedures, and Eurostat counts persons, not applications.

Points: |difference| ≤ 2% = 1, ≤ 5% = 0.5, otherwise 0. **D6** = 100 × points / 6. To tell a real difference from rounding: with monthly values rounded to the nearest 5, each month is off by at most 2, so an annual sum by at most ±24; a larger gap cannot be rounding.

### Step 9: score, bounds and uncertainty

```bash
python analysis/v2/score_coding_sheet_v2.py <your_sheet>.csv
```

It prints D1–D7, I1–I3, the score, the category and the bounds when every unknown is set to 0 or 1, and writes `<your_sheet>_scores.json`. Categories are the IncNav bands, used as conventions: very high ≥ 75, high 50–74.9, low 25–49.9, very low < 25.

**The coding sheet is the authority for the codes.** `metodologie_v2.py` reads `coding_sheet_v2_RO_BG_PL_ai_assisted.csv` and, where a code there differs from the value embedded in the script (for example after the human check), uses the sheet and prints the change. To correct a code, edit the sheet and re-run the script.

For uncertainty, add the country's block to `analysis/v2/metodologie_v2.py` (`TARI`) and its rows to the sheet, then run it: 20,000 Monte Carlo draws (Dirichlet weights, lag thresholds, D6 tolerance, partial codes 0.25–0.75, unknowns 0–1) and Sobol indices. Report P(score ≥ 50) rather than a single category whenever it is between 0.2 and 0.8. A second person codes the same cells blind (`recodare/`, Human Validation Lab task E) before the result is reported; report Cohen's κ.

### The diagnostic (outside the score)
- **Channel C1–C4:** the same questions on 13 statistics, coded once for the national channel and once for the international one; computed in `explorator.html` (Romania: 48 vs 66; `analysis/v2/diagnostic_channel_RO.json`).
- **Language C5:** how many nationally published statistics are available in the languages of the main displaced groups (Romania: 0 of 7 in Ukrainian or English).

## C. Statistical tests (Romania analysis)

| Hypothesis | Test | Why this test |
|---|---|---|
| H1 subpopulation | McNemar exact, Wilcoxon signed-rank, Lin's CCC (bootstrap CI), Bland–Altman | Paired monthly data, n = 22, non-normal |
| H2 stock vs cumulative | Binomial and beta-binomial on monthly decreases, OLS ΔStock ~ grants with HAC errors, cross-country percentile | Tests the cumulative-count signature (intercept = 0, slope = 1) |
| H3 timeliness | Mann–Whitney U, Hodges–Lehmann with batch-bootstrap CI, Cliff's δ, Fisher exact, Kendall τ, Theil–Sen | Skewed delays, unequal groups |
| H4 coherence | Deterministic rounding bound (±24 a year); the earlier z-test under a uniform rounding model is kept as historical | Separates rounding from real differences without a probability model |
| H5 small cells | Wilson CI, Fisher exact | Proportions with small n |
| H6 data use | Rule v2 (`analysis/data_use_rules.py`); Cohen's κ on a hand-coded sample | v1 withdrawn (κ = 0); validate v2 on a fresh sample |
| H7 sensitivity (v2.2) | Monte Carlo (20,000 draws), Sobol indices (Saltelli 2010, Jansen 1999) | Attributes the uncertainty to weights, thresholds, codes and the choice of statistics |

Holm correction is applied across the family of 8 tests (H1 is post-hoc): `analysis/statistica/teste_primare_holm.csv`.

## D. Known limits for replication

- Eurostat revises data, so values may differ from ours after 24.11.2026.
- Some national websites block automated access (403/502). Log each failure with a timestamp and retry from a browser.
- Partial codes and the correctness of metadata need judgement. Use two coders and report κ.
- The full pipeline with raw data was tested on Windows 11 with Python 3.12. Everything that needs no raw data runs in CI on Linux (Python 3.9 and 3.12, Node, Chromium) and was run on macOS (Python 3.9); see `REPRODUCIBILITY_REPORT.md`.
