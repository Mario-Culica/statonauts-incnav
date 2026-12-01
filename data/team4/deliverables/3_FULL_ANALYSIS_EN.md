# Romania pilot: full analysis
**UNHCR Datathon 2026 · Statonauts (Team 4) · IncNav – Data Dissemination**

> **Methodology v2.2 is primary from 1 Dec 2026** (`METHODOLOGY_AUDIT_V2.md`): Romania **35.5** (90% interval 19.2–51.4). Earlier versions are kept: v1 49.8, v2 45.7, v2.1 43.7. The sections below were written with v1 and are kept as the baseline; their tests and findings are unchanged. Only the scoring formulas changed.

## 0. Results under methodology v2.2

| | Romania | Bulgaria* | Poland* |
|---|---|---|---|
| D1 Availability | 66.7 | 50.0 | 83.3 |
| D2 Format and licence, weighted by coverage | 18.9 | 16.7 | 62.5 |
| D3 Timeliness, per statistic, thresholds by periodicity | 12.5 | 32.6 | 46.5 |
| D4 Disaggregation, matrix, weighted by coverage | 10.3 | 20.0 | 41.7 |
| D5 Metadata, present and correct | 58.3 | 50.0 | 83.3 |
| D6 Coherence, 6 fixed core slots | 33.3 | 91.7 | 91.7 |
| D7 Findability, institution-neutral | 50.0 | 50.0 | 80.0 |
| I1 · I2 · I3 | 58.4 · 36.8 · 11.4 | 50.0 · 52.8 · 26.3 | 81.7 · 79.2 · 44.1 |
| **Score v2.2 (mean of 3 indicators)** | **35.5** | **43.0** | **68.3** |
| 90% interval · P(≥ 50) | 19.2–51.4 · 0.07 | 31.9–51.3 · 0.11 | 52.0–80.5 · 0.97 |
| Bounds for unknown values | 35.1–36.0 | 42.1–44.0 | 64.2–72.5 |
| v2.1 (1 Dec, before the coverage weight) | 43.7 | 43.0 | 68.3 |
| v1 baseline (mean of 7) | 49.8 | 53.4 | 76.5 |

\* preliminary, AI-assisted codes; to be checked by two people (lab tasks P and V).

Romania falls from “on the threshold” (v1) to “low”. The main reasons:
- decisions appear once in 8 required quarters (PDF, about 105 days after the year);
- stateless persons appear only in the 2021 census;
- few statistics carry breakdowns;
- the structured asylum file covers only 38.5% of applicants (Ukrainians), and the temporary-protection file counts permits issued, not the stock. v2.2 credits a release only for the share of the population it covers, which lowers D2–D4. Bulgaria and Poland do not change, because their structured releases cover the full population.

On 20,000 common scenarios, Poland is above both other countries (P = 1.00). Romania − Bulgaria = −7.5 (90% interval −14.8 to 3.0), so the two are not ranked.

Under v2.2 the proposals take Romania to 86.3 (first 12), 92.7 (14) and 100 (18). The last four add breakdowns (sex and standard age, citizenship for pending cases and protection stocks, age for stateless persons) and reconcile first-instance decisions with Eurostat. Eurostat already receives decisions, pending cases and temporary protection by citizenship, sex and age (`migr_asydcfstq`, `migr_asypenctzm`, `migr_asytpsm`). The protection stock (`migr_resvalid`) has citizenship but no sex or age, so that part would be a new tabulation. The age of stateless persons is not in our Eurostat extract.

## 0b. Data availability, feasibility and limitations (Task Outline, deliverable 3)

This is an exploratory test of the indicators and the method. It is not an official IncNav assessment or classification of Romania.

**Data availability (Romania, national channels, 24–30 Nov 2026).**

