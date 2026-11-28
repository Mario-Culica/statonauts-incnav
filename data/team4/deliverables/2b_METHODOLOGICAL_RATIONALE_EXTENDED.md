# Methodological rationale, extended version: IncNav · Data Dissemination (Statonauts, Team 4)

*The one-page rationale required by the Task Outline is `2_METHODOLOGICAL_RATIONALE.md`. This version keeps the full detail.*

## Why these indicators

The Task Outline asks three questions for this dimension:
1. Can users find the statistics in an open format?
2. How often are they updated?
3. How far can they be disaggregated?

We answer them with 3 indicators, each built from measurable components:
- **I1 Availability and findability** (D1, D7): the first illustrative indicator of the IncNav Background paper and question 1 (can users find them);
- **I2 Open, documented format** (D2, D5, D6): the second illustrative indicator and question 1 (in an open format);
- **I3 Timeliness and detail** (D3, D4): questions 2 and 3.

We first built 7 separate measures; we grouped them into 3 indicators so the result is easier to read. Nothing was dropped and no value changed.

The Romania pilot showed that this is not enough. Statistics can be found, opened and up to date and still lead a user to a wrong number. The national open-data file on asylum applications is the case in point. It is structured, published monthly under an open licence, and listed on the national portal. Yet it silently covers only Ukrainian citizens: 20 of 22 months match that subpopulation (McNemar exact p_Holm = 0.0002), and read as a total it undercounts 2025 by 97%.

Dissemination for displaced populations is therefore also about whether the published number can be **read correctly**. That is why the indicators carry three more components:
- **D5 Metadata & clarity** (in I2): is the population, concept and method stated?
- **D6 Coherence** (in I2): can the figure be reconciled with a reference source using only published information?
- **D7 Findability & access** (in I1): does the producer link to its data, and are the routes stable?

## How the set builds on existing frameworks

| Framework | What we reuse | What IncNav adds |
|---|---|---|
| **ODIN** | Openness elements (machine-readable, licence, metadata, download options) and coverage elements; the 0–100 scale | Coverage defined by EGRISS population groups instead of generic sectors; a test of whether the published definition matches the figure (D5, D6) |
| **World Bank SPI, pillar 2 (data services)** | Release practices: calendars, data portals, timeliness | Applied to the producer of displacement statistics, which is often a ministry or agency rather than the national statistics office |
| **GSBPM v5.1, phase 7 (Disseminate)** | Sub-processes 7.1–7.5: update output systems, produce and release products, promote, manage user support | Used as a conceptual frame, not a one-to-one mapping: 7 components do not map onto 5 sub-processes. D1, D2 and D3 relate mainly to 7.2–7.3 (produce and release), D5 to 7.2, D7 to 7.4 (promote); D4 and D6 have no single GSBPM counterpart. GSBPM describes the process; we measure its result for one population |
| **EGRISS IRRS / IROSS** | Population categories (asylum-seekers, refugees, temporary protection, stateless persons) and recommended breakdowns | The core-statistics list (S1–S7) and the dimensions behind D4. Disability is added because the Task Outline names it explicitly |
| **data.europa.eu Metadata Quality Assessment (MQA)** | An official, automated metadata-quality score for every dataset on European national portals | A cross-country, zero-cost proxy for D5, used in our 31-country scalability test |
| **Statistical Disclosure Control** | Threshold rule (cells under 5) | A do-no-harm flag next to D4, so more breakdowns are never scored as better when they expose small groups |

## Boundaries with other IncNav dimensions

- **Data Production** asks whether displaced persons are *identified* in sources. We start from whatever is produced and ask whether it is *released, readable and reachable*. If a statistic exists but is never released, it is a gap here. If it is never collected, it is a gap in Production.
- **Governance** covers laws and mandates. The fact that INS has no legal mandate for these statistics belongs to Governance. D7 only records the observable consequence: INS publishes none.
- **Data Use** begins once a user has the number. Our D6 tests whether the number is coherent. Whether anyone uses it is Data Use (see the bonus extension).

