# Methodological rationale · IncNav Data Dissemination · Statonauts (Team 4)

**Why these indicators fit the dimension.** The Background paper (p. 2) defines Data Dissemination as the “timely, accessible, documented, appropriately disaggregated and confidentiality-protected release” of statistics. Each word maps to a component: *timely* → D3; *accessible* → D1, D2, D7; *documented* → D5; *disaggregated* → D4; *confidentiality-protected* → the do-no-harm flag. D6 (coherence) is our addition. The components form 3 indicators, each tied to an organisers' text:
- **I1 Availability and findability** (D1, D7): the Background paper's first illustrative indicator and the Task Outline question “can users find the statistics”.
- **I2 Open, documented format** (D2, D5, D6): the second illustrative indicator and “in an accessible and open format”.
- **I3 Timeliness and detail** (D3, D4): “how often are the statistics updated” and “to what degree can they be disaggregated”.

D5 and D6 come from the standards, not from the pilot: the Background paper asks for *documented* release, and IROSS §338 asks for publication online with detailed metadata at regular intervals. The pilot shows why: the IGI open asylum file is structured, monthly and openly licensed, yet silently covers only Ukrainian citizens (20 of 22 months; McNemar p_Holm = 0.0003). D5 scores metadata as *correct*, not just present; D6 checks the figure against Eurostat for the same concept.

**Four scoring rules, and why.**
1. **One defect, one component:** format and licence in D2, lateness in D3, breakdowns in D4, a wrong label in D5, a differing figure in D6, findability in D7.
2. **A fixed denominator of 6 statistics, unpublished = 0 on every element** (ODIN's hierarchy). A denominator of published statistics only is not monotone: one more weak release can lower the score (tested: Bulgaria 53.7 → 51.2).
3. **Coverage:** a release is credited by the share of the population it covers, so a file for 38.5% of applicants counts as 38.5% of a release.
4. **Timeliness by periodicity:** lag thresholds of 30, 45 and 90 days for monthly, quarterly and annual statistics (Reg. 862/2007, amended by 2020/851).

**How it builds on existing frameworks.** **ODIN:** openness elements, the 0–100 scale, the coverage hierarchy. **World Bank SPI pillar 2** and **GSBPM phase 7:** release practices and outcomes. **EGRISS:** IRRS and IROSS give the populations and breakdowns; IRIS adds IDPs (S7) only where a country has them. Citizenship is never treated as status. **PARIS21** (financing) is used in the bonus. **What we add:** coverage by EGRISS group, metadata tested for correctness, coherence with the reference, and a do-no-harm flag.

**Checked against UNHCR's seven selection criteria** (*Building indicators*, 27 Nov 2026): conceptually relevant, clear and measurable, methodologically sound, feasible, comparable and disaggregable, sustainable and do no harm, useful. Each answer, with its evidence, and a full metadata sheet per indicator are in `INDICATOR_METADATA.md`.

**Protection as a flag, not a score.** More data cannot compensate for an identification risk, so small cells (1–4 persons) are reported beside D4 and never added. The score alone does not see the risk (in our adversarial test, publishing more small cells adds up to +5 through D4), which is why the flag is shown beside every score. Justified suppression or rounding is never penalised.

**Boundaries with other dimensions.** *Data Production* asks whether people are identified in sources; we ask whether what is produced is released, readable and reachable. D1 counts unpublished statistics as gaps only where they are produced: in Romania S3 and S4 reach Eurostat from IGI but are not published nationally, so the gap is one of dissemination. A statistic is in scope only if it identifies these persons by status: mainstream tables broken down by citizenship or country of birth do not (in Romania, none of 418 sustainable-development tables counts them), and that gap belongs to Production. *Governance* covers mandates; *Financing* the resources; *Data Use* starts once a user has the number; *Meaningful Participation* is touched only by the language diagnostic (C5).

**Alternatives considered and rejected.**
1. **Portal dataset counts:** volume is not coverage (424 Romanian datasets on data.europa.eu, 12% with “good” metadata).
2. **Population estimation** (capture–recapture, small-area): needs microdata, so it belongs to Data Production.
3. **Ukrainian citizenship as a proxy for status:** contradicts EGRISS; the IGI file shows the harm.
4. **Expert rating of portals:** replaced by rule-based coding with evidence for each code.
5. **Search-rank metrics (MRR, Recall@k):** not reproducible across time, place and user; kept as a diagnostic.

**Aggregation and categories.** The score is the mean of the 3 indicators, so an indicator's weight does not depend on how many components it has. Weights drive about 90% of the uncertainty (Sobol), so we tested other rules: geometric mean 29.0, Mazziotta–Pareto 25.1; Romania stays “low”. The arithmetic mean is the most favourable to Romania and is kept for transparency. It is compensatory (one severe defect alone still leaves 83–89 in synthetic tests), so the non-compensatory IncNav-X measure U is reported beside it. The 25/50/75 bands are IncNav conventions, so we report P(score ≥ 50) directly: 0.07 for Romania (35.5; 90% interval 19.2–51.4).

**What we do not claim.** This is not an official IncNav assessment. We do not say the temporary-protection series is wrong, only that its two official definitions contradict each other. Convergent validity is not shown: no external measure of dissemination for these populations exists, and the SPI check is inconclusive (ρ = −0.07, n = 30).
