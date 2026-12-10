# Statonauts – IncNav Data Dissemination

> **Historical record (earlier full document, written for methodology v1, 24–28 Nov 2026).** Its figures (49.8 and its components) are the v1 baseline. The current headline is methodology v2.2: Romania 47.2 (90% interval 31.3–67.6), Bulgaria 55.0, Poland 74.1; see `METHODOLOGY_AUDIT_V2.md`. The current documents are in `data/team4/deliverables/`.

Nov 24, 2026 · Team Statonauts

## 1. Dimension card

Romania scores **49.8/100 (low, on the threshold with high)** on the Data Dissemination dimension for reference year 2026 (90% sensitivity range 39.7–58.8). This is the single dimension score, and it comes from **3 indicators**: I1 Availability and findability (58.4), I2 Open, documented format (45.2), I3 Timeliness and detail (48.4), with 7 components D1–D7. **Why it is not higher (the diagnostic):** on the same 13 statistics, the channel part (C1–C4) gives 49 for the national channel and 66 for the international channel (Eurostat, UNHCR), a 17-point gap. The data exist, but reach the public mainly through international channels.

| Field | Content |
| --- | --- |
| Indicators | **I1 Availability and findability** (components: D1 Public availability; D7 Findability and access) · **I2 Open, documented format** (D2 Open, machine-readable format; D5 Metadata and clarity; D6 Coherence across sources) · **I3 Timeliness and detail** (D3 Timeliness and regularity; D4 Disaggregation); plus a separate do-no-harm flag. Diagnostic, outside the score: channel (C1–C4) and language (C5). |
| Questions answered | Can users find official statistics on displaced and stateless persons (D1, D7), open them in an open format (D2), get them on time (D3) and at the required level of detail (D4), and read them correctly (D5, D6)? Are they released without identification risk (flag)? |
| What it measures | Dissemination by the national statistical system of 6 core statistics (an operational selection informed by IRRS and IROSS, not an official EGRISS list): S1 asylum applications, S2 first-instance decisions, S3 pending cases, S4 beneficiaries of international protection, S5 temporary protection, S6 stateless persons. National channels are INS (TEMPO and census) and IGI (website and data.gov.ro). Eurostat and UNHCR serve as reference sources. It does not measure whether data are collected (Data Production) or used (Data Use). |
| Anchor and added value | D1 and D2 are the two illustrative indicators in the IncNav background paper. Anchors: ODIN (openness elements, 0–100 scale, majority rule), World Bank SPI pillar 2, GSBPM phase 7, EGRISS IRRS/IROSS, data.europa.eu MQA. Added value: coverage measured on EGRISS populations, a test of whether the published definition matches the published number (D5, D6), the do-no-harm flag, and the channel comparison, which shows where information is lost. |
| Data sources | data.gov.ro (CKAN, 144 IGI datasets), IGI website (PDFs, releases), INS TEMPO (1,939 tables) and the 2021 Census, Eurostat API, UNHCR Refugee Data Finder, data.europa.eu (31 countries), a corpus of 116 documents. The evidence inventory has 333 records with URL, access date and HTTP status. Press articles never count as an official source. |
| Scoring | Each component 0–100: very low under 25, low 25–49.9, high 50–74.9, very high 75 or more (for the dimension score, only with D4 ≥ 25: the disaggregation floor). Each indicator is the mean of its components. Dimension score = equal-weight mean of the 7 components (the rule fixed before grouping; the mean of the 3 indicators would be 50.7), with D3 capped at D1 (ODIN rule: a quality element cannot exceed coverage), stress-tested with 20,000 Monte Carlo draws (Dirichlet weights, thresholds ±5, delay thresholds ±15 days, partial codes ±0.25). |
| Computation | D1 = core statistics with at least one national release / applicable core statistics. D2 = Σ format weights (full 1, partial 0.5) / applicable statistics. D3 = ½ delay score + ½ periods published / expected (last 12/24 months); in the score, D3 ≤ D1. D4 = sex, standard age classes, citizenship, location, disability (yes 1, partial 0.5) / 5. D5 = population, concept, period, producer, date, licence, method / 7. D6 = coherence points / 13 cross-checks. D7 = producer link, portal listing, NSO coverage, release calendar, stable access (×2) / 6. |
| Limitations | Partial codes involve judgement (varied in the Monte Carlo). Eurostat revises monthly figures. The flag sees published tables, not linkage across them. The second coding was AI-assisted; a human coder on a fresh sample is still needed. |
| Romania result (2026) | **49.8 (low, on the threshold)**, 90% range 39.7–58.8, P(high or above) ≈ 0.50; without the ODIN cap on D3 it would be 54.6. Confidence: medium. D1, D3, D5 and D6 rest on hard evidence; D2 and D4 involve coding judgement. Without the cap, D3 would drive the result, yet the timeliness improvement after 2024 is not statistically significant (p = 0.27). |

