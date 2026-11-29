# Indicator codebook · IncNav Data Dissemination · Statonauts

Version 28.11.2026. Written so that two analysts can code a country independently. The blank coding sheet is `recodare/fisa_recodare_D1-D7.csv`; the blind coding interface is `validare/` (Human Validation Lab, task E). Romania values come from `data/team4/analysis/out/results.json` and `team4-engine.js` (identical, checked by `audit.html`).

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

## 2. Measurement specification per component

All components are proportions on 0–100. Partial codes are 0.5. “Unknown” and “temporarily inaccessible” are recorded separately in the coding sheet; in the current scoring they are treated as 0 after a retry (see §5, limitation L1).

| | Definition | Numerator | Denominator | Applicability | Reference period | Coding rule | Formula | Romania (worked) |
|---|---|---|---|---|---|---|---|---|
| **D1** Availability | share of applicable core statistics released by a national channel in any format | statistics with best national level ≥ 1 | applicable core statistics (6) | S7 n/a | latest release within the reference window (monthly series: last 24 months; annual: last 2 years; census: last census) | level per statistic × channel: 0 not published; 1 PDF or web text; 2 structured but partial; 3 structured and complete; best national level kept (rule R2: counted once) | 100 × #(best ≥ 1) / n | 4 / 6 → **66.7** |
| **D2** Open format | machine-readable and complete | Σ weights (best level 3 → 1; 2 → 0.5; 0–1 → 0) | 6 | as D1 | as D1 | a structured file covering only a subpopulation is 2 (partial) | 100 × Σ / n | (1 + 0.5 + 0.5) = 1.5 / 6 → **25** |
| **D3** Timeliness and regularity | how fast and how regularly structured national series appear | 0.5 × delay score + 0.5 × regularity | — | computed only if at least one structured series exists | last 12 months (delay), last 24 months (regularity) | delay score: ≤ 30 days 1; ≤ 60 ⅔; ≤ 90 ⅓; > 90 0 (median delay); regularity = periods published / expected | 100 × (…) then **capped at D1** | median 14 days → 1; 24/24 → 1; 100 → capped **66.7** |
| **D4** Disaggregation | breakdowns available in national structured data | sex, age (standard classes), citizenship, subnational location, disability: yes 1, partial 0.5, no 0 | 5 | breakdown applicable to the population | as D1 | plus a separate do-no-harm flag if non-zero cells under 5 are published unprotected | 100 × Σ / 5 | 1 + 0.5 + 0 + 0 + 0 → **30** (+ flag) |
| **D5** Metadata | can a user read the figure correctly | population covered; concept (flow/stock) and unit; reference period; producer; release date; licence; method/contact | 7 | — | as D1 | partial if stated but incomplete or ambiguous; a stated but wrong definition is “no” | 100 × Σ / 7 | 0 + 0.5 + 1 + 1 + 1 + 1 + 0 = 4.5 → **64.3** |
| **D6** Coherence | can national figures be reconciled with the reference using published information | points per cross-check: within 2% 1; 2–5% 0.5; undocumented definition 0.25; concept conflict or > 5% unexplained 0 | cross-checks (13) | concepts aligned first; non-comparable pairs are not scored as errors | the year of each figure | integer rounding to 5 can explain at most ±24 a year (deterministic bound) | 100 × Σ / 13 | 6 / 13 → **46.2** |
| **D7** Findability and access | can a user find and open the data through official routes | producer page links to datasets; portal listing; NSO publishes; release calendar; stable site access; stable portal access | 6 | — | repeated checks during collection | intermittent 502 errors → partial; one failed attempt alone is never coded 0 | 100 × Σ / 6 | 0 + 1 + 0.5 + 0 + 0.5 + 1 = 3 → **50** |

