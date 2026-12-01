# Replication documentation · IncNav Data Dissemination · Statonauts (Team 4)

This guide lets another analyst (a) reproduce every Romania number and (b) apply the indicators to another country. All inputs are public.

**Structure.** The score has 3 indicators, each the mean of its components: I1 Availability and findability (D1, D7), I2 Open, documented format (D2, D5, D6), I3 Timeliness and detail (D3, D4). The dimension score is the equal-weight mean of the 7 components. The diagnostic has two parts: channel (C1–C4) and language (C5).

## A. Reproduce the Romania pilot

The raw inputs (549 files, about 970 MB) are not in the repository. `data/team4/DATE_BRUTE.md` explains where each group comes from, and `DATE_BRUTE_manifest.csv` lists every file with its size, SHA-256 and public URL. From `data/team4/`:

```bash
unzip statonauts_date_brute_2026-11-24.zip   # open-data package, published separately
bash descarca_surse.sh                       # public PDFs and pages, checked against the manifest
bash run_all.sh                              # rebuilds every number, table, figure and the app
```
Requires Python 3.12 (the only version tested; 3.9 is untested, see AUD-22). The first run creates `analysis/.venv` with the pinned packages in `analysis/requirements.txt`: numpy 2.0.2, scipy 1.13.1, statsmodels 0.14.6, matplotlib 3.9.4, PyMuPDF 1.26.5. Random seeds are fixed (2026).

| Step | Script | Output |
|---|---|---|
| 1 | `_evidenta/build_inventar.py` | `_evidenta/inventar_dovezi.csv`: one row per source (URL, access date, HTTP status, format, how it was saved, evidence status) |
| 2 | `analysis/pipeline.py` | `analysis/out/indicator_scores.csv`, `coherence_checks.csv`, `igi_opendata_releases.csv`, `igi_regularity_24m.csv`, `igi_bulletins_timeline.csv`, `results.json` |
| 3 | `analysis/statistica.py` | `analysis/statistica/*.csv`, `*.png`, `rezultate.json`, `teste_primare_holm.csv` |
| 4 | `analysis/build_app.py` | `analysis/app/index.html` (interactive app) |

Raw inputs are already in the folder: Eurostat SDMX-CSV extracts, IGI PDFs and XLSX, the data.gov.ro catalogue (JSON), INS TEMPO metadata, UNHCR API extracts, EGRISS/ODIN/SPI documents. Each item is listed with its source URL in `SURSE.md`. To refresh them, re-run the API calls below. Results will change if the sources have been revised.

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

### Step 1: list the core statistics
Use the EGRISS list below and mark any that do not apply (for example IDPs in most EU countries).

| ID | Statistic | EGRISS population |
|---|---|---|
| S1 | Asylum applications (flow) | Asylum-seekers (IRRS) |
| S2 | First-instance decisions | Asylum-seekers / refugees (IRRS) |
| S3 | Pending applications (stock) | Asylum-seekers (IRRS) |
| S4 | Refugees & international protection beneficiaries (stock) | Refugees (IRRS) |
| S5 | Temporary protection or similar (stock) | Refugee-like (IRRS) |
| S6 | Stateless persons (stock) | Stateless (IROSS) |
| S7 | Internally displaced persons (stock) | IDPs (IRIS), where relevant |

### Step 2: map the national channels
Up to three:
- the national statistics office database;
- the producing ministry or agency website;
- the national open-data portal.

International re-publishers (Eurostat, UNHCR) are reference sources, not national channels.

### Step 3: code each statistic by channel (codebook)

| Level | Code when… | Example (Romania) |
|---|---|---|
| 0 | No public figure found for the last 24 months | INS TEMPO: no table on asylum |
| 1 | Figure published only in text, PDF, a press release or an image | IGI annual report: decisions 2024 |
| 2 | Structured (CSV, XLSX, API) but partial: a subpopulation, a different concept (flow instead of stock) or an undocumented scope | IGI XLSX: asylum sheet covers Ukrainians only |
| 3 | Structured, full population, concept stated | Eurostat SDMX (reference only) |

Rules:
- Code the **best** channel per statistic.
- Record the evidence file and a one-line note in `analysis/input/coding_sheet_core_statistics.csv`. A blank template is in `analysis/input/TEMPLATE_coding_sheet.csv`.
- Two coders work independently, and disagreements are resolved by discussion. Report Cohen's κ.

### Step 4: timeliness (D3)
Harvest release dates from the portal API (`metadata_created`). Then compute:
- **delay** = release date − end of reference period;
- **regularity** = periods published ÷ periods expected in the last 24 months.

Score: 0.5 × delay score + 0.5 × regularity, where the delay score is 1 for ≤30 days, ⅔ for ≤60, ⅓ for ≤90 and 0 above.

**Cap (ODIN rule):** D3 = min(D3, D1). Timeliness cannot score higher than availability: a country that publishes one statistic quickly must not look timely overall. For Romania, D3 is computed as 100 and capped at 66.7. The same cap is applied in every Monte Carlo draw.

### Step 5: disaggregation (D4) and do-no-harm flag
In the best structured national dataset, five breakdowns are checked (the four from IRRS plus disability, which the Task Outline names):

