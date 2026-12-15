# Indicator codebook · IncNav Data Dissemination · Statonauts

Version 28.11.2026, brought up to date on 10.12.2026 (method v2.2). Written so that two analysts can code a country independently. The blank coding sheet is `analysis/v2/coding_sheet_v2_blank.csv`; the blind coding interface is `validare/` (Human Validation Lab, tasks E and V). Romania values come from `analysis/v2/rezultate_v2.json`, written by `analysis/v2/metodologie_v2.py`; `assets/js/team4-engine-v2.js` gives identical results.

## 0. Scoring rules

Rule: **one defect, one component.** Denominator for D1–D4: the 6 applicable statistics. An unpublished statistic is 0 on every property, as in ODIN; this keeps the score monotone. Unknown ≠ 0: it takes 0.5, the midpoint, with bounds (0 and 1) reported. The midpoint, not the mean of the measured elements, keeps the score monotone (property tests, `tests/test_v2_proprietati.py`).

**Coverage rule.** Each statistic may carry `cov`, the share of its population that the structured release covers, and a separate full-population release `full` (for example a PDF press release). The credit on property k is max(cov × q_k(structured), q_k(full)). D1 = Σ max(cov, 1 if a full release exists) / 6. Romania: S1 cov unknown (the CA sheet does not state whom it covers; we measured 1,122 of 2,915 applications, 38.5%); S5 cov = 0 (the PT sheet counts permits, not the stock).

