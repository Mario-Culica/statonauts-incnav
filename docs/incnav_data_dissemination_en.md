# Statonauts – IncNav Data Dissemination

Nov 24, 2026 · Team Statonauts

## 1. Dimension card

Romania scores **49.8/100 (low, on the threshold with high)** on the Data Dissemination dimension for reference year 2026 (90% sensitivity range 39.7–58.8). This is the single dimension score. **Why it is not higher:** on the same 13 statistics, a channel comparison (indices C1–C4) gives 43 for the national channel and 66 for the international channel (Eurostat, UNHCR), a 24-point gap. The data exist, but reach the public mainly through international channels.

| Field | Content |
| --- | --- |
| Indicators | D1 Public availability; D2 Open, machine-readable format; D3 Timeliness and regularity; D4 Disaggregation; D5 Metadata and clarity; D6 Coherence across sources; D7 Findability and access; plus a separate do-no-harm flag |
| Questions answered | Can users find official statistics on displaced and stateless persons (D1, D7), open them in an open format (D2), get them on time (D3) and at the required level of detail (D4), and read them correctly (D5, D6)? Are they released without identification risk (flag)? |
| What it measures | Dissemination by the national statistical system of the EGRISS core statistics: S1 asylum applications, S2 first-instance decisions, S3 pending cases, S4 beneficiaries of international protection, S5 temporary protection, S6 stateless persons. National channels are INS (TEMPO and census) and IGI (website and data.gov.ro). Eurostat and UNHCR serve as reference sources. It does not measure whether data are collected (Data Production) or used (Data Use). |
| Anchor and added value | D1 and D2 are the two illustrative indicators in the IncNav background paper. Anchors: ODIN (openness elements, 0–100 scale, majority rule), World Bank SPI pillar 2, GSBPM phase 7, EGRISS IRRS/IROSS, data.europa.eu MQA. Added value: coverage measured on EGRISS populations, a test of whether the published definition matches the published number (D5, D6), the do-no-harm flag, and the channel comparison, which shows where information is lost. |
| Data sources | data.gov.ro (CKAN, 144 IGI datasets), IGI website (PDFs, releases), INS TEMPO (1,939 tables) and the 2021 Census, Eurostat API, UNHCR Refugee Data Finder, data.europa.eu (31 countries), a corpus of 116 documents. The evidence inventory has 333 records with URL, access date and HTTP status. Press articles never count as an official source. |
| Scoring | Each indicator 0–100: very low under 25, low 25–49.9, high 50–74.9, very high 75 or more. Dimension score = equal-weight mean of the seven, with D3 capped at D1 (ODIN rule: a quality element cannot exceed coverage), stress-tested with 20,000 Monte Carlo draws (Dirichlet weights, thresholds ±5, delay thresholds ±15 days, partial codes ±0.25). |
| Computation | D1 = core statistics with at least one national release / applicable core statistics. D2 = Σ format weights (full 1, partial 0.5) / applicable statistics. D3 = ½ delay score + ½ periods published / expected (last 12/24 months); in the score, D3 ≤ D1. D4 = sex, standard age classes, citizenship, location, disability (yes 1, partial 0.5) / 5. D5 = population, concept, period, producer, date, licence, method / 7. D6 = coherence points / 13 cross-checks. D7 = producer link, portal listing, NSO coverage, release calendar, stable access (×2) / 6. |
| Limitations | Partial codes involve judgement (varied in the Monte Carlo). Eurostat revises monthly figures. The flag sees published tables, not linkage across them. The second coding was AI-assisted; a human coder on a fresh sample is still needed. |
| Romania result (2026) | **49.8 (low, on the threshold)**, 90% range 39.7–58.8, P(high or above) ≈ 0.50; without the ODIN cap on D3 it would be 54.6. Confidence: medium. D1, D3, D5 and D6 rest on hard evidence; D2 and D4 involve coding judgement. Without the cap, D3 would drive the result, yet the timeliness improvement after 2024 is not statistically significant (p = 0.27). |

| Indicator | Score | Category |
| --- | --- | --- |
| D1 Public availability | 67 | high |
| D2 Open format | 25 | low |
| D3 Timeliness and regularity | 66.7 (computed 100, capped at D1) | high |
| D4 Disaggregation | 30 | low (+ do-no-harm flag) |
| D5 Metadata and clarity | 64 | high |
| D6 Coherence across sources | 46 | low |
| D7 Findability and access | 50 | high |
| **Dimension** | **49.8** | **low, on the threshold** |

## 2. Methodological rationale

We operationalise the indicators UNHCR already proposed and make them comparable across countries and years, adding three elements that existing frameworks lack for these populations.

**Why these indicators.** D1 and D2 are the illustrative Data Dissemination indicators in the background paper. D3 and D4 answer the other two questions of the dimension in the task outline: how often statistics are updated and how far they can be disaggregated. D5, D6 and D7 ask whether a user finds the statistics and reads them correctly: the published definition, coherence with other official sources, findability. All seven have an explicit numerator and denominator. The channel comparison C1–C4 applies the first four questions to both channels, as a diagnostic.

