# Indicator metadata sheets · IncNav Data Dissemination · Statonauts (Team 4)

One sheet per indicator, with the fields of the UNHCR Global Data Service presentation *Indicators: Concepts, Methods and Use* (Romania Datathon, 27 Nov 2026): what is measured, how it is produced, when and where it applies, how it should be used. Values are those of `analysis/v2/rezultate_v2.json`; definitions and rules are in `CODEBOOK.md`.

## 1. The indicator set at a glance

| | QUESTION it answers | WHAT | HOW MUCH (Romania) | WHO and WHERE | WHEN |
|---|---|---|---|---|---|
| **Score** | Is the system effective at releasing these statistics? | how far official statistics on forcibly displaced and stateless persons are released in an accessible, open, documented, timely and disaggregated way | **47.2 / 100**, “low” (90% interval 31.3–67.6) | national statistical system of Romania; 6 EGRISS population statistics | evidence of 24 Nov–1 Dec 2026; releases of Nov 2024–Oct 2026 |
| **I1** Availability and findability | Can users find statistics on forcibly displaced persons? | whether each statistic is released by a national channel, and whether users can reach it | **77.5** | as above | as above |
| **I2** Open and documented format | Are they in an accessible and open format, correctly described? | whether the releases are machine-readable, openly licensed, correctly described and coherent with the reference | **39.6** | as above | as above |
| **I3** Timeliness and detail | How often are they updated, and how far can they be disaggregated? | how soon and how regularly the statistics are released, and how far they are broken down | **24.4** | as above | as above |

**Form of each measure** (the forms named in the presentation): D1 is a *proportion* (statistics released / 6); D2, D3 and D4 are coverage-weighted proportions; D5 and D7 are *scores* built from binary or partial elements; D6 is a proportion of reconciled slots; I1–I3 and the dimension score are *scores* on 0–100; the IncNav band (very high, high, low, very low) is a *category*. The dimension score is meant to be one input to the presentation's example of an *index*, the Statistical Inclusion Index combining the six IncNav dimensions. The do-no-harm flag beside D4 is a separate *proportion* (small cells / non-zero cells).

## 2. Metadata, field by field

### What is measured

| Field | I1 Availability and findability | I2 Open and documented format | I3 Timeliness and detail |
|---|---|---|---|
| **Definition** | mean of D1 (coverage of the national release, summed over the 6 core statistics: a full-population release counts 1, unknown 0.5) and D7 (5 findability elements: link from the producer, open-data portal, release calendar, stable site, stable portal) | mean of D2 (structured format and open licence, weighted by population coverage), D5 (6 metadata elements present *and* correct) and D6 (agreement with Eurostat on 6 fixed slots) | mean of D3 (lag and regularity against the required periodicity, weighted by coverage) and D4 (share of the applicable breakdowns by sex, age, citizenship, location and disability, weighted by coverage) |
| **Rationale** | Background paper, first illustrative indicator (“publicly available online through national statistical portals or official publications”); Task Outline: “can users find…” | Background paper, second illustrative indicator (“machine-readable formats with appropriate metadata”); Task Outline: “accessible and open format” | Task Outline: “how often are the statistics updated?” and “to what degree can the data be disaggregated?” |
| **Concepts and population coverage** | the 6 core statistics, one per EGRISS group by status: S1 asylum applications, S2 first-instance decisions, S3 pending cases, S4 refugees and complementary protection, S5 temporary protection, S6 stateless persons; S7 IDPs where they exist. Citizenship is never used as status. | same | same; breakdowns as recommended by IRRS and IROSS, with disability added because the Task Outline names it |
| **Classifications** | release channel: national (scored) or international (reference only) | format: structured (CSV, XLSX, API) or not; licence: open (CC BY, CC0, OGL) or not | periodicity from Reg. 862/2007 as amended by 2020/851: monthly S1, S3, S5; quarterly S2; annual S4, S6, S7 |
| **Unit** | points, 0–100 | points, 0–100 | points, 0–100 |

### How it is produced

