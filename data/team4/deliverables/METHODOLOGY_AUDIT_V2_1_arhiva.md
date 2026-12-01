# Final methodological audit and methodology v2 · Statonauts (Team 4)

> **Archived version (methodology v2.1, Romania 43.7).** Superseded by v2.2 on 1 Dec 2026. The current headline is methodology v2.2: Romania 35.5 (90% interval 19.2–51.4), Bulgaria 43.0, Poland 68.3; see `METHODOLOGY_AUDIT_V2.md`.

Version 2.1, 1 December 2026.
- **Code.** Scripts: `analysis/v2/metodologie_v2.py` (Python) and `team4-engine-v2.js` (browser). Both read the same codes in `analysis/v2/coduri_v2.json`, and `reproducere.html` checks that they give identical results.
- **Tests.** Property tests: `tests/test_v2_proprietati.py`. Benchmark: `analysis/v2/benchmark_injectii.py`.
- **Baseline.** The previous methodology (v1, Romania 49.8) is kept unchanged in `team4-engine.js` and in every earlier report.

The question throughout was not "what else can we compute?". It was: does each formula measure one thing, once, with a defensible denominator, and does it behave as its meaning requires? Proposals that failed this test were not adopted. Rules were fixed before country results were computed. Two rules changed after automated tests exposed a flaw (§3); this is recorded, with the test that found it.

## 1. Measurement space and status of each statistic

**Space.**
- **Statistics:** 6 core statistics S1–S6 per country. S7 (IDPs) does not apply.
- **National channels:** statistics office, producing agency, open-data portal.
- **Reference window:** November 2024–October 2026.
- **Breakdowns:** sex, age in standard classes, citizenship, sub-national location, disability.
- **Evidence:** one archived file, URL and SHA-256 hash per code.
- **Population type:** fixed by the statistic itself (asylum applicants, beneficiaries, temporary protection, stateless persons), so it is not repeated as a breakdown.

**Status taxonomy** (stored per statistic in `rezultate_v2.json → diagnostice_v2`). Each status has a different treatment:

| Status | Treatment |
|---|---|
| not applicable | leaves the denominator |
| published · partly published · suppressed by a documented rule | counts as published; justified suppression is never penalised |
| produced, not published (the data reach Eurostat) | 0, reported separately: this is a dissemination failure |
| not produced | 0, flagged as a production issue (Data Production dimension) |
| not published, production not verified | 0, with that note |
| temporarily inaccessible | retried after 24 hours or more; if it persists, unavailable to users (also D7) |
| insufficient evidence | unknown: midpoint 0.5, bounds 0 and 1 |

Current status of the unpublished statistics:
- **Romania:** S3 and S4 are produced but not published.
- **Bulgaria:** S3 is produced but not published; for S4 and S5 production was not verified.
- **Poland:** S3 is produced but not published.

## 2. Formulas (v2.1)

Rule: **one defect, one component.** Denominator for D1–D4: the 6 applicable statistics. An unpublished statistic is 0 on every dissemination property, as in ODIN; this nested penalty keeps the score monotone (§3).

| | Formula | Notes |
|---|---|---|
| D1 Availability | Σ_s published(s) / 6 | any national public release for the statistic's population; production capacity does not count |
| D2 Format and licence | Σ_s [structured(s) + open licence(s)] / 2 / 6 | completeness is not part of D2; "Copyright" without an open licence = 0 |
| D3 Timeliness | Σ_s [½ lag(s) + ½ regularity(s)] / 6 | lag: ≤30 days 1, ≤60 ⅔, ≤90 ⅓, else 0. Regularity: share of the periods required by Eurostat (Reg. 862/2007, 2020/851: S1, S3, S5 monthly; S2 quarterly; S4, S6 annual) that have a national release; no release in the window = 0. The v1 cap is gone. |
| D4 Disaggregation | Σ_s [published applicable breakdowns / applicable breakdowns] / 6 | any format; "protected" = yes; citizenship not applicable to stateless persons or Ukraine-only temporary protection |
| D5 Metadata | 6 elements (population, concept, period, producer, date, method), each 1 present and correct, 0.5 partial, 0 missing or wrong | correctness is tested where a test exists (H1: population; H2: concept) |
| D6 Coherence | Σ points over **6 fixed core slots** (S1, S2, S5 × 2024, 2025) / 6 | ≤2% = 1, ≤5% = 0.5, else 0. National figure not published, or concept not comparable = 0. Slot not checked by us = unknown. A slot counts once (duplicates ignored). |
| D7 Findability | 5 elements: link, portal, calendar, stable site, stable portal | institution-neutral |
| Indicators | I1 = (D1 + D7)/2 · I2 = (D2 + D5 + D6)/3 · I3 = (D3 + D4)/2 | |
| Score | (I1 + I2 + I3) / 3 | weights do not depend on component counts |

