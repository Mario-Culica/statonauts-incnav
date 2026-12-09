# Methodological rationale, extended version: IncNav · Data Dissemination (Statonauts, Team 4)

*The one-page rationale required by the Task Outline is `2_METHODOLOGICAL_RATIONALE.md`. This version keeps the full detail. Methodology: **v2.2** (1 December 2026); full audit and proofs in `METHODOLOGY_AUDIT_V2.md`. Values come from `data/team4/analysis/v2/rezultate_v2.json`.*

## Why these indicators

The Task Outline asks three questions for this dimension:
1. Can users find the statistics in an open format?
2. How often are they updated?
3. How far can they be disaggregated?

We answer them with 3 indicators, each built from measurable components:
- **I1 Availability and findability** (D1, D7): the first illustrative indicator of the IncNav Background paper and question 1 (can users find them);
- **I2 Open, documented format** (D2, D5, D6): the second illustrative indicator and question 1 (in an open format);
- **I3 Timeliness and detail** (D3, D4): questions 2 and 3.

The score is the mean of the 3 indicators: Romania I1 77.5, I2 39.6, I3 24.4, score **47.2** (“low”). The 7 components stay visible underneath, so a user can see which property is weak.

The Romania pilot showed that availability and format are not enough. Statistics can be found, opened and up to date and still lead a user to a wrong number. The national open-data file on asylum applications is the case in point. It is structured, published monthly under an open licence, and listed on the national portal. Yet it silently covers only Ukrainian citizens: 20 of 22 months match that subpopulation (McNemar exact p_Holm = 0.0003), and read as a total it undercounts 2025 by 97%.

Dissemination for displaced populations is therefore also about whether the published number can be **read correctly**. That is why the indicators carry three more components:
- **D5 Metadata & clarity** (in I2): are the population, concept and method stated, and are they correct?
- **D6 Coherence** (in I2): does the national figure match the reference for the same concept?
- **D7 Findability & access** (in I1): does the producer link to its data, and are the routes stable?

## The four rules, and why

1. **One defect, one component.** Each defect of a published release is scored once: format and licence in D2, lateness in D3, missing breakdowns in D4, a wrong label in D5, a differing figure in D6, findability in D7. Otherwise the Ukrainian-only sheet would be scored up to three times (D2, D5 and D6).
2. **A fixed denominator, with unpublished = 0 on every property.** This is ODIN's hierarchical structure: properties of a release cannot exist without the release. It is one absence read on every property, not several penalties. The alternative, a denominator of published statistics only, is not monotone: on real data Bulgaria falls from 58.2 to 57.8 when it publishes one more statistic in PDF (`test_monotonie`).
3. **Coverage.** Each release is credited by the share of the statistic's population it covers: credit = p · max(cov × q(structured), q(full)). A file that covers 40% of applicants is 40% of a release. Without this rule, an adversarial test country with perfect files for 2% of its population scored high.
4. **Timeliness thresholds by periodicity (PRAG).** A single 30-day threshold is wrong for annual data. The base delay D is 30 days for monthly statistics (S1, S3, S5), 45 for quarterly (S2) and 90 for annual (S4, S6, S7). The thresholds are D, 2D and 3D. Outside the EU, the national programme sets the periodicity; if it sets none, it is annual.

**S7 (IDPs).** S7 enters only where the country has IDPs (UNHCR or IDMC). The denominator becomes 7, and the score on the common core of 6 is reported for comparability. It does not apply to Romania, Bulgaria or Poland.

**Unknown ≠ 0.** An element we could not measure takes 0.5, with the bounds 0 and 1 reported. The midpoint, not the mean of the measured elements, keeps the score monotone. Romania has six unknowns (licence of S1 and S6, release lag of S2 and S6, coverage of S1 and S2); their bounds are 42.1–55.4.

## How the set builds on existing frameworks

