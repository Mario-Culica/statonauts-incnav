# Statonauts – IncNav Data Dissemination

Nov 24, 2026 · Team Statonauts

## 1. Dimension card

| Field | Content |
| --- | --- |
| Indicators | D1 Public availability; D2 Machine-readable format and metadata; D3 Timeliness and frequency; D4 Disaggregation; plus a do-no-harm gate |
| Questions answered | Can users find the statistics in an accessible, open format (D1, D2)? How often are they updated (D3)? How far can they be disaggregated (D4)? Are they released without identification risk (gate)? |
| What it measures | Public dissemination of a fixed basket of 13 core statistics on refugees and other beneficiaries of international protection, asylum seekers, beneficiaries of temporary protection, stateless persons and their integration. Measured separately for the national channel (the country’s institutions) and the international channel (Eurostat, UNHCR). It does not measure whether data are collected (Data Production) or used (Data Use). |
| Anchor and added value | D1 and D2 are the two illustrative indicators in the IncNav background paper. Each basket item maps to an EGRISS stock or flow statistic (IRRS, IROSS). From ODIN (SDG 17.18.1 metadata): the majority rule for monthly series, the first administrative level for geography, and the rule that an openness element cannot exceed coverage. Added value: the channel gap, the protection gate and a basket specific to displaced and stateless populations. |
| Data sources | Eurostat API (10 tables), UNHCR Population API, data.gov.ro (CKAN), INS Tempo, IGI press releases, ANOFM. Press articles never count as an official source. |
| Scoring | Each indicator 0–100: very low under 25, low 25–49, high 50–74, very high 75 or more. Composite = mean of the four, with D2 and D3 capped at D1. If the gate fails, the composite is capped at 74. |
| Computation | D1 = officially published statistics / 13. D2 = mean over available statistics of (½ machine-readable + ½ metadata checks / 4). D3 = mean of (frequency × coverage + lag) / 6. D4 = published cells / 19 (4 populations × 5 dimensions, citizenship not applicable to stateless persons). |
| Limitations | National coding depends on the coder (independent recoding pending). Eurostat revises monthly figures. Integration statistics are absent from the international channel. The gate sees published tables, not linkage across them. |
| Romania result (2026) | National 43 (low); international 66 (high); channel gap 24 points. Sensitivity ranges: national 25–44, international 65–67, gap 23–41, with no change of category. Confidence: medium. Every score has a verified public source; inter-coder agreement is still to be reported. |

## 2. Methodological rationale

We operationalise the indicators UNHCR already proposed and make them comparable across countries and years, adding three elements that existing frameworks lack for these populations.

**Why these indicators.** D1 and D2 are the illustrative Data Dissemination indicators in the background paper. D3 and D4 answer the other two questions of the dimension in the task outline: how often statistics are updated and how far they can be disaggregated. All four have an explicit numerator and denominator.

**A common denominator anchored in EGRISS.** A fixed basket of 13 core statistics stops a country from being scored only on what it chose to publish. Each item maps to an EGRISS stock or flow statistic (for example, persons admitted for temporary protection, stock and flow, IRRS). EGRISS also sets the dissemination standard: IROSS §338 asks national authorities to publish official statistics online, with detailed metadata, at regular intervals (D1–D3). IROSS §339 treats sharing with UNHCR as the fallback when no national platform exists, which motivates measuring the two channels separately. The IRRS summary asks for disaggregation by sex and age (D4) and for transparent, timely, accessible and confidential dissemination (the gate).

| Framework | What we take | What we add for displaced and stateless populations |
| --- | --- | --- |
| ODIN (SDG 17.18.1) | coverage plus openness; majority rule (7 of 12 months, 3 of 4 quarters); first administrative level; an element cannot exceed coverage | ODIN has no category for refugees, asylum or statelessness and only assesses the NSO website |
| SPI, pillar 2 (data services) | accessibility, timeliness, metadata | the national versus international channel |
| GSBPM, phase 7 (Disseminate) | release, metadata | the do-no-harm gate |
| SDG target 17.18 | disaggregation by migratory status, age, sex, disability, location | the 19-cell D4 matrix |

**Three methodological choices.** (1) The channel gap: what a local user finds on national portals versus what an analyst finds at Eurostat. (2) Protection as a gate, not a score: more data cannot compensate for identification risk. (3) Quality capped at coverage, following ODIN: without the cap, Romania would score 47 instead of 43 by publishing a few statistics well.

**Alternatives considered.** Counting published tables (rewards quantity, not coverage); applying ODIN directly (no EGRISS definitions, no small-cell check); a user survey (valid but not reproducible within the datathon); unequal weights (tested in the sensitivity analysis; the gap stays at 23–41 points, so equal weights are kept).

## 3. Romania pilot

