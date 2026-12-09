# Dimension card, extended version: IncNav · Data Dissemination (Statonauts, Team 4)

*The one-page card required by the Task Outline is `1_DIMENSION_CARD.md`. This version keeps the full detail. Values come from `data/team4/analysis/v2/rezultate_v2.json` and `coduri_v2.json`, written by `analysis/v2/metodologie_v2.py`.*

**Indicators (3), each with its components (7 in total):**
- **I1 Availability and findability:** D1 Public availability; D7 Findability & access
- **I2 Open, documented format:** D2 Format and licence; D5 Metadata & clarity; D6 Coherence across sources
- **I3 Timeliness and detail:** D3 Timeliness & regularity; D4 Disaggregation, with a contextual small-cell risk flag

I1 and I2 follow the two illustrative indicators of the IncNav Background paper (statistics publicly available; accessible, machine-readable formats with metadata). I3 answers the Task Outline questions on how often statistics are updated and how far they are disaggregated.

**Diagnostic (outside the score):** channel comparison C1–C4 (national vs international, 13 statistics) and language C5 (statistics in Ukrainian or English).

**Questions answered:** can users find official statistics on forcibly displaced and stateless persons, open them in an open format, get them on time and at the level of detail the Task Outline asks for (population type, sex, age, citizenship, location, disability), and read them correctly?

**What it measures:** the national statistical system's own dissemination of core statistics selected by Statonauts from the stock and flow statistics recommended in IRRS and IROSS (an operational selection, not an official EGRISS list):
- S1 asylum applications;
- S2 first-instance decisions;
- S3 pending cases;
- S4 refugees and beneficiaries of international protection;
- S5 temporary protection;
- S6 stateless persons;
- S7 IDPs, only where the country has IDPs (not Romania, Bulgaria or Poland).

National channels are the statistics office (database and census), the producing agency and the national open-data portal. Eurostat and UNHCR serve only as reference sources.

**Anchor and added value:**
- **Anchors:**
  - ODIN: openness elements, the 0–100 scale, and an unpublished statistic scores 0 on every element;
  - World Bank SPI pillar 2: data services;
  - GSBPM phase 7: Disseminate;
  - EGRISS IRRS/IROSS: populations and breakdowns;
  - required periodicities: Reg. 862/2007, as amended by Reg. 2020/851;
  - data.europa.eu MQA: metadata quality.
- **What IncNav adds:**
  - coverage measured on EGRISS population groups, and each release credited by the share of the population it covers;
  - a test of whether metadata are **correct**, not only present (D5);
  - a **contextual small-cell risk flag**, outside the score.

**Data sources (pilot):**
- IGI website (PDFs, press releases);
- data.gov.ro via the CKAN API (144 IGI datasets);
- INS TEMPO (1,939 tables) and the 2021 Census;
- Eurostat SDMX (7 datasets, plus 31 countries for comparison);
- UNHCR Refugee Data Finder API;
- UNHCR Operational Data Portal (Romania page and the temporary-protection and SEIS 2025 dashboards) and the UNHCR Microdata Library (16 licensed survey datasets on Romania, 2022–2024), as context outside the score;
- data.europa.eu (4,166 harvested records, of which 1,278 are relevant datasets from 31 countries);
- a corpus of 116 documents (3,654 pages).

The evidence inventory has 333 records, each with URL, access date and HTTP status.

## Computation

**Rule 1: one defect, one component.** A defect of a published release is scored in one component only. PDF only → D2. No open licence → D2. Late or irregular → D3. Breakdown missing → D4. Wrong population or concept label → D5. Figure differs from the reference → D6. Not findable → D7.

**Rule 2: fixed denominator.** N = 6 core statistics, or 7 where S7 applies. An unpublished statistic is 0 on every property, as in ODIN. This keeps the score monotone: publishing more never lowers it.

**Rule 3: coverage.** A statistic s can have a structured release that covers only a share cov_s of its population, and a separate full-population release (for example a PDF press release). The credit of s on property k is p_s · max(cov_s · q_k(structured), q_k(full)), where q_k is the quality of the release on k, from 0 to 1.

**Rule 4: unknown ≠ 0.** An element we could not measure takes 0.5, the midpoint. The bounds (unknown = 0 and unknown = 1) are always reported.

| | Numerator | Denominator | Rule |
|---|---|---|---|
| D1 | Σ_s p_s · max(cov_s, 1 if a full release exists) | N | any national public release; data sent only to Eurostat do not count |
| D2 | Σ_s credit[(structured format + open licence) / 2] | N | structured = CSV, XLSX or API; “Copyright” without an open licence = 0 |
| D3 | Σ_s credit[0.5 × lag score + 0.5 × regularity] | N | lag score 1 / ⅔ / ⅓ / 0 at D, 2D, 3D days; regularity = share of required periods with a national release, November 2024–October 2026; no release in the window = 0 |
| D4 | Σ_s credit[published applicable breakdowns / applicable breakdowns] | N | sex, age (standard classes), citizenship, location, disability; any format; “protected” = yes |
| D5 | population, concept, period, producer, date, method | 6 | 1 present and correct, 0.5 partial, 0 missing or wrong |
| D6 | points on 6 fixed slots: S1, S2, S5 × 2024, 2025, against Eurostat | 6 | ≤2% = 1, ≤5% = 0.5, else 0; not published or not comparable = 0; not checked by us = 0.5 |
| D7 | link from producer page, portal listing, release calendar, stable site, stable portal | 5 | 1 / 0.5 / 0; institution-neutral |

