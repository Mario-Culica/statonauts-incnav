# Indicator codebook · IncNav Data Dissemination · Statonauts

Version 28.11.2026. Written so that two analysts can code a country independently. The blank coding sheet is `recodare/fisa_recodare_D1-D7.csv`; the blind coding interface is `validare/` (Human Validation Lab, task E). Romania values come from `data/team4/analysis/out/results.json` and `team4-engine.js` (identical, checked by `audit.html`).

## 0. Methodology v2.2 (primary from 1 Dec 2026; v2 of 30 Nov and v2.1 kept in the changelog)

The sections below specify v1, the baseline. v2 changes only what the final audit (`METHODOLOGY_AUDIT_V2.md`) found conceptually wrong or redundant. Rule: **one defect, one component.** Denominator for D1–D4: the 6 applicable statistics. An unpublished statistic is 0 on every property, as in ODIN; this keeps the score monotone. Unknown ≠ 0: it takes 0.5, the midpoint, with bounds (0 and 1) reported. The midpoint, not the mean of the measured elements, keeps the score monotone (property tests, `tests/test_v2_proprietati.py`).

**v2.2 coverage rule.** Each statistic may carry `cov`, the share of its population that the structured release covers, and a separate full-population release `full` (for example a PDF press release). The credit on property k is max(cov × q_k(structured), q_k(full)). D1 = Σ max(cov, 1 if a full release exists) / 6. Romania: S1 cov = 0.385 (the CA sheet, 1,122 of 2,915 applications); S5 cov = 0 (the PT sheet counts permits, not the stock).

**v2.2 timeliness thresholds.** Lag thresholds are 1, 2 and 3 base delays D, where D = 30 days for monthly, 45 for quarterly and 90 for annual statistics. Outside the EU the required periodicity comes from the national statistical programme; if it sets none, it is annual.

**v2.2 IDPs.** S7 (IDP stock, annual) is added where the country has IDPs; the denominator becomes 7, and the score on the core 6 is reported for comparability.

| Component | v2 definition | Coding scale | Change from v1 |
|---|---|---|---|
| D1 | statistics with any national public release / 6 | 1 / 0 per statistic | rule written out: production capacity (data sent to Eurostat) does not count |
| D2 | Σ (format + licence) / 2 / 6 | format: 1 structured (CSV, XLSX, API), 0 PDF or web text; licence: 1 open licence declared, 0 none (“Copyright” = 0) | completeness removed (now D5); licence added (from D5) |
| D3 | Σ (0.5 × lag + 0.5 × regularity) / 6 | lag: ≤D days 1, ≤2D ⅔, ≤3D ⅓, else 0 (D = 30 monthly, 45 quarterly, 90 annual); regularity: share of required periods (Eurostat: S1, S3, S5 monthly; S2 quarterly; S4, S6 annual) with a national release, Nov 2024–Oct 2026; no release in the window = 0 | per statistic instead of one series; cap D3 ≤ D1 removed (no longer needed) |
| D4 | Σ (applicable breakdowns published / applicable breakdowns) / 6 | yes 1, partial 0.5 (non-standard age classes), no 0, not applicable (citizenship for stateless persons and Ukraine-only temporary protection) | per statistic instead of one country code; any format |
| D5 | 6 elements / 6 | 1 present and correct, 0.5 partial, 0 missing or wrong | licence moved to D2; correctness added (a title that hides a subpopulation = 0) |
| D6 | Σ points / 6 fixed core slots (S1, S2, S5 × 2024, 2025) | ≤2% = 1, ≤5% = 0.5, else 0; national figure not published or concept not comparable = 0; slot not checked by us = unknown (0.5, with bounds); duplicates counted once | fixed denominator, so a country with few checks is not advantaged; the 13-check audit stays as an extended, unscored audit |
| D7 | 5 elements / 5 | yes 1, partial 0.5, no 0 | “the NSO publishes” removed (institution-neutral) |
| Score | mean of I1 (D1, D7), I2 (D2, D5, D6), I3 (D3, D4) | — | was the mean of 7 components |