| Framework | What we reuse | What IncNav adds |
|---|---|---|
| **ODIN** | Openness elements (machine-readable, licence, metadata, download options) and coverage elements; the 0–100 scale; an unpublished statistic scores 0 on every element | Coverage defined by EGRISS population groups instead of generic sectors, and weighted by the share of the population each release covers; a test of whether metadata are correct (D5) |
| **World Bank SPI, pillar 2 (data services)** | Release practices: calendars, data portals, timeliness | Applied to the producer of displacement statistics, which is often a ministry or agency rather than the national statistics office |
| **GSBPM v5.1, phase 7 (Disseminate)** | Sub-processes 7.1–7.5: update output systems, produce and release products, promote, manage user support | Used as a conceptual frame, not a one-to-one mapping: 7 components do not map onto 5 sub-processes. D1, D2 and D3 relate mainly to 7.2–7.3 (produce and release), D5 to 7.2, D7 to 7.4 (promote); D4 and D6 have no single GSBPM counterpart. GSBPM describes the process; we measure its result for one population |
| **EGRISS IRRS / IROSS / IRIS** | Population categories (asylum-seekers, refugees, temporary protection, stateless persons, IDPs) and recommended breakdowns | The core-statistics list (S1–S7) and the dimensions behind D4. Disability is added because the Task Outline names it explicitly |
| **EU regulations 862/2007 and 2020/851** | Required periodicity of each statistic | Lag thresholds and regularity in D3 measured against that periodicity |
| **data.europa.eu Metadata Quality Assessment (MQA)** | An official, automated metadata-quality score for every dataset on European national portals | A cross-country, zero-cost proxy for D5, used in our 31-country scalability test |
| **Statistical Disclosure Control (ESS handbook)** | Disclosure rules differ by agency (thresholds of 3, 5 or 10, rounding, suppression, noise) | A contextual small-cell risk flag beside D4, outside the score, built on four factors: small cells, granularity, sensitive combinations, differencing. Justified suppression is never penalised |

## Boundaries with other IncNav dimensions

Each dimension of the Background paper answers a different question. We score only the release, and leave each other question to its dimension:

| Dimension | Its question | What we leave to it | Romania example |
|---|---|---|---|
| **Governance and Standards** | Do laws, strategies and mandates include these populations? | mandates and responsibilities | INS has no legal mandate for these statistics; the National Statistical Programme 2025 sets the IGI goal as “transmission to Eurostat” |
| **Data Financing** | Are there resources to produce and maintain the statistics? | budgets and aid flows | not coded; the cost of each proposal is not estimated |
| **Data Production** | Are the populations identified and counted in censuses, surveys and registers? | whether a statistic is produced at all, and whether mainstream statistics can identify displacement status | the poverty and SDG tables identify citizenship and country of birth, not status (see the scope rule below) |
| **Data Dissemination (ours)** | Is what is produced released, open, documented, timely, disaggregated and safe? | — | S3 is produced and sent to Eurostat, but not published nationally: a gap here, not in Production |
| **Data Use** | Is the released number used in policy, media and services? | citation and use | 4 of 24 statistical statements in policy documents cite a source (bonus extension) |
| **Meaningful Participation** | Do these persons and their organisations take part in the data lifecycle? | consultation and roles | RLO partnerships exist as consultation, not influence; language (C5) is reported as a diagnostic only |

**The scope rule: what counts as a statistic on these populations.** A statistic is in scope when it identifies one of the EGRISS population groups by status (asylum-seeker, refugee or complementary protection, temporary protection, stateless person, IDP), whatever its source: register, census or survey. S6 comes from the census for this reason. A table that breaks a mainstream statistic down by citizenship or country of birth does not identify these persons: a Ukrainian citizen may or may not hold temporary protection, and EGRISS warns against citizenship as a proxy for status. Whether mainstream statistics can identify displacement status is therefore the Data Production question; the Background paper names it there (“proportion of relevant national SDG indicators … with disaggregation by forced displacement and/or statelessness status”). Scoring it again here would count one gap twice.

*The Romanian evidence for this rule (TEMPO, checked 3 Dec 2026).* Of the 418 tables of the national sustainable-development indicator set, 3 concern these populations: two give the number and capacity of reception centres for asylum-seekers by county (TCF0311, TTP1733), one the monthly aid paid (TLA1013). None counts the people. The poverty tables (for example SAR114D, AROPE) are broken down by citizenship and country of birth, not by status. So Romania publishes no mainstream statistic on these populations, because none is produced: a Production gap, recorded here for the next dimension rather than scored.

**Why D6 belongs to Dissemination.** D6 compares only *released* figures with the same figures released by the reference. It does not judge how a statistic was produced. A user who finds two official figures for the same thing cannot interpret either, so coherence is part of a *documented* release in the Background paper's sense.

**Why protection is a flag and not a component.** The Background paper's definition includes “confidentiality-protected release”. Adding it to the score would make the index trade protection against disclosure: a country could raise its score by publishing more small cells, or by suppressing useful data. Protection is therefore reported beside every score as a separate signal, and justified suppression or rounding is never penalised.

