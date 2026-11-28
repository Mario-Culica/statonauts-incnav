# Dimension card, extended version: IncNav · Data Dissemination (Statonauts, Team 4)

*The one-page card required by the Task Outline is `1_DIMENSION_CARD.md`. This version keeps the full detail.*

**Indicators (3), each with its components (7 in total):**
- **I1 Availability and findability:** D1 Public availability; D7 Findability & access
- **I2 Open, documented format:** D2 Open, machine-readable format; D5 Metadata & clarity; D6 Coherence across sources
- **I3 Timeliness and detail:** D3 Timeliness & regularity; D4 Disaggregation, with a do-no-harm flag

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
- S7 IDPs, where relevant.

National channels are the statistics office (database and census), the producing agency and the national open-data portal. Eurostat and UNHCR serve only as reference sources.

**Anchor and added value:**
- **Anchors:**
  - ODIN: openness elements and the 0–100 scale;
  - World Bank SPI pillar 2: data services;
  - GSBPM phase 7: Disseminate;
  - EGRISS IRRS/IROSS: populations and breakdowns;
  - data.europa.eu MQA: metadata quality.
- **What IncNav adds:**
  - coverage measured on EGRISS population groups;
  - a test of whether the **published definition matches the published number** (D5, D6);
  - a **do-no-harm flag** on small cells.

**Data sources (pilot):**
- IGI website (PDFs, press releases);
- data.gov.ro via the CKAN API (144 IGI datasets);
- INS TEMPO (1,939 tables) and the 2021 Census;
- Eurostat SDMX (7 datasets, plus 31 countries for comparison);
- UNHCR Refugee Data Finder API;
- data.europa.eu (4,166 harvested records, of which 1,278 are relevant datasets from 31 countries);
- a corpus of 116 documents (3,654 pages).

The evidence inventory has 333 records, each with URL, access date and HTTP status.

**Computation:**

| | Numerator | Denominator | Rule |
|---|---|---|---|
| D1 | core statistics with ≥1 national release | applicable core statistics | share × 100 |
| D2 | Σ format weights (full = 1, partial = 0.5) | applicable core statistics | best national channel |
| D3 | 0.5 × delay score (≤30 d = 1, ≤60 = ⅔, ≤90 = ⅓) + 0.5 × periods published/expected | last 12/24 months | 0 if no structured series |
| D4 | sex, age (standard classes), citizenship, location, disability: yes = 1, partial = 0.5 | 5 | + flag if cells under 5 are unprotected |
| D5 | population, concept, period, producer, date, licence, method | 7 | partial = 0.5 |
| D6 | coherent ≤2% = 1, 2–5% = 0.5, hidden definition = 0.25, concept conflict = 0 | cross-checks (13) | concepts aligned first |
| D7 | link from producer page, portal listing, NSO coverage, release calendar, stable access ×2 | 6 | partial = 0.5 |

**Scoring:** each component runs from 0 to 100 and falls into one of IncNav's non-ranking categories: very high ≥75, high 50–74.9, low 25–49.9, very low <25. Each indicator is the mean of its components. The dimension score is the equal-weight mean of the 7 components, the rule fixed before grouping (the mean of the 3 indicators would be 50.7), stress-tested with a 20,000-draw Monte Carlo (Dirichlet weights, thresholds ±5, delay thresholds ±15 days, partial codes ±0.25).

**Romania result (pilot):**

| | Score | Category |
|---|---|---|
| **I1 Availability and findability** | **58.4** | **High** |
| D1 | 67 | High |
| D7 | 50 | High |
| **I2 Open, documented format** | **45.2** | **Low** |
| D2 | 25 | Low |
| D5 | 64 | High |
| D6 | 46 | Low |
| **I3 Timeliness and detail** | **48.4** | **Low** |
| D3 | 67 | High (computed 100, capped at D1: timeliness cannot exceed availability, as in ODIN) |
| D4 | 30 | Low (+ do-no-harm flag) |
| **Dimension** | **49.8** | **Low, on the threshold with high (P(high or above) = 0.50)** |