**Lag thresholds by periodicity (PRAG).** The base delay D depends on the periodicity required by EU law:

| Periodicity | D | Thresholds (days) | Statistics |
|---|---|---|---|
| monthly | 30 | 30 / 60 / 90 | S1, S3, S5 |
| quarterly | 45 | 45 / 90 / 135 | S2 |
| annual | 90 | 90 / 180 / 270 | S4, S6, S7 |

Outside the EU, the periodicity comes from the national statistical programme or law. If none is set, it is annual (the UNHCR reporting cycle), with D = 90.

**S7 rule (IDPs).** S7 is added only where the country has IDPs according to UNHCR or IDMC. The denominator then becomes 7. The score on the common 6-statistic core (`core6`) is reported next to it, so countries with and without IDPs stay comparable. In the non-EU screening, S7 applies to Ukraine and Serbia, not to Moldova (`incnav_x/results/international.json`).

**Scoring:** each indicator is the mean of its components: I1 = (D1 + D7)/2, I2 = (D2 + D5 + D6)/3, I3 = (D3 + D4)/2. The dimension score is the **mean of the 3 indicators**, so the weights do not depend on how many components an indicator has. Each component and the score fall into one of IncNav's non-ranking categories: very high ≥75, high 50–74.9, low 25–49.9, very low <25.

**Uncertainty:** a Monte Carlo with 20,000 draws (seed 2026) varies the indicator weights (Dirichlet(1)), the lag thresholds (±5 days), the D6 tolerance, every “partial” code (0.25–0.75) and every unknown value (0–1).

## Romania result (pilot)

| | Score | Category |
|---|---|---|
| **I1 Availability and findability** | **77.5** | **High** |
| D1 | 75.0 | Very high |
| D7 | 80.0 | Very high |
| **I2 Open, documented format** | **39.6** | **Low** |
| D2 | 18.8 | Very low |
| D5 | 66.7 | High |
| D6 | 33.3 | Low |
| **I3 Timeliness and detail** | **24.4** | **Very low** |
| D3 | 33.7 | Low |
| D4 | 15.0 | Very low (+ small-cell risk flag, outside the score) |
| **Dimension** | **47.2** | **Low** |

- **Uncertainty:** 90% interval 31.3–67.6. The score reaches 50 or more in 38% of the draws (P(≥50) = 0.38).
- **Bounds for unknown values:** 42.1–55.4. Six codes are unknown after the human adjudication: the licence of S1 and S6, the release lag of S2 and S6, and the coverage of S1 and S2.
- **What drives the uncertainty:** the indicator weights (Sobol total effect 0.81), then the selection of statistics (0.06). Lag thresholds explain none of it (0.00).
- **Aggregation check:** geometric mean 42.1, Mazziotta–Pareto 36.6, minimum indicator 24.4. The arithmetic mean is the most favourable rule for Romania, because its profile is uneven (I1 77.5 against I3 24.4).
- **Conditional variant** (denominator = published statistics only): 38.5. It is reported, not used, because it is not monotone.
- **Confidence:** medium. The per-statistic codes are AI-assisted extractions from archived files. Two people coded these blind (lab task V): 55.6% agreement, κ 0.50; the 48 disagreements were adjudicated at the source on 8 Dec 2026. The 42 D1–D7 codes were re-coded blind by one person on 6 Dec 2026: 71% agreement, κ 0.63; after adjudication the AI-assisted codes were right on 39 of 42 (93%) and one error was corrected (42.5 → 45.8). A second team member then coded the same 42 codes blind: the two people agree on 71.4% (κ 0.65).

**What pulls the score down:**
- The structured asylum sheet (CA) holds 1,122 of 2,915 applications (38.5%, Ukrainians only) but does not say so, so its coverage is coded unknown. The full population appears only in a press release.
- The temporary-protection sheet (PT) counts permits issued per month, a flow. It covers 0% of the stock. The stock appears only in the IGI 2024 evaluation PDF.
- First-instance decisions appear only in an annual PDF; its publication date and regularity are not confirmed (coded unknown).
- Stateless persons appear once a year in INS TEMPO (matrix POP105B), with no confirmed release date or licence.
- S3 (pending cases) is produced and sent to Eurostat, but not published nationally. S4 (protection stock) appears only as one figure in an IGI press release (17.07.2026), with no table and no breakdowns.