**Why D6 changed in v2.1.** v2 averaged only the checks that could be made. A country that publishes little has few checks and could reach 100. With a fixed denominator, Romania's D6 falls from 50.0 to 33.3, because decisions for 2025 are not published nationally and the 2025 temporary-protection figure uses another concept.

**Why the unknown rule changed in v2.1.** v2 imputed an unknown element with the mean of the measured elements in the same country. The property test (§3) found 39 monotonicity violations in 600 random test countries: publishing a new, weak statistic lowered the imputed value of others. The midpoint 0.5 removes this, and the bounds are still reported.

## 3. Mathematical properties: automated tests (12 of 12 pass)

Test countries are constructed and labelled as such; they are not data.

| Property | Result |
|---|---|
| Empty country (nothing published) = 0 · perfect country = 100 | pass |
| Justified suppression not penalised | pass (= 100) |
| Each single defect: 0 < score < 100 | pass. PDF-only 88.9 · open but semantically wrong 85.2 · unfindable 83.3 · late and irregular 83.3 |
| Open but wrong data never above correct PDF-only data | pass (85.2 < 88.9) |
| Invariance to duplicated D6 checks, to a change of producer, to splitting a dataset into files | pass (the unit is the statistic, not the file) |
| Bounded in [0, 100] (600 random test countries) | pass, 0 violations |
| Monotone: publishing one more statistic or one more metadata element never lowers the score | pass, 0 violations in 600 (39 with the v2 mean imputation) |
| Missing values: score lies between the bounds "unknown = 0" and "unknown = 1" | pass |
| Manipulation: publishing an empty file gains at most D1/6 ≈ 2.8 points | pass (2.8) |