## Evidence of validity

- **Content validity.** Each of the 3 indicators maps to a Task Outline question or a Background paper illustrative indicator. GSBPM phase 7 is a conceptual frame, not a one-to-one map. The 6 core statistics are an **operational selection** by Statonauts, informed by the stock and flow statistics recommended in IRRS and IROSS; EGRISS does not publish an official exhaustive “core” list for dissemination.
- **Criterion check (Romania).** The indicators flagged problems that we then confirmed independently: the Ukrainian-only sheet (H1, plus IGI's own report), the coherence gaps (H4), and the low metadata quality (confirmed by the official MQA score).
- **Discriminant check (30 countries).** Our score is unrelated to the World Bank SPI data-services pillar (ρ = −0.07, CI −0.42 to 0.32), and SPI barely varies across Europe. So IncNav captures something general capacity indices do not.
- **What is not yet shown.** Convergent validity against an external measure of dissemination for displaced populations; none exists yet.

## Alternatives we considered and rejected

1. **A single composite score.** Rejected as the headline result. The Monte Carlo puts Romania on the low/high boundary (49.8; P(high or above) = 0.50, 90% interval 39.7–58.8, with D3 capped at D1 as in ODIN). Without the cap, one indicator, D3, would drive the score (Spearman ρ = 0.72), although its improvement is not statistically supported (Mann–Whitney p = 0.27). A profile of 3 indicators with 7 components is more honest and easier to act on.
2. **Counting datasets on the portal.** Rejected because volume is not coverage. Romania has the second-largest number of displacement datasets among 31 European countries (424 on data.europa.eu), yet 38% are operational (transit centres, payments), its statistics office publishes none, and only 12% reach the “good” metadata-quality level. Across countries, volume and coverage are correlated (Spearman ρ = 0.83), but volume alone hides these gaps.
3. **Population estimation methods** (capture–recapture, small-area estimation). These need microdata or overlapping registers. They belong to Data Production and cannot be done with public evidence alone.
4. **Using Ukrainian citizenship as a proxy for protection status.** Rejected, because it contradicts EGRISS concepts. Our H1 result shows the harm this proxy causes when it is left undocumented.
5. **Expert rating of portals.** Rejected for D1, D2 and D5–D7 in favour of rule-based coding, with the evidence attached to each code. Judgement remains only in a few partial codes, and the Monte Carlo varies each of them by ±0.25.

## Scoring choices

- **Aggregation.** Each indicator is the mean of its components; the score is the equal-weight mean of the 7 components, the rule fixed before grouping and used in every sensitivity run. The mean of the 3 indicators would be 50.7 (“high”); we do not change the rule after seeing the result.
- **Scale and categories.** Each component is a proportion on 0–100, following ODIN. The four IncNav categories use fixed quartile cut-offs (25/50/75). These carry no claim that the categories are equally hard to reach, so we test them: thresholds moved by ±5 and weights drawn at random do not change the profile, only the overall category.
- **Partial credit.** A partial code (0.5) is used only where the evidence shows the condition is met for part of the population or with a non-standard classification, never as a default.
- **D6 tolerance.** 2% for coherent and 5% for a minor gap. These are wider than the rounding error, which is at most ±24 cases a year for asylum applications (integer values rounded to the nearest 5; ±30 under the continuous approximation).

## What we do not claim

- This is not an official assessment of Romania.
- We do not claim the temporary-protection series is wrong. We show that the official definitions of the same figure contradict each other, and that a 9.8% gap in 2024 is unexplained.
- Double-coding is part of the method, and it matters. Second coding of the Data Use sample showed that the automated attribution rule counted “Responsabil: MAI prin IGI” as a source (κ = 0), so the earlier Data Use result (56% → 8%) was withdrawn.