**A common denominator anchored in EGRISS.** The D1–D7 score uses the EGRISS core statistics applicable to the country (six for Romania). The channel comparison uses a fixed basket of 13 core statistics, which stops a country from being scored only on what it chose to publish. Each item maps to an EGRISS stock or flow statistic (for example, persons admitted for temporary protection, stock and flow, IRRS). EGRISS also sets the dissemination standard: IROSS §338 asks national authorities to publish official statistics online, with detailed metadata, at regular intervals (D1–D3, D5). IROSS §339 treats sharing with UNHCR as the fallback when no national platform exists, which motivates measuring the two channels separately. The IRRS summary asks for disaggregation by sex and age (D4) and for transparent, timely, accessible and confidential dissemination (the do-no-harm flag).

| Framework | What we take | What we add for displaced and stateless populations |
| --- | --- | --- |
| ODIN (SDG 17.18.1) | coverage plus openness; majority rule (7 of 12 months, 3 of 4 quarters); first administrative level; an element cannot exceed coverage | ODIN has no category for refugees, asylum or statelessness and only assesses the NSO website |
| SPI, pillar 2 (data services) | accessibility, timeliness, metadata | the national versus international channel |
| GSBPM, phase 7 (Disseminate) | release, metadata | the do-no-harm gate |
| SDG target 17.18 | disaggregation by migratory status, age, sex, disability, location | D4 on five dimensions; the 19-cell C4 matrix |

**Three methodological choices.** (1) One dimension score, D1–D7, with the channel gap as its diagnostic: what a local user finds on national portals versus what an analyst finds at Eurostat explains why D1, D2 and D4 are low. (2) Protection as a flag, not a score: more data cannot compensate for identification risk, so small cells are reported separately; in the channel index a failing gate caps the value at 74. (3) Quality is capped at coverage, following ODIN, in both measures: in the dimension score D3 cannot exceed D1 (without the cap Romania would score 54.6 instead of 49.8), and in the channel index C2 and C3 cannot exceed C1 (47 instead of 43).

**Alternatives considered.** Counting published tables (rewards quantity, not coverage); applying ODIN directly (no EGRISS definitions, no small-cell check); a user survey (valid but not reproducible within the datathon); two dimension scores, national and international (rejected: IncNav assesses the national system; the international channel is a benchmark); unequal weights (tested: D1–D7 comes out “high” in about half of the draws, so it sits on the threshold and the channel gap stays at 23–41 points, so equal weights are kept); a geometric mean (46.9, low; reported as sensitivity; with D3 capped, 8 of 13 aggregation variants give “low” and 5 give “high”).

## 3. Romania pilot

The indicators are feasible with public data: all 13 statistics could be coded for Romania and the international channel is computed automatically. Romania sends its data to Eurostat but publishes it in fragments at home. Interactive tool: the site in this repository (`index.html`, Romanian interface).

**Channel comparison (C1–C4): where the gaps come from.** The channel indices are not a second dimension score and are not combined with it. C1 feeds D1, C2 feeds D2 and D5, C3 feeds D3, C4 feeds D4.

| Channel index | National | International |
| --- | --- | --- |
| C1 Availability | 46 (6 of 13) | 69 (9 of 13) |
| C2 Format and metadata | 54 (3 of 6 machine-readable); 46 in the index | 100; 69 in the index |
| C3 Timeliness | 58; 46 in the index | 69 |
| C4 Disaggregation | 32 (6 of 19 cells) | 58 (11 of 19 cells) |
| Gate | fails (5 of 38 non-zero cells under 5 persons in IGI files) | passes (rounded to 5) |
| Channel index | **43, low** (25–44) | **66, high** (65–67) |

The channel gap is 24 points and stays within 23–41 in every sensitivity scenario.

**Findings.**

- The dimension score is 49.8 (low, on the threshold): IGI releases are fast and regular once found (D3 computed at 100, capped at D1 = 66.7 because only 4 of 6 statistics are published), but weak on open format (D2 = 25), disaggregation (D4 = 30), coherence (D6 = 46) and findability (D7 = 50).
- Only 6 of 13 statistics are officially published nationally, and only 1 as a full machine-readable table with the required detail (temporary protection granted, IGI monthly XLSX); 2 more are machine-readable but measure another concept (the Ukrainian-only asylum sheet, the census). Asylum decisions appear only in the IGI 2024 evaluation (PDF: 724 positive, Eurostat 745) and are absent from the 2025 analysis; the temporary protection stock appears only in the IGI 2025 annual analysis (PDF) and press releases; employment only in an ANOFM PDF; stateless persons only in the 2021 census.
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