| Breakdown | Yes (1) | Partial (0.5) | No (0) |
|---|---|---|---|
| Sex | M/F (+ unknown) | – | absent |
| Age | Classes compatible with IRRS/Eurostat (<14, 14–17, 18–34, 35–64, 65+) | other classes | absent |
| Citizenship / country of origin | full list | top-N only | absent |
| Sub-national location | NUTS 2/3 or equivalent | some regions or institutions | absent |
| Disability | Washington Group short set or equivalent | any other disability variable | absent |

**Do-no-harm flag:** raise it if any published non-zero cell is under 5 persons without rounding, suppression or aggregation.

### Step 6: metadata (D5)
For each release, check seven elements: population covered, concept and unit (flow or stock), reference period, producer, release date, open licence, methodology/notes/contact. Score yes = 1, partial = 0.5, no = 0.

### Step 7: coherence (D6)
Pick at least 6 national figures and compare each with a reference source for the same period: Eurostat in the EU and EFTA, UNHCR RDF elsewhere.

| Situation | Points |
|---|---|
| Same concept, difference ≤2% | 1 |
| Same concept, difference 2–5% | 0.5 |
| Matches only under an undocumented definition | 0.25 |
| Concept conflict, or difference >5% unexplained | 0 |

To separate a real difference from rounding: with integer monthly values rounded to the nearest 5, each month is off by at most 2, so an annual sum is off by at most ±24 (σ = 5 and ±30 under the continuous approximation). A difference above 24 cannot be rounding; this is an arithmetic bound, not a test.

### Step 8: findability & access (D7)
Six yes/no checks:
- the producer's statistics page links to the datasets;
- the datasets are listed on the national open-data portal;
- the national statistics office publishes these statistics;
- a release calendar is announced;
- the producer's site is reachable on repeated checks;
- the portal is reachable on repeated checks.

Log the HTTP status and a timestamp for every failed access.

### Step 9: score and stress-test
- Compute each indicator on 0–100, then the profile and the equal-weight mean.
- Run the Monte Carlo in `analysis/pipeline.py` §9: Dirichlet weights, thresholds ±5, partial codes ±0.25, with D3 ≤ D1 in every draw. Report P(category) rather than a single category whenever the probability is below 0.8.
- **Coding sheets v2.2:** `analysis/v2/coding_sheet_v2_blank.csv` (any new country), `coding_sheet_v2_RO_BG_PL_ai_assisted.csv` (filled; AI-assisted, preliminary) and `coding_sheet_v2_instructions.txt`; regenerate with `python analysis/v2/export_fisa_codare_v2.py analysis/v2/coduri_v2.json analysis/v2`.
- **Methodology v2 (primary):** `python analysis/v2/metodologie_v2.py` → `analysis/v2/rezultate_v2.json`. Expected (v2.2): Romania **35.5** (90% interval 19.2–51.4, P(≥ 50) = 0.07), Bulgaria 43.0, Poland 68.3; the policy path is 86.3 after 12 proposals, 92.7 after 14 and 100 after 18. `reproducere.html` recomputes v2 in the browser from `analysis/v2/coduri_v2.json` and checks it against the Python output.
- Expected Romania result under the v1 baseline: **49.8** (90% interval 39.7–58.8, P(high or above) ≈ 0.50). Without the cap it would be 54.6.
- **Check without Python:** `node scripts/sensibilitate_plafon_odin.js` runs the same Monte Carlo, with and without the cap. `node tests/team4.test.cjs` checks the app engine (49.8; 100 with all 14 fixes and 97.1 with the first 12; D3 ≤ D1 in all 16,384 fix combinations).
- The executed notebook in `notebooks/` was regenerated on 28.11.2026 and shows 49.8 (54.6 appears only as the uncapped variant).

The interactive app (*Assess a country* section) implements steps 3–9 for manual entry and exports JSON/CSV.

## C. Statistical tests (Romania analysis)

| Hypothesis | Test | Why this test |
|---|---|---|
| H1 subpopulation | McNemar exact, Wilcoxon signed-rank, Lin's CCC (bootstrap CI), Bland–Altman | Paired monthly data, n = 22, non-normal |
| H2 stock vs cumulative | Binomial on monthly decreases, OLS ΔStock ~ grants, cross-country percentile | Tests the cumulative-count signature (intercept = 0, slope = 1) |
| H3 timeliness | Mann–Whitney U, Hodges–Lehmann with bootstrap CI, Cliff's δ, Fisher exact, Kendall τ, Theil–Sen | Skewed delays, unequal groups |
| H4 coherence | z-test under a uniform rounding model, plus a deterministic bound | Separates rounding from real differences |
| H5 small cells | Exact binomial, Wilson CI, Fisher exact | Proportions with small n |
| H6 data use | rule v2 (`analysis/data_use_rules.py`); validation by Cohen's κ on a hand-coded sample | v1 withdrawn (κ = 0); validate v2 on a fresh sample |
| H7 sensitivity | Dirichlet Monte Carlo, Spearman ρ | Global sensitivity of the weights |

Holm correction is applied across the family of 8 tests (H1 is post-hoc): `analysis/statistica/teste_primare_holm.csv`.

## D. Known limits for replication

- Eurostat revises data, so values may differ from ours after 24.11.2026.
- Some national websites block automated access (403/502). Log each failure with a timestamp and retry from a browser.
- Coding levels 1 and 2 involves judgement. Use two coders.