| What | Finding | Source |
|---|---|---|
| Core statistics published nationally | 4 of 6 (S1, S2, S5, S6) | `analysis/v2/coduri_v2.json` |
| Produced but not published | 2 (S3 pending cases, S4 protection stock): both are transmitted to Eurostat | Eurostat `migr_asypenctzm`, `migr_resvalid` |
| Published as structured data | 3 of 6 | coding sheet |
| Structured releases covering the full population | 33.3%: the asylum sheet covers Ukrainians only, and the temporary-protection sheet counts permits, not the stock | `rezultate_v2.json → diagnostice_v2` |
| Open licence declared | 2 of 3 verified (data.gov.ro CC-BY-4.0); the INS census table is not verified; the IGI site states only "Copyright" | CKAN catalogue, archived pages |
| Reusable without manual work | 0 of 3 structured files. The IGI series is split across 156 files, each sheet holds two tables side by side, and the census table has a title and blank rows above the header. | parsing test with `pandas` |
| Available in Ukrainian or English | 0 of 7 nationally published statistics | diagnostic C5 |

**Feasibility.**
- **Access:** all evidence is public and needs no login; every figure is traceable to a 333-record evidence register with SHA-256 hashes.
- **What can be automated:**
  - the international reference (Eurostat SDMX, UNHCR API);
  - portal inventories (CKAN APIs);
  - coherence and timeliness checks;
  - the scoring.
- **What needs a person:**
  - national PDFs and websites;
  - licence statements;
  - whether metadata are *correct*;
  - which release covers which population.

  One coder needs about 2.5–4 hours per country (Bulgaria and Poland pilots).
- **Outside the EU:** without Eurostat, the coherence checks need another external reference. The benchmark shows that internal checks alone produce false alarms on every negative control.

**Limitations.**
- The v2 per-statistic codes were extracted with AI assistance and have not yet been checked by two independent people (lab task V).
- Timeliness thresholds are conventions.
- The indicator weights are normative and drive most of the methodological uncertainty (Sobol total effect 0.66–0.90).
- The 6-statistic selection is ours, and the second largest source of uncertainty.
- Results hold at the extraction date; Eurostat revises its monthly figures.

> **v1 baseline structure.** The score came from 3 indicators: I1 Availability and findability (D1, D7) 58.4 · I2 Open, documented format (D2, D5, D6) 45.2 · I3 Timeliness and detail (D3, D4) 48.4. The analysis below works on the 7 components D1–D7; the 49.8 score is their mean. The diagnostic (channel C1–C4, language C5) is outside the score.

Data accessed 24.11.2026. Every number in this report is rebuilt by one command:
```bash
bash run_all.sh
```
It uses Python 3.12.10 (the only version tested) with numpy, pandas, scipy, statsmodels, scikit-learn, ruptures and PyMuPDF, all at pinned versions, with a fixed random seed of 2026.