**Audit corrections made before submission.** The protection stock first used `migr_resvas` (all valid permits) and now uses `migr_resvalid` with reasons refugee status and subsidiary protection. National decisions and education were downgraded to “not published” because the sources found did not contain them. A second check against a parallel evidence archive, verified at source, then restored the temporary protection stock (IGI 2025 analysis), added the 2021 census for stateless persons, scored the IGI asylum sheet 2 because it covers Ukrainians only, confirmed the Maramureș centre at Șomcuta Mare, and restored national asylum decisions (score 1) from the IGI 2024 evaluation. The UNHCR SEIS survey was then removed from Romania’s international channel index so that all 31 countries are scored on the same sources. The channel comparison was then renamed C1–C4 and used as the diagnostic of the single D1–D7 dimension score. Finally, D3 was capped at D1 under the ODIN rule already used in the channel index, so the dimension score is 49.8 (low, on the threshold; 90% range 39.7–58.8) instead of 54.6. City coordinates come from Wikidata. The scanner’s first run matched “azil” inside “străzilor” (streets) and now matches word starts only.

## 5. Bonus: extension to other dimensions

The same basket and channel split carry over to the other IncNav dimensions, starting from the SDG metadata provided by the organisers.

| Dimension | Starting source | How the method adapts | Limitation |
| --- | --- | --- | --- |
| Governance and Standards | SDG 17.18.2: statistics law compliant with the 10 Fundamental Principles; for EU countries, compliance with the European Statistics Code of Practice is treated as equivalent | Check whether the statistics law and the national statistical strategy name displaced and stateless populations, and how many of the 13 statistics have a designated producer | General compliance says nothing about these populations |
| Data Financing | SDG 17.18.3 (PARIS21): national statistical plan fully funded and under implementation | The basket becomes a checklist: how many statistics are budgeted in the plan or in funded programmes | Budgets are rarely published per statistic |
| Data Use | national strategies, the SDG Voluntary National Review, Global Compact on Refugees reporting | The AI-assisted protocol searches documents for citations of the 13 statistics and their source, scored 0–3 as in C1. First result: in four policy documents only 3 of 24 statistical statements name their source | Citation is not the same as use in decisions |
| Data Production | SDG indicators to be disaggregated by migrant status, for example 8.8.2; census and household surveys | Apply the C4/D4 matrix to sources instead of publications: which sources can identify protection status. The Tempo scan already shows no INS matrix does | Microdata are not public, so the check uses questionnaires and metadata |

## Sources

[Eurostat asylum and temporary protection database](https://ec.europa.eu/eurostat/web/migration-asylum/asylum/database) (CC BY 4.0, [copyright notice](https://ec.europa.eu/eurostat/help/copyright-notice)) · [UNHCR Population API](https://api.unhcr.org/population/v1/population/?coa=ROM&yearFrom=2018&yearTo=2025) (CC BY 4.0, [methodology](https://www.unhcr.org/refugee-statistics/methodology/)) · [IGI on data.gov.ro](https://data.gov.ro/organization/inspectoratul-general-pentru-imigrari) · [IGI 2025 asylum release](https://igi.mai.gov.ro/1-200-de-cereri-de-azil-depuse-in-anul-2025/) · [IGI Q1 2026 temporary protection release](https://igi.mai.gov.ro/in-primul-trimestru-al-acestui-an-politistii-de-imigrari-au-inregistrat-peste-200-de-cereri-de-azil-si-au-emis-reemis-peste-8600-de-permise-de-sedere-pentru-beneficiarii-de-protectie-temporara/) · [INS Tempo Online](http://statistici.insse.ro:8077/tempo-online/) · [ANOFM, 1 September 2026](https://www.anofm.ro/wp-content/uploads/2026/09/Situatia-incadrarii-cetatenilor-ucraineni_31-august-2026.pdf) · [AIDA Romania 2025](https://asylumineurope.org/wp-content/uploads/2026/06/AIDA-RO_2025-Update.pdf) · [UNHCR SEIS 2025](https://data.unhcr.org/en/documents/details/124673) · [Edupedu, 26 November 2023](https://www.edupedu.ro/35-000-de-prescolari-si-elevi-ucraineni-invata-in-gradinitele-si-scolile-din-romania-peste-10-000-sunt-inscrisi-si-au-statut-de-elev-de-12-ori-mai-multi-decat-la-inceputul-anului-scolar-trecut/) (press, used only as evidence of absence of an official release) · [EGRISS IRRS summary 2024](https://egrisstats.org/wp-content/uploads/2024-EGRISS_IRRS_FINAL_WEB.pdf) · [EGRISS IROSS 2023](https://egrisstats.org/wp-content/uploads/International_Recommendations_on_Statelessness_Statistics_Jan_2023_final.pdf) · Eurostat GISCO NUTS 2021 boundaries · Wikidata (city coordinates) · SDG metadata 17.18.1, 17.18.2, 17.18.3 and 8.8.2 provided by the organisers. A full number-by-number source register (Romanian) is in section 6 of the [Romanian document](incnav_data_dissemination_ro.md) and in `cod/registru_surse.md`.
