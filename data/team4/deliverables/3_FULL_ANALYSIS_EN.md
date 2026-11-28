# Romania pilot: full analysis
**UNHCR Datathon 2026 · Statonauts (Team 4) · IncNav – Data Dissemination**

> **Indicator structure.** The score comes from 3 indicators: I1 Availability and findability (D1, D7) 58.4 · I2 Open, documented format (D2, D5, D6) 45.2 · I3 Timeliness and detail (D3, D4) 48.4. The analysis below works on the 7 components D1–D7; the 49.8 score is their mean. The diagnostic (channel C1–C4, language C5) is outside the score.

Data accessed 24.11.2026. Every number in this report is rebuilt by one command:
```bash
bash run_all.sh
```
It uses Python 3.9 with numpy, pandas, scipy, statsmodels, scikit-learn, ruptures and PyMuPDF, all at pinned versions, with a fixed random seed of 2026.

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

## 1. Results at a glance

| | D1 Availability | D2 Open format | D3 Timeliness | D4 Disaggregation | D5 Metadata | D6 Coherence | D7 Findability | **Dimension** |
|---|---|---|---|---|---|---|---|---|
| Score | 67 | 25 | 67 (computed 100, capped at D1) | 30 (+ flag) | 64 | 46 | 50 | **49.8** |
| Category | High | Low | High | Low | High | Low | High | **Low, on the threshold (P(high or above) = 0.50)** |

D3 is capped at D1, as in ODIN: timeliness cannot score higher than availability. The Monte Carlo (20,000 draws varying weights, thresholds and every partial code) then gives a 90% interval of 39.7–58.9 (pipeline.py; the JavaScript check gives 58.8 with a different random generator), and no single indicator dominates: the weight on D2 moves the score most (Spearman ρ = −0.55), then D4 (ρ = −0.45). Without the cap the score would be 54.6 (41.5–69.2), driven by D3 (ρ = 0.72). We therefore present the **profile** rather than the single category.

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
6. **Published tables do not add up.** Every Eurostat value is rounded to 5. As a result, the citizenship parts differ from the total in 95% of months (up to 35 persons), the age groups in 40% of cells and the sex categories in 22%. Eurostat's dataset metadata (ESMS) does state that “Data are rounded to the nearest 5”; what it does not state is the consequence, that parts may not add up to totals.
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

## 3. Statistical tests (confirmatory, Holm-adjusted)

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
| E3 | Sex and age | The shares of women (11–32%) and minors (9–30%) swing with the citizenship mix (Cochran–Armitage p < 10⁻⁵). Sex and age breakdowns are therefore uninterpretable without citizenship. |
| E5 | Recognition | The crude rate rose from about 20% to about 50%, but within citizenships there is **no trend**: a quasi-binomial GLM on all 19 citizenships with ≥100 decisions gives OR = 1.00 a year (95% CI 0.97–1.04, p = 0.89). The rise comes **mainly** from composition: a Kitagawa decomposition 2022→2025 (audit 28.11.2026) attributes 0.23 of the 0.29-point rise (78%) to composition and 0.07 (95% CI 0.04–0.09) to higher rates within citizenships, so a non-significant GLM year coefficient does not mean the whole change is composition (*corrected: an earlier top-10 binomial model gave 1.12, an artefact*). Citizenship matters most (V = 0.72): 0% for Bangladesh and Nepal, 90% for Palestine. |
| E6 | Pending cases | The backlog relative to inflow rose from 0.8 to 2.6 months (Kendall τ = 0.66, p = 7·10⁻¹²). |
| E8 | Seasonality | None (STL seasonal strength 0.14; Kruskal–Wallis p = 0.73). Seasonal peaks therefore cannot justify publication delays. |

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

We ran a convergent and discriminant validity check across 30 countries (`analysis/validitate.py`). We correlated our automated country score (mean of the portal-based D1, D2, D3 and D5 components) with the World Bank Statistical Performance Indicators for 2024.

| SPI pillar | Spearman ρ with IncNav score | 95% bootstrap CI |
|---|---|---|
| Pillar 2, data services (expected convergent) | −0.07 | −0.42 to 0.32 |
| Overall SPI | 0.31 | −0.07 to 0.63 |
| Pillar 3, data products | 0.23 | −0.14 to 0.57 |
| Pillar 4, data sources (expected discriminant) | 0.15 | −0.22 to 0.46 |

**Interpretation.**
- European SPI scores are tightly bunched (overall SPI SD = 3.1, against a worldwide SD of 20.5 for pillar 2). Our score ranges from 0 to 82 (SD 27.7) among countries that SPI rates almost equally. General statistical capacity therefore does not predict how statistics on displaced and stateless people are disseminated. This is the gap IncNav is meant to fill.
- **Convergent validity is not demonstrated.** Part of the reason is the restricted range. Part is that the cross-country score is a portal-based screen: Finland, Portugal, Slovenia and Norway score low because nothing is harvested into data.europa.eu, though they may publish on their own websites. We treat the automated cross-country score as **screening**, and keep manual coding (as in the Romania pilot) for the actual assessment.

## 6c. Recommendations for Romania, ranked by score gain

Each fix is applied to Romania's inputs and re-scored with the same engine (computed live in the app).

| # | Who | Fix | Gain |
|---|---|---|---|
| 1 | IGI | Publish the stock of refugees and beneficiaries of international protection as open data | +7.1 |
| 2 | IGI | Publish pending asylum cases (stock) as monthly open data | +7.1 |
| 3 | IGI | Publish asylum applications for all citizenships as open data, by citizenship, sex and standard age classes | +5.5 |
| 4 | IGI | Add a definitions sheet to every monthly file: who is covered, flow or stock, rounding | +4.7 |
| 5 | INS | Publish in TEMPO the annual stateless count it already sends to Eurostat; explain the gap with the census (61 vs 297) | +4.6 |
| 6 | IGI + Eurostat | Publish the temporary-protection stock, state stock vs cumulative, reconcile the 2024 gap | +4.5 |
| 7 | IGI | Add a county or region breakdown | +2.9 |
| 8 | IGI + INS | Collect and publish a disability breakdown (Washington Group) | +2.9 |
| 9–10 | IGI | Link datasets from the statistics page; announce a release calendar | +2.4 each |
| 11 | IGI | Add a methodology and contact note to each dataset | +2.0 |
| 12 | IGI / MAI | Keep the statistics pages reliably reachable (intermittent 502 errors) | +1.2 |
| ! | IGI | Do no harm: round or suppress cells under 5 before adding breakdowns | removes the flag |

All 14 fixes together take Romania from **49.8 to 100** (the first 12 to 97.1; a counterfactual under the current rules, not a forecast). Most of the top fixes are documentation and links, not new data collection.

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
- **No large language models:** we used none, so that every extraction rule is public and reproducible offline.
- **No status proxies:** Ukrainian citizenship is never used as a proxy for protection status.