| Indicator · component | Score | Category |
| --- | --- | --- |
| **I1 Availability and findability** | **66.7** | **high** |
| D1 Public availability | 67 | high |
| D7 Findability and access | 50 | high |
| **I2 Open, documented format** | **45.2** | **low** |
| D2 Open format | 25 | low |
| D5 Metadata and clarity | 64 | high |
| D6 Coherence across sources | 46 | low |
| **I3 Timeliness and detail** | **48.4** | **low** |
| D3 Timeliness and regularity | 66.7 (computed 100, capped at D1) | high |
| D4 Disaggregation | 30 | low (+ do-no-harm flag) |
| **Dimension** | **49.8** | **low, on the threshold** |

## 2. Methodological rationale

We operationalise the indicators UNHCR already proposed and make them comparable across countries and years, adding three elements that existing frameworks lack for these populations.

**Why these indicators.** We propose 3 indicators, each tied to an organisers' text. **I1 Availability and findability** (D1, D7) matches the first illustrative indicator in the background paper (official statistics publicly available) and the task outline question “can users find the statistics”. **I2 Open, documented format** (D2, D5, D6) matches the second illustrative indicator (accessible, machine-readable formats with metadata). **I3 Timeliness and detail** (D3, D4) answers the other two task outline questions: how often statistics are updated and how far they can be disaggregated. Components D5, D6 and D7 check whether a user finds the statistics and reads them correctly: the published definition, coherence with other official sources, findability. Every component has an explicit numerator and denominator. We first built 7 separate measures and grouped them into 3 indicators so the result is easier to read, without changing any value. The channel diagnostic C1–C4 applies the first four questions to both channels.

**A common denominator anchored in EGRISS.** The score (the 3 indicators) uses the core statistics applicable to the country (six for Romania), selected from the stock and flow statistics recommended in IRRS and IROSS. The channel comparison uses a fixed basket of 13 core statistics, which stops a country from being scored only on what it chose to publish. Each item maps to an EGRISS stock or flow statistic (for example, persons admitted for temporary protection, stock and flow, IRRS). EGRISS also sets the dissemination standard: IROSS §338 asks national authorities to publish official statistics online, with detailed metadata, at regular intervals (D1–D3, D5). IROSS §339 treats sharing with UNHCR as the fallback when no national platform exists, which motivates measuring the two channels separately. The IRRS summary asks for disaggregation by sex and age (D4) and for transparent, timely, accessible and confidential dissemination (the do-no-harm flag).

| Framework | What we take | What we add for displaced and stateless populations |
| --- | --- | --- |
| ODIN (SDG 17.18.1) | coverage plus openness; majority rule (7 of 12 months, 3 of 4 quarters); first administrative level; an element cannot exceed coverage | ODIN has no category for refugees, asylum or statelessness and only assesses the NSO website |
| SPI, pillar 2 (data services) | accessibility, timeliness, metadata | the national versus international channel |
| GSBPM, phase 7 (Disseminate) | release, metadata | the do-no-harm gate |
| SDG target 17.18 | disaggregation by migratory status, age, sex, disability, location | D4 on five dimensions; the 19-cell C4 matrix |

**Three methodological choices.** (1) One dimension score, from 3 indicators, with the channel gap as its diagnostic: what a local user finds on national portals versus what an analyst finds at Eurostat explains why components D1, D2 and D4 are low. (2) Protection as a flag, not a score: more data cannot compensate for identification risk, so small cells are reported separately; in the channel index a failing gate caps the value at 74. (3) Quality is capped at coverage, following ODIN, in both measures: in the dimension score D3 cannot exceed D1 (without the cap Romania would score 54.6 instead of 49.8), and in the channel index C2 and C3 cannot exceed C1 (it does not bind now: 49).