Codes: `analysis/v2/coduri_v2.json`. Scripts: `analysis/v2/metodologie_v2.py` and `team4-engine-v2.js`, with identical results. Human verification: lab task V (96 items).

## 1. Unit, population and scope

**Unit of assessment:** the national statistical system of one country, at one extraction date (Romania: 24–26.11.2026).
**Channels assessed (national):** national statistical office database and census outputs; the producing agency's website; the national open-data portal. **Reference channels (not scored):** Eurostat, UNHCR. They are used for coherence checks (D6) and for the channel diagnostic (C1–C4).
**Core statistics (the denominator of D1–D3):** an operational selection informed by the stock and flow statistics recommended in IRRS (2018) and IROSS (2023). EGRISS does not publish an official exhaustive “core” list for dissemination; IRRS (2024 summary, p. 4) presents “an extensive list of stock and flow statistics … that countries are encouraged to produce”.

| ID | Statistic | EGRISS concept (statistical) | Administrative / legal category used in Romania | Romania | Why included | What is excluded |
|---|---|---|---|---|---|---|
| S1 | Asylum applications (flow) | asylum-seekers, flow (IRRS) | applications lodged with IGI | applies | the basic inflow statistic | Dublin transfers counted elsewhere; applications by citizenship used only as breakdown |
| S2 | First-instance decisions | flow of decisions (IRRS) | IGI decisions (refugee status, subsidiary protection, rejection) | applies | recognition and outcomes | appeals (second instance) |
| S3 | Pending applications (stock) | asylum-seekers, stock (IRRS) | cases pending at month end | applies | backlog, service planning | — |
| S4 | Refugees and beneficiaries of international protection (stock) | refugees and persons with complementary protection, stock (IRRS) | valid residence permits for protection reasons | applies | the core stock | naturalised former refugees |
| S5 | Temporary protection beneficiaries | other persons in need of international protection (IRRS: temporary protection) | TP residence permits | applies | largest group in Romania (226,710) | Ukrainian citizens **without** TP: citizenship is never used as a proxy for status |
| S6 | Stateless persons | stateless persons (IROSS) | self-declared in the 2021 Census; persons reported to Eurostat | applies | IROSS population | persons at risk of statelessness (no source) |
| S7 | Internally displaced persons | IDPs (IRIS) | — | **not applicable** (no internal displacement of concern in the pilot period) | completeness of the EGRISS frame | — |

**Optional extended module (not scored):** education, employment, health, housing and SDG outcomes for these populations. They are documented as context (MEC 2024–2025; ANOFM; Government integration report; UNHCR SEIS 2025) but kept out of the mandatory set so that a country can be coded in a day.

## 2. Measurement specification per component (v1 baseline)

**This section is the v1 specification, kept as the baseline (Romania 49.8).** The current method is v2.2 (§0); its worked Romania example is in §2b.

All components are proportions on 0–100. Partial codes are 0.5. “Unknown” and “temporarily inaccessible” are recorded separately in the coding sheet; in v1 scoring they were treated as 0 after a retry (see §6, limitation L1). In v2.1 and v2.2 an unknown takes 0.5, with bounds.

