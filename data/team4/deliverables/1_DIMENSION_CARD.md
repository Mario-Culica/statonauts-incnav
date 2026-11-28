# Dimension card · IncNav Data Dissemination · Statonauts (Team 4)

**Indicator name:** Dissemination of statistics on forcibly displaced and stateless persons. **One score, from 3 indicators:** I1 Availability and findability, I2 Open, documented format, I3 Timeliness and detail, with 7 components (D1–D7) inside them. **One diagnostic**, outside the score, explains where gaps come from: channel (C1–C4, national vs international) and language (C5).

**Question it answers:** Can a user in the country find the official statistics on these populations, open them in an open format, get them on time, at the needed level of detail, and read them correctly?

**What it measures:** how the national statistical system itself releases 6 core statistics that apply to Romania (an operational selection informed by IRRS and IROSS, not an official EGRISS list): asylum applications, first-instance decisions, pending cases, refugees and international protection (stock), temporary protection, and stateless persons. National channels are the statistics office, the producing agency and the open-data portal. Eurostat and UNHCR are the reference. IDP statistics (IRIS) are out of scope for this pilot; internal displacement would need a separate module.

**Anchor and added value:** builds on ODIN (openness elements, 0–100 scale, timeliness capped at availability), SPI pillar 2, GSBPM phase 7 and EGRISS IRRS/IROSS. It adds three things: coverage defined by EGRISS population groups; a check that the published definition matches the published number (D5, D6, both in I2); and a do-no-harm flag on small cells. I1 and I2 follow the two illustrative indicators of the Background paper; I3 answers the Task Outline's “how often” and “how detailed”.

**Data sources:** INS Tempo and the 2021 Census, the IGI site and its files on data.gov.ro, the ANOFM and Ministry of Education reports, Eurostat and the UNHCR API. Public sources only, logged in a 333-record evidence register.

**Scoring:** each component is 0–100; each indicator is the mean of its components; the dimension score is the equal-weight mean of the 7 components, a rule fixed before grouping (the mean of the 3 indicators would be 50.7). Categories: very high ≥75, high 50–74.9, low 25–49.9, very low <25.

**Computation method:**

| Indicator · component | Numerator / denominator | Romania |
|---|---|---|
| **I1 Availability and findability** | mean of D1, D7 | **58.4** |
| D1 Availability | core statistics with a national release / 6 | 66.7 |
| D7 Findability | 6 elements: links, portal, statistics office, calendar, stable access | 50 |
| **I2 Open, documented format** | mean of D2, D5, D6 | **45.2** |
| D2 Open format | format points (full 1, partial 0.5) / 6 | 25 |
| D5 Metadata | 7 elements: population, concept, period, producer, date, licence, method | 64.3 |
| D6 Coherence | 13 cross-checks with the reference (≤2% = 1, 2–5% = 0.5) | 46.2 |
| **I3 Timeliness and detail** | mean of D3, D4 | **48.4** |
| D3 Timeliness | 0.5 × delay + 0.5 × regularity, **capped at D1** | 66.7 |
| D4 Disaggregation | sex, age, citizenship, location, disability / 5, plus a flag for cells under 5 | 30 + flag |

**Limitations:** the national coding relies on judgement in a few partial codes. Human recoding is ready but not yet done; the second pass so far was AI-assisted. Results are valid at the extraction date (24–26 Nov 2026); Eurostat revises monthly figures. Only published data are seen.

**Romania result: 49.8 out of 100, “low”, on the threshold with “high”** (90% interval 39.7–58.8; high or above in 50% of 20,000 simulations). **Confidence: medium.**

- **Diagnostic, channel:** 48 national vs 66 international (gap 18; sensitivity 17–41 points).
- **Reason, from the 2025 National Statistical Programme:** the IGI work aims at “transmission to Eurostat” and provides only a press release for the national public.
- **Key evidence:** the open-data asylum file covers Ukrainians only without saying so (2025 undercounted by 97%); the same temporary-protection figure is “cumulative” at IGI and a “stock” at Eurostat; stateless persons are 61 in the census and 297 in what INS sends to Eurostat.
- **Diagnostic, language (C5):** 0 of 7 national statistics are available in Ukrainian or English.
- **Policy path:** publishing only what already exists lifts the score from 49.8 to 88.8; county and all-citizenship tables from existing registers reach 97.1; a disability breakdown completes it to 100 (eight proposals, each with who acts and what decision it enables).

*Full detail: `1b_DIMENSION_CARD_EXTENDED.md`.*