**Alternatives considered.** Counting published tables (rewards quantity, not coverage); applying ODIN directly (no EGRISS definitions, no small-cell check); a user survey (valid but not reproducible within the datathon); two dimension scores, national and international (rejected: IncNav assesses the national system; the international channel is a benchmark); the mean of the 3 indicators instead of the 7 components (50.7, “high”; rejected because the rule was fixed before grouping and we do not change the method after seeing the result); unequal weights (tested: the score comes out “high” in about half of the draws, so it sits on the threshold and the channel gap stays at 15–41 points, so equal weights are kept); a geometric mean (46.9, low; reported as sensitivity; with D3 capped, 8 of 13 aggregation variants give “low” and 5 give “high”).

## 3. Romania pilot

The indicators are feasible with public data: all 13 statistics could be coded for Romania and the international channel is computed automatically. Romania sends its data to Eurostat but publishes it in fragments at home. Interactive tool: the site in this repository (`index.html`, Romanian interface).

**The diagnostic, channel part (C1–C4): where the gaps come from.** The diagnostic is not a second dimension score and is not combined with it. C1 feeds D1 (I1), C2 feeds D2 and D5 (I2), C3 feeds D3 and C4 feeds D4 (I3). The second part, language (C5), is described below.

| Channel index | National | International |
| --- | --- | --- |
| C1 Availability | 54 (7 of 13) | 69 (9 of 13) |
| C2 Format and metadata | 52 (3 of 7 machine-readable); 52 in the index | 100; 69 in the index |
| C3 Timeliness | 54; 54 in the index | 69 |
| C4 Disaggregation | 32 (6 of 19 cells) | 58 (11 of 19 cells) |
| Gate | fails (5 of 38 non-zero cells under 5 persons in IGI files) | passes (rounded to 5) |
| Channel index | **49, low** (25–52) | **66, high** (65–67) |

The channel gap is 17 points and stays within 15–41 in every sensitivity scenario.

**Findings.**

- The dimension score is 49.8 (low, on the threshold): IGI releases are fast and regular once found (D3 computed at 100, capped at D1 = 66.7 because only 4 of 6 statistics are published), but weak on open format (D2 = 25), disaggregation (D4 = 30), coherence (D6 = 46) and findability (D7 = 50).
- Only 7 of 13 statistics are officially published nationally, and only 1 as a full machine-readable table with the required detail (temporary protection granted, IGI monthly XLSX); 2 more are machine-readable but measure another concept (the Ukrainian-only asylum sheet, the census). Asylum decisions appear only in the IGI 2024 evaluation (PDF: 724 positive, Eurostat 745) and are absent from the 2025 analysis; the temporary protection stock appears only in the IGI 2025 annual analysis (PDF) and press releases; employment only in an ANOFM PDF; stateless persons only in the 2021 census.
- The monthly IGI “asylum applications” sheet on data.gov.ro counts, in most months, Ukrainian citizens only, and the file never says so. From January 2025 to June 2026 it shows 1–6 applications a month, matching Eurostat’s Ukrainian applications (0–5) while the Eurostat total is 50–150. In September and October 2026 it shows 303 and 201, against 305 and 200 Ukrainian applications at Eurostat. Read as a total, it undercounts by more than 90%.
- The same temporary protection number carries two definitions. The IGI 2025 analysis describes 201,890 as permits issued or reissued since the start of the conflict (cumulative); Eurostat publishes exactly 201,890 as the stock on 31 December 2025.
- Stateless persons have three official numbers with no note linking them: 61 self-declared in the 2021 census, 297 in the data INS sends to Eurostat for 1 January 2022, and 316 at UNHCR for 2021. The census is the only national statistic in the basket published by county.
- Timeliness improved: IGI moved from half-yearly files (2014–2021, median lag 92 days) to weekly (2022–2024) and monthly releases (since August 2024; median lag 15 days in 2026).
- The gate fails: IGI files for August–October 2026 contain 5 non-zero cells under 5 persons out of 38, for example a single asylum seeker aged 15–17 in September. Eurostat rounds to multiples of 5. INS suppresses some census cells (“\*”) but still publishes values of 3 and 4.
- IGI age groups do not match Eurostat’s, and the IGI file for September 2025 is headed “Luna august 2025” (August 2025).

* The IGI definition of the temporary protection figure changed between reports: 162,147 for 2024, 9.8% below the Eurostat stock (179,735), but identical to Eurostat for 2025. Neither report defines it.
* Findability: on data.gov.ro, searching “refugiați” (refugees) returns 482 results and no IGI dataset in the top 50; “apatrizi” (stateless) returns one unrelated result. Only technical terms (“azil”, “protecție temporară”) lead to IGI.
* On the international channel the 31 countries’ channel indices fall within 61–69 (six distinct values), so a comparison with the World Bank SPI is not a meaningful validity test (ρ = 0.45; 0.39 without Iceland). The UNHCR SEIS survey is kept as supplementary evidence for Romania but excluded from the channel index, so all countries are scored the same way.