## Where dissemination is held back: the four interoperability layers

The datathon course (S. Fierăscu, *From Counting People to Making People Count*, 27.11.2026) describes how information travels between organisations through four layers: technical (T), semantic (S), organisational (O) and legal & ethical (L). Its hypothesis for Data Dissemination is **T · L**. Placing each piece of Romanian evidence on its layer, as a reading lens over D1–D7 rather than a second score, shows that **S · O** hold it back most:

| Layer | Evidence (Romania pilot) | Verdict |
|---|---|---|
| T | format and licence is a weak component (D2 = 18.8): 3 of 6 statistics have a structured file, but the asylum file does not state whom it covers (it holds Ukrainians only; coverage coded unknown) and the temporary-protection file covers 0% of the stock; decisions are PDF only; intermittent 502 errors on the IGI site | holds back |
| S | the open-data asylum sheet covers Ukrainians only without saying so (20 of 22 months); the same temporary-protection figure is “cumulative” at IGI and a “stock” at Eurostat; stateless persons 61 vs 297 | **strongest** |
| O | the National Statistical Programme 2025 sets the IGI goal as “transmission to Eurostat”, with only a press release for the public; no release calendar | **strong** |
| L | open licence on data.gov.ro, but the IGI site states only “Copyright”; small cells published unprotected; 0 of 8 national statistics in Ukrainian or English | partial |

Of 16 documented data flows, 3 structured ones go from IGI and INS to Eurostat and UNHCR, 6 reach the public in Romania (3 of them incomplete or undocumented) and 1 stays internal. The interactive map is in `pages/metodologie.html#fluxuri`; the possible allies per proposal (National Working Group on Data, a CIVITAS-type shared taxonomy, a Living Lab with refugee-led organisations) are in `pages/politici.html#propuneri`.

## Evidence of validity