| | Definition | Numerator | Denominator | Applicability | Reference period | Coding rule | Formula | Romania (worked) |
|---|---|---|---|---|---|---|---|---|
| **D1** Availability | share of applicable core statistics released by a national channel in any format | statistics with best national level ≥ 1 | applicable core statistics (6) | S7 n/a | latest release within the reference window (monthly series: last 24 months; annual: last 2 years; census: last census) | level per statistic × channel: 0 not published; 1 PDF or web text; 2 structured but partial; 3 structured and complete; best national level kept (rule R2: counted once) | 100 × #(best ≥ 1) / n | 4 / 6 → **66.7** |
| **D2** Open format | machine-readable and complete | Σ weights (best level 3 → 1; 2 → 0.5; 0–1 → 0) | 6 | as D1 | as D1 | a structured file covering only a subpopulation is 2 (partial) | 100 × Σ / n | (1 + 0.5 + 0.5) = 1.5 / 6 → **25** |
| **D3** Timeliness and regularity | how fast and how regularly structured national series appear | 0.5 × delay score + 0.5 × regularity | — | computed only if at least one structured series exists | last 12 months (delay), last 24 months (regularity) | delay score: ≤ 30 days 1; ≤ 60 ⅔; ≤ 90 ⅓; > 90 0 (median delay); regularity = periods published / expected | 100 × (…) then **capped at D1** | median 14 days → 1; 24/24 → 1; 100 → capped **66.7** |
| **D4** Disaggregation | breakdowns available in national structured data | sex, age (standard classes), citizenship, subnational location, disability: yes 1, partial 0.5, no 0 | 5 | breakdown applicable to the population | as D1 | plus a separate do-no-harm flag if non-zero cells under 5 are published unprotected | 100 × Σ / 5 | 1 + 0.5 + 0 + 0 + 0 → **30** (+ flag) |
| **D5** Metadata | can a user read the figure correctly | population covered; concept (flow/stock) and unit; reference period; producer; release date; licence; method/contact | 7 | — | as D1 | partial if stated but incomplete or ambiguous; a stated but wrong definition is “no” | 100 × Σ / 7 | 0 + 0.5 + 1 + 1 + 1 + 1 + 0 = 4.5 → **64.3** |
| **D6** Coherence | can national figures be reconciled with the reference using published information | points per cross-check: within 2% 1; 2–5% 0.5; undocumented definition 0.25; concept conflict or > 5% unexplained 0 | cross-checks (13) | concepts aligned first; non-comparable pairs are not scored as errors | the year of each figure | integer rounding to 5 can explain at most ±24 a year (deterministic bound) | 100 × Σ / 13 | 6 / 13 → **46.2** |
| **D7** Findability and access | can a user find and open the data through official routes | producer page links to datasets; portal listing; NSO publishes; release calendar; stable site access; stable portal access | 6 | — | repeated checks during collection | intermittent 502 errors → partial; one failed attempt alone is never coded 0 | 100 × Σ / 6 | 0 + 1 + 0.5 + 0 + 0.5 + 1 = 3 → **50** |

**Indicators (reading layer, v1):** I1 = mean(D1, D7) = 58.4 · I2 = mean(D2, D5, D6) = 45.2 · I3 = mean(D3, D4) = 48.4.
**Score v1:** equal-weight mean of the 7 components = **49.8** (the rule fixed before grouping; the mean of the 3 indicators would be 50.7).
**Categories (IncNav):** very low < 25 · low 25–49.9 · high 50–74.9 · very high ≥ 75.

## 2b. Worked Romania example under v2.2 (current method)

Codes from `analysis/v2/coduri_v2.json`; results from `analysis/v2/rezultate_v2.json` (both written by `metodologie_v2.py`). The per-statistic codes are **AI-assisted extractions** from archived files and await two-person checking (lab task V).

**Romania's coded releases (inputs).**

| Statistic | Published | Structured release | Coverage (cov) | Full-population release |
|---|---|---|---|---|
| S1 applications | yes | CA sheet, data.gov.ro, XLSX, CC-BY-4.0; median lag 14 days; 24 of 24 months | 0.385 | IGI press release of 20.01.2026 (total only, no licence, lag 20 days, no series) |
| S2 decisions | yes | none: IGI 2024 evaluation PDF only, ≈105 days after the year, 1 of 8 quarters, “Copyright” | 1 (PDF) | — |
| S3 pending cases | no (produced, sent to Eurostat) | — | — | — |
| S4 protection stock | no (produced, sent to Eurostat) | — | — | — |
| S5 temporary protection | yes | PT sheet, XLSX, CC-BY-4.0, lag 14 days; counts permits issued (a flow), not the stock | 0 | stock only in the IGI 2024 evaluation PDF (lag ≈105 days, 1 of 24 months) |
| S6 stateless persons | yes | census 2021, table 1.18, by sex and county; licence **unknown**; no release in the window | 1 | — |