**Scalability.** The international channel runs automatically for 31 EU and EEA countries and the years 2022–2026. On this channel countries look alike because Eurostat harmonises the data; real differences appear only on the national channel, which is coded once a year with the protocol in section 4. Internally displaced persons (IRIS) do not apply to Romania: UNHCR reports 0 IDPs for every year from 2018 to 2025.

## 4. Replication documentation

Every result can be rebuilt from public APIs with the scripts and rules below, for any country and year. All values were extracted and checked on 24 November 2026; none is simulated or estimated. Where a source publishes nothing we write “not published”, never 0.

**Steps.**

1. Run `cod/scanner.ps1`. It scans the full INS Tempo catalogue (1,939 matrices), all 144 IGI datasets on data.gov.ro and, through `cod/colecteaza_ue.ps1`, 10 Eurostat tables and the UNHCR API for 31 countries. It writes dated CSV snapshots.
2. For the national channel, look up each of the 13 statistics on official national portals only. An AI agent (`cod/agent_prompt.md`) may do the first pass; a person checks every score and link.
3. Code each statistic with the rules below and record the link and access date.
4. A second team member recodes independently in `cod/fisa_recodare.csv`; `cod/kappa.ps1` reports exact agreement, Cohen’s kappa and quadratic-weighted kappa. The script is tested (identical codings give 1.00; one disagreement in 13 gives 0.76).
5. Check national tables for non-zero cells under 5 persons (do-no-harm flag).
6. Enter the coding in the tool (“Codează canalul național”) and export it as CSV.

| Item | Values | Rule |
| --- | --- | --- |
| Score | 0–3 | 0 not found; 1 official PDF or release only; 2 official table, other concept or no detail; 3 machine-readable official table with the required detail. Press does not count. |
| Machine-readable | yes / no | CSV, XLSX, JSON or API |
| Metadata | 0–4 | population definition, reference period, release date, licence or source |
| Frequency | 0–3 | monthly or more 3; quarterly 2; annual or half-yearly 1; ad hoc 0 |
| Lag | 0–3 | up to 31 days 3; up to 92 days 2; up to one year 1; more 0 |
| Coverage in year | 0–1 | as in ODIN: 1 if most months or quarters have data, otherwise the share covered |
| Dimensions | age, sex, citizenship, county, disability | ticked only if published for that statistic |

**Latest correction (fourth check).** Education is no longer “not published”: the Ministry of Education’s report on pre-university education 2024–2025 (p. 99) publishes Ukrainian-citizen pupils, 21,358 enrolled and 7,247 auditors, by level. Score 1 (annual PDF, no counties, population defined by citizenship). The national channel index rises from 43 to 48 and the gap falls from 24 to 18 points (17–41 in the sensitivity scenarios). The D1–D7 score is unchanged because education is not an EGRISS core statistic. CNAS publishes nothing on insured temporary protection beneficiaries; AJOFM annual reports give occasional county figures (for example, AJOFM Cluj: 11 Ukrainian citizens placed in jobs in 2025).

**Audit corrections made before submission.** The protection stock first used `migr_resvas` (all valid permits) and now uses `migr_resvalid` with reasons refugee status and subsidiary protection. National decisions and education were downgraded to “not published” because the sources found did not contain them. A second check against a parallel evidence archive, verified at source, then restored the temporary protection stock (IGI 2025 analysis), added the 2021 census for stateless persons, scored the IGI asylum sheet 2 because it covers Ukrainians only, confirmed the Maramureș centre at Șomcuta Mare, and restored national asylum decisions (score 1) from the IGI 2024 evaluation. The UNHCR SEIS survey was then removed from Romania’s international channel index so that all 31 countries are scored on the same sources. The channel comparison was then renamed C1–C4 and used as the diagnostic of the single D1–D7 dimension score. Finally, D3 was capped at D1 under the ODIN rule already used in the channel index, so the dimension score is 49.8 (low, on the threshold; 90% range 39.7–58.8) instead of 54.6. City coordinates come from Wikidata. The scanner’s first run matched “azil” inside “străzilor” (streets) and now matches word starts only.

**Counting rules (made explicit).**

