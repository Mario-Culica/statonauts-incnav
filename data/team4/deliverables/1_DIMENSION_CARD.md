# Dimension card · IncNav Data Dissemination · Statonauts (Team 4)

**Indicator name:** Dissemination of statistics on forcibly displaced and stateless persons: one score from **3 indicators** (I1–I3, 7 components D1–D7), plus a **diagnostic outside the score** (channel C1–C4, language C5).

**Questions it answers** (the Task Outline's three): *Can users find statistics on forcibly displaced persons in an accessible and open format?* → **I1, I2** · *How often are they updated?* → **I3** (D3) · *To what degree can they be disaggregated?* → **I3** (D4).

**What it measures:** how the national statistical system releases 6 core statistics on these populations: S1 asylum applications, S2 first-instance decisions, S3 pending cases (asylum seekers); S4 international protection stock (refugees and subsidiary protection); S5 temporary protection; S6 stateless persons. An operational selection informed by the UN recommendations on refugee (IRRS) and statelessness (IROSS) statistics, not an official list; internally displaced persons (S7) count where they exist, not in Romania. Eurostat and UNHCR are references only.

**Anchor and added value:** ODIN, the Open Data Inventory (openness elements, 0–100, unpublished = 0 everywhere), World Bank SPI pillar 2, GSBPM phase 7 (dissemination), EGRISS (the UN expert group on these statistics), Reg. 862/2007 periodicities; I1 and I2 follow the Background paper's illustrative indicators. **Added for displaced and stateless persons:** coverage measured by EGRISS population group; metadata scored as *correct*, not just present (D5); coherence with Eurostat (D6); a do-no-harm flag on small cells (1–4 persons).

**Data sources:** *in the score:* IGI, the immigration authority (website, PDF reports, press releases), and its open data on data.gov.ro, the national open-data portal; the National Institute of Statistics (INS: the TEMPO database and the 2021 Census); with Eurostat and the UNHCR API as references. *Context only:* ANOFM (employment agency), Ministry of Education; UNHCR's Operational Data Portal, SEIS dashboard and Microdata Library. 333-record public evidence register.

**Scoring:** 0–100. Categories are the IncNav non-ranking bands, used as conventions, not calibrated thresholds: very high ≥ 75, high 50–74.9, low 25–49.9, very low < 25. One defect counts in one component only; the denominator is always 6, so publishing more never lowers the score; releases are credited by population coverage; unknown = 0.5, with bounds.

| Indicator · component | Numerator / denominator | Romania |
|---|---|---|
| **I1 Availability and findability** | mean of D1, D7 | **76.7** |
| D1 Availability | statistics with any national public release / 6 | 83.3 |
| D7 Findability | 5 elements: links, portal, calendar, stable site, stable portal | 70.0 |
| **I2 Open, documented format** | mean of D2, D5, D6 | **36.8** |
| D2 Format and licence | Σ coverage × (structured + open licence) / 2 / 6 | 18.9 |
| D5 Metadata | 6 elements present *and* correct (population, concept, period, producer, date, method) | 58.3 |
| D6 Coherence | S1, S2, S5 × 2024–25 vs Eurostat (≤ 2% = 1, ≤ 5% = 0.5, else 0) | 33.3 |
| **I3 Timeliness and detail** | mean of D3, D4 | **23.9** |
| D3 Timeliness | Σ coverage × (0.5 lag + 0.5 regularity) / 6 (lag 30/45/90 days by periodicity) | 33.3 |
| D4 Disaggregation | Σ coverage × share of sex, age, citizenship, location, disability / 6 | 14.4 |

**Metadata:** one sheet per indicator (definition, population, unit, method, source, validation, period, frequency, disaggregations, uses, comparability, limitations) and a check against the seven selection criteria of UNHCR's *Building indicators* session: `INDICATOR_METADATA.md`.

**Computation:** score = mean of I1–I3. Uncertainty: the score is recomputed 20,000 times with varied weights, thresholds, partial codes and unknowns (Monte Carlo), and Sobol indices split that uncertainty by source. **Limitations:** codes extracted with AI assistance; one person re-coded blind the 42 D1–D7 codes on 6 Dec 2026 (κ 0.63; AI-assisted codes right on 39 of 42; one error corrected, 42.5 → 45.8); a second person then coded the same tasks blind (agreement between the two people: κ 0.65 on D1–D7, 0.50 on the per-statistic codes; disagreements under adjudication). About 90% of the score's uncertainty comes from how the three indicators are weighted (Sobol total index 0.90), not from the evidence. The two unknown codes (licence and release lag of S6 in INS TEMPO) move the score only within 44.0–47.7. Valid 24 Nov–3 Dec 2026.

**Romania result** (an exploratory test of the method, not an official IncNav assessment): **45.8 out of 100, "low"**; 90% interval 29.8–66.3; 66% of simulations fall below 50. **Confidence:** moderate for the category (below 50 in two runs out of three), low for the exact value until the per-statistic codes are human-checked.
- **What pulls it down:** decisions published once in 8 expected quarters (PDF, ~105 days late); stateless persons once a year in INS TEMPO (POP105B), with no confirmed release date or licence; the open asylum file covers 38.5% of applicants (Ukrainians only, unstated); the temporary-protection file counts permits, not the stock.
- **Protection (do no harm):** 34 of the 42 non-zero cells in the IGI asylum sheet (81%, 95% CI 67–90%) are 1–4 persons, unrounded; a flag, not in the score.
- **Diagnostic:** national sources 49 vs Eurostat and UNHCR 66 (gap 17 points, 15–41 in sensitivity); UNHCR's Microdata Library holds 16 survey datasets on Romania (2022–2024, licensed access), none from a Romanian public body; none of the 8 nationally published statistics is available in Ukrainian or English.
- **Other countries (same codebook, preliminary AI-assisted codes):** Bulgaria 43.0, Poland 68.3; Poland − Romania +22.6 (90%: 10.2–35.9); Romania − Bulgaria +2.8 (90%: −10.3 to 18.6), not distinguishable.
- **Policy path:** 18 proposals naming who acts, simulated on the real codes: 45.8 → 87.0 (12) → 100 (18).
