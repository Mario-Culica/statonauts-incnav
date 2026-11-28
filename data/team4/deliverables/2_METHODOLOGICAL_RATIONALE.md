# Methodological rationale · IncNav Data Dissemination · Statonauts (Team 4)

**Why these indicators fit the dimension.** We propose 3 indicators, each tied to an organisers' text:
- **I1 Availability and findability** (components D1, D7): the first illustrative indicator of the IncNav Background paper, official statistics publicly available, and the Task Outline question “can users find the statistics”.
- **I2 Open, documented format** (D2, D5, D6): the second illustrative indicator, accessible, machine-readable formats with metadata, and the Task Outline question “in an open format”.
- **I3 Timeliness and detail** (D3, D4): the Task Outline questions “how often are they updated” and “how far can they be disaggregated”.

The components inside I1 and I2 go beyond the minimum because the Romania pilot showed it is not enough. A file can be open, monthly and listed on the national portal and still mislead. The IGI asylum file silently covers only Ukrainian citizens (20 of 22 months; McNemar p_Holm = 0.0002). So I2 also checks whether the population, concept and method are stated (D5) and whether the figure can be reconciled with a reference using only published information (D6). I1 also checks whether the producer links to its data and whether the routes are stable (D7).

We first built 7 separate measures; on the mentor's advice we grouped them into 3 indicators so the result is easier to read. Nothing was dropped and no value changed.

**How it builds on existing frameworks and standards.**
- **ODIN:** openness elements, the 0–100 scale and its rule that timeliness cannot exceed availability, which we apply as D3 ≤ D1.
- **World Bank SPI pillar 2 and GSBPM phase 7:** release practices and dissemination outcomes.
- **EGRISS IRRS/IROSS:** the population groups and the breakdowns behind D4. Citizenship is never treated as status.
- **What we add for displaced and stateless persons:** coverage measured on EGRISS groups, a test of whether the definition matches the number, and a do-no-harm flag for cells under 5.

**Boundaries with other dimensions.**
- *Data Production* asks whether people are identified in sources. We ask whether what is produced is released, readable and reachable.
- *Governance* covers mandates.
- *Data Use* starts once a user has the number.
- *Meaningful Participation* is a separate dimension. We touch it only through the language part of the diagnostic (C5) and by sharing results back in Ukrainian.

**Alternatives considered and rejected.**
1. **Portal dataset counts.** Volume is not coverage: Romania has 424 displacement-related datasets on data.europa.eu, yet only 12% reach “good” metadata quality.
2. **Population estimation** (capture–recapture, small-area estimation). It needs microdata, so it belongs to Data Production.
3. **Ukrainian citizenship as a proxy for protection status.** It contradicts EGRISS, and the IGI file shows the harm when the proxy is undocumented.
4. **Expert rating of portals.** We use rule-based coding with evidence attached to each code instead. Judgement remains only in a few partial codes, which the Monte Carlo varies by ±0.25.

**Scoring choices.** Each component is a proportion on 0–100, as in ODIN; each indicator is the mean of its components (I1 58.4, I2 45.2, I3 48.4). The score is the equal-weight mean of the 7 components, the rule fixed before grouping and used in every sensitivity run. The mean of the 3 indicators would be 50.7, which would cross into “high”; we keep the original rule rather than change it after seeing the result.
- **Categories:** the four IncNav categories use fixed cut-offs (25/50/75). We do not claim they are equally hard to reach, so we test them: thresholds ±5, random Dirichlet weights, delay thresholds ±15 days, 20,000 draws.
- **Result:** the profile of the 3 indicators and 7 components is stable, but the overall category is not. Romania sits on the low/high boundary at 49.8 (90% interval 39.7–58.8). That is why we report the profile with the score.
- **Partial credit:** 0.5, used only where the evidence shows partial coverage.
- **D6 tolerance:** 2% for “coherent” and 5% for a “minor gap”, wider than the rounding error.

**What we do not claim.**
- This is not an official assessment of Romania.
- We do not say the temporary-protection series is wrong, only that its two official definitions contradict each other.
- Convergent validity is not shown: no external measure of dissemination for these populations exists. Our score is unrelated to SPI (ρ = −0.07), which suggests it captures something general capacity indices do not.

*Full detail: `2b_METHODOLOGICAL_RATIONALE_EXTENDED.md`.*