- **R1 · Qualifying.** A statistic counts in the numerator if it is released by a national public institution (press does not count), has a reference period, covers Romania nationally and is publicly accessible without an information request. Format and metadata are scored separately in D2 and D5.
- **R2 · No double counting.** Each core statistic counts once, at the best level found on any national channel. The same figure released by several institutions does not raise availability; different figures for the same thing go to D6 (coherence).
- **R3 · Identification basis.** For each table we record how the population is recognised: directly (legal status), conditionally (filter question, self-declaration), indirectly (citizenship, country of birth), lack of documents, or unknown. Citizenship is never treated as status.

| Statistic | National source | Identification |
| --- | --- | --- |
| Asylum applications | IGI monthly XLSX (CA sheet) | direct, on an undeclared subpopulation (Ukrainians only) |
| Asylum decisions | IGI 2024 evaluation | direct |
| Temporary protection | IGI monthly XLSX (PT sheet); 2025 analysis | direct, “stock” or “cumulative” undefined |
| Stateless persons | INS, 2021 Census, table 1.18 | conditional (self-declared citizenship) |
| Employment | ANOFM monthly report | indirect (citizenship) |
| Education | Ministry of Education 2024–2025 report, p. 99 | indirect (citizenship) |
| Pending cases, refugee stock | not published | — |

### Why the channel gap exists (official evidence, checked on 26.11.2026)

- **The 2025 National Statistical Programme** (Government Decision, Official Gazette no. 982 bis/24.10.2025, p. 281) has an IGI entry, “Statistics on migration and international protection”:
  - its objective is “collecting and transmitting to EUROSTAT” (Regulation (EC) 862/2007);
  - its external beneficiary is Eurostat, with deadlines M+60, Q+60, Y+90 and Y+180;
  - for national dissemination it provides only a “press release”, with no table, calendar or open format.

  So the 17-point gap does not show a lack of data. It shows a system built to report outward.
- **The 2026 INS calendars** (press releases and publications) contain no release on asylum or protection. This confirms the existing D7 coding: IGI files have no release calendar.
- **New finding.**
  - INS includes Ukrainian temporary protection holders in the resident population, following Eurostat guidance and using IGI data.
  - Their number is not in the methodological note, in press release no. 215 of 29.08.2025 or in Tempo. The statistic is computed but not disseminated.
  - It does not change the score, because resident population is not an EGRISS core statistic. It goes into the recommendations.
  - We do not use the figures quoted at the INS webinar, because we found no official publication of them.

- **Social services collect but do not publish (checked on 27.11.2026).**
  - DGASPC Sector 1 (Bucharest) acted as legal representative for 7 unaccompanied Ukrainian children in the temporary protection procedure, and took steps for 9 more (2025 activity report, p. 32).
  - The same office reports monthly on refugee children from Ukraine in special protection and on Ukrainians with a disability certificate (p. 32–33).
  - No Romanian institution publishes unaccompanied minors or disability. One district does not cover the country (rule R1), so the score is unchanged.
  - UNHCR publishes, from IGI data, 1,745 temporary protection permits issued to unaccompanied and separated children (cumulative to 8.11.2026). The figure reaches the public through the international channel, not through IGI.
  - AJPIS and ANPIS publish no breakdown by citizenship or status.
- **A discontinued government series.**
  - The government platform `protectieucraina.gov.ro` published 42 reports on Ukrainian refugees (2022–2025), with employment contracts by county.
  - The last one covers the period to 30.04.2025 and appeared in June 2025; none has appeared since.
  - It gives 252,407 people who “have benefited from temporary protection”, cumulative, which is one more cumulative definition (D6).
  - Table 2 of the last report gives active employment contracts for all 42 units (total 6,112, Bucharest 2,523 â¦ MehedinÈi 2); we put them on the map as the layer âContracte de muncÄ (Guvern)â. The text of the same report gives 6,104 and different values for MaramureÈ (305 vs 306), IaÈi (180 vs 181) and Sibiu (155 vs 159): an internal inconsistency of the D6 type. We use the table.
- **County data exist, but UNHCR publishes them, not IGI (checked on 27.11.2026).**
  - UNHCR's “Overview of Temporary Protection Directive” dashboard shows, from IGI data, temporary protection permits issued in all 41 counties and Bucharest. It was last updated in June 2024 (Bucharest 52,468, Constanța 20,107, Maramureș 17,541).
  - The map shows where permits were issued, not where people live now.
  - The same dashboard gives 1,745 permits for unaccompanied and separated children.
  - This is the clearest example of the channel gap: administrative county data reach the public through UNHCR, while IGI publishes only the national total.
  - It does not change the score, which measures national channels.