**Transferability test (AI-assisted codes, checked blind by two team members and adjudicated):** Bulgaria 55.0, Poland 74.1. On 20,000 common scenarios, Poland is above Romania in every scenario and above Bulgaria in 99.8% of them. Romania − Bulgaria = −7.5 (90% interval −17.6 to 5.4): Bulgaria is ahead, but not firmly (Romania higher in 16% of scenarios).

## Key findings (all tested)

1. The national open-data asylum sheet covers **Ukrainian citizens only**, and the file never says so (McNemar p_Holm = 0.0003). Read as a total, it undercounts 2025 by 97%. A change-point algorithm detects its undocumented coverage switch in July 2026 without supervision.
2. **The same temporary-protection number carries two definitions.** IGI calls it a cumulative total, Eurostat an end-of-month stock. The 2024 values differ by 9.8%.
3. **Stateless persons get three official numbers:** 61 in the 2021 Census (self-declared, small cells suppressed), 297 in the population statistics INS publishes in TEMPO (matrix POP105B) and sends to Eurostat (1 January 2022), and 316 from UNHCR. No metadata explains the gaps, and two of the numbers come from INS itself.
4. **Published tables do not add up:** citizenship parts differ from the Eurostat total in 95% of months, because of rounding. The metadata pages we checked do not warn users about this.
5. **Findability:** data.gov.ro is cited 0 times across 116 documents. Searching the portal for “refugiați” returns no IGI statistics in the top 50 results (MRR = 0.38 over 12 user queries).
6. **Scalability:** the automatic components ran on 31 countries. Romania is second on volume (424 datasets) and 6th on coverage of core statistics, but 4th-lowest of 21 on metadata quality: 12% of its datasets reach MQA “good”, against a median of 92%. Its statistics office publishes none of them; in 10 of 31 countries the statistics office does.
7. **Validity check:** across 30 countries, we found no clear correlation between our cross-country score and the World Bank SPI data-services pillar (ρ = −0.07, CI −0.42 to 0.32). With n = 30 and SPI barely varying across Europe, this cannot tell whether general statistical capacity predicts dissemination for displaced and stateless people. Convergent validity is not demonstrated, so the cross-country score is used for screening only.

## Top fixes for Romania

The 18 proposals, applied in order to Romania's codes, give the path **47.2 → 84.6 (first 12) → 92.9 (14) → 100 (18)** (`rezultate_v2.json → interventii_RO_v2`). This is a counterfactual under the scoring rules, not a forecast.

The largest exact Shapley values on the score (`incnav_x/results/twin.json`; status: simulated on Romania's real codes, not a demonstrated causal effect):
- publish the temporary-protection stock as open data, labelled as a stock (+10.08);
- publish pending cases (+8.80);
- publish first-instance decisions quarterly, structured, by citizenship (+7.81);
- publish asylum applications for all citizenships, with age (+4.00);
- publish a release calendar (+3.33).

Most proposals publish or document data the institutions already hold. Eurostat already receives decisions, pending cases and temporary protection by citizenship, sex and age. The protection stock (`migr_resvalid`) has citizenship only, so sex and age there would be new tabulations.

**Why the gap exists:** in the 2025 National Statistical Programme (Official Gazette no. 982 bis/24.10.2025, p. 281), the IGI work on migration and international protection aims at “transmission to Eurostat” and provides only a press release for national dissemination. INS also counts temporary protection holders in the resident population without publishing how many. **Language:** none of the 8 nationally published statistics is available in Ukrainian or English (language diagnostic C5, not in the score).

## Limitations

- The per-statistic codes for Romania were extracted with AI assistance from files the team had coded at country level. Bulgaria and Poland codes are AI-assisted, checked blind by two people and adjudicated. **None has been checked by two people yet** (lab tasks V and P).
- Coding partial elements takes judgement, so the coding sheet is public and partial codes are varied in the Monte Carlo.
- Lag thresholds and the 25/50/75 categories are conventions, not calibrated values.
- NLP extraction is validated on 40 cases (85% value precision). A second, AI-assisted coding pass (Claude, not a second human) gives Cohen's κ = 1.0 on the year, 0.66 on the audit decision and 0.25 on “value correct”, a criterion the two coders read differently.
- Portal-based cross-country measures depend on what each country harvests into data.europa.eu.
- The decennial census measures statelessness through self-declaration, which differs from the IROSS concept.
- Ukrainian citizenship is never used as a proxy for protection status.

## Replication

```bash
bash run_all.sh
```
The run rebuilds every number, figure and table. `analysis/v2/metodologie_v2.py` and `assets/js/team4-engine-v2.js` read the same codes (`analysis/v2/coduri_v2.json`), and `pages/reproducere.html` checks that they give identical results. A blank coding template (`analysis/v2/coding_sheet_v2_blank.csv`), the codebook and a self-assessment tool (in the app) let the method be applied to any country.