**Coding rule for coverage, licence and release date (adjudication of 8–9 Dec 2026).** A code records what the release itself, its metadata page or its catalogue entry establishes. A share we estimate ourselves, by comparing a file with Eurostat, is a finding, not a code: the Romanian asylum file holds 1,122 of 2,915 applications (38.5%, Nov 2024–Oct 2026; 37 of 1,185, 3.1%, in 2025), Ukrainians only, but it does not say whom it covers, so its coverage is coded unknown (0.5, bounds 0–1). The same holds for the S1 licence (the catalogue and the file page disagree) and for the S2 release date and regularity (the PDF's creation date is not a publication date). With our own estimates instead (S1 coverage 0.385 and an open licence; S2 full coverage, about 105 days, 1 of 8 quarters) Romania scores 48.4; each change alone gives 46.8–49.2. The category does not change.

**Timeliness thresholds.** Lag thresholds are 1, 2 and 3 base delays D, where D = 30 days for monthly, 45 for quarterly and 90 for annual statistics. Outside the EU the required periodicity comes from the national statistical programme; if it sets none, it is annual.

**IDPs.** S7 (IDP stock, annual) is added where the country has IDPs; the denominator becomes 7, and the score on the core 6 is reported for comparability.

| Component | Definition | Coding scale |
|---|---|---|
| D1 | Σ coverage of the national release (a full-population release counts 1; unknown 0.5) / 6 | coverage 0–1 per statistic |
| D2 | Σ (format + licence) / 2 / 6 | format: 1 structured (CSV, XLSX, API), 0 PDF or web text; licence: 1 open licence declared, 0 none (“Copyright” = 0) |
| D3 | Σ (0.5 × lag + 0.5 × regularity) / 6 | lag: ≤D days 1, ≤2D ⅔, ≤3D ⅓, else 0 (D = 30 monthly, 45 quarterly, 90 annual); regularity: share of required periods (Eurostat: S1, S3, S5 monthly; S2 quarterly; S4, S6 annual) with a national release, Nov 2024–Oct 2026; no release in the window = 0 |
| D4 | Σ (applicable breakdowns published / applicable breakdowns) / 6 | yes 1, partial 0.5 (non-standard age classes), no 0, not applicable (citizenship for stateless persons; for temporary protection, citizenship was adjudicated as applicable) |
| D5 | 6 elements / 6 | 1 present and correct, 0.5 partial, 0 missing or wrong |
| D6 | Σ points / 6 fixed core slots (S1, S2, S5 × 2024, 2025) | ≤2% = 1, ≤5% = 0.5, else 0; national figure not published or concept not comparable = 0; slot not checked by us = unknown (0.5, with bounds); duplicates counted once |
| D7 | 5 elements / 5 | yes 1, partial 0.5, no 0 |
| Score | mean of I1 (D1, D7), I2 (D2, D5, D6), I3 (D3, D4) | — |

Codes: `analysis/v2/coduri_v2.json`. Scripts: `analysis/v2/metodologie_v2.py` and `assets/js/team4-engine-v2.js`, with identical results. Human verification: lab task V (108 items).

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

## 2. Worked Romania example

Codes from `analysis/v2/coduri_v2.json`; results from `analysis/v2/rezultate_v2.json` (both written by `metodologie_v2.py`). The per-statistic codes are **AI-assisted extractions** from archived files, then coded blind by two people (lab task V) and adjudicated at source on 8–9 December 2026.

**Romania's coded releases (inputs).**

| Statistic | Published | Structured release | Coverage (cov) | Full-population release |
|---|---|---|---|---|
| S1 applications | yes | CA sheet, data.gov.ro, XLSX, CC-BY-4.0 in the catalogue (licence coded unknown); median lag 14 days; 24 of 24 months | unknown (measured 0.385) | IGI press release of 20.01.2026 (total only, no licence, lag 20 days, no series) |
| S2 decisions | yes | none: IGI 2024 evaluation PDF only (created ≈105 days after the year; publication date and regularity not confirmed, coded unknown), “Copyright” | unknown | — |
| S3 pending cases | no (produced, sent to Eurostat) | — | — | — |
| S4 protection stock | yes | none: one figure (4,634 beneficiaries) in an IGI press release of 17.07.2026, lag 10 days, 1 of 2 years, no licence, no breakdowns | 1 (press release) | — |
| S5 temporary protection | yes | PT sheet, XLSX, CC-BY-4.0, lag 14 days; counts permits issued (a flow), not the stock | 0 | stock only in the IGI 2024 evaluation PDF (lag ≈105 days, 1 of 24 months) |
| S6 stateless persons | yes | INS TEMPO, matrix POP105B, category “Apatrid” (annual 2014–2025, updated 19.10.2026), by sex and age; county from the census 2021, table 1.18; licence and lag **unknown**; regularity 0.5 | 1 | — |

**Component by component.** N = 6 (S7 does not apply). Credit on property k = p · max(cov × q_k(structured), q_k(full)).

| | Calculation | Value |
|---|---|---|
| **D1** | S1 max(unknown 0.5, 1) = 1 · S2 coverage unknown → 0.5 · S3 0 · S4 1 (IGI release, 17.07.2026) · S5 max(0, 1) = 1 · S6 1 → 4.5 / 6 | **75.0** |
| **D2** | q = (format + licence) / 2. S1 max(0.5 coverage unknown × (1 + 0.5 licence unknown) / 2, 0) = 0.375 · S2 0 · S5 max(0 × 1, 0) = 0 · S6 (1 + 0.5 unknown) / 2 = 0.75 → 1.125 / 6 | **18.8** |
| **D3** | q = 0.5 × lag score + 0.5 × regularity. S1: structured 1 × 0.5 (coverage unknown) = 0.5; press release 0.5 × 1 + 0.5 × 0 = 0.5 → 0.5 · S2: coverage, lag and regularity unknown → 0.5 × 0.5 = 0.25 · S5: structured × 0 = 0; PDF: monthly, D = 30, 105 days > 90 → 0; 0.5 × 0 + 0.5 × 1/24 = 0.021 · S4: annual, D = 90, 10 days → 1; 0.5 × 1 + 0.5 × 0.5 = 0.75 · S6: lag unknown, regularity 0.5 → unknown, counted at the midpoint 0.5 → 2.021 / 6 | **33.7** |
| **D4** | q = applicable breakdowns published / applicable. S1: sex 1, age 0.5, citizenship 0, location 0, disability 0 → 0.3; × 0.5 (coverage unknown) = 0.15 · S2 0 · S5: citizenship applies (adjudicated: “no”, not “n/a”) → 0.3; × 0 = 0 · S4: no breakdowns → 0 · S6: sex 1, age 1, location 1, disability 0 (citizenship n/a) → 0.75 → 0.9 / 6 | **15.0** |
| **D5** | population 0.5 (H1: the CA sheet holds only Ukrainians, the title does not say so; adjudicated as partial) · concept 0.5 (H2: “cumulative” presented as beneficiaries) · period 1 · producer 1 · date 1 · method 0 → 4 / 6 | **66.7** |
| **D6** | S1 2024: 2,467 vs 2,400 (+2.8%) → 0.5 · S1 2025: 1,200 vs 1,185 (+1.3%) → 1 · S2 2024: 724 vs 745 (−2.8%) → 0.5 · S5 2024: 162,147 vs 179,735 (−9.8%) → 0 · S2 2025: not published → 0 · S5 2025: cumulative, not a stock (not comparable) → 0 → 2 / 6 | **33.3** |
| **D7** | link 1 (“Date deschise”, corrected after the human check of 6 Dec 2026) · portal 1 · calendar 0 · stable site 1 (adjudicated) · stable portal 1 → 4 / 5 | **80.0** |

**Indicators:** I1 = (75.0 + 80.0) / 2 = **77.5** · I2 = (18.8 + 66.7 + 33.3) / 3 = **39.6** · I3 = (33.7 + 15.0) / 2 = **24.4**.
**Score v2.2:** (77.5 + 39.6 + 24.4) / 3 = **47.2**, “low”. Rounding is half up to one decimal, as in `assets/js/team4-engine-v2.js`. Each component is rounded first and the indicators are computed from the rounded components, so every table can be recomputed by hand from the values shown. Computed from unrounded components, I3 would be 24.3 and the score 47.1 (I1 and I2 stay 77.5 and 39.6).
**Uncertainty:** Monte Carlo 90% interval 31.3–67.6; P(≥ 50) = 0.38. Bounds for the six unknowns (licence of S1 and S6, release lag of S2 and S6, coverage of S1 and S2): 42.1 (unknown = 0) to 55.4 (unknown = 1).

## 3. Why each choice was made

Classification: **S** internationally established standard · **C** convention in the literature or practice · **O** operational assumption · **J** expert judgement · **E** empirically calibrated. No threshold below is empirically calibrated.

| Choice | Value | Class | Source or reason | What happens if it changes |
|---|---|---|---|---|
| Scale | 0–100 | C | ODIN and SPI report 0–100 | none (linear rescaling) |
| Categories | 25 / 50 / 75 | O | IncNav proposes four levels; equal-width cut-offs are a convention, not a validated standard | Romania: P(≥ 50) = 0.38 |
| Equal weights | 1/3 per indicator | C | no published evidence for unequal weights; the ODIN and SPI aggregates are unweighted means | Dirichlet sensitivity: 31.3–67.6 |
| Partial code | 0.5 | O | midpoint between absent and present; used only with evidence of partial coverage | Sobol total effect 0.01 |
| Delay thresholds | D, 2D, 3D (D = 30 monthly, 45 quarterly, 90 annual) | O | one, two, three reporting periods; not a published standard | ±5 days: 0% of the variance (Sobol) |
| Window | 24 months (regularity), 12 months (delay) | O | two full annual cycles; recent behaviour | per-release delay score 97.2 instead of 100 (audit D3 variants) |
| Coherence tolerance | 2% / 5% | J | wider than the rounding error for annual totals (≤ ±24 on ≥ 1,000) | 2024 asylum (+2.8%) moves between 0.5 and 0 |
| Small-cell screening | non-zero cells < 5 | C | common screening rule in disclosure control; not a universal disclosure threshold | it is a flag, not part of the score |
| Dirichlet concentration | α = 1 | C | uniform over weight vectors; α = 0.5, 2, 5, 20 also reported | SD of the score 7.6 (α = 0.5) to 1.4 (α = 20); mean unchanged |
| Category confidence | none | — | the project uses **no** confidence threshold: it reports P(score ≥ 50) directly (Romania: 0.38, “low”) | a fixed threshold such as 0.8 would only change the label; it is not used |

## 4. Conceptual mapping (primary sources, archived)

The Background paper (p. 2) defines the dimension as “timely, accessible, documented, appropriately disaggregated and confidentiality-protected release”: timely → D3; accessible → D1, D2, D7; documented → D5; disaggregated → D4; confidentiality-protected → the do-no-harm flag. D6 (coherence) is our addition.

| | Task Outline (p. 2) | Background paper (p. 2) | EGRISS | ODIN (SDG 17.18.1) | SPI | GSBPM 7 | Confidentiality | Added value for displaced and stateless persons |
|---|---|---|---|---|---|---|---|---|
| D1 | “Can users find statistics … ?” | indicator 1: “publicly available online through national statistical portals or official publications” | IROSS §338 (p. 108): publish statistics online at regular intervals | coverage element 1 | pillar 2 (data services) | 7.2–7.3 | — | coverage counted on EGRISS populations, not on dataset counts |
| D2 | “accessible and open format” | indicator 2: “machine-readable formats with appropriate metadata” | IROSS §338 | openness elements | pillar 2 | 7.2 | — | a file covering a subpopulation is not credited as complete |
| D3 | “How often are the statistics updated?” | “timely” release (p. 2) | IROSS §338 “at regular intervals” | coverage elements 2–3 (time) | pillar 2 | 7.3 | — | with the denominator fixed at 6, D3 cannot exceed D1, so one fast series cannot inflate the score |
| D4 | “To what degree the data can be disaggregated (population type, age, sex, disability, geography)” | “appropriately disaggregated” | IRRS: disaggregation by sex and age (p. 16) | coverage elements 4–5 (geography) | pillar 3 | 7.2 | do-no-harm flag (“confidentiality-protected release”, Background p. 2) | disability and population type required |
| D5 | (implicit: correct interpretation) | indicator 2: “appropriate metadata” | IROSS §338 “detailed accompanying metadata” | openness: metadata | pillar 2 | 7.2, 7.5 | rounding and suppression must be documented | the population definition is checked against the number (undocumented subpopulation) |
| D6 | — (original) | — | IRRS/IROSS concepts (stock vs flow) | — | — | (quality, not a GSBPM 7 sub-process) | rounding bound | detects “stock” vs “cumulative” conflicts and undocumented scope; **original contribution** |
| D7 | “Can users find …” | “official portals and publications; release calendars; APIs” | IROSS §339: share with UNHCR where no platform exists | — | pillar 2 | 7.4 | — | tests the routes a refugee-serving NGO would use |

PARIS21 is relevant to the financing readout (SDG 17.18.3) in the bonus document, not to D1–D7.

## 5. Boundaries with other IncNav dimensions (decision tree)

```
Does the statistic identify an EGRISS population by status (not by citizenship or country of birth)?
├─ no ───────────────────────────────────────► out of scope; whether mainstream statistics can identify status is Data Production
└─ yes
Is there evidence that the statistic is collected or compiled?
├─ no / unknown ─────────────────────────────► Data Production (do not penalise D1 twice; record “not produced” or “unknown”)
└─ yes
   Is it released publicly by a national channel?
   ├─ no ────────────────────────────────────► D1 = 0 for this statistic (Dissemination)            e.g. S3 pending cases: sent to Eurostat, not published nationally
   └─ yes
      Is it machine-readable and complete?      no → D2 partial/0                                   e.g. decisions only in the IGI 2024 evaluation PDF
      Is it findable through official routes?   no → D7                                            e.g. no release calendar for the IGI files on data.gov.ro    
      Is the population/concept stated?         no → D5                                            e.g. the asylum sheet does not say “Ukrainian citizens only”
      Does it reconcile with the reference?     no → D6 (after checking comparability)              e.g. 2024 asylum total +67 vs Eurostat
      Is it used in policy documents?           → Data Use (not Dissemination)                      e.g. 4 of 24 statistical statements cite a source
      Were displaced persons involved?          → Meaningful Participation                          e.g. RLO partnerships (consultation, not influence)
```

**Double counting.** The rule is “one defect, one component”:
- the missing part of the population enters as coverage, that is availability (D1–D4, through the credit rule);
- the missing label enters only D5;
- the defect → component table is in `METHODOLOGY_AUDIT_V2.md` §2.1.

## 6. Limitations of the codebook

- **L1 Missing evidence:** “unknown” and “temporarily inaccessible” are recorded and scored after retries. Unknowns take 0.5, with the bounds 0 and 1 reported: Romania 42.1–55.4.
- **L2 Justified suppression:** a separate code **“protected”** now exists (`assets/js/team4-engine.js`): a breakdown published with cells suppressed under a documented rule counts as “yes”, so protection is never penalised. In the Romania coding no breakdown is partial because of suppression (age is partial because the classes are not standard), so the score does not change; a test in `pages/audit.html` checks the rule.
- **L3 Judgement:** partial codes and D6 tolerances involve judgement; inter-rater reliability for D1–D7 (task E, 6 Dec 2026, one person vs the AI-assisted codes): 71% agreement, κ 0.63; between two blind human coders: task E 71.4% (κ 0.65), task V 55.6% (κ 0.50), task P 56.0% (κ 0.49); every disagreement was adjudicated at source on 8–9 Dec 2026 by two University of Bucharest professors.
- **L4 Three EU countries:** the codebook has been applied fully to Romania, Bulgaria and Poland, all in the EU; outside the EU only portal searches were run, and the 31-country analysis is an automated portal screening.