- **Places of worship are not a data source.** There are no official statistics, and religion is a sensitive category, so the do-no-harm principle rules out using them to identify people.

### The diagnostic, language part (C5)

IncNav asks for “accessible formats (e.g. language...)”. Language is the second part of the diagnostic and is not part of the score: we report it separately, so that the method is not changed after the calculation and because the relevant language differs by country.

- **C5a** = nationally published statistics also available in English or Ukrainian, divided by nationally published statistics: **0 of 8**.
- **C5b** = the same statistics, available in Ukrainian: **0 of 8**.
- **What we checked:**
  - the IGI datasets on data.gov.ro have Romanian-only titles and sheets;
  - the IGI site has an English version, but no statistics in it;
  - census table 1.18 and the ANOFM and Ministry of Education reports are in Romanian.
- **In Ukrainian** there is only the IGI information page on temporary protection, with no figures.
- **International channel:** all 9 available statistics are in English (Eurostat, UNHCR), but none is in Ukrainian.

### Link with participation (EGRISS)

Meaningful Participation is a separate IncNav dimension, so we do not score it. But EGRISS also asks whether results are “shared back” with the population, which is part of dissemination. We do three things:

1. we measure C5;
2. we publish our findings on a page in Ukrainian and English (`pages/ua.html`);
3. we propose validating the interpretation with a refugee-led organisation and one that works with refugees (for example CNRR), starting from one question: “Which statistic would help you that you cannot find?”. Possible partners: the 10 refugee-led and community-based organisations UNHCR works with in 2026, in 9 counties (for example EDNAE in Suceava, Help Ukraine in Galați, Phoneo in Cluj and Sibiu, Solidaritatea ROUA in Tulcea; UNHCR factsheet, November 2026).

Step 3 is not done yet, and no results from it are reported.

### Human recoding

The `pages/recodare.html` form lets a second human coder score the 24 pairs. The team coding is loaded only at calculation time, and the app returns exact agreement, Cohen’s kappa and weighted kappa. The second coder in the NLP extraction validation (N6) was AI-assisted, not a person, and we say so.

### Alternative sources, critically assessed

| Source | What it offers | Decision | Why |
|---|---|---|---|
| Ministry of Education, report on pre-university education 2024–2025 | Ukrainian-citizen pupils by level | used in the basket (score 1) | official, national, public; population defined by citizenship (R3, indirect) |
| ANOFM monthly report | registered Ukrainians, by county | used in the basket (score 1) | official, national; PDF, population defined by citizenship |
| 2025 National Statistical Programme, 2026 INS calendars | how dissemination is planned | evidence for the channel gap and D7 | an official plan, not a statistic |
| INS note on the resident population | TP holders included, number not given | finding (D5, recommendations) | the statistic exists but is not published |
| Government report (protectieucraina.gov.ro) | employment contracts by county, cumulative TP, 2022–April 2025 | map layer, county panel, assistant | official, but discontinued after April 2025 and cumulative |
| DGASPC Sector 1 | 7 unaccompanied Ukrainian children (2025) | evidence of “collected, not published” | local, does not cover the country (R1), so the score is unchanged |
| AJOFM (e.g. Cluj) | occasional county figures | context | not national, not a series |
| CNAS, AJPIS, ANPIS | nothing by citizenship or status | coded “not published” | searched, no publication exists |
| UNHCR SEIS 2025 (survey, 599 respondents) | employment and living conditions | supplementary, not scored | the other 30 countries have no hand-coded survey in the index, so the comparison would be uneven |
| UNHCR Power BI “SEIS 2025” (Romania) | 60.8% of working-age refugees in the labour force, 84.2% of them employed; 17% of households with a level-3 disability (Washington Group); 48% of children in education in Romania (2024–2025); preferred information channels: Telegram 67%, official websites 12% | context for employment, disability, children and the dissemination proposal | weighted survey; the dashboard states that methodology and limitations are not included |
| UNHCR Microdata Library (Europe collection, Romania; read 08.12.2026) | 16 anonymised survey datasets on refugees in Romania, 2022–2024 (5 Romania only: protection monitoring 2022, MSNA 2022 and 2023, SEIS 2024, livelihoods 2024) | channel diagnostic, context | licensed access only; produced by UNHCR and partners, none by a Romanian public body |
| UNHCR portal: “Refugees from Ukraine recorded in Romania” (JSON) | 226,855 on 30.09.2026; monthly from June 2022 with 14 months missing | coherence check (audit A11) | unflagged break in July 2024 (80,654 → 162,180): before it, the series differs from the Eurostat TP stock by up to −50%; after it, it follows Eurostat within 2.5%. The same kind of undocumented definition change as at IGI, on the international channel |
| UNHCR portal: the same “recorded” series for 6 countries (BG, CZ, HU, PL, RO, SK) | one-month jumps above 20% in 5 of 6 countries (Poland −38% and Czechia −34% in June 2023, Hungary +49% in April 2023, Romania +101% in July 2024) | coherence check (audit A12) | the problem is not only Romanian; since 2025 Romania is the closest to the Eurostat stock (under 1%), Hungary differs by up to 66%; the series cannot be compared over time or across countries without break notes |
| UNHCR “Transitioning from temporary protection” (May 2026) and “Lives on hold #7” (July 2026) | Romania: 44% would stay in a fragile-peace scenario (80,504 of 183,516); 46% would likely return if the war ends, 17% in no scenario | context for the proposals (planning the transition) | model projection and survey, not official statistics; the survey is weighted on the same “recorded” series |
| data.europa.eu MQA | metadata quality, automatic, 31 countries | used for scalability (D5 proxy) | official, free, comparable across countries |
| World Bank SPI | general statistical capacity | validity test | ρ = −0.07 (CI −0.42 to 0.32, n = 30): no clear association; the test is too weak to say whether capacity predicts dissemination |
| Press (e.g. Edupedu) | county ranking of Ukrainian pupils (2023) | context only, labelled “press” | not an official institution (R1) |
| Places of worship | — | excluded | no official statistics; religion is a sensitive category and do no harm rules out identifying people this way |
| AI agent | proposes scores with links | working tool only | every score is checked by a person; not a data source |