| Field | All indicators |
|---|---|
| **Method of computation** | each component on 0–100 with a fixed denominator of 6 statistics (unpublished = 0 on every element); a release is credited by the share of the population it covers, credit = max(coverage × quality of the structured release, quality of a full release); components rounded to one decimal, then indicators as means of their components, then the score as the mean of I1–I3. Unknown elements take 0.5, with bounds 0 and 1 reported. Uncertainty: 20,000 Monte Carlo draws, attributed with Sobol indices. |
| **Data source and collection method** | desk review of public releases, archived with URL, date, HTTP status and SHA-256 (333 records): IGI website, reports and press releases; IGI open data on data.gov.ro (CKAN metadata read automatically); INS TEMPO (read through its API) and the 2021 Census. Reference for D6 and the diagnostic: Eurostat and the UNHCR API. No new data collection and no microdata analysed; the UNHCR Microdata Library (16 licensed survey datasets on Romania, none national) was listed as context. |
| **Data provider and compiling organisation** | providers: IGI, INS, data.gov.ro; compiled by Statonauts (Team 4) for the UNHCR Datathon 2026. Not an official IncNav or national assessment. |
| **Validation and quality assurance** | automated: Python tests (IncNav-X 35/35, properties 17/17, coding sheet 5/5) and in-browser checks (reproduction 4/4, audit 3/3 data checks), run on GitHub at every push; Python and JavaScript give identical results; the coding-sheet scorer reproduces every country. Codes are AI-assisted and labelled as such; one person re-coded blind the 42 D1–D7 codes for Romania on 6 Dec 2026 (71% agreement, κ 0.63; AI-assisted codes right on 39 of 42 after adjudication; one error corrected, 42.5 → 45.8); the per-statistic codes (task V) were then coded blind by two people (55.6% agreement, κ 0.50) and every disagreement was adjudicated at source on 8–9 Dec 2026. |

### When and where it applies

| Field | All indicators |
|---|---|
| **Reference period** | releases from November 2024 to October 2026 (24 months for regularity; 12 months for lag); evidence collected 24 Nov–1 Dec 2026, source check 3 Dec 2026 |
| **Geographic coverage** | national. County is assessed as a breakdown (D4 location), not as a unit. Pilot: Romania; same codebook applied to Bulgaria and Poland; the international channel computed automatically for 31 EU and EEA countries. |
| **Frequency and release calendar** | proposed: recoding once a year, at a fixed date; the source watch (`scripts/observator_zilnic.py`) flags changes between recodings |
| **Available disaggregations** | by statistic (S1–S6), by component (D1–D7) and by breakdown (the D4 matrix of statistic × breakdown); not by county or population subgroup, since the unit is the national system |
| **Date of latest update** | 3 December 2026 (codes and results after the source check; methodology v2.2) |

### How it should be used

| Field | All indicators |
|---|---|
| **Interpretation and appropriate uses** | the score shows where a statistical system loses users between producing and releasing these statistics; read it with its interval, the indicator profile and the per-statistic codes. Categories are the IncNav non-ranking bands, conventions rather than calibrated thresholds; we report P(score ≥ 50) instead of a confidence label. Appropriate uses: diagnosis, dialogue with producers, tracking a country over time with the same codebook. |
| **Not appropriate for** | ranking countries; judging the quality of the underlying data (that is Data Production); concluding that a statistic is wrong when two sources differ (D6 shows that a user cannot reconcile them, not which one is right) |
| **Comparability** | across countries: same codebook and coding sheet; Bulgaria is ahead of Romania, but not firmly (difference −7.5, 90% interval −17.6 to 5.4), Poland is above both. Over time: comparable if recoded with the same rules. With other frameworks: shares ODIN's openness elements and 0–100 scale, but counts coverage by EGRISS population instead of by sector, so the values are not interchangeable. |
| **Data gaps, adjustments and limitations** | adjustments: an element that cannot be established is set to 0.5, with the bounds 0 and 1 reported; components are rounded to one decimal before the indicators are computed (from unrounded components I3 would be 24.3 and the score 47.1, while I1 and I2 stay 77.5 and 39.6); no other imputation, smoothing or weighting. Gaps and limitations: six unknowns (licence of S1 and S6, release lag of S2 and S6, coverage of S1 and S2) in Romania (bounds 42.1–55.4); the mean compensates, so a single severe defect still leaves a high score (wrong figures 85.2, unfindable 83.3 on synthetic test countries): read the score with the indicator profile, and see the less compensatory aggregations in `2b_METHODOLOGICAL_RATIONALE_EXTENDED.md` (Romania 42.1 geometric, 36.6 Mazziotta–Pareto, 24.4 minimum; Poland stays first under every rule; Bulgaria stays above Romania under every rule, though not firmly); the indicator weights explain about 80% of the uncertainty and the six unknown codes 12%; the score alone rises if more small cells are published, so protection is reported beside it; codes checked blind by two team members with moderate agreement (κ 0.49–0.65) and adjudicated; convergent validity not shown, since no external measure of dissemination for these populations exists |
| **Related or complementary indicators** | the do-no-harm flag (small cells); the channel diagnostic C1–C4 (national against international channel) and language C5; the Background paper's illustrative indicators for Data Production (identification in censuses, surveys and registers) and Data Use; ODIN (SDG 17.18.1) and the World Bank SPI pillar 2 |

## 3. Sources of data and evidence

The presentation groups sources in three families and notes that not every indicator needs new data collection. Ours needs none: every code comes from evidence that already exists.