**Component by component.** N = 6 (S7 does not apply). Credit on property k = p · max(cov × q_k(structured), q_k(full)).

| | Calculation | Value |
|---|---|---|
| **D1** | S1 max(0.385, 1) = 1 · S2 1 · S3 0 · S4 0 · S5 max(0, 1) = 1 · S6 1 → 4 / 6 | **66.7** |
| **D2** | q = (format + licence) / 2. S1 max(0.385 × 1, 0) = 0.385 · S2 0 · S5 max(0 × 1, 0) = 0 · S6 (1 + 0.5 unknown) / 2 = 0.75 → 1.135 / 6 | **18.9** |
| **D3** | q = 0.5 × lag score + 0.5 × regularity. S1: structured 1 × 0.385 = 0.385; press release 0.5 × 1 + 0.5 × 0 = 0.5 → 0.5 · S2: quarterly, D = 45, 105 days ≤ 135 → ⅓; 0.5 × ⅓ + 0.5 × 0.125 = 0.229 · S5: structured × 0 = 0; PDF: monthly, D = 30, 105 days > 90 → 0; 0.5 × 0 + 0.5 × 1/24 = 0.021 · S6: no release in the window → 0 → 0.750 / 6 | **12.5** |
| **D4** | q = applicable breakdowns published / applicable. S1: sex 1, age 0.5, citizenship 0, location 0, disability 0 → 0.3; × 0.385 = 0.116 · S2 0 · S5: 4 applicable (citizenship n/a) → 0.375; × 0 = 0 · S6: sex 1, age 0, location 1, disability 0 → 0.5 → 0.616 / 6 | **10.3** |
| **D5** | population 0 (H1: the CA sheet holds only Ukrainians, the title does not say so) · concept 0.5 (H2: “cumulative” presented as beneficiaries) · period 1 · producer 1 · date 1 · method 0 → 3.5 / 6 | **58.3** |
| **D6** | S1 2024: 2,467 vs 2,400 (+2.8%) → 0.5 · S1 2025: 1,200 vs 1,185 (+1.3%) → 1 · S2 2024: 724 vs 745 (−2.8%) → 0.5 · S5 2024: 162,147 vs 179,735 (−9.8%) → 0 · S2 2025: not published → 0 · S5 2025: cumulative, not a stock (not comparable) → 0 → 2 / 6 | **33.3** |
| **D7** | link 0 · portal 1 · calendar 0 · stable site 0.5 · stable portal 1 → 2.5 / 5 | **50.0** |

**Indicators:** I1 = (66.7 + 50.0) / 2 = **58.4** · I2 = (18.9 + 58.3 + 33.3) / 3 = **36.8** · I3 = (12.5 + 10.3) / 2 = **11.4**.
**Score v2.2:** (58.4 + 36.8 + 11.4) / 3 = **35.5**, “low”. Rounding is half up to one decimal, as in `team4-engine-v2.js`.
**Uncertainty:** Monte Carlo 90% interval 19.2–51.4; P(≥ 50) = 0.07. Bounds for the one unknown (S6 licence): 35.1 (unknown = 0) to 36.0 (unknown = 1).

## 3. Why each choice was made

Classification: **S** internationally established standard · **C** convention in the literature or practice · **O** operational assumption · **J** expert judgement · **E** empirically calibrated. No threshold below is empirically calibrated.