### From data to decisions: eight proposals for the Romanian state

Scores are computed with the app engine, starting from 49.8. The path has three phases:
- **phase 1, publication only:** 88.8, with no new collection (including publishing first-instance decisions as open data and reconciling the annual asylum totals with Eurostat);
- **phase 2, aggregation from registers:** 97.1;
- **phase 3, disability as a new variable:** 100 (a counterfactual under the current scoring rules, not a forecast).

| Proposal | Who and how | Decision it enables | Who benefits | Score |
|---|---|---|---|---|
| 1. One line in the National Statistical Programme: a monthly table on data.gov.ro, with a calendar date, linked from the IGI site | IGI and INS, at the next Government Decision on the programme | anyone knows when and where the figure appears | municipalities, NGOs, journalists | +6.0 |
| 2. Publish the stocks (refugees and international protection, pending cases) | IGI; the figures are already sent to Eurostat | sizing integration and the processing of applications | protection holders, applicants | +14.3 |
| 3. Definitions in every file, stock or cumulative, rounding to 5 | IGI; align the TP stock with Eurostat | the file is no longer misread; small groups are not exposed | users; children and small groups | +11.2 |
| 4. INS publishes stateless persons and the TP holders it counts in the resident population | INS, one Tempo table and a note in the release | correct “per 1,000 residents” indicators | stateless persons; service planners | +4.6 |
| 5. Resume the government's monthly report, stopped after April 2025 | protectieucraina.gov.ro, same format | tracking labour-market integration by county | prefectures, employment agencies | context |
| 6. Temporary protection by county; asylum applications for all citizenships | IGI, aggregation from territorial registers | school places, family doctors and social services where people live | families with children; local authorities | +8.3 |
| 7. A national yearly figure for unaccompanied minors | labour ministry, from the monthly DGASPC reports | guardians and placements | unaccompanied children | basket |
| 8. A yearly summary in Ukrainian and English; disability as a variable | IGI and INS; Washington Group short set | rights claimed with data; services for people with disabilities | refugees; people with disabilities | +2.9 |

**Children in the statistics:**
- 8.4% of TP holders are aged 0–6 and 12.3% are aged 7–18 (Government, 30.04.2025);
- 21,358 Ukrainian pupils are enrolled and 7,247 are auditors (Ministry of Education, 2024–2025), with no county figures;
- unaccompanied and separated children: UNHCR publishes, from IGI data, 1,745 TP permits; no Romanian institution publishes the figure; locally, a single DGASPC reports 7;
- in one month, the IGI file shows a single applicant aged 15–17, unrounded.

Proposals 3, 6 and 7 concern children directly.

## 5. Bonus: extension to other dimensions

The same basket and channel split carry over to the other IncNav dimensions, starting from the SDG metadata provided by the organisers.