The indicators are feasible with public data: all 13 statistics could be coded for Romania and the international channel is computed automatically. Romania sends its data to Eurostat but publishes it in fragments at home. Interactive tool: [Can anyone find out?](https://claude.ai/artifact/4n4a6T5oXF1A7tmbN3R58z) (Romanian interface).

| Indicator | National | International |
| --- | --- | --- |
| D1 Availability | 46 (6 of 13) | 69 (9 of 13) |
| D2 Format and metadata | 54 (3 of 6 machine-readable); 46 in the composite | 100; 69 in the composite |
| D3 Timeliness | 58; 46 in the composite | 69 |
| D4 Disaggregation | 32 (6 of 19 cells) | 58 (11 of 19 cells) |
| Gate | fails (5 of 38 non-zero cells under 5 persons in IGI files) | passes (rounded to 5) |
| Composite | **43, low** | **66, high** |

**Findings.**

- Only 6 of 13 statistics are officially published nationally, and only 1 as a full machine-readable table with the required detail (temporary protection granted, IGI monthly XLSX); 2 more are machine-readable but measure another concept (the Ukrainian-only asylum sheet, the census). Asylum decisions appear only in the IGI 2024 evaluation (PDF: 724 positive, Eurostat 745) and are absent from the 2025 analysis; the temporary protection stock appears only in the IGI 2025 annual analysis (PDF) and press releases; employment only in an ANOFM PDF; stateless persons only in the 2021 census.
- The monthly IGI “asylum applications” sheet on data.gov.ro counts, in most months, Ukrainian citizens only, and the file never says so. From January 2025 to June 2026 it shows 1–6 applications a month, matching Eurostat’s Ukrainian applications (0–5) while the Eurostat total is 50–150. In September and October 2026 it shows 303 and 201, against 305 and 200 Ukrainian applications at Eurostat. Read as a total, it undercounts by more than 90%.
- The same temporary protection number carries two definitions. The IGI 2025 analysis describes 201,890 as permits issued or reissued since the start of the conflict (cumulative); Eurostat publishes exactly 201,890 as the stock on 31 December 2025.
- Stateless persons have three official numbers with no note linking them: 61 self-declared in the 2021 census, 297 in the data INS sends to Eurostat for 1 January 2022, and 316 at UNHCR for 2021. The census is the only national statistic in the basket published by county.
- Timeliness improved: IGI moved from half-yearly files (2014–2021, median lag 92 days) to weekly (2022–2024) and monthly releases (since August 2024; median lag 15 days in 2026).
- The gate fails: IGI files for August–October 2026 contain 5 non-zero cells under 5 persons out of 38, for example a single asylum seeker aged 15–17 in September. Eurostat rounds to multiples of 5. INS suppresses some census cells (“\*”) but still publishes values of 3 and 4.
- IGI age groups do not match Eurostat’s, and the IGI file for September 2025 is headed “Luna august 2025” (August 2025).

* The IGI definition of the temporary protection figure changed between reports: 162,147 for 2024, 9.8% below the Eurostat stock (179,735), but identical to Eurostat for 2025. Neither report defines it.
* Findability: on data.gov.ro, searching “refugiați” (refugees) returns 482 results and no IGI dataset in the top 50; “apatrizi” (stateless) returns one unrelated result. Only technical terms (“azil”, “protecție temporară”) lead to IGI.
* On the international channel the 31 countries score within 61–69 (six distinct values), so a comparison with the World Bank SPI is not a meaningful validity test (ρ = 0.45; 0.39 without Iceland). The UNHCR SEIS survey is kept as supplementary evidence for Romania but excluded from the score, so all countries are scored the same way.

**Scalability.** The international channel runs automatically for 31 EU and EEA countries and the years 2022–2026. On this channel countries look alike because Eurostat harmonises the data; real differences appear only on the national channel, which is coded once a year with the protocol in section 4. Internally displaced persons (IRIS) do not apply to Romania: UNHCR reports 0 IDPs for every year from 2018 to 2025.

## 4. Replication documentation

Every result can be rebuilt from public APIs with the scripts and rules below, for any country and year. All values were extracted and checked on 24 November 2026; none is simulated or estimated. Where a source publishes nothing we write “not published”, never 0.

**Steps.**

1. Run `cod/scanner.ps1`. It scans the full INS Tempo catalogue (1,939 matrices), all 144 IGI datasets on data.gov.ro and, through `cod/colecteaza_ue.ps1`, 10 Eurostat tables and the UNHCR API for 31 countries. It writes dated CSV snapshots.
2. For the national channel, look up each of the 13 statistics on official national portals only. An AI agent (`cod/agent_prompt.md`) may do the first pass; a person checks every score and link.
3. Code each statistic with the rules below and record the link and access date.
4. A second team member recodes independently in `cod/fisa_recodare.csv`; `cod/kappa.ps1` reports exact agreement, Cohen’s kappa and quadratic-weighted kappa. The script is tested (identical codings give 1.00; one disagreement in 13 gives 0.76).
5. Check national tables for non-zero cells under 5 persons (gate).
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

**Audit corrections made before submission.** The protection stock first used `migr_resvas` (all valid permits) and now uses `migr_resvalid` with reasons refugee status and subsidiary protection. National decisions and education were downgraded to “not published” because the sources found did not contain them. A second check against a parallel evidence archive, verified at source, then restored the temporary protection stock (IGI 2025 analysis), added the 2021 census for stateless persons, scored the IGI asylum sheet 2 because it covers Ukrainians only, confirmed the Maramureș centre at Șomcuta Mare, and restored national asylum decisions (score 1) from the IGI 2024 evaluation. The UNHCR SEIS survey was then removed from Romania’s international score so that all 31 countries are scored on the same sources. City coordinates come from Wikidata. The scanner’s first run matched “azil” inside “străzilor” (streets) and now matches word starts only.

## 5. Bonus: extension to other dimensions

The same basket and channel split carry over to the other IncNav dimensions, starting from the SDG metadata provided by the organisers.

| Dimension | Starting source | How the method adapts | Limitation |
| --- | --- | --- | --- |
| Governance and Standards | SDG 17.18.2: statistics law compliant with the 10 Fundamental Principles; for EU countries, compliance with the European Statistics Code of Practice is treated as equivalent | Check whether the statistics law and the national statistical strategy name displaced and stateless populations, and how many of the 13 statistics have a designated producer | General compliance says nothing about these populations |
| Data Financing | SDG 17.18.3 (PARIS21): national statistical plan fully funded and under implementation | The basket becomes a checklist: how many statistics are budgeted in the plan or in funded programmes | Budgets are rarely published per statistic |
| Data Use | national strategies, the SDG Voluntary National Review, Global Compact on Refugees reporting | The AI-assisted protocol searches documents for citations of the 13 statistics and their source, scored 0–3 as in D1 | Citation is not the same as use in decisions |
| Data Production | SDG indicators to be disaggregated by migrant status, for example 8.8.2; census and household surveys | Apply the D4 matrix to sources instead of publications: which sources can identify protection status. The Tempo scan already shows no INS matrix does | Microdata are not public, so the check uses questionnaires and metadata |

## Sources

[Eurostat asylum and temporary protection database](https://ec.europa.eu/eurostat/web/migration-asylum/asylum/database) (CC BY 4.0, [copyright notice](https://ec.europa.eu/eurostat/help/copyright-notice)) · [UNHCR Population API](https://api.unhcr.org/population/v1/population/?coa=ROM&yearFrom=2018&yearTo=2025) (CC BY 4.0, [methodology](https://www.unhcr.org/refugee-statistics/methodology/)) · [IGI on data.gov.ro](https://data.gov.ro/organization/inspectoratul-general-pentru-imigrari) · [IGI 2025 asylum release](https://igi.mai.gov.ro/1-200-de-cereri-de-azil-depuse-in-anul-2025/) · [IGI Q1 2026 temporary protection release](https://igi.mai.gov.ro/in-primul-trimestru-al-acestui-an-politistii-de-imigrari-au-inregistrat-peste-200-de-cereri-de-azil-si-au-emis-reemis-peste-8600-de-permise-de-sedere-pentru-beneficiarii-de-protectie-temporara/) · [INS Tempo Online](http://statistici.insse.ro:8077/tempo-online/) · [ANOFM, 1 September 2026](https://www.anofm.ro/wp-content/uploads/2026/09/Situatia-incadrarii-cetatenilor-ucraineni_31-august-2026.pdf) · [AIDA Romania 2025](https://asylumineurope.org/wp-content/uploads/2026/06/AIDA-RO_2025-Update.pdf) · [UNHCR SEIS 2025](https://data.unhcr.org/en/documents/details/124673) · [Edupedu, 26 November 2023](https://www.edupedu.ro/35-000-de-prescolari-si-elevi-ucraineni-invata-in-gradinitele-si-scolile-din-romania-peste-10-000-sunt-inscrisi-si-au-statut-de-elev-de-12-ori-mai-multi-decat-la-inceputul-anului-scolar-trecut/) (press, used only as evidence of absence of an official release) · [EGRISS IRRS summary 2024](https://egrisstats.org/wp-content/uploads/2024-EGRISS_IRRS_FINAL_WEB.pdf) · [EGRISS IROSS 2023](https://egrisstats.org/wp-content/uploads/International_Recommendations_on_Statelessness_Statistics_Jan_2023_final.pdf) · Eurostat GISCO NUTS 2021 boundaries · Wikidata (city coordinates) · SDG metadata 17.18.1, 17.18.2, 17.18.3 and 8.8.2 provided by the organisers. A full number-by-number source register (Romanian) is in section 6 of the [Romanian document](incnav_data_dissemination_ro.md) and in `cod/registru_surse.md`.