| Choice | Value | Class | Source or reason | What happens if it changes |
|---|---|---|---|---|
| Scale | 0–100 | C | ODIN and SPI report 0–100 | none (linear rescaling) |
| Categories | 25 / 50 / 75 | O | IncNav proposes four levels; equal-width cut-offs are a convention, not a validated standard | v1: Romania sat on 50: P(score ≥ 47.5) = 0.67, P(≥ 52.5) = 0.34 (`audit_v2_rezultate.json` A5); v2.2: P(≥ 50) = 0.07 |
| Equal weights | 1/7 (v1); 1/3 per indicator (v2 onwards) | C | no published evidence for unequal weights; the ODIN and SPI aggregates are unweighted means | Dirichlet sensitivity: v1 39.7–58.8; v2.2 19.2–51.4 |
| Partial code | 0.5 | O | midpoint between absent and present; used only with evidence of partial coverage | v1: coding ±0.25 explains about 3% of score variance (A5); v2.2: Sobol total effect 0.01 |
| Coverage cap (v1) | D3 ≤ D1 | S (adapted) | ODIN, SDG 17.18.1 metadata p. 2 and p. 4: elements 2–5 “cannot score higher … than coverage element 1 … to prevent inflated coverage scores based on the publication of just a few indicators”; we applied it to timeliness | without the cap 54.6 (high); from v2 the cap is no longer needed, because D3 is per statistic |
| Delay thresholds | v1: 30 / 60 / 90 days; v2.2: D, 2D, 3D (D = 30 monthly, 45 quarterly, 90 annual) | O | one, two, three reporting periods; not a published standard | ±5 days: 0% of the variance (Sobol, v2.2) |
| Window | 24 months (regularity), 12 months (delay) | O | two full annual cycles; recent behaviour | per-release delay score 97.2 instead of 100 (audit D3 variants) |
| Coherence tolerance | 2% / 5% | J | wider than the rounding error for annual totals (≤ ±24 on ≥ 1,000) | 2024 asylum (+2.8%) moves between 0.5 and 0 |
| Small-cell screening | non-zero cells < 5 | C | common screening rule in disclosure control; not a universal disclosure threshold | it is a flag, not part of the score |
| Dirichlet concentration | α = 1 | C | uniform over weight vectors; α = 0.5, 2, 5, 20 also reported | SD of the score 7.6 (α = 0.5) to 1.4 (α = 20); mean unchanged |
| Category confidence | none | — | the project uses **no** confidence threshold: it reports P(score ≥ 50) directly (Romania: v1 0.50, “on the threshold”; v2.2 0.07, “low”) | a fixed threshold such as 0.8 would only change the label; it is not used |

## 4. Conceptual mapping (primary sources, archived)

The Background paper (p. 2) defines the dimension as “timely, accessible, documented, appropriately disaggregated and confidentiality-protected release”: timely → D3; accessible → D1, D2, D7; documented → D5; disaggregated → D4; confidentiality-protected → the do-no-harm flag. D6 (coherence) is our addition.

| | Task Outline (p. 2) | Background paper (p. 2) | EGRISS | ODIN (SDG 17.18.1) | SPI | GSBPM 7 | Confidentiality | Added value for displaced and stateless persons |
|---|---|---|---|---|---|---|---|---|
| D1 | “Can users find statistics … ?” | indicator 1: “publicly available online through national statistical portals or official publications” | IROSS §338 (p. 108): publish statistics online at regular intervals | coverage element 1 | pillar 2 (data services) | 7.2–7.3 | — | coverage counted on EGRISS populations, not on dataset counts |
| D2 | “accessible and open format” | indicator 2: “machine-readable formats with appropriate metadata” | IROSS §338 | openness elements | pillar 2 | 7.2 | — | a file covering a subpopulation is not credited as complete |
| D3 | “How often are the statistics updated?” | “timely” release (p. 2) | IROSS §338 “at regular intervals” | coverage elements 2–3 (time); cap rule | pillar 2 | 7.3 | — | capped at availability so that one fast series does not inflate the score |
| D4 | “To what degree the data can be disaggregated (population type, age, sex, disability, geography)” | “appropriately disaggregated” | IRRS: disaggregation by sex and age (p. 16) | coverage elements 4–5 (geography) | pillar 3 | 7.2 | do-no-harm flag (“confidentiality-protected release”, Background p. 2) | disability and population type required |
| D5 | (implicit: correct interpretation) | indicator 2: “appropriate metadata” | IROSS §338 “detailed accompanying metadata” | openness: metadata | pillar 2 | 7.2, 7.5 | rounding and suppression must be documented | the population definition is checked against the number (undocumented subpopulation) |
| D6 | — (original) | — | IRRS/IROSS concepts (stock vs flow) | — | — | (quality, not a GSBPM 7 sub-process) | rounding bound | detects “stock” vs “cumulative” conflicts and undocumented scope; **original contribution** |
| D7 | “Can users find …” | “official portals and publications; release calendars; APIs” | IROSS §339: share with UNHCR where no platform exists | — | pillar 2 | 7.4 | — | tests the routes a refugee-serving NGO would use |

