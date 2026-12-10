# Dimension card · IncNav Data Dissemination · Statonauts (Team 4)

**Indicator name:** Dissemination of statistics on forcibly displaced and stateless persons: one score from **3 indicators** (I1–I3, 7 components D1–D7), plus a **diagnostic outside the score** (channel C1–C4, language C5).

**Questions it answers** (the Task Outline's three): *Can users find statistics on forcibly displaced persons in an accessible and open format?* → **I1, I2** · *How often are they updated?* → **I3** (D3) · *To what degree can they be disaggregated?* → **I3** (D4).

**What it measures:** how the national statistical system releases 6 core statistics on these populations: S1 asylum applications, S2 first-instance decisions, S3 pending cases (asylum seekers); S4 international protection stock (refugees and subsidiary protection); S5 temporary protection; S6 stateless persons. An operational selection informed by the UN recommendations on refugee (IRRS) and statelessness (IROSS) statistics, not an official list; internally displaced persons (S7) count where they exist, not in Romania. Eurostat and UNHCR are references only.

**Anchor and added value:** ODIN, the Open Data Inventory (openness elements, 0–100, unpublished = 0 everywhere), World Bank SPI pillar 2, GSBPM phase 7 (dissemination), EGRISS (the UN expert group on these statistics), Reg. 862/2007 periodicities; I1 and I2 follow the Background paper's illustrative indicators. **Added for displaced and stateless persons:** coverage measured by EGRISS population group; metadata scored as *correct*, not just present (D5); coherence with Eurostat (D6); a do-no-harm flag on small cells (1–4 persons).

**Data sources:** *in the score:* IGI, the immigration authority (website, PDF reports, press releases), and its open data on data.gov.ro, the national open-data portal; the National Institute of Statistics (INS: the TEMPO database and the 2021 Census); with Eurostat and the UNHCR API as references. *Context only:* ANOFM (employment agency), Ministry of Education; UNHCR's Operational Data Portal, SEIS dashboard and Microdata Library. 333-record public evidence register.

**Collection method:** desk review of each producer's public channels (statistics office, producing agency, open-data portal); every file saved with its URL, date and SHA-256, then coded statistic by statistic in one coding sheet and checked against Eurostat.

**AI use:** an AI assistant proposed the first codes, each with its evidence. Two team members re-coded them blind in the Validation Lab (agreement κ 0.65 on D1–D7, 0.50 on the per-statistic codes, 0.49 on the Bulgaria–Poland codes), and every disagreement was settled at the source on 8 Dec 2026. The score uses only the adjudicated codes. Process chart: `4_REPLICATION`, Figure 1.

**Scoring:** 0–100. Categories are the IncNav non-ranking bands, used as conventions, not calibrated thresholds: very high ≥ 75 and D4 ≥ 25, high 50–74.9, low 25–49.9, very low < 25. One defect counts in one component only; the denominator is always 6, so publishing more never lowers the score; releases are credited by population coverage; unknown = 0.5, with bounds. What each band means, with anchor profiles: `METHODOLOGY_AUDIT_V2` §9.2. **Disaggregation floor:** the mean is compensatory, so a score of 75 or more with D4 < 25 is capped at “high” (open, timely totals with no breakdowns: 83.3, high); the score itself is unchanged.

| Indicator · component | Numerator / denominator | Romania |
|---|---|---|
| **I1 Availability and findability** | mean of D1, D7 | **77.5** |
| D1 Availability | Σ coverage of the national release (a full-population release counts 1; unknown 0.5) / 6 | 75.0 |
| D7 Findability | 5 elements: links, portal, calendar, stable site, stable portal | 80.0 |
| **I2 Open, documented format** | mean of D2, D5, D6 | **39.6** |
| D2 Format and licence | Σ coverage × (structured + open licence) / 2 / 6 | 18.8 |
| D5 Metadata | 6 elements present *and* correct (population, concept, period, producer, date, method) | 66.7 |
| D6 Coherence | S1, S2, S5 × 2024–25 vs Eurostat (≤ 2% = 1, ≤ 5% = 0.5, else 0) | 33.3 |
| **I3 Timeliness and detail** | mean of D3, D4 | **24.4** |
| D3 Timeliness | Σ coverage × (0.5 lag + 0.5 regularity) / 6 (lag 30/45/90 days by periodicity) | 33.7 |
| D4 Disaggregation | Σ coverage × share of sex, age, citizenship, location, disability / 6 | 15.0 |

**Metadata:** one sheet per indicator (definition, population, unit, method, source, validation, period, frequency, disaggregations, uses, comparability, limitations) and a check against the seven selection criteria of UNHCR's *Building indicators* session: `INDICATOR_METADATA.md`.

**Computation:** score = mean of I1–I3. Uncertainty: the score is recomputed 20,000 times with varied weights, thresholds, partial codes and unknowns (Monte Carlo), and Sobol indices split that uncertainty by source. **Limitations:** the two coders agree only moderately (κ 0.49–0.65). About 80% of the score's uncertainty comes from how the three indicators are weighted (Sobol total index 0.81), 12% from the six unknown codes. The six unknown codes (licence of S1 and S6, release lag of S2 and S6, coverage of S1 and S2) move the score within 42.1–55.4. Valid 24 Nov–9 Dec 2026.

**Romania result** (an exploratory test of the method, not an official IncNav assessment): **47.2 out of 100, "low"**; 90% interval 31.3–67.6; 62% of simulations fall below 50 (72%, interval 40.6–54.7, with the three questions weighted about equally). **Confidence:** moderate for the category (below 50 in about three runs out of five), low for the exact value because six codes stay unknown and the two coders agree only moderately.
- **What pulls it down:** decisions only in an annual PDF (its release date and regularity are not confirmed, coded unknown); stateless persons once a year in INS TEMPO (POP105B), with no confirmed release date or licence; the open asylum file does not state whom it covers (in 2025 it held 37 of the 1,185 applications Eurostat counts, 3.1%, Ukrainians only; coded unknown, because the file does not state it); the temporary-protection file counts permits, not the stock.
- **Protection (do no harm):** 34 of the 42 non-zero cells in the IGI asylum sheet (81%, 95% CI 67–90%) are 1–4 persons, unrounded; a flag, not in the score. Any suppression must also be secondary, so a hidden cell cannot be recomputed from the totals.
- **Diagnostic:** national sources 49 vs Eurostat and UNHCR 66 (gap 17 points, 15–41 in sensitivity); UNHCR's Microdata Library holds 16 survey datasets on Romania (2022–2024, licensed access), none from a Romanian public body; none of the 8 nationally published statistics is available in Ukrainian or English.
- **Other countries (same codebook, AI-assisted codes, checked blind by two people and adjudicated):** Bulgaria 55.0, Poland 74.1; Poland − Romania +26.5 (90%: 15.2–39.3); Romania − Bulgaria −7.5 (90%: −17.6 to 5.4): Bulgaria ahead, not firmly.
- **Policy path:** 18 proposals naming who acts, simulated on the real codes: 47.2 → 84.6 (12) → 100 (18).