The rejected alternative, with denominator = published statistics (the Background paper's illustrative wording), fails monotonicity on real data: one more minimal publication lowers Romania from 50.8 to 49.3. v2 rises from 43.7 to 46.5.

## 4. Results

| | Romania | Bulgaria* | Poland* |
|---|---|---|---|
| D1 · D2 · D3 · D4 | 66.7 · 45.8 · 34.4 · 19.6 | 50.0 · 16.7 · 32.6 · 20.0 | 83.3 · 62.5 · 46.5 · 41.7 |
| D5 · D6 · D7 | 58.3 · 33.3 · 50.0 | 50.0 · 91.7 · 50.0 | 83.3 · 91.7 · 80.0 |
| I1 · I2 · I3 | 58.4 · 45.8 · 27.0 | 50.0 · 52.8 · 26.3 | 81.7 · 79.2 · 44.1 |
| **Score v2.1** | **43.7** | **43.0** | **68.3** |
| 90% interval (Monte Carlo, 20,000 draws) · P(≥ 50) | 32.4–54.1 · 0.18 | 31.9–51.3 · 0.11 | 52.0–80.5 · 0.97 |
| Bounds for unknown values | 43.3–44.2 | 42.1–44.0 | 64.2–72.5 |
| v1 baseline | 49.8 | 53.4 | 76.5 |

\* Preliminary, AI-assisted codes. Romania's v2 per-statistic codes are also AI-assisted extractions from archived files. **None has been checked by two people yet** (lab tasks V, E and P).

**Reading.**
- Romania is "low" in 82% of scenarios.
- Romania and Bulgaria cannot be ranked: their intervals overlap almost entirely. Poland is clearly higher.
- **Policy path (Romania):**
  - the 14 proposals give 85.8 after 12 and 92.7 after 14;
  - four more close the remaining gaps and give 100: tables by sex and standard age classes; pending cases and protection stocks by citizenship; stateless persons by age; decisions reconciled with Eurostat.
  - Eurostat already receives decisions, pending cases and temporary protection by citizenship, sex and age. The protection stock (`migr_resvalid`) has citizenship only, so sex and age there would be new tabulations. The age of stateless persons was not verified.

**Diagnostics (outside the score, so the same defect is not counted twice).**

| | Romania | Bulgaria | Poland |
|---|---|---|---|
| D1 conditional on production (published / produced) | 66.7 | 75.0 | 83.3 |
| Full-population coverage of structured releases | 33.3 (the asylum sheet is Ukrainian-only, the temporary-protection sheet counts permits) | 33.3 | 83.3 |

**D2, tested on the actual Romanian files** with `pandas.read_excel`:
- machine-readable: 3 of 6 statistics;
- open licence: 2 of 3 verified;
- bulk download: 1 of 3; the IGI series needs 156 separate files;
- parsable without manual work: 0 of 3; the sheets hold two tables side by side, and the census table has a title and blank rows above the header;
- the format is declared three different ways in the catalogue.

## 5. Aggregation, compensability and global sensitivity

| | Mean of 3 (headline) | Geometric | Mazziotta–Pareto | Minimum |
|---|---|---|---|---|
| Romania | 43.7 | 41.6 | 39.9 | 27.0 |
| Bulgaria | 43.0 | 41.1 | 39.7 | 26.3 |
| Poland | 68.3 | 65.8 | 64.0 | 44.1 |

- **Same order under every rule:** Poland > Romania > Bulgaria, but Romania and Bulgaria differ by less than one point.
- **Limited compensation:** the Mazziotta–Pareto index penalises uneven profiles. It lowers every country by 4 points, and lowers all three by similar amounts. Strong availability (I1) therefore does not hide weak timeliness and detail (I3) in a way that changes conclusions. We keep the arithmetic mean as the headline because it is the most transparent, and report the others.

**Global sensitivity** (Sobol; Saltelli 2010 first-order, Jansen total). N = 4,096 per matrix, 7 sources of methodological uncertainty; the weights are a group of 3 with Dirichlet(1). Total-effect indices:

| Source | Romania | Bulgaria | Poland |
|---|---|---|---|
| Indicator weights | 0.70 | 0.66 | 0.79 |
| Selection of statistics (leave one out) | 0.27 | 0.32 | 0.11 |
| Value of a "partial" code | 0.02 | 0.02 | 0.03 |
| Unknown values | 0.00 | 0.01 | 0.07 |
| Selection of D6 slots | 0.02 | 0.01 | 0.00 |
| Lag thresholds ±5 days · D6 tolerance | 0.00 | 0.00 | 0.00 |

Small negative estimates of interactions are sampling noise.
- **Most uncertainty is normative:** the weights. The choice of statistics comes second. Thresholds barely matter for these countries.
- **Statistical (coding) uncertainty is a separate source.** It is not in this table; only the two-person validation can measure it.

## 6. Benchmark: injected dissemination problems

Defects and negative controls were injected into Romania's real Eurostat series: monthly applications by citizenship, 2022–2026, and the temporary-protection stock. A realistic noise of about 1.5% separates the "national" release from the reference.

- **Cases:** 30 per type, plus 30 hard variants per type for 6 types, plus 60 clean cases.
- **Seed:** 20261201.
- **These results describe the methods, not Romania.**

| Detector | Precision | Recall | F1 | False alarms on negative controls |
|---|---|---|---|---|
| Our rules (D3, D5, D6, D7, H1, H2), with an external reference | 0.95 | 1.00 | 0.98 | 0.15 |
| Our rules without an external reference (as outside the EU) | 0.73 | 0.86 | 0.79 | 1.00 |
| Availability only | 1.00 | 0.06 | 0.12 | 0 |
| Volume only | 1.00 | 0.06 | 0.12 | 0 |
| Timeliness only | 1.00 | 0.19 | 0.32 | 0 |
| Format only | — | 0.00 | 0.00 | 0 |

- **Detected only by our rules:**
  - undeclared subpopulation, including the hard variant where the dominant citizenship nearly equals the total;
  - removed citizenships (hard variant: small ones, 97%);
  - a temporary definition change (hard variant: 2 months);
  - a cumulative count labelled as a stock (hard variant: 0.2–0.6% monthly exits);
  - numeric errors (hard variant: ±8–12%);
  - wrong metadata.
- **PELT** locates the start of a definition change in 30 of 30 cases. Median error 1 month, maximum 3, exact in 6.
- **Honest limits.**
  - False alarms are 27% on legitimate rounding and 27% on documented revisions. The tolerance was *not* tuned to the benchmark, to avoid overfitting.
  - Without an external reference, the internal jump test flags real shocks, so it is not usable. Outside the EU an external reference is essential (UNHCR Refugee Data Finder, annual).
  - The benchmark checks that the rules detect what they are specified to detect. It is not evidence of performance on unseen real defects.

## 7. Correspondence matrix

| Organisers' requirement (Background paper, Task Outline) | Standard | Concept | Component | Evidence |
|---|---|---|---|---|
| "publicly available" (illustrative indicator 1) | ODIN coverage, SPI P2, GSBPM 7.1 | release exists | D1 | coding sheet, evidence register |
| "machine-readable formats with appropriate metadata" (illustrative 2) | ODIN openness (machine-readable, licence) | format + reuse right | D2 | data.gov.ro catalogue, file tests §4 |
| "timely" | ESS quality: timeliness and punctuality; Eurostat periodicity | lag, regularity | D3 | release dates, PDF metadata (Evaluare 2024: 15.04.2025) |
| "appropriately disaggregated" | IRRS/IROSS breakdowns, SDG 17.18.1 | statistic × breakdown | D4 | sheets CA and PT, census table 1.18 |
| "documented" | ESMS/SIMS, MQA | metadata present and correct | D5 | H1, H2, file titles |
| (implicit) can the figure be trusted | ESS coherence | same-concept agreement | D6 | Eurostat series |
| "can users find" | FAIR findable, GSBPM 7.4 | links, portal, calendar, stability | D7 | site checks, HTTP log |
| "confidentiality-protected" | ESS confidentiality, do no harm | small cells | flag outside the score | H5 (81% of non-zero cells are 1–4) |
| "accessible formats (e.g. language)" | — | language | diagnostic C5 | 0 of 7 in Ukrainian or English |

**Concepts examined and decided:**
- **Free access without login:** all Romanian sources are open without registration. This is recorded, not scored, since there is no variation.
- **Disability accessibility (tagged PDFs, WCAG):** diagnostic. Scoring it would double-count PDF-only releases already penalised in D2.
- **Revision policy:** part of D5 method notes.
- **API:** inside D2 (structured).
- **Release calendar:** inside D7.
- **Microdata access, user consultation:** excluded. They belong to Data Use and Meaningful Participation.
- **MRR, Recall@k, time to find:** not scored. There is no reproducible measurement; search results vary by time, place and user. Lab task F records success, clicks and time, as a small pilot.

## 8. Original contributions (with what they are compared to)

| Contribution | Baseline it improves on | Evidence |
|---|---|---|
| Correctness of metadata, not only presence (D5): detects an undeclared subpopulation | ODIN and MQA score metadata presence | H1 (McNemar p_Holm 0.0003), benchmark: 1.00 vs 0 for the other baselines |
| Stock vs cumulative test (H2) | timeliness and format checks | benchmark: 1.00 (hard variant 1.00) |
| Fixed-slot coherence core comparable across countries | ad hoc reconciliation | §2, test "duplicates" |
| Status taxonomy (produced but not published vs not produced) | binary availability | §1 |
| One-defect-one-component rule with property tests | composite indices without formal tests | §3 |

We do not claim absolute originality. We did not run a systematic literature search beyond the frameworks cited.

## 9. Human validation: what is ready, what is not

**Ready.**
- The lab has tasks E, V, P, A, R, B, C, D, G and F, with independent coding for two annotators.
- Each item shows:
  - the criterion being judged;
  - the exact passage and page;
  - the archived file and the official link;
  - an explanation of every option;
  - "unknown" and "temporarily inaccessible" options;
  - a notes field.
- References (the AI or team code) appear only after the coder locks the task.
- The lab saves automatically, resumes sessions, exports, has keyboard shortcuts, and shows progress and time estimates.
- Practice items with immediate answers are separate from the final sample.
- **Analysis after coding (`calculeaza_validare.py`, tested on throwaway test coders):**
  - raw agreement, Cohen and weighted κ, Krippendorff α, Gwet AC1, document bootstrap;
  - confusion matrices and per-class precision, recall and F1;
  - Wilson precision of each sample;
  - recall for NLP (task R);
  - the v2 score recomputed independently per coder; "unknown" stays unknown, it never falls back to the AI code.

**Not done:** no human coding has been entered by the team for E, V, P or A; the coding started in `A.json` is the user's own and untouched. Inter-coder reliability is therefore **not established**.

**Precision the samples allow:**

| Task | n | ±95% at about 85% agreement |
|---|---|---|
| V | 96 | ±0.06 |
| E | 42 | ±0.11 |
| A | 60 | ±0.09 |

So E alone cannot separate κ = 0.6 from κ = 0.8 with confidence; together with V it can.

## 10. Remaining work, by type

| | What | Status |
|---|---|---|
| **A · automatic** | v2.1, property tests, Sobol, compensability, benchmark, diagnostics, lab fields, metrics, app, docs, deck, PDFs | done in this pass (changelog) |
| **B · a quick decision by you** | 1. accept v2.1 as the headline (43.7), or keep v1 (49.8) as the headline with v2.1 as robustness · 2. accept the midpoint rule for unknowns · 3. confirm the Eurostat periodicities as the expected ones for D3 | open |
| **C · two independent people** | tasks V (Romania 32 items, about 30 minutes; all 100), E (42), P (50), A (60), R (30), then adjudication | open |
| **D · external evidence** | licence of the INS and GUS census tables; timeliness of Polish S4 and S5; IGI on the scope of the CA sheet; INS on publishing the stateless count; expert review (EGRISS or UNHCR) | requests drafted in `OUTSTANDING_VALIDATION.md` |

## 11. Residual risks

| Risk | Effect on the jury's view | Mitigation | Owner |
|---|---|---|---|
| No inter-coder reliability | robustness and validation criteria | task V + E: 2 people, about 1.5 hours each | team |
| Methodology changed three times (v1 → v2 → v2.1) | "moving target" objection | every change tied to a written rule and a test; v1 kept; jury questions 65–68 | team |
| v2 per-statistic codes extracted with AI assistance | "AI did the coding" | stated everywhere; task V | team |
| BG and PL preliminary | transferability | task P | team |
| Benchmark built by us | "self-fulfilling" | hard cases, noise, no-reference variant, limits stated | — |
| Weights are normative and drive 66–79% of the variance | arbitrariness | reported, alternative rules give the same order | — |
| Repository still private | reproducibility | the user makes it public at the end | user |
| Late headline change in the deck | delivery | rehearse with the new numbers | team |

## 12. Critical self-assessment per category (not a score; what still keeps each one from the maximum)

| Category | Strongest evidence | What still keeps it from the maximum |
|---|---|---|
| Choice of indicators, conceptual validity | correspondence matrix §7, one-defect rule, status taxonomy | the 6-statistic selection is ours and not reviewed by an expert |
| Formulas | §2, written per component, with properties | the D3 thresholds are conventions, not calibrated |
| Robustness | Monte Carlo, Sobol, bounds, compensability | the selection of statistics is a large source (11–32%), so a second expert list would help |
| Statistical rigour | Holm family, effect sizes, post-hoc labels | coding uncertainty not yet measured |
| Originality | benchmark §6, correctness of metadata | no systematic literature review |
| Empirical validation | real evidence for 3 countries, benchmark | **no two-person validation yet**: the main gap |
| Scalability, reproducibility | in-browser reproduction, SHA-256, onboarding | not tested on Linux; outside the EU the coherence check needs a different reference |

## 13. Adversarial simulations (simulated reviewers, not real reviews)

| Simulated reviewer | Objection | Answer now |
|---|---|---|
| Statistician | "Your score moved 49.8 → 45.7 → 43.7; you are tuning." | Each move is a rule fixed before results and exposed by a written test (§2, §3). v1 is kept, and all three are reported. |
| UNHCR expert | "Stateless census vs UNHCR is not an error." | It is no longer a D6 core check; it stays in the extended audit. |
| EGRISS expert | "Citizenship is not status." | Never used as status; D4 marks citizenship not applicable where it would be. |
| Data-protection specialist | "Breakdowns create disclosure risk." | Justified suppression is not penalised (test §3); a small-cell flag; synthetic tables only in lab task G. |
| ML researcher | "Your benchmark detects what you designed it to detect." | Agreed, and stated. Hard cases, noise and the no-reference variant show where the method fails (false alarms 15%; 100% without a reference). |
| Policy maker | "What do I do Monday?" | 14 proposals, each with who acts. The first group only publishes data that already exist. |