PARIS21 is relevant to the financing readout (SDG 17.18.3) in the bonus document, not to D1–D7.

## 5. Boundaries with other IncNav dimensions (decision tree)

```
Is there evidence that the statistic is collected or compiled?
├─ no / unknown ─────────────────────────────► Data Production (do not penalise D1 twice; record “not produced” or “unknown”)
└─ yes
   Is it released publicly by a national channel?
   ├─ no ────────────────────────────────────► D1 = 0 for this statistic (Dissemination)            e.g. S4 refugee stock: sent to Eurostat, not published nationally
   └─ yes
      Is it machine-readable and complete?      no → D2 partial/0                                   e.g. decisions only in the IGI 2024 evaluation PDF
      Is it findable through official routes?   no → D7                                            e.g. data.gov.ro files not linked from the IGI statistics page
      Is the population/concept stated?         no → D5                                            e.g. the asylum sheet does not say “Ukrainian citizens only”
      Does it reconcile with the reference?     no → D6 (after checking comparability)              e.g. 2024 asylum total +67 vs Eurostat
      Is it used in policy documents?           → Data Use (not Dissemination)                      e.g. 3 of 24 statistical statements cite a source
      Were displaced persons involved?          → Meaningful Participation                          e.g. RLO partnerships (consultation, not influence)
```

**Double counting:** one underlying failure can affect two components only when it damages two distinct user tasks. Example: the undocumented subpopulation in the asylum sheet lowers D2 (the file is partial, so a user cannot use it as a total) and D5 (the definition is missing, so a user cannot know it is partial). Fixing the definition (D5) does not make the file complete (D2), so the two are not redundant. D1 is not lowered by the same failure (the statistic is available).

## 6. Limitations of the codebook

- **L1 Missing evidence:** “unknown” and “temporarily inaccessible” are recorded and scored after retries. **Bounds are now computed** (`audit.html`, block `Limite_L1`): each element coded partial only because access failed is set to “no” (lower) and “yes” (upper). v1 bounds: Romania (IGI site, intermittent 502 errors) **48.7 – 49.8 – 51.0**; Bulgaria pilot (portal 403) 52.2 – 53.4 – 54.6. In v2.2, unknowns take 0.5 with bounds 0 and 1: Romania 35.1–36.0.
- **L2 Justified suppression:** a separate code **“protected”** now exists (`team4-engine.js`): a breakdown published with cells suppressed under a documented rule counts as “yes”, so protection is never penalised. In the Romania coding no breakdown is partial because of suppression (age is partial because the classes are not standard), so the score does not change; a test in `audit.html` checks the rule.
- **L3 Judgement:** partial codes and D6 tolerances involve judgement; inter-rater reliability is pending (Human Validation Lab, task E).
- **L4 One country:** the codebook has been applied fully to Romania only; the 31-country analysis is an automated portal screening.
