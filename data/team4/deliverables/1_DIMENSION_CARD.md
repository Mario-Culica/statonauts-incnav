# Dimension card · IncNav Data Dissemination · Statonauts (Team 4)

**Indicator name:** Dissemination of statistics on forcibly displaced and stateless persons. **One score, from 3 indicators:** I1 Availability and findability, I2 Open, documented format, I3 Timeliness and detail, with 7 components (D1–D7). **One diagnostic** outside the score shows where gaps come from: channel (C1–C4, national vs international) and language (C5).

**Question it answers:** Can a user in the country find the official statistics on these populations, open and reuse them, get them on time, at the needed detail, and read them correctly?

**What it measures:** how the national statistical system releases 6 core statistics (an operational selection informed by IRRS and IROSS, not an official EGRISS list): asylum applications, first-instance decisions, pending cases, international protection stock, temporary protection, stateless persons. National channels: statistics office, producing agency, open-data portal; Eurostat and UNHCR are the reference. IDPs (S7) count where they exist; not in Romania.

**Anchor and added value:** ODIN (openness elements, 0–100 scale, unpublished = 0 everywhere), SPI pillar 2, GSBPM phase 7, EGRISS IRRS/IROSS, required periodicities (Reg. 862/2007, 2020/851). It adds coverage by EGRISS groups, a check that metadata are *correct*, not just present (D5), and a do-no-harm flag on small cells. I1 and I2 follow the Background paper's illustrative indicators; I3 answers the Task Outline's “how often” and “how detailed”.

**Data sources:** INS Tempo, the 2021 Census, IGI and data.gov.ro, ANOFM, Ministry of Education, Eurostat, UNHCR API; public only, 333-record evidence register.

**Scoring (methodology v2.2, 1 Dec 2026; v1 49.8, v2 45.7, v2.1 43.7 kept):** one defect is scored in one component only. The denominator is the 6 statistics, so publishing more never lowers the score. Each release is credited by the share of the population it covers. Unknown ≠ 0: it takes 0.5, with bounds reported. Dimension score = mean of the 3 indicators. Categories: very high ≥75, high 50–74.9, low 25–49.9, very low <25.

| Indicator · component | Numerator / denominator | Romania |
|---|---|---|
| **I1 Availability and findability** | mean of D1, D7 | **58.4** |
| D1 Availability | statistics with any national public release / 6 | 66.7 |
| D7 Findability | 5 elements: links, portal, calendar, stable site, stable portal (institution-neutral) | 50.0 |
| **I2 Open, documented format** | mean of D2, D5, D6 | **36.8** |
| D2 Format and licence | Σ coverage × (structured + open licence) / 2 / 6 | 18.9 |
| D5 Metadata | 6 elements, each present *and* correct: population, concept, period, producer, date, method | 58.3 |
| D6 Coherence | 6 fixed core slots, S1, S2, S5 × 2024–25, vs Eurostat (≤2% = 1, ≤5% = 0.5; unpublished or not comparable = 0) | 33.3 |
| **I3 Timeliness and detail** | mean of D3, D4 | **11.4** |
| D3 Timeliness | Σ coverage × (0.5 lag + 0.5 regularity), lag thresholds by periodicity (30/45/90 days) / 6 | 12.5 |
| D4 Disaggregation | Σ coverage × share of applicable breakdowns (sex, age, citizenship, location, disability) / 6, plus a contextual small-cell risk flag | 10.3 + flag |

**Limitations:** v2 per-statistic codes were AI-assisted extractions from archived files; two-coder human checking is prepared, not done. INS census licence unverified (bounds 35.1–36.0). Valid at 24 Nov–1 Dec 2026. Detail: `METHODOLOGY_AUDIT_V2.md`.

**Romania result (exploratory test of the method, not an official IncNav assessment or ranking): 35.5 out of 100, “low”** (90% interval 19.2–51.4; high or above in 7% of 20,000 simulations). **Confidence: medium.**

- **What pulls it down:** decisions are published once in 8 required quarters, as a PDF about 105 days after the year. Stateless persons appear only in the 2021 census. The structured asylum file covers 38.5% of applicants; the temporary-protection file counts permits, not the stock.
- **Key evidence:** the open asylum file covers Ukrainians only, unstated; temporary protection is “cumulative” at IGI, a “stock” at Eurostat; stateless 61 (census) vs 297 (INS to Eurostat).
- **Diagnostic:** channel 48 national vs 66 international; 0 of 7 nationally published statistics (of 13 in the diagnostic) in Ukrainian or English.
- **Transferability test (preliminary, AI-assisted):** Bulgaria 43.0, Poland 68.3; Poland is above both, Romania and Bulgaria are not ranked (difference −7.5, 90%: −14.8 to 3.0).
- **Policy path:** 18 proposals, each naming who acts: 35.5 → 86.3 (12) → 92.7 (14) → 100 (18).