| Family (presentation) | What we use | Role |
|---|---|---|
| **Administrative and institutional** | IGI releases, reports and press releases; IGI open data on data.gov.ro; the National Statistical Programme 2025; Reg. 862/2007 and 2020/851 (required periodicity) | scored (national channel); periodicity rules |
| **Statistical and research** | INS TEMPO (stateless persons, matrix POP105B); the 2021 Census (county breakdown of stateless persons); the national sustainable-development indicator set (scope check) | scored (S6); scope rule |
| **Other and external** | Eurostat and the UNHCR API (international databases); the UNHCR Operational Data Portal, SEIS 2025 dashboard and Microdata Library (context); ODIN, World Bank SPI and the data.europa.eu metadata quality score (statistical-system indices) | reference only: coherence (D6), the channel diagnostic, the 31-country screening and the validity checks; never scored as a national release |

## 4. What the indicators enable, and how they are used

| The presentation says indicators… | How ours do it, in Romania |
|---|---|
| **clarify commitments**: translate norms and standards into measurable concepts | IROSS §338 (“publish online, at regular intervals, with detailed metadata”) and the Background paper's definition become 7 components with explicit rules |
| **track progress and disparities**: change over time, differences between groups and places | the per-statistic profile shows the gaps between populations: asylum applications are released monthly, while pending cases and the protection stock are not released at all; recoding with the same codebook tracks change over time |
| **inform decisions**: priorities, action, allocation of resources | 18 proposals, each naming who acts, ranked by their simulated effect on the real codes |
| **strengthen accountability**: visible results, transparent monitoring | every code links to an archived, fingerprinted source; the scores can be recomputed in the browser |
| **compare** across time, places and groups | Romania, Bulgaria and Poland with the same coding sheet, with intervals for the differences |
| **disaggregate**: look beneath averages | by statistic, component and breakdown (the D4 matrix), not only the headline |
| **interpret** with context and other evidence | the channel diagnostic and the 22-month comparison with Eurostat explain *why* the asylum file scores low (it covers Ukrainian applicants only) |
| **communicate** to different audiences | the web application, a key-figures page with a reading warning for each figure, and a summary in Ukrainian and English for the people the figures are about |

## 5. The seven selection criteria

The presentation lists seven questions to ask before selecting an indicator, and advises starting from what needs to be measured. We did so: the three questions of the Task Outline came first, and each indicator answers one of them. Our answers, with the evidence:

| Criterion | Question | Our answer | Evidence |
|---|---|---|---|
| **1. Conceptually relevant** | Does it clearly measure the concept we want to understand? | Each indicator answers one Task Outline question, and each word of the Background paper's definition maps to a component | `CODEBOOK.md` §4; boundary table with the six dimensions in `2b_METHODOLOGICAL_RATIONALE_EXTENDED.md` |
| **2. Clear and measurable** | Is it precisely defined, with a clear unit, population, scope and method? | Numerator, denominator and coding scale for every component; the scope rule says which statistics count (by status, not citizenship) | `CODEBOOK.md` §0–§2; this document §2 |
| **3. Methodologically sound** | Can it be measured consistently with agreed concepts, standards and methods? | EGRISS populations and breakdowns, ODIN openness, EU periodicities; the score is bounded, monotone and resists duplication, file splitting and irrelevant statistics | `METHODOLOGY_AUDIT_V2.md` §3; `incnav_x/results/adversarial.json` |
| **4. Feasible** | Are data available without disproportionate cost or burden? | Public releases only, no new collection; one country can be coded in a day with the coding sheet | `ONBOARDING_NEW_COUNTRY.md`; Bulgaria and Poland coded with the same sheet |
| **5. Comparable and can be disaggregated** | Can it support comparison over time, places and groups? | Same codebook for every country; results broken down by statistic, component and breakdown | `PILOT_INTERNATIONAL.md`; the D4 matrix in `rezultate_v2.json` |
| **6. Sustainable and do no harm** | Can it be produced with quality and frequency over time? Could it create risks for these people? | Annual recoding plus an automated source watch; no microdata or personal data are used; small cells are flagged beside the score and justified suppression is never penalised | `scripts/observator_zilnic.py`; `3_FULL_ANALYSIS_EN.md` (H5) |
| **7. Useful** | Will it inform decisions, dialogue, learning or accountability? | 18 proposals, each naming who acts, simulated on the real codes (47.2 → 84.6 with the first 12, mostly publishing what is already produced) | `pages/politici.html`; `rezultate_v2.json` |

**The presentation's own examples.** Two of its dissemination examples are covered directly: “statistics … available through the national statistical portal: yes / no” is the D7 portal element, and “extent to which official refugee statistics are routinely disseminated through national statistical products and platforms” is I1 together with D3 regularity. A third, “rate of publication of planned refugee-related statistical releases within the scheduled timeframe”, cannot be computed for Romania because no release calendar exists for these statistics; D7 records the missing calendar as 0. A fourth, “number of national statistical products that publish data disaggregated by forced displacement status”, needs the status to be identified in the source first, which is the Data Production question of the scope rule; for Romania its value would be 0, since none of the 418 national sustainable-development tables in TEMPO counts these persons.