The interactive version, with all charts in English, is the app [IncNav Dissemination Lab](https://claude.ai/artifact/7GRWWUyLRga6uwRNKGe5ef). The figure files in `analysis/*/` carry Romanian labels, and full Romanian versions of this report are in `3_ANALIZA_COMPLETA_EDA_STATISTICA_ML_NLP.md` and `3b_ANALIZA_STATISTICA_RO.md`.

| Part | Script | Outputs |
|---|---|---|
| Indicators D1–D7, cross-checks, Monte Carlo | `analysis/pipeline.py` | `analysis/out/` |
| Hypothesis tests H1–H7 | `analysis/statistica.py` | `analysis/statistica/` |
| Exploratory analysis E1–E10 | `analysis/eda.py` | `analysis/eda/` |
| Machine learning M1–M4 | `analysis/ml.py` | `analysis/ml/` |
| Text mining N1–N6 | `analysis/nlp.py` | `analysis/nlp/` |
| 31-country scalability test | `analysis/comparatie_tari.py` | `analysis/tari/` |
| Validity check vs World Bank SPI | `analysis/validitate.py` | `analysis/validitate/` |
| PDF accessibility and portal findability | `analysis/accesibilitate.py` | `analysis/accesibilitate/` |

---

## 1. Results at a glance (v1 baseline)

*The current headline is v2.2 (§0): Romania 35.5, “low”. This table is the v1 baseline.*

| | D1 Availability | D2 Open format | D3 Timeliness | D4 Disaggregation | D5 Metadata | D6 Coherence | D7 Findability | **Dimension** |
|---|---|---|---|---|---|---|---|---|
| Score | 67 | 25 | 67 (computed 100, capped at D1) | 30 (+ flag) | 64 | 46 | 50 | **49.8** |
| Category | High | Low | High | Low | High | Low | High | **Low, on the threshold (P(high or above) = 0.50)** |

D3 is capped at D1, as in ODIN: timeliness cannot score higher than availability. The Monte Carlo (20,000 draws varying weights, thresholds and every partial code) then gives a 90% interval of 39.7–58.8 (the application engine, the value used everywhere; pipeline.py gives 58.9 with a different random generator), and no single indicator dominates: the weight on D2 moves the score most (Spearman ρ = −0.55), then D4 (ρ = −0.45). Without the cap the score would be 54.6 (41.5–69.2), driven by D3 (ρ = 0.72). We therefore present the **profile** rather than the single category.

## 2. Twelve findings, all backed by a test or a reproducible count

1. **An undocumented subpopulation.** IGI's monthly open-data sheet on asylum applications matches Eurostat's figure for *Ukrainian citizens* in 20 of 22 months, and the total in only 2 (McNemar exact, one-sided p = 6.1·10⁻⁵, two-sided 1.2·10⁻⁴, p_Holm = 3.0·10⁻⁴; concordance CCC 0.99 with Ukrainians vs 0.79 with the total). The direction was chosen after looking at the data, so the test is post-hoc. IGI's own 2025 report confirms it: “37 applications by Ukrainian citizens”, exactly the sum of the twelve files. Read as a total, the file undercounts 2025 by 97% and October 2026 by 44%.
2. **The coverage changes temporarily, without notice.** In July–August 2026 the same sheet tracks the total, then returns to Ukrainians in September and October. PELT finds the July switch with no supervision (stable for penalties 0.5×–2×), but a single change point describes the episode as permanent; a temporary-window model describes it exactly (audit 28.11.2026, A1).
3. **One number, two definitions.** The December 2025 temporary-protection value (201,890) is described by IGI as permits issued since 2022 (cumulative) and by Eurostat as an end-of-month stock. In 2024 the two sources differ by 9.8% (162,147 vs 179,735).
   - We tested whether the series is in fact cumulative and **rejected** it: the OLS regression ΔStock = a + b·Grants gives a = −419 (95% CI −569 to −269) and b = 1.02; the joint test a = 0 and b = 1 gives F(2, 52) = 25.8, p = 1.7·10⁻⁸, robust to HAC errors. From the stock–flow identity, aggregate data identify only G − ΔS ≈ 419 − 0.02·G a month: net exits after revisions and adjustments, not exits as such.
   - Romania's stock-to-cumulative-grants ratio (0.93) is above 87% of countries (we do not call it retention: no persons are followed).
   - Zero monthly falls in 54 months looks rare under a pooled binomial (p = 0.001), but not under a beta-binomial that lets countries differ (P = 0.13); we treat it as exploratory. In a 31-country clustering (KMeans k = 3, silhouette 0.48), Romania sits with Hungary and Greece.
   - Conclusion: a definition conflict, not a data error.
4. **Statelessness: three official numbers.** The 2021 Census publishes 61 stateless persons (self-declared, small cells suppressed). The population statistics INS transmits to Eurostat show 297 on 1 January 2022 (268–319 a year since 2015), but these are **not published in TEMPO**. UNHCR reports 316 for 2021. No metadata explains the gaps; IROSS warns that censuses based on self-declaration undercount statelessness.
5. **Annual totals differ beyond rounding.** IGI and Eurostat annual asylum totals differ by +57 (2023) and +67 (2024). Both exceed the maximum gap rounding can produce: with integer values rounded to the nearest 5, each month is off by at most 2, so a year by at most ±24 (±30 under the continuous approximation). This is an arithmetic bound, not a probability; the original z-test (z = 11–13) is kept as a historical analysis. Eurostat's metadata explains the direction of the gap (Dublin cases are excluded) but not its size. UNHCR differs again, by up to −7.4%.
6. **Published tables do not add up.** Every Eurostat value is rounded to 5. As a result, the citizenship parts differ from the total in 95% of months (up to 35 persons), the age groups in 40% of cells and the sex categories in 22%. Eurostat's dataset metadata (ESMS) does state that “Data are rounded to the nearest 5”; in the metadata we checked (the ESMS pages of the asylum datasets used here), it does not state the consequence, that parts may not add up to totals.
7. **Small cells are published unprotected.** In IGI's monthly asylum sheet, 81% of non-zero cells contain 1–4 persons (95% Wilson CI 67–90%). The Census, by contrast, suppresses 387 small cells with “*”.
8. **More regular, not faster.** Monthly files are not published significantly faster than the earlier weekly files (Mann–Whitney p = 0.27, Cliff's δ = 0.08). Regularity looks better (27/27 months vs 83/97 weeks, Fisher p = 0.026), but not after Holm correction over the 8-test family (p_Holm = 0.077). The earlier report said 0.051, from a smaller family. Non-significance is not evidence of equality: the delay difference is 7 days with a batch-bootstrap 95% CI of −8 to +18.
9. **Hard to find.** Over 12 realistic searches on data.gov.ro, the mean reciprocal rank (MRR) is 0.38. “refugiați” returns 482 results and no IGI statistics in the top 50, “solicitanți azil” returns none, and “apatrizi” finds nothing. Across 116 documents (3,654 pages), **data.gov.ro is cited 0 times**.
10. **Headline totals are coherent, but figures are fragmented.** Our NLP audit extracted 103 figures:
    - all 10 that can be compared with Eurostat are within 5%;
    - 49 describe a subgroup or another country, and 28 a partial period or no year, mostly with no total alongside;
    - hand validation on 40 cases: value precision 85% (CI 71–93%), audit decision 97.5%. The sample was coded on an earlier version of the rules and the second coder was AI-assisted; class imbalance is strong (28 of 40 “not comparable”), so we also report balanced accuracy (0.99) and PABAK (0.75 for value correctness, κ = 0.25). Fresh human validation on the current rules is pending.
11. **Policy documents rarely say where their numbers come from.** Four national policy documents contain 24 statistical statements on displaced and stateless people. Only 3 name a source, and none cites Eurostat. An earlier finding that attribution fell from 56% to 8% between the two strategies was **withdrawn**: second coding showed the rule had counted “Responsabil: MAI prin IGI” as a source (κ = 0).
12. **Scalable at zero cost.** The automatable parts of D1, D2, D3 and D5 ran on 31 countries via data.europa.eu:
    - Romania is 2nd on volume (424 datasets) and 6th on coverage, but 4th-lowest of 21 on metadata quality (12% of datasets at MQA “good”, against a median of 92%);
    - 38% of its datasets are operational records (transit centres, payments);
    - its statistics office publishes none of them, while in 10 of 31 countries the statistics office does.

## 3. Statistical tests (one family of 8, Holm-adjusted)

H1 was formulated after we had looked at the data, so it is a post-hoc test. Its p-value describes how strong the pattern is; it is not a pre-registered confirmation. The other tests check claims we made before testing them.

| | Hypothesis | Test | Effect | p (Holm) | Verdict |
|---|---|---|---|---|---|
| H1 | Open-data asylum sheet = Ukrainians only | McNemar exact (one-sided); Wilcoxon | 20/22 months match Ukrainians; MAE 6.2 vs 81.8; temporary exception Jul–Aug 2026 | 3.0·10⁻⁴; 1.6·10⁻⁴ | Supported (post-hoc) |
| H2 | TP stock never falls, unlike other countries | Exact binomial vs pooled rate; beta-binomial | 0/54 falls vs 12% elsewhere | 4.0·10⁻³ (beta-binomial P = 0.13) | Exploratory; not a pure cumulative (joint test p = 1.7·10⁻⁸) |
| H3a | Monthly files are faster | Mann–Whitney, Hodges–Lehmann; batch bootstrap | median 17 vs 24 days; δ = 0.08 | 0.53 | Inconclusive |
| H3b | Monthly files are more regular | Fisher exact | 27/27 vs 83/97 | 0.077 | Not significant after Holm |
| H4 | IGI ≠ Eurostat beyond rounding (2024) | deterministic rounding bound (z-test historical) | +67 > ±24 bound | – (arithmetic) | Supported |
| H5 | Small cells unprotected | Wilson; Fisher CA vs PT | 81% of non-zero asylum cells | binomial vs 0 not meaningful | Supported descriptively (screening flag) |
| H6 | Source attribution fell (Data Use) | Fisher; Newcombe CI | v1 rule invalid (κ = 0); corrected rule: 0/1 → 3/15 | 1.0 | **Withdrawn** |
| H7 | What drives the category | Dirichlet MC; Spearman; analytical moments | with D3 capped: D2 ρ = −0.55 (full MC) / −0.59 (weights only), P(high) = 0.50 (uncapped: D3 ρ = 0.72, P(high) = 0.70) | – | Descriptive |

## 4. Exploratory analysis (context for the indicators)

| | Topic | Result |
|---|---|---|
| E1 | Volume | 27,775 applications from January 2022 to October 2026. By year: 12,360, 10,100, 2,400, 1,185 and 1,730 (2026, ten months). The peak was March 2022 (4,315). |
| E2 | Composition | Changed sharply over time (χ² = 12,054, df = 40, Cramér's V = 0.33). Concentration (HHI) went from 0.15 to 0.40 in 2026, and the number of citizenships fell from 43 to 22. |
| E3 | Sex and age | The shares of women (11–32%) and minors (9–30%) swing with the citizenship mix (Cochran–Armitage p < 10⁻⁵). Without the citizenship breakdown, changes in the sex and age shares are therefore hard to interpret. |
| E5 | Recognition | The crude rate rose from about 20% to about 50%, but within citizenships there is **no trend**: a quasi-binomial GLM on all 19 citizenships with ≥100 decisions gives OR = 1.00 a year (95% CI 0.97–1.04, p = 0.89). The rise comes **mainly** from composition: a Kitagawa decomposition 2022→2025 (audit 28.11.2026) attributes 0.23 of the 0.29-point rise (78%) to composition and 0.07 (95% CI 0.04–0.09) to higher rates within citizenships, so a non-significant GLM year coefficient does not mean the whole change is composition (*corrected: an earlier top-10 binomial model gave 1.12, an artefact*). Citizenship matters most (V = 0.72): 0% for Bangladesh and Nepal, 90% for Palestine. |
| E6 | Pending cases | The backlog relative to inflow rose from 0.8 to 2.6 months (Kendall τ = 0.66, p = 7·10⁻¹²). |
| E8 | Seasonality | No clear seasonal pattern detected in applications (STL seasonal strength 0.14; Kruskal–Wallis p = 0.73), with few years and limited power. This is about the number of applications; publication delays were not modelled against workload. |

## 5. Machine learning: what it adds

| | Method | Result | Use for IncNav |
|---|---|---|---|
| M1 | PELT on the log-distance from two references | Single break, July 2026 | **Automatic monitoring** of published series for undocumented scope changes (D5, D6) |
| M2 | Isolation Forest + robust z-score | 8 months flagged by both (κ = 0.69) | A list of months that should carry an explanatory note |
| M3 | KMeans, Ward, PCA, bootstrap stability on 31 countries | Romania is unusual but not unique | Benchmarking reporting behaviour across countries |
| M4 | PELT on applications | 4 regimes: ≈910, 201, 85 and 440 a month | Context; each break merits a release note |

## 6. Text mining

- **Corpus:** 116 documents, 3,654 pages, 1.3 million words (83 in English, 33 in Romanian).
- **Claim audit:** rule-based extraction, a scope classifier, year attribution and footnote filtering. The first unfiltered run flagged dozens of false “incoherences”. Checked by hand, they were subgroups, other countries or footnote numbers. The classifier we built in response is part of the method.
- **Citation footprint:** data.gov.ro is cited 0 times. Eurostat appears in 11 of 116 documents and never in IGI's. INS appears in 8, mostly education and labour reports.
- **Topics:** NMF topic modelling on TF-IDF, 8 topics computed per language (one Romanian topic is withheld because it consists of personal names, so 7 are reported; stability across random seeds 0.91–0.97, exploratory). Policy documents focus on funding and action plans, not statistical indicators.

## 6b. Validity: do the indicators measure what they claim?

We ran an exploratory convergent and discriminant validity check across 30 countries (`analysis/validitate.py`). We correlated our automated country score (mean of the portal-based D1, D2, D3 and D5 components) with the World Bank Statistical Performance Indicators for 2024.

| SPI pillar | Spearman ρ with IncNav score | 95% bootstrap CI |
|---|---|---|
| Pillar 2, data services (expected convergent) | −0.07 | −0.42 to 0.32 |
| Overall SPI | 0.31 | −0.07 to 0.63 |
| Pillar 3, data products | 0.23 | −0.14 to 0.57 |
| Pillar 4, data sources (expected discriminant) | 0.15 | −0.22 to 0.46 |

**Interpretation.**
- SPI scores vary little across these 30 European countries (overall SPI SD = 3.1), while our score ranges from 0 to 82 (SD 27.7). We found no clear association between overall statistical capacity and our score. With a restricted range and n = 30, the test cannot tell whether capacity predicts how statistics on displaced and stateless people are disseminated.
- **Discriminant validity is not demonstrated either.** The expected-discriminant pillar (data sources, ρ = 0.15) is not clearly weaker than the expected-convergent one (ρ = −0.07); all intervals include zero and overlap.
- **Convergent validity is not demonstrated.** Part of the reason is the restricted range. Part is that the cross-country score is a portal-based screen: Finland, Portugal, Slovenia and Norway score low because nothing is harvested into data.europa.eu, though they may publish on their own websites. We treat the automated cross-country score as **screening**, and keep manual coding (as in the Romania pilot) for the actual assessment.

## 6b-bis. Robustness variants requested in review (29.11.2026, v1)

Script: `analysis/robustete/variante_recenzent.py`, full tables in `analysis/robustete/VARIANTE_RECENZENT.md` (English: `ROBUSTNESS_VARIANTS_EN.md`). **The v1 headline of that time does not change (49.8).** Most of these variants were later built into v2 (per-statistic D3 and D4, licence in D2, institution-neutral D7, mean of 3 indicators); the v2.2 results are in §0. These variants are sensitivity checks. Bulgaria and Poland are still preliminary, AI-assisted codes.

| Variant | Romania | Bulgaria | Poland | Reading |
|---|---|---|---|---|
| Headline (mean of 7) | 49.8 | 53.4 | 76.5 | — |
| D3 per statistic (D3*), unknown timeliness = 0 / 0.5 / 1 | 45.1 / 47.5 / 49.8 | — | — | timeliness measured only for S1 and S5; S2 and S6 exist but were not timed. The cap min(D3, D1) = 66.7 equals the upper bound of D3*, so **the headline is the optimistic end**: it assumes the two untimed series are as timely as the monthly ones |
| D2 split: machine-readable / complete | 50.0 / 0.0 | 33.3 / 33.3 | 83.3 / 66.7 | D2 = their mean; as 8 components: 46.7 · 50.9 · 76.3 |
| D2c open reuse licence of structured statistics | 66.7–100 | 0 | 50 | Romania per statistic: S1 and S5 CC-BY-4.0 on data.gov.ro, S6 (INS census table) not verified. Bulgaria and Poland: country-level licence code only, preliminary. The licence already counts in D5 |
| D6 on a common benchmark (asylum 2024, 2025, stateless census vs UNHCR) | 50.0 → 50.4 | 66.7 → 50.4 | 66.7 → 74.6 | coverage: RO 3 of 6 statistics checked, BG and PL 4 of 6. With the common benchmark Romania and Bulgaria tie |
| D6 on the two asylum checks only | 75.0 → 54.0 | 100 → 55.2 | 100 → 79.3 | the stateless check compares different concepts (census self-declaration vs UNHCR figure; coded “different concepts”, 0 points), so it records the missing reconciliation, not an arithmetic error. Without it the order is unchanged |
| D7 without “the NSO publishes” | 50.0 → 49.8 | 50.0 → 53.4 | 80.0 → 77.3 | institution-neutral findability |
| Mean of the 3 indicators | 50.7 | 53.2 | 76.3 | effective weights in the headline: I1 2/7, I2 3/7, I3 2/7 (a normative choice) |
| Geometric mean of 7 / of 3 | 46.9 / 50.4 | 51.3 / 53.2 | 76.1 / 76.2 | — |
| Lowest indicator | 45.2 | 50.0 | 71.6 | — |

The country order (Poland > Bulgaria > Romania) is the same under every aggregation rule. Only the three-check D6 benchmark makes Romania and Bulgaria equal, and it does so through the stateless check, which is not conceptually comparable. On the two asylum checks the order is unchanged.

**D4 per statistic × breakdown (Romania).** S1 and S5 (IGI monthly files): sex yes, age partial (non-standard classes), citizenship, location and disability no. S6 (census table 1.18): sex yes, location yes (counties), age no, citizenship not applicable. S2–S4 are not published as structured data (0). Matrix D4 = 18.3 over all 6 statistics, 36.7 over the 3 structured ones; the country-level code used in the score is 30. **Finding:** the census table gives stateless persons by county, while the country-level code has location = no. This goes to the human check (item E-D4-loc). The base code is unchanged until then.

## 6c. Recommendations for Romania, ranked by score gain (v1 baseline)

Each fix is applied to Romania's inputs and re-scored with the same engine (computed live in the app). The gains in the table are from v1; the v2.2 path is in §0.

**Under v2.2** the 18 proposals give 35.5 → 86.3 (first 12) → 92.7 (14) → 100 (18) (`analysis/v2/rezultate_v2.json`). The largest exact Shapley values on the v2.2 score (`incnav_x/results/twin.json`, simulated on Romania's real codes, not a causal effect): temporary-protection stock as open data, labelled as a stock (+10.19); protection stock (+8.79); pending cases (+8.79); quarterly structured decisions by citizenship (+5.94); asylum applications for all citizenships, with age (+4.16).

| # | Who | Fix | Gain (v1) |
|---|---|---|---|
| 1 | IGI | Publish the stock of refugees and beneficiaries of international protection as open data | +7.1 |
| 2 | IGI | Publish pending asylum cases (stock) as monthly open data | +7.1 |
| 3 | IGI | Publish asylum applications for all citizenships as open data, by citizenship, sex and standard age classes | +5.5 |
| 4 | IGI | Add a definitions sheet to every monthly file: who is covered, flow or stock, rounding | +4.7 |
| 5 | INS | Publish in TEMPO the annual stateless count it already sends to Eurostat; explain the gap with the census (61 vs 297) | +4.6 |
| 6 | IGI + Eurostat | Publish the temporary-protection stock, state stock vs cumulative, reconcile the 2024 gap | +4.5 |
| 7 | IGI | Add a county or region breakdown | +2.9 |
| 8 | IGI + INS | Collect and publish a disability breakdown (Washington Group). **New data collection.** | +2.9 |
| 9–10 | IGI | Link datasets from the statistics page; announce a release calendar | +2.4 each |
| 11 | IGI | Add a methodology and contact note to each dataset | +2.0 |
| 12 | IGI / MAI | Keep the statistics pages reliably reachable (intermittent 502 errors) | +1.2 |
| ! | IGI | Do no harm: round or suppress cells under 5 before adding breakdowns | removes the flag |

Under v1, all 14 fixes together took Romania **from 49.8 to 100** (the first 12 to 97.1; a counterfactual under the rules of that time, not a forecast). Only one fix needs new data collection: the disability breakdown (#8). The other 13 publish, document or link data the institutions already hold; most of these data already go to Eurostat. The county breakdown (#7) already reaches the public through UNHCR's dashboard.

## 7. What the analysis changed in our proposal

| Evidence | Change to the indicators |
|---|---|
| Undocumented coverage, detectable automatically (H1, M1) | D5 + a proposed change-point monitor |
| Same figure, two definitions (H2, E10) | D6 records a definition conflict, not an error |
| Tables do not add up (E9) | D5 gains a “rounding and non-additivity note” element |
| Small cells (H5) | Do-no-harm flag beside D4 |
| Disability named in the Task Outline | D4 now has 5 breakdowns |
| Census publishes stateless persons | INS Census added as a national channel; D1 rose from 50 to 67 |
| INS sends stateless counts to Eurostat but not to TEMPO | New cross-check C13 (INS vs INS); Eurostat fills S4 (permits) and S6 |
| IGI site back online on retry | D7 stable access = 0.5 (intermittent), not 0 |
| Search vocabulary mismatch (MRR 0.38) | D7 gets an automated findability test |
| Fragmented figures (NLP) | D6 scales through claim extraction |
| Volume ≠ coverage (31 countries) | Coverage is counted on EGRISS core statistics, never on dataset counts |

## 8. Claims we withdrew after testing

These withdrawals are part of the method:
- **“The temporary-protection series is cumulative.”** Rejected: exits are significant (H2).
- **“Publication became faster after 2024.”** Not significant (H3a).
- **“INS publishes nothing.”** Wrong: the Census publishes stateless persons.
- **“National PDFs are less accessible.”** Wrong: they are as good or better on tagging and language (Mann–Whitney p = 0.98).
- **“Recognition rose within citizenships.”** An artefact of a top-10 cut and an over-dispersed binomial model; with all 19 citizenships and a quasi-binomial model there is no within-citizenship trend (OR 1.00, p = 0.89).

## 9. Limitations

- **Small samples:** 22 months for H1, 27 monthly files, 4 years for H4. We therefore used exact and non-parametric tests.
- **Revisions:** Eurostat values are rounded and may be revised after the access date.
- **Coding judgement:** levels 1–2 need judgement, so partial codes are varied in the Monte Carlo. A second, AI-assisted coding pass (Claude, not a second human) gives Cohen's κ = 1.0 on the year, 0.66 on the audit decision and 0.25 on “value correct”, a criterion the two coders read differently. On H6 the second coding invalidated the attribution rule (see finding 11). A human coder on fresh samples remains the recommended check.
- **Portal coverage:** cross-country measures depend on what each country harvests into data.europa.eu, and 8 countries have no matching dataset there.
- **Census concept:** the Census measures statelessness by self-declaration, which differs from the IROSS concept.
- **No large language models in the NLP extraction:** the extraction rules are public and reproducible offline. Separately, the v2 per-statistic codes and the second coding pass were AI-assisted, which is stated everywhere.
- **No status proxies:** Ukrainian citizenship is never used as a proxy for protection status.
