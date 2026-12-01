# Methodological rationale · IncNav Data Dissemination · Statonauts (Team 4)

**Why these indicators fit the dimension.** We propose 3 indicators, each tied to an organisers' text:
- **I1 Availability and findability** (components D1, D7): the first illustrative indicator of the IncNav Background paper, official statistics publicly available, and the Task Outline question “can users find the statistics”.
- **I2 Open, documented format** (D2, D5, D6): the second illustrative indicator, accessible, machine-readable formats with metadata, and the Task Outline question “in an open format”.
- **I3 Timeliness and detail** (D3, D4): the Task Outline questions “how often are they updated” and “how far can they be disaggregated”.

The components inside I1 and I2 go beyond the minimum because the Romania pilot showed it is not enough. A file can be open, monthly and listed on the national portal and still mislead. The IGI asylum file silently covers only Ukrainian citizens (20 of 22 months; McNemar p_Holm = 0.0003). So I2 also checks whether the population, concept and method are stated (D5) and whether the figure can be reconciled with a reference using only published information (D6). I1 also checks whether the producer links to its data and whether the routes are stable (D7).

**Methodology v2 (final audit, 30 Nov 2026).** One defect is scored in one component only. Licence moves from D5 to D2, completeness leaves D2, and concept conflicts leave D6 because D5 already scores them. D3 and D4 are measured per statistic. D7 drops “the NSO publishes”. v1 (49.8) is kept as the baseline. Detail: `2b_…EXTENDED.md`, `METHODOLOGY_AUDIT_V2.md`.

**How it builds on existing frameworks and standards.**
- **ODIN:** openness elements (machine-readable, licence), the 0–100 scale, and an unpublished statistic scores 0 on every element.
- **World Bank SPI pillar 2 and GSBPM phase 7:** release practices and dissemination outcomes. **PARIS21** (Statistical Capacity Monitor) bears on financing (SDG 17.18.3), so we use it in the bonus, not in D1–D7.
- **EGRISS IRRS/IROSS:** the population groups and the breakdowns behind D4. Citizenship is never treated as status.
- **What we add:** coverage on EGRISS groups, a test that the definition matches the number, a do-no-harm flag for cells under 5.

**Boundaries with other dimensions.** *Data Production* asks whether people are identified in sources; we ask whether what is produced is released, readable and reachable. *Governance* covers mandates, *Data Use* starts once a user has the number, and *Meaningful Participation* is separate: we touch it only through the language diagnostic (C5) and by sharing results back in Ukrainian.

**Alternatives considered and rejected.**
1. **Portal dataset counts:** volume is not coverage (424 Romanian datasets on data.europa.eu, 12% with “good” metadata).
2. **Population estimation** (capture–recapture, small-area): needs microdata, so it belongs to Data Production.
3. **Ukrainian citizenship as a proxy for status:** contradicts EGRISS; the IGI file shows the harm.
4. **Expert rating of portals:** replaced by rule-based coding with evidence per code.
5. **Search-rank metrics (MRR, Recall@k):** not reproducible (results vary by time, place and user).

**Scoring choices.** The score is the mean of the 3 indicators (I1 58.4, I2 36.8, I3 11.4), so weights do not depend on how many components an indicator has. The denominator stays 6, not “published statistics”: that alternative lets a new, minimal publication *lower* the score (tested on real data: Bulgaria 53.7 → 51.2).
- **Categories:** fixed cut-offs (25/50/75), tested with Dirichlet weights, thresholds ±5 and partial codes 0.25–0.75 (20,000 draws).
- **Result:** Romania 35.5, “low” (90% interval 19.2–51.4; methodology v2.2, v1 49.8 kept); unknowns = 0.5, bounds 35.1–36.0. Each release is credited by the share of the population it covers. D6 uses 6 fixed same-concept slots; the 13-check audit stays a diagnostic.

**Transferability.** The same rules give Bulgaria 43.0 and Poland 68.3 (preliminary, AI-assisted): a test of the method, not a ranking.

**What we do not claim.**
- This is not an official IncNav assessment of Romania.
- We do not say the temporary-protection series is wrong, only that its two official definitions contradict each other.
- Convergent validity is not shown: no external measure of dissemination for these populations exists. The SPI check is inconclusive (ρ = −0.07, n = 30, restricted range).