| Dimension | Starting source | How the method adapts | Limitation |
| --- | --- | --- | --- |
| Governance and Standards | SDG 17.18.2: statistics law compliant with the 10 Fundamental Principles; for EU countries, compliance with the European Statistics Code of Practice is treated as equivalent | Check whether the statistics law and the national statistical strategy name displaced and stateless populations, and how many of the 13 statistics have a designated producer | General compliance says nothing about these populations |
| Data Financing | SDG 17.18.3 (PARIS21): national statistical plan fully funded and under implementation | The basket becomes a checklist: how many statistics are budgeted in the plan or in funded programmes | Budgets are rarely published per statistic |
| Data Use | national strategies, the SDG Voluntary National Review, Global Compact on Refugees reporting | The AI-assisted protocol searches documents for citations of the 13 statistics and their source, scored 0–3 as in C1. First result: in four policy documents only 4 of 24 statistical statements name their source | Citation is not the same as use in decisions |
| Data Production | SDG indicators to be disaggregated by migrant status, for example 8.8.2; census and household surveys | Apply the C4/D4 matrix to sources instead of publications: which sources can identify protection status. The Tempo scan already shows no INS matrix does | Microdata are not public, so the check uses questionnaires and metadata |

**Data Production, a concrete proposal.** The question becomes: can statistical instruments identify the target population, including after a change of residence or status? Two indicators: **P1 · identifiability rate** = relevant sources with direct or conditional identification / relevant sources; **P2 · direct identification rate** = sources identifying by legal status / relevant sources. Illustrative pilot on five sources: IGI registers (direct, follow status changes), 2021 Census (conditional, a single observation), ANOFM and the Ministry of Education (indirect, by citizenship), INS Tempo (none). This gives P1 = 2 of 5 (40%) and P2 = 1 of 5 (20%). The list must be completed with INS surveys once their questionnaires are checked.


## Sources

[Eurostat asylum and temporary protection database](https://ec.europa.eu/eurostat/web/migration-asylum/asylum/database) (CC BY 4.0, [copyright notice](https://ec.europa.eu/eurostat/help/copyright-notice)) · [UNHCR Population API](https://api.unhcr.org/population/v1/population/?coa=ROM&yearFrom=2018&yearTo=2025) (CC BY 4.0, [methodology](https://www.unhcr.org/refugee-statistics/methodology/)) · [IGI on data.gov.ro](https://data.gov.ro/organization/inspectoratul-general-pentru-imigrari) · [IGI 2025 asylum release](https://igi.mai.gov.ro/1-200-de-cereri-de-azil-depuse-in-anul-2025/) · [IGI Q1 2026 temporary protection release](https://igi.mai.gov.ro/in-primul-trimestru-al-acestui-an-politistii-de-imigrari-au-inregistrat-peste-200-de-cereri-de-azil-si-au-emis-reemis-peste-8600-de-permise-de-sedere-pentru-beneficiarii-de-protectie-temporara/) · [INS Tempo Online](http://statistici.insse.ro:8077/tempo-online/) · [ANOFM, 2 November 2026](https://www.anofm.ro/wp-content/uploads/2026/11/Situatia-incadrarii-cetatenilor-ucraineni_31-octombrie-2026.pdf) · [AIDA Romania 2025](https://asylumineurope.org/wp-content/uploads/2026/06/AIDA-RO_2025-Update.pdf) · [UNHCR SEIS 2025](https://data.unhcr.org/en/documents/details/124673) · [Edupedu, 26 November 2023](https://www.edupedu.ro/35-000-de-prescolari-si-elevi-ucraineni-invata-in-gradinitele-si-scolile-din-romania-peste-10-000-sunt-inscrisi-si-au-statut-de-elev-de-12-ori-mai-multi-decat-la-inceputul-anului-scolar-trecut/) (press, used only as evidence of absence of an official release) · [EGRISS IRRS summary 2024](https://egrisstats.org/wp-content/uploads/2024-EGRISS_IRRS_FINAL_WEB.pdf) · [EGRISS IROSS 2023](https://egrisstats.org/wp-content/uploads/International_Recommendations_on_Statelessness_Statistics_Jan_2023_final.pdf) · Eurostat GISCO NUTS 2021 boundaries · Wikidata (city coordinates) · SDG metadata 17.18.1, 17.18.2, 17.18.3 and 8.8.2 provided by the organisers. A full number-by-number source register (Romanian) is in section 6 of the [Romanian document](incnav_data_dissemination_ro.md) and in `cod/registru_surse.md`.