- **Uncertainty:** 90% interval 39.7–58.8. With D3 capped, no single indicator dominates: the weight given to D2 (open format) moves the score most (Spearman ρ = −0.55), then D4 (ρ = −0.45). Without the cap the score would be 54.6 (41.5–69.2), driven by D3 (ρ = 0.72), even though the improvement in timeliness after 2024 is not significant (p = 0.27).
- **Confidence:** medium. D1, D3, D5 and D6 rest on hard evidence and pass statistical tests. D2 and D4 involve coding judgement.

**Key findings (all tested):**
1. The national open-data asylum sheet covers **Ukrainian citizens only**, and the file never says so (McNemar p_Holm = 0.0002). Read as a total, it undercounts 2025 by 97%. A change-point algorithm detects its undocumented coverage switch in July 2026 without supervision.
2. **The same temporary-protection number carries two definitions.** IGI calls it a cumulative total, Eurostat an end-of-month stock. The 2024 values differ by 9.8%.
3. **Stateless persons get three official numbers:** 61 in the 2021 Census (self-declared, small cells suppressed), 297 in the population statistics INS sends to Eurostat (1 January 2022, not published in TEMPO), and 316 from UNHCR. No metadata explains the gaps, and two of the numbers come from INS itself.
4. **Published tables do not add up:** citizenship parts differ from the Eurostat total in 95% of months, because of rounding, and no note warns users.
5. **Findability:** data.gov.ro is cited 0 times across 116 documents. Searching the portal for “refugiați” returns no IGI statistics in the top 50 results (MRR = 0.38 over 12 user queries).
6. **Scalability:** the automatic components ran on 31 countries. Romania is second on volume (424 datasets) and 6th on coverage of core statistics, but 4th-lowest of 21 on metadata quality: 12% of its datasets reach MQA “good”, against a median of 92%. Its statistics office publishes none of them; in 10 of 31 countries the statistics office does.

7. **Validity check:** across 30 countries, our score is unrelated to the World Bank SPI data-services pillar (ρ = −0.07). General statistical capacity does not predict dissemination for displaced and stateless people, which is what IncNav adds. Convergent validity is not demonstrated, so the cross-country score is used for screening only.

**Top fixes for Romania** (re-scored with the same engine):
- publish the stocks of refugees and pending cases (+7.1 each);
- publish all-citizenship asylum data by breakdown (+5.5);
- add a definitions sheet to every file (+4.7);
- INS: publish the stateless count it already sends to Eurostat (+4.6).

All 14 fixes together raise the score from 49.8 to 100 (the first 12 reach 97.1; the last two close the remaining gaps in D2, first-instance decisions as open data, and D6, reconciling the annual asylum totals). This is a counterfactual under the current scoring rules, not a forecast.

**Why the gap exists:** in the 2025 National Statistical Programme (Official Gazette no. 982 bis/24.10.2025, p. 281), the IGI work on migration and international protection aims at “transmission to Eurostat” and provides only a press release for national dissemination. INS also counts temporary protection holders in the resident population without publishing how many. **Language:** none of the 7 nationally published statistics is available in Ukrainian or English (language diagnostic C5, not in the score).

**Limitations:**
- Coding levels 1–2 takes judgement, so the coding sheet is public and partial codes are varied in the Monte Carlo.
- NLP extraction is validated on 40 cases (85% value precision). A second, AI-assisted coding pass (Claude, not a second human) gives Cohen's κ = 1.0 on the year, 0.66 on the audit decision and 0.25 on “value correct”, a criterion the two coders read differently.
- Portal-based cross-country measures depend on what each country harvests into data.europa.eu.
- The decennial census measures statelessness through self-declaration, which differs from the IROSS concept.
- Ukrainian citizenship is never used as a proxy for protection status.

**Replication:**
```bash
bash run_all.sh
```
The run rebuilds every number, figure and table. A blank coding template, the codebook and a self-assessment tool (in the app) let the method be applied to any country.