**Indicators (reading layer):** I1 = mean(D1, D7) = 58.4 · I2 = mean(D2, D5, D6) = 45.2 · I3 = mean(D3, D4) = 48.4.
**Score:** equal-weight mean of the 7 components = **49.8** (the rule fixed before grouping; the mean of the 3 indicators would be 50.7).
**Categories (IncNav):** very low < 25 · low 25–49.9 · high 50–74.9 · very high ≥ 75.

## 3. Why each choice was made

Classification: **S** internationally established standard · **C** convention in the literature or practice · **O** operational assumption · **J** expert judgement · **E** empirically calibrated. No threshold below is empirically calibrated.

| Choice | Value | Class | Source or reason | What happens if it changes |
|---|---|---|---|---|
| Scale | 0–100 | C | ODIN and SPI report 0–100 | none (linear rescaling) |
| Categories | 25 / 50 / 75 | O | IncNav proposes four levels; equal-width cut-offs are a convention, not a validated standard | Romania sits on 50: P(score ≥ 47.5) = 0.67, P(≥ 52.5) = 0.34 (`audit_v2_rezultate.json` A5) |
| Equal weights | 1/7 | C | no published evidence for unequal weights; the ODIN and SPI aggregates are unweighted means | Dirichlet sensitivity: 90% range 39.7–58.9; mean of 3 indicators 50.7; geometric mean 46.9 |
| Partial code | 0.5 | O | midpoint between absent and present; used only with evidence of partial coverage | coding ±0.25 explains about 3% of score variance (A5) |
| Coverage cap | D3 ≤ D1 | S (adapted) | ODIN, SDG 17.18.1 metadata p. 2 and p. 4: elements 2–5 “cannot score higher … than coverage element 1 … to prevent inflated coverage scores based on the publication of just a few indicators”; we apply it to timeliness | without the cap 54.6 (high) |
| Delay thresholds | 30 / 60 / 90 days | O | monthly series: one, two, three reporting periods; not a published standard | ±15 days in sensitivity runs; D3 is capped anyway |
| Window | 24 months (regularity), 12 months (delay) | O | two full annual cycles; recent behaviour | per-release delay score 97.2 instead of 100 (audit D3 variants) |
| Coherence tolerance | 2% / 5% | J | wider than the rounding error for annual totals (≤ ±24 on ≥ 1,000) | 2024 asylum (+2.8%) moves between 0.5 and 0 |
| Small-cell screening | non-zero cells < 5 | C | common screening rule in disclosure control; not a universal disclosure threshold | it is a flag, not part of the score |
| Dirichlet concentration | α = 1 | C | uniform over weight vectors; α = 0.5, 2, 5, 20 also reported | SD of the score 7.6 (α = 0.5) to 1.4 (α = 20); mean unchanged |
| Category confidence | none | — | the project uses **no** confidence threshold: it reports P(score ≥ 50) directly (Romania 0.50) and calls the category “on the threshold” | a fixed threshold such as 0.8 would only change the label; it is not used |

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

- **L1 Missing evidence:** “unknown” and “temporarily inaccessible” are recorded and scored after retries. **Bounds are now computed** (`audit.html`, block `Limite_L1`): each element coded partial only because access failed is set to “no” (lower) and “yes” (upper). Romania (IGI site, intermittent 502 errors): **48.7 – 49.8 – 51.0**; Bulgaria pilot (portal 403): 52.2 – 53.4 – 54.6. The headline score is unchanged; the upper bound crossing 50 confirms that Romania sits on the low/high threshold.
- **L2 Justified suppression:** a separate code **“protected”** now exists (`team4-engine.js`): a breakdown published with cells suppressed under a documented rule counts as “yes”, so protection is never penalised. In the Romania coding no breakdown is partial because of suppression (age is partial because the classes are not standard), so the score does not change; a test in `audit.html` checks the rule.
- **L3 Judgement:** partial codes and D6 tolerances involve judgement; inter-rater reliability is pending (Human Validation Lab, task E).
- **L4 One country:** the codebook has been applied fully to Romania only; the 31-country analysis is an automated portal screening.