- **Content validity.** Each of the 3 indicators maps to a Task Outline question or a Background paper illustrative indicator. GSBPM phase 7 is a conceptual frame, not a one-to-one map. The 6 core statistics are an **operational selection** by Statonauts, informed by the stock and flow statistics recommended in IRRS and IROSS; EGRISS does not publish an official exhaustive “core” list for dissemination.
- **Criterion check (Romania).** The indicators flagged problems that we then confirmed independently: the Ukrainian-only sheet (H1, plus IGI's own report), the coherence gaps (H4), and the low metadata quality (confirmed by the official MQA score).
- **Analytic properties.** The score is bounded, monotone, invariant to duplicated checks and to file splitting, and gives 0 to an empty country and 100 to a perfect one. The proofs and automated tests are in `METHODOLOGY_AUDIT_V2.md` §3.
- **SPI comparison (30 countries).** Our cross-country score shows no clear correlation with any SPI pillar (data services ρ = −0.07, CI −0.42 to 0.32; data sources ρ = 0.15, CI −0.22 to 0.46). All intervals include zero and overlap, so this check shows neither convergent nor discriminant validity. SPI scores vary little across these 30 countries, which limits any correlation.
- **Adversarial test (13 attempts to raise the score without making the data more useful, on Romania's real codes).** The score does not move when datasets are duplicated twenty times, split into daily files or padded with hundreds of irrelevant statistics, which add +70 points to a count of files. Legitimate rounding, justified suppression of small cells, a real population shock and an institutional reorganisation do not change it either, so the score does not penalise good practice. Four attempts do move it, and we report them: frequent but incomplete releases (+1.1), working links that cannot be discovered (+1.7), an API that does not return what it promises (−3.4 instead of a larger fall) and publishing small cells (+5.0). The last one is why protection is a separate signal (above). Results: `analysis/incnav_x/results/adversarial.json`.
- **What is not yet shown.** Convergent validity against an external measure of dissemination for displaced populations; none exists yet. Inter-coder reliability is measured but not settled: two people coded blind (κ 0.65 on D1–D7, 0.50 on the per-statistic checks, 0.49 on the pilot codes) and all 82 disagreements were adjudicated at the source on 8 December 2026.

## Alternatives we considered and rejected

1. **A conditional denominator** (published statistics only). Rejected because it is not monotone: publishing one more weak statistic can lower the score (Bulgaria 58.2 → 57.8). It is reported as a variant (Romania 38.5).
2. **Unknown = mean of the measured elements.** Rejected because a new weak element lowers the imputed value of the others, which breaks monotonicity. The midpoint 0.5 with bounds replaced it.
3. **Crediting a partial-coverage file as a full release.** Rejected after the adversarial coverage test: it would have credited Romania's Ukrainian-only asylum file as full availability. Bulgaria and Poland did not change, because their structured releases cover their full populations.
4. **Counting datasets on the portal.** Rejected because volume is not coverage. Romania has the second-largest number of displacement datasets among 31 European countries (424 on data.europa.eu), yet 38% are operational (transit centres, payments), its statistics office publishes none, and only 12% reach the “good” metadata-quality level. Across countries, volume and coverage are correlated (Spearman ρ = 0.83), but volume alone hides these gaps.
5. **Population estimation methods** (capture–recapture, small-area estimation). These need microdata or overlapping registers. They belong to Data Production and cannot be done with public evidence alone.
6. **Using Ukrainian citizenship as a proxy for protection status.** Rejected, because it contradicts EGRISS concepts. Our H1 result shows the harm this proxy causes when it is left undocumented.
7. **Expert rating of portals.** Rejected in favour of rule-based coding, with the evidence attached to each code. Judgement remains only in a few partial codes, and the Monte Carlo varies each of them between 0.25 and 0.75.
8. **Portal search rank (MRR, Recall@k) as a scored element.** Kept as a diagnostic only: it measures the portal, not the producer's site, and Bulgaria's portal API could not be measured.

## Scoring choices

- **Aggregation.** Each indicator is the mean of its components; the score is the mean of the 3 indicators, so weights do not depend on how many components an indicator has. Alternative rules do not change the conclusions: for Romania the geometric mean is 42.1, Mazziotta–Pareto 36.6 and the minimum indicator 24.4, and the order Poland, Bulgaria, Romania holds, though Bulgaria's lead over Romania is not firm (Romania − Bulgaria −7.5, 90%: −17.6 to 5.4). This is a test of the method, not a ranking.
- **Compensation, a known limit.** The mean lets strong components offset a weak one. On synthetic test countries (`tests/rezultate_proprietati_v2.json`), a single severe defect leaves a high score: every release PDF-only and unlicensed 88.9, correct but impossible to find 83.3, late and irregular 83.3. We keep the mean for transparency and report two safeguards: the non-compensatory aggregations above (minimum indicator, geometric mean, Mazziotta–Pareto) and IncNav-X's user measure U, in which a statistic nobody can find counts for nothing (findability 0 → U = 0, `tests/test_incnavx.py`). The arithmetic mean is the most favourable rule for Romania, and it stays the headline for transparency.
- **Scale and categories.** Each component is a proportion on 0–100, following ODIN. The four IncNav categories use fixed, equally spaced cut-offs at 25, 50 and 75 (not quartiles of any observed distribution). They are conventions, so we report P(score ≥ 50) directly: 0.38 for Romania.
- **Uncertainty.** A Monte Carlo with 20,000 draws varies the weights (Dirichlet(1)), the lag thresholds (±5 days), the D6 tolerance, every partial code (0.25–0.75) and every unknown (0–1). Romania: 90% interval 31.3–67.6. Sobol total-effect indices show that the weights drive most of the variance (0.81 for Romania), then the unknown codes (0.12) and the selection of statistics (0.06); the lag thresholds explain none (0.00).
- **Partial credit.** A partial code (0.5) is used only where the evidence shows the condition is met for part of the population or with a non-standard classification, never as a default.
- **D6 tolerance and slots.** 2% for coherent and 5% for a minor gap, on 6 fixed slots (S1, S2 and S5 × 2024 and 2025). A slot whose national figure is not published, or is published with a different concept, scores 0. Romania: 5 of 6 slots published, 4 comparable, numeric coherence 50% on the 4 checked, D6 = 33.3. The 13-check coherence audit stays as an extended, unscored audit.
- **Coding status.** The per-statistic codes are AI-assisted, then coded blind by two people (lab tasks V and P) and adjudicated at source on 8–9 December 2026.

## What we do not claim

- This is not an official assessment of Romania.
- We do not claim the temporary-protection series is wrong. We show that the official definitions of the same figure contradict each other, and that a 9.8% gap in 2024 is unexplained.
- We do not claim the codes are certain: they are AI-assisted, checked blind by two team members (κ 0.49–0.65) and adjudicated, and six Romanian codes stay unknown.
- Double-coding is part of the method, and it matters. Second coding of the Data Use sample showed that the automated attribution rule counted “Responsabil: MAI prin IGI” as a source (κ = 0), so the earlier Data Use result (56% → 8%) was withdrawn.
