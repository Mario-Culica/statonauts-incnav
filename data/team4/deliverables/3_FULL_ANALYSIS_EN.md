# Romania pilot: testing the Data Dissemination indicators on public evidence
**UNHCR Datathon 2026 · Statonauts (Team 4) · IncNav – Data Dissemination**

**Summary.** We applied our Data Dissemination indicators to Romania, using only evidence that any member of the public can reach. The question was simple: can someone in Romania find, from official national sources, how many refugees, asylum-seekers and stateless people live in the country, and what is known about them? Romania scores **47.2 out of 100**, in the “low” band (90% interval 31.3–67.6). Most of the core statistics exist and five of six are published nationally in some form, but they reach users late, in formats that are hard to reuse, with few breakdowns and with descriptions that are sometimes wrong. The open asylum file, for example, counts Ukrainian applicants only and does not say so. The method could be applied with public evidence alone, in a few hours per country, and the same coding sheet also separated Poland (74.1) from Romania and Bulgaria (55.0). This is an exploratory test of the method, not an official IncNav assessment of Romania.

## 1. Introduction

IncNav asks how well national statistical systems include forcibly displaced and stateless people. Our team worked on one of its dimensions, **Data Dissemination**: whether the statistics that exist about these people are released in a way that others can find, understand and use. The Task Outline asks three questions for this dimension: can users find the statistics in an accessible and open format, how often are they updated, and to what degree can they be disaggregated.

We designed seven measurable components that answer these questions, grouped them into three indicators and combined them into a single score. A design is only useful if it works on a real country, so we tested it on Romania. The pilot had three aims:

- to see whether every component can be coded from public evidence, and how long it takes;
- to see whether the result says something true and useful about Romania;
- to find the weak points of the method and correct them before others use it.

This report describes how the pilot was done, what it found and what it could not establish. All values come from `analysis/v2/rezultate_v2.json` and `analysis/v2/coduri_v2.json`. The evidence was collected between 24 and 30 November 2026, and the sources were checked again on 3 December 2026.

## 2. How to read this report

The method works in three layers. At the bottom are **6 core statistics** that a country should publish about forcibly displaced and stateless people, labelled S1 to S6: S1 asylum applications, S2 first-instance asylum decisions, S3 pending asylum cases, S4 people with international protection, S5 people with temporary protection and S6 stateless persons. Each statistic is checked on **7 components**, D1 to D7: is it available (D1), in an open format and under an open licence (D2), published on time (D3), broken down by sex, age and other characteristics (D4), described correctly (metadata, D5), consistent with Eurostat (D6) and easy to find (D7). The components are grouped into **3 indicators**: I1 availability and findability, I2 open and documented format, and I3 timeliness and detail. The final **score** is the average of the three indicators, from 0 (nothing usable is published) to 100 (everything is published well).

The main Romanian sources are **IGI**, the General Inspectorate for Immigration, which handles asylum and publishes most of the figures, and **INS**, the National Institute of Statistics, whose online database is called **TEMPO**. **data.gov.ro** is the national open-data portal. **Eurostat**, the statistical office of the EU, and **UNHCR**, the UN Refugee Agency, publish the same figures internationally; we use them as references, not as national sources. Other abbreviations and the statistical terms are explained in the glossary at the end (§14).

## 3. Method

### 3.1 What is assessed

The unit of assessment is the national statistical system of one country at one extraction date. For Romania, the national channels are the INS database and census outputs, the website of IGI, and the national open-data portal. Eurostat and UNHCR are reference channels: they are used to check national figures (D6) and to compare what a user can learn nationally and internationally (the diagnostic), but they never earn points for the country.

The six core statistics are an operational selection informed by the international recommendations on refugee statistics (IRRS) and on statelessness statistics (IROSS), written by the UN expert group EGRISS. EGRISS does not publish an official list of “core” statistics for dissemination, so the selection is ours, made in close consultation with two University of Bucharest professors, Marian Necula (formerly at INS) and Viorel Mihăilă, who also adjudicated the codes; the table shows the population group each statistic covers.

| ID | Statistic | Population (EGRISS) | Romanian category | Required periodicity |
|---|---|---|---|---|
| S1 | Asylum applications (flow) | Asylum-seekers (IRRS) | applications lodged with IGI | monthly |
| S2 | First-instance decisions | Asylum-seekers / refugees (IRRS) | IGI decisions: refugee status, subsidiary protection, rejection | quarterly |
| S3 | Pending applications (stock) | Asylum-seekers (IRRS) | cases pending at the end of the month | monthly |
| S4 | International protection (stock) | Refugees and persons with complementary protection (IRRS) | valid residence permits for protection reasons | annual |
| S5 | Temporary protection (stock) | Other persons in need of international protection (IRRS) | temporary-protection residence permits | monthly |
| S6 | Stateless persons (stock) | Stateless persons (IROSS) | “Apatrid” in INS population statistics and the 2021 Census | annual |

A seventh statistic, internally displaced persons (S7, from the IRIS recommendations), is added only for countries that have them; it does not apply to Romania. The periodicities follow the EU regulation on migration and international protection statistics (Reg. 862/2007, amended by 2020/851). Citizenship is never used as a substitute for protection status: Ukrainian citizens without temporary protection are not counted in S5.

### 3.2 How the evidence was collected

Every file and web page that holds one of the six statistics was downloaded, archived and fingerprinted with SHA-256 so that anyone can check that it has not changed. The result is a public evidence register of 333 records, and every figure in this report can be traced back to one of them. Older snapshots are never overwritten. Where a website failed to respond, the failure was logged with a timestamp and the request was repeated later.

For each statistic we looked where a user would look: the “statistics” and “reports” pages of IGI, the IGI datasets on data.gov.ro (found through the portal's search interface), the INS TEMPO database and the census annex tables. We also downloaded the matching Eurostat and UNHCR series for comparison.

### 3.3 How the evidence was coded

The coding is recorded in one table, the coding sheet. Each statistic gets one row with its status (published, produced but not published, not produced), the share of its population that the release covers, its format and licence, its delay and regularity, and its breakdowns. Six further rows record the metadata elements, five the findability elements and six the coherence checks against Eurostat. Every code is accompanied by the file it comes from and a one-line reason.

The per-statistic codes for Romania were extracted from the archived files with AI assistance. Two team members then coded them blind in our Human Validation Lab (task V), and the disagreements were adjudicated at the source on 8–9 December 2026.

**Human check (6 December 2026).** One team member re-coded blind the 42 D1–D7 codes for Romania (lab task E), without seeing the AI-assisted codes until all answers were locked: 71% agreement, Cohen's κ 0.63 (95% CI 0.46–0.79). The 12 disagreements were checked at source: the AI-assisted code was right 9 times, the person once (the IGI page does link to its open data, “Date deschise”, which raised Romania from 42.5 to 45.8), neither once and one case is borderline. Against the adjudicated codes the AI-assisted coding was right on 39 of 42 (93%, 95% CI 81–97%) and the single person on 31 of 42 (74%). An automatic link check (`validare/verificare_automata_D7.py`) now covers the one consequential error. A second team member then coded the same tasks blind. Between the two people: 71.4% agreement on the 42 D1–D7 codes (κ 0.65, 95% CI 0.49–0.80, substantial), 55.6% on the per-statistic checks (task V, 108 items, κ 0.50) and 56.0% on the Bulgaria and Poland codes (task P, 50 items, κ 0.49), both moderate. The 82 disagreements go to adjudication (`validare/rezultate/RAPORT_VALIDARE.md`).
 Where a code could not be established from the evidence, it is recorded as **unknown** and counted as 0.5, halfway between absent and present, and we report how far the score would move if it were 0 or 1. For Romania six codes are unknown after the human adjudication: the licence of S1 and S6, the release lag of S2 and S6, and the coverage of S1 and S2.

### 3.4 How the score is computed

Four rules shape the score.

- **One defect counts in one component only.** Format and licence are judged in D2, lateness in D3, missing breakdowns in D4, a wrong description in D5, a differing figure in D6 and findability in D7. This avoids punishing the same problem twice.
- **The denominator is always the 6 statistics.** An unpublished statistic scores 0 on every element, as in ODIN, the Open Data Inventory. If only published statistics were counted, publishing one more weak release could lower the score; with a fixed denominator, publishing more can never hurt.
- **A release earns credit for the share of the population it covers.** A file that covers 40% of applicants counts as 40% of a release. If a separate release covers everyone, for example a PDF report or a press release, the statistic earns the better of the two.
- **Timeliness depends on how often a statistic should appear.** The delay is compared with a base of 30 days for monthly statistics, 45 for quarterly and 90 for annual ones. A release within one base delay scores 1, within two ⅔, within three ⅓, and later 0. Timeliness is half this delay score and half regularity, the share of expected releases that actually appeared in the last 24 months.

Each component is scored from 0 to 100 and rounded to one decimal. The indicators are the means of their components (I1 of D1 and D7; I2 of D2, D5 and D6; I3 of D3 and D4), and the score is the mean of the three indicators, so each indicator weighs the same regardless of how many components it has. The score is read in the four IncNav bands, which are conventions rather than calibrated thresholds: very high from 75, high from 50, low from 25 and very low below 25.

Protection is treated separately. If published tables contain cells of 1–4 persons that are not rounded or suppressed, a **do-no-harm flag** is raised beside D4. The flag never enters the score, because more data cannot make up for a risk of identifying people, and justified suppression or rounding is never penalised.

### 3.5 How uncertainty is measured

Several choices in the method are ours: the equal weights of the indicators, the delay thresholds, the 2% and 5% tolerances in D6, the value of partial codes and the selection of statistics. To see how much the score depends on them, we recomputed it 20,000 times, each time varying these choices at random within reasonable ranges (a Monte Carlo simulation). The **90% interval** is the range in which the score fell in 90% of those runs, and **P(score ≥ 50)** is the share of runs in which it reached the “high” band. A **Sobol analysis** then splits the variation of the score among its sources, so that we can say which choice matters most. Finally, we computed the score with two less forgiving ways of averaging, the geometric mean and the Mazziotta–Pareto index, which penalise uneven profiles.

## 4. What Romania publishes

Before looking at the score, it helps to see what a user actually finds for each statistic.

**S1 Asylum applications.** IGI publishes a monthly Excel file on data.gov.ro (the “CA” sheet) under an open licence (CC BY 4.0), about 14 days after the end of the month and without gaps over the last 24 months. On its face this is an excellent release. The problem is what it counts: the sheet holds only applications by Ukrainian citizens, 1,122 of 2,915 applications, or 38.5%, and its title does not say so (§8, finding 1). The total appears separately, in an IGI press release of 20.01.2026, about 20 days after the year, as text and under “Copyright”. The file gives sex and age in non-standard classes, but no citizenship, location or disability.

**S2 First-instance decisions.** Decisions appear only in the IGI Evaluation 2024, a PDF created on 15.04.2025, about 105 days after the reference year. This is one release in the 8 quarters a user should expect, with no open licence and no breakdown other than the outcome.

**S3 Pending cases.** IGI produces this statistic and sends it to Eurostat (`migr_asypenctzm`), but it is not published nationally. A user in Romania can learn it only from Eurostat.

**S4 International protection stock.** The stock appears once, as a number in an IGI press release of 17.07.2026: 4,634 beneficiaries of international protection with a valid right of residence on 7 July 2026. It was published 10 days after the reference date, but as text only, without a table, breakdowns or an open licence.

**S5 Temporary protection.** The monthly Excel file (the “PT” sheet) is open and timely, but it counts permits issued, a flow, not the number of people currently protected. The stock, 162,147, appears only in the IGI Evaluation 2024, about 105 days after the year, which is one release in the 24 months a user should expect.

**S6 Stateless persons.** INS publishes an annual series in TEMPO (matrix POP105B, category “Apatrid”, 2014–2025, updated on 19.10.2026), by sex and age; the 2021 Census adds a county breakdown (table 1.18). We could not confirm the release date or the licence of the TEMPO series, so both are coded as unknown.

The table summarises these codes.

| Statistic | National release used | Structured · open licence | Population covered | Lag · regularity | Breakdowns published |
|---|---|---|---|---|---|
| S1 Asylum applications | IGI monthly XLSX on data.gov.ro (sheet CA); annual total in an IGI press release | CC BY 4.0 in the catalogue, not confirmed on the file page: coded unknown (the press release: no, "Copyright") | measured 38.5% (Ukrainian citizens only, not stated): coded unknown | 14 days · 24 of 24 months | sex yes; age in non-standard classes; citizenship, location, disability no |
| S2 First-instance decisions | IGI Evaluation 2024 (PDF) | no · no | not stated: coded unknown | PDF created about 105 days after the year; publication date and regularity not confirmed: coded unknown | none (outcome only) |
| S3 Pending cases | none (produced: IGI sends it to Eurostat, `migr_asypenctzm`) | – | – | – | – |
| S4 International protection stock | IGI press release of 17.07.2026: 4,634 beneficiaries with a valid right of residence at 7 July 2026, as text | no · no | full | 10 days · 0.5 | none |
| S5 Temporary protection | IGI monthly XLSX (sheet PT) counts permits issued, not the stock; the stock appears only in the IGI Evaluation 2024 (PDF, 162,147) | file yes · CC BY 4.0 | 0% of the stock in the file | file 14 days; stock about 105 days · 1 of 24 months | sex yes; age non-standard (file) |
| S6 Stateless persons | INS TEMPO, matrix POP105B, category “Apatrid” (annual series 2014–2025, updated 19.10.2026); county from the 2021 Census, table 1.18 | yes · not verified (unknown) | full | lag unknown · regularity 0.5 | sex, age, county |

Three components are coded once for the whole country rather than per statistic.

For **metadata (D5)**, an element counts only if it is present and correct. The population covered is coded “partial” after the human adjudication, because the tests showed that the asylum file describes the wrong population (H1). The concept is partial, since a cumulative count is presented as the number of beneficiaries (H2). The reference period, the producer and the release date are present and correct, and no method is described.

For **coherence (D6)**, six fixed comparisons are made with Eurostat: asylum applications, decisions and temporary protection, each for 2024 and 2025. Applications differ by +2.8% in 2024 and +1.3% in 2025. Decisions differ by −2.8% in 2024 and were not published for 2025. Temporary protection differs by −9.8% in 2024, and in 2025 a cumulative count would have to be compared with a stock, which is not comparable.

For **findability (D7)**, the IGI statistics page links to its datasets on the national portal (first link, “Date deschise”), and the datasets are listed there. This link was first coded as missing; the human check of 6 December 2026 corrected it. There is no release calendar. The IGI site returned intermittent 502 errors but answered on retry, so it is coded stable, as is the portal. A findability test (§9.7) adds what D7 does not measure: the statistics page itself is not reachable within 3 clicks of the IGI home page.

## 5. Results

### 5.1 The score

The table shows Romania's components, indicators and score. To see whether the method can tell countries apart, we coded Bulgaria and Poland in the same way, from the same coding sheet.

| | Romania | Bulgaria* | Poland* |
|---|---|---|---|
| D1 Availability | 75.0 | 75.0 | 100.0 |
| D2 Format and licence, weighted by coverage | 18.8 | 20.8 | 79.2 |
| D3 Timeliness, per statistic, thresholds by periodicity | 33.7 | 45.1 | 53.5 |
| D4 Disaggregation, weighted by coverage | 15.0 | 36.3 | 41.7 |
| D5 Metadata, present and correct | 66.7 | 58.3 | 83.3 |
| D6 Coherence, 6 fixed slots | 33.3 | 91.7 | 91.7 |
| D7 Findability | 80.0 | 60.0 | 80.0 |
| I1 · I2 · I3 | 77.5 · 39.6 · 24.4 | 67.5 · 56.9 · 40.7 | 90.0 · 84.7 · 47.6 |
| **Score (mean of the 3 indicators)** | **47.2, low** | **55.0, low** | **74.1, high** |
| 90% interval · P(score ≥ 50) | 31.3–67.6 · 0.38 | 44.0–65.2 · 0.78 | 56.6–87.6 · 0.99 |
| Bounds for unknown values | 42.1–55.4 | 39.2–72.4 | 65.1–83.1 |

\* AI-assisted codes, checked blind by two people and adjudicated.

### 5.2 How Romania's score was computed

Every value in the table can be recomputed by hand from the codes in §4. The credit of a statistic on a property is the better of its main release weighted by coverage and a separate full release.

| Component | Calculation | Value |
|---|---|---|
| D1 | S1: the press release covers everyone, so 1 · S2 0.5 (coverage unknown) · S3 0 · S4 1 · S5 1 (the PDF stock) · S6 1 → 4.5 / 6 | 75.0 |
| D2 | (format + licence) / 2: S1 0.5 (coverage unknown) × (1 + 0.5 licence unknown) / 2 = 0.375 · S2 0 · S3 0 · S4 0 · S5 0 × 1 = 0 · S6 (1 + 0.5 unknown) / 2 = 0.75 → 1.125 / 6 | 18.8 |
| D3 | 0.5 × delay score + 0.5 × regularity: S1 0.5 (the press release, and the file at coverage 0.5) · S2 0.25 (coverage, lag and regularity unknown) · S3 0 · S4 0.75 (10 days, annual → 1; regularity 0.5) · S5 0.021 (the PDF stock: 105 days, monthly → 0; 1 of 24 months) · S6 0.5 (unknown) → 2.021 / 6 | 33.7 |
| D4 | share of applicable breakdowns: S1 0.3 × 0.5 (coverage unknown) = 0.15 · S2 0 · S3 0 · S4 0 · S5 0 (the file covers 0% of the stock) · S6 0.75 (sex, age, county; no disability) → 0.9 / 6 | 15.0 |
| D5 | population 0.5 · concept 0.5 · period 1 · producer 1 · date 1 · method 0 → 4 / 6 | 66.7 |
| D6 | S1 2024 +2.8% → 0.5 · S1 2025 +1.3% → 1 · S2 2024 −2.8% → 0.5 · S2 2025 not published → 0 · S5 2024 −9.8% → 0 · S5 2025 not comparable → 0 → 2 / 6 | 33.3 |
| D7 | links 1 · portal 1 · calendar 0 · stable site 1 · stable portal 1 → 4 / 5 | 80.0 |

The indicators follow: I1 = (75.0 + 80.0) / 2 = 77.5, I2 = (18.8 + 66.7 + 33.3) / 3 = 39.6 and I3 = (33.7 + 15.0) / 2 = 24.4, so the score is (77.5 + 39.6 + 24.4) / 3 = 47.2. Computed from unrounded components, I3 would be 24.3 and the score 47.1.

### 5.3 Why Romania scores low

The profile tells the story better than the score. Availability is good: five of six statistics have some national release, and the coverage of one (decisions) stayed unknown, so D1 is 75.0. Almost everything after that is weak. Decisions appear only in an annual PDF, with no confirmed publication date or regularity. Stateless persons appear once a year in INS TEMPO (POP105B), with no confirmed release date. Few statistics carry breakdowns. The structured asylum file holds Ukrainians only (38.5% of applicants) without saying so, so its coverage is coded unknown, and the temporary-protection file counts permits issued rather than the number of people currently protected. Because the method credits a release only for the share of the population it actually covers, these two open files, which look good on paper, count for little. Timeliness and detail (I3, 24.4) is the weakest indicator.

### 5.4 How certain the result is

About 80% of the variance of Romania's score comes from how the three indicators are weighted (Sobol total index 0.81). The six unknown codes explain 12%, the choice of statistics another 6%, and the delay thresholds explain nothing. In other words, the uncertainty comes mostly from a normative choice, the weights, and little from the evidence. The category is fairly stable: Romania stays below 50 in about three runs out of five (62%; P(score ≥ 50) = 0.38), and the two less forgiving averages keep it “low” as well, with 42.1 for the geometric mean and 36.6 for the Mazziotta–Pareto index. The six unknown codes move the score between 42.1 and 55.4. The category is therefore likely but not certain.

### 5.5 Comparison with Bulgaria and Poland

The comparison uses the same 20,000 simulated scenarios for all three countries. Poland is above Romania by 26.5 points (90% interval 15.2 to 39.3), while Romania and Bulgaria differ by −7.5 (−17.6 to 5.4). Poland is therefore clearly above both, but Romania and Bulgaria cannot be told apart. The order Poland, Bulgaria, Romania stays the same under every way of averaging we tried. This is a test of the method's ability to discriminate, not a ranking of countries.

### 5.6 Beside the score: diagnostic and protection

The diagnostic explains where the gaps are. When the same 13 statistics are judged through the national channel (the Romanian institutions' own websites and files), they score 49; through the international channel (Eurostat, UNHCR) they score 66. The gap is 17 points, and between 15 and 41 in the sensitivity runs (`analysis/v2/diagnostic_channel_RO.json`). A user therefore learns more about Romania from Eurostat and UNHCR than from Romanian sources. The same holds for survey microdata: the UNHCR Microdata Library lists 16 datasets covering refugees in Romania (2022–2024, all under licensed access), and none of them comes from a Romanian public body (`cod/registru_surse.md`, read 8 December 2026). None of the 8 nationally published statistics is available in Ukrainian or English (diagnostic C5).

The do-no-harm flag is raised: 34 of the 42 non-zero cells in the IGI asylum sheet hold 1–4 persons (81%, 95% CI 67–90%), without rounding or suppression.

## 6. Data availability

The table below summarises what Romania's national channels release, and the paragraph after it explains what it means for a user.

| What | Finding | Source |
|---|---|---|
| Core statistics published nationally | 5 of 6 (S1, S2, S4, S5, S6); S4 only as one figure in an IGI press release (17.07.2026) | `analysis/v2/coduri_v2.json` |
| Produced but not published | 1 (S3 pending cases), transmitted to Eurostat | Eurostat `migr_asypenctzm` |
| Published as structured data | 3 of 6 | coding sheet |
| Structured releases covering the full population | 33.3%: the asylum sheet covers Ukrainians only, and the temporary-protection sheet counts permits, not the stock | `rezultate_v2.json → diagnostice_v2` |
| Open licence declared | 2 of 3 verified (data.gov.ro CC-BY-4.0); the INS TEMPO licence (S6) is not verified; the IGI site states only "Copyright" | CKAN catalogue, archived pages |
| Reusable without manual work | 0 of 3 structured files. The IGI series is split across 156 files, each sheet holds two tables side by side, and the census table (county breakdown of S6) has a title and blank rows above the header. | parsing test with `pandas` |
| Available in Ukrainian or English | 0 of 8 nationally published statistics | diagnostic C5 |

Availability in Romania is a problem of form more than of existence. Five of six statistics are released in some form, and the sixth is produced and sent to Eurostat. But only three are machine-readable, none of the structured files can be read by software without manual cleaning, and only a third of the structured releases cover the population they appear to describe. A researcher who wanted the monthly series of asylum applications would have to download 156 files and separate the two tables in each sheet, and would then find that the files count only one citizenship.

## 7. Feasibility

The pilot shows that the method can be applied with public evidence alone. Each component has a part that a script can do and a part that needs a person, as the table shows.

| Component | Can be automated | Needs a person | Romania pilot |
|---|---|---|---|
| D1 Availability | portal inventories (CKAN API); proof of production via Eurostat | national PDFs and websites | coded for all 6 statistics |
| D2 Format and licence | file formats from the portal catalogue | licence statements on producer sites | 1 unknown (S6 licence, INS TEMPO) |
| D3 Timeliness | release dates of portal series (CKAN `metadata_created`) | dates of PDF reports | measured for all published statistics except S6 (release date unknown) |
| D4 Disaggregation | headers of structured files | breakdowns in PDFs | coded per statistic × breakdown |
| D5 Metadata | presence of fields | whether they are *correct* (needs a reference) | 2 errors found by tests (H1, H2) |
| D6 Coherence | comparison with Eurostat (SDMX) | which national figure matches which concept | 6 of 6 slots coded |
| D7 Findability | stability (repeated HTTP checks) | links and calendars on producer pages | coded |

All the evidence is public and needs no login. In the Bulgaria and Poland pilots, one coder needed about 2.5–4 hours per country, more for a language the coder does not read. The automatable parts of D1, D2, D3 and D5 also ran on 31 countries through the European data portal at no cost (§8, finding 12), which makes a first screening possible for the whole of Europe.

Two conditions limit feasibility. First, the most informative codes, such as whether metadata are *correct*, need a reference and a person's judgement; this is where two coders and an agreement measure are needed. Second, outside the EU there is no Eurostat, so D6 needs another external reference, such as UNHCR; our benchmark shows that internal checks alone produce false alarms on every negative control.

## 8. What the tests found

The coding was accompanied by statistical tests, because several codes depend on claims that should be proven rather than assumed. Twelve findings came out of this work, each backed by a test or by a count that anyone can reproduce.

**1. An undocumented subpopulation.** IGI's monthly open-data sheet on asylum applications matches Eurostat's figure for *Ukrainian citizens* in 20 of 22 months, and the total in only 2 (McNemar exact, one-sided p = 6.1·10⁻⁵, two-sided 1.2·10⁻⁴, p_Holm = 3.0·10⁻⁴). The concordance is 0.99 with Ukrainians and 0.79 with the total (CCC). We chose the direction of the test after looking at the data, so it is post-hoc. IGI's own 2025 report confirms the finding: it mentions “37 applications by Ukrainian citizens”, exactly the sum of the twelve files. Read as a total, the file undercounts 2025 by 97% and October 2026 by 44%. In plain terms, a file that looks like the total number of asylum applications in fact counts Ukrainian applicants only, and nothing in it says so.

**2. The coverage changes for a while, without notice.** In July–August 2026 the same sheet follows the total, then goes back to Ukrainians in September and October. PELT, an algorithm that finds the points where a series changes, detects the July switch on its own, and the result is stable for penalties from 0.5× to 2×. A single change point, however, makes the episode look permanent; a model with a temporary window describes it exactly (audit 28.11.2026, A1).

**3. One number, two definitions.** IGI describes the December 2025 temporary-protection value (201,890) as permits issued since 2022, a cumulative count. Eurostat publishes it as an end-of-month stock. In 2024 the two sources differ by 9.8% (162,147 against 179,735). The difference matters: a stock counts the people protected on a given date, while a cumulative count adds up every permit ever issued, including people who have since left.

We tested whether the series really is cumulative, and **rejected** it. If it were a running total of permits, each month's increase would equal the permits granted that month. The OLS regression ΔStock = a + b·Grants gives a = −419 (95% CI −569 to −269) and b = 1.02, and the joint test of a = 0 and b = 1 gives F(2, 52) = 25.8, p = 1.7·10⁻⁸, robust to HAC errors. From the stock–flow identity, aggregate data identify only G − ΔS ≈ 419 − 0.02·G a month: net outflows after revisions and adjustments, not exits as such. Romania's ratio of stock to cumulative grants (0.93) is above that of 87% of countries; we do not call this retention, because no persons are followed. The stock never fell in 54 months. Under a pooled binomial this looks rare (p = 0.001), but not under a beta-binomial that lets countries differ (P = 0.13), so we treat it as exploratory. In a clustering of 31 countries (KMeans k = 3, silhouette 0.48), Romania sits with Hungary and Greece. Our conclusion is that this is a conflict of definitions, not an error in the data.

**4. Statelessness: three official numbers.** The 2021 Census publishes 61 stateless persons, self-declared, with small cells suppressed. The population statistics that INS sends to Eurostat show 297 on 1 January 2022 (between 268 and 319 a year since 2015), and the same series is published in TEMPO (matrix POP105B), which we missed until the source check of 3 December 2026. UNHCR reports 316 for 2021. No metadata explains the gaps, and IROSS warns that censuses based on self-declaration undercount statelessness.

**5. Annual totals differ by more than rounding allows.** The IGI and Eurostat annual asylum totals differ by +57 (2023) and +67 (2024). Both gaps are larger than rounding can produce. With integer values rounded to the nearest 5, each month is off by at most 2, so a year is off by at most ±24 (±30 under the continuous approximation). This is an arithmetic bound, not a probability; the original z-test (z = 11–13) is kept as a historical analysis. Eurostat's metadata explains the direction of the gap, because Dublin cases are excluded, but not its size. UNHCR differs again, by up to −7.4%.

**6. Published tables do not add up.** Every Eurostat value is rounded to 5. As a result, the parts by citizenship differ from the total in 95% of months (by up to 35 persons), the age groups in 40% of cells and the sex categories in 22%. Eurostat's dataset metadata (ESMS) does say that “Data are rounded to the nearest 5”. In the metadata we checked (the ESMS pages of the asylum datasets used here), it does not mention the consequence, that the parts may not add up to the totals.

**7. Small cells are published without protection.** In IGI's monthly asylum sheet, 81% of the non-zero cells contain 1–4 persons (95% Wilson CI 67–90%). The Census, by contrast, suppresses 387 small cells with “*”.

**8. More regular, but not faster.** The monthly files are not published significantly faster than the earlier weekly files (Mann–Whitney p = 0.27, Cliff's δ = 0.08). Regularity looks better (27/27 months against 83/97 weeks, Fisher p = 0.026), but not after the Holm correction, which adjusts the p-values because we ran 8 tests together (p_Holm = 0.077). A non-significant result is not proof that the two are equal: the difference in delay is 7 days, with a batch-bootstrap 95% CI of −8 to +18.

**9. Hard to find.** Over 12 realistic searches on data.gov.ro, the mean reciprocal rank (MRR) is 0.38. MRR averages 1 divided by the position of the first useful result, so 1 would mean the IGI statistics always come first and 0.5 that they come second. A search for “refugiați” returns 482 results but no IGI statistics in the top 50, “solicitanți azil” returns none, and “apatrizi” finds nothing. Across 116 documents (3,654 pages), **data.gov.ro is cited 0 times**.

**10. Headline totals agree, but figures are scattered.** Our NLP audit, an automatic extraction of figures from the text of reports, extracted 103 figures. All 10 that can be compared with Eurostat are within 5% of it. Of the rest, 49 describe a subgroup or another country, and 28 a partial period or no year, usually with no total next to them. A hand check of 40 cases gave a value precision of 85% (CI 71–93%) and 97.5% agreement on the audit decision. Two caveats apply: the sample was coded with a preliminary set of rules, and the second coder was AI-assisted. The classes are also very unbalanced (28 of 40 “not comparable”), so we report the balanced accuracy (0.99) and PABAK (0.75 for value correctness, κ = 0.25) as well. A fresh human check on the current rules is still to be done.

**11. Policy documents rarely say where their numbers come from.** Four national policy documents contain 24 statistical statements about displaced and stateless people. Only 4 name a source (IGI 3, Eurostat 1), and none cites INS. We **withdrew** an earlier finding that attribution fell from 56% to 8% between the two strategies: a second coding showed that the rule had counted “Responsabil: MAI prin IGI” as a source (κ = 0).

**12. The screening part costs nothing to scale.** We ran the automatable parts of D1, D2, D3 and D5 on 31 countries through data.europa.eu. Romania is 2nd on volume (424 datasets) and 6th on coverage, but 4th-lowest of 21 on metadata quality: 12% of its datasets are rated “good” by MQA, the portal's own metadata quality rating, against a median of 92%. And 38% of its datasets are operational records, such as transit centres and payments, and its statistics office publishes none of them. In 10 of the 31 countries, the statistics office does.

The tests form one family of eight, adjusted together with the Holm correction. A p-value is the probability of seeing a pattern at least this strong if it were due to chance alone; values below 0.05 are conventionally read as evidence, and the Holm correction makes each test stricter because several were run. We formulated H1 after looking at the data, so it is a post-hoc test: its p-value describes how strong the pattern is, not a pre-registered confirmation. The other tests check claims we made before testing them. H1–H6 test facts about the published data and do not depend on the scoring method.

| | Hypothesis | Test | Effect | p (Holm) | Verdict |
|---|---|---|---|---|---|
| H1 | Open-data asylum sheet = Ukrainians only | McNemar exact (one-sided); Wilcoxon | 20/22 months match Ukrainians; MAE 6.2 vs 81.8; temporary exception Jul–Aug 2026 | 3.0·10⁻⁴; 1.6·10⁻⁴ | Supported (post-hoc) |
| H2 | TP stock never falls, unlike other countries | Exact binomial vs pooled rate; beta-binomial | 0/54 falls vs 12% elsewhere | 4.0·10⁻³ (beta-binomial P = 0.13) | Exploratory; not a pure cumulative (joint test p = 1.7·10⁻⁸) |
| H3a | Monthly files are faster | Mann–Whitney, Hodges–Lehmann; batch bootstrap | median 17 vs 24 days; δ = 0.08 | 0.53 | Inconclusive |
| H3b | Monthly files are more regular | Fisher exact | 27/27 vs 83/97 | 0.077 | Not significant after Holm |
| H4 | IGI ≠ Eurostat beyond rounding (2024) | deterministic rounding bound (z-test historical) | +67 > ±24 bound | – (arithmetic) | Supported |
| H5 | Small cells unprotected | Wilson; Fisher CA vs PT | 81% of non-zero asylum cells | binomial vs 0 not meaningful | Supported descriptively (screening flag) |
| H6 | Source attribution fell (Data Use) | Fisher; Newcombe CI | initial rule invalid (κ = 0); corrected rule: 0/1 → 3/15 | 1.0 | **Withdrawn** |
| H7 | What drives the score | Monte Carlo (20,000 draws); Sobol indices | weights total effect 0.81, unknown codes 0.12, choice of statistics 0.06, lag thresholds 0.00; P(score ≥ 50) = 0.38 | – | Descriptive |

## 9. Supporting analyses

### 9.1 Who is behind the statistics

The exploratory analysis does not enter the score. It describes the population behind the statistics, which helps to read the indicators: a breakdown matters more when the population changes quickly. The statistical terms are explained in the glossary (§14).

| | Topic | Result |
|---|---|---|
| E1 | Volume | 27,775 applications from January 2022 to October 2026. By year: 12,360, 10,100, 2,400, 1,185 and 1,730 (2026, ten months). The peak was March 2022 (4,315). |
| E2 | Composition | Changed sharply over time (χ² = 12,054, df = 40, Cramér's V = 0.33). Concentration (HHI) went from 0.15 to 0.40 in 2026, and the number of citizenships fell from 43 to 22. |
| E3 | Sex and age | The shares of women (11–32%) and minors (9–30%) swing with the citizenship mix (Cochran–Armitage p < 10⁻⁵). Without the citizenship breakdown, changes in the sex and age shares are therefore hard to interpret. |
| E5 | Recognition | The crude rate rose from about 20% to about 50%, but within citizenships there is **no trend**: a quasi-binomial GLM on all 19 citizenships with ≥100 decisions gives OR = 1.00 a year (95% CI 0.97–1.04, p = 0.89). The rise comes **mainly** from composition: a Kitagawa decomposition 2022→2025 attributes 0.23 of the 0.29-point rise (78%) to composition and 0.07 (95% CI 0.04–0.09) to higher rates within citizenships, so a non-significant GLM year coefficient does not mean the whole change is composition. Citizenship matters most (V = 0.72): 0% for Bangladesh and Nepal, 90% for Palestine. |
| E6 | Pending cases | The backlog relative to inflow rose from 0.8 to 2.6 months (Kendall τ = 0.66, p = 7·10⁻¹²). |
| E8 | Seasonality | No clear seasonal pattern detected in applications (STL seasonal strength 0.14; Kruskal–Wallis p = 0.73), with few years and limited power. This is about the number of applications; publication delays were not modelled against workload. |

The recognition result (E5) is a good example of why breakdowns belong in the method. Without the citizenship breakdown, a reader would conclude that recognition rose; with it, the change turns out to come mainly from who applied.

### 9.2 Machine learning

We used machine learning where it can do a job that a person would do badly at scale: watching published series for silent changes.

| | Method | Result | Use for IncNav |
|---|---|---|---|
| M1 | PELT on the log-distance from two references | Single break, July 2026 | **Automatic monitoring** of published series for undocumented scope changes (D5, D6) |
| M2 | Isolation Forest + robust z-score | 8 months flagged by both (κ = 0.69) | A list of months that should carry an explanatory note |
| M3 | KMeans, Ward, PCA, bootstrap stability on 31 countries | Romania is unusual but not unique | Benchmarking reporting behaviour across countries |
| M4 | PELT on applications | 4 regimes: ≈910, 201, 85 and 440 a month | Context; each break merits a release note |

### 9.3 Text mining

The corpus has 116 documents, 3,654 pages and 1.3 million words (83 documents in English, 33 in Romanian). For the claim audit we used rule-based extraction, a scope classifier, year attribution and footnote filtering. The first run, without filters, flagged dozens of false “incoherences”. When we checked them by hand, they turned out to be subgroups, other countries or footnote numbers, and the classifier we built in response is now part of the method.

The citation footprint is small. data.gov.ro is cited 0 times. Eurostat appears in 11 of the 116 documents and never in IGI's, and INS appears in 8, mostly education and labour reports. We also ran NMF topic modelling on TF-IDF, with 8 topics per language; one Romanian topic is withheld because it consists of personal names, so 7 are reported (stability across random seeds 0.91–0.97, exploratory). The policy documents focus on funding and action plans, not on statistical indicators.

### 9.4 Do the indicators measure what they claim?

We ran an exploratory check of convergent and discriminant validity across 30 countries (`analysis/validitate.py`). We correlated our automated country score, the mean of the portal-based D1, D2, D3 and D5, with the World Bank Statistical Performance Indicators (SPI) for 2024.

| SPI pillar | Spearman ρ with IncNav score | 95% bootstrap CI |
|---|---|---|
| Pillar 2, data services (expected convergent) | −0.07 | −0.42 to 0.32 |
| Overall SPI | 0.31 | −0.07 to 0.63 |
| Pillar 3, data products | 0.23 | −0.14 to 0.57 |
| Pillar 4, data sources (expected discriminant) | 0.15 | −0.22 to 0.46 |

The result is inconclusive, and we report it as such. SPI scores vary little across these 30 European countries (overall SPI SD = 3.1), while our score ranges from 0 to 82 (SD 27.7). We found no clear association between overall statistical capacity and our score; with such a restricted range and n = 30, the test cannot tell whether capacity predicts how statistics on displaced and stateless people are disseminated.

Neither kind of validity is demonstrated. The pillar we expected to be unrelated (data sources, ρ = 0.15) is not clearly weaker than the one we expected to be related (ρ = −0.07); all intervals include zero and overlap. Part of the reason is the restricted range. Another part is that the cross-country score only screens portals: Finland, Portugal, Slovenia and Norway score low because nothing is harvested into data.europa.eu, although they may publish on their own websites. We therefore use the automated cross-country score for **screening** only, and keep manual coding, as in the Romania pilot, for the actual assessment.

### 9.5 Do the three hand-coded countries rank as general open-data indices predict?

The 30-country check above uses the automated screening score. For the three countries we coded by hand we compared the ranking with three independent indices of open data in general (`analysis/validitate_indici_generali.py`; values, sources and access dates in `analysis/validitate/V2_indici_generali_surse.csv`). With three countries this is an agreement of ranking over the three pairs of countries, not a correlation.

| | Poland | Romania | Bulgaria | Order |
|---|---|---|---|---|
| ODIN, overall (Open Data Watch, database of 9 Dec 2026) | 91 | 83 | 62 | PL > RO > BG |
| ODIN, openness | 98 | 85 | 61 | PL > RO > BG |
| Open Data Maturity 2025 (data.europa.eu), % | 97.8 | 74.9 | 62.9 | PL > RO > BG |
| SPI 2024, pillar 2 data services (World Bank) | 99.0 | 94.7 | 92.5 | PL > RO > BG |
| **Our I1, availability and findability** | **90.0** | **77.5** | **67.5** | **PL > RO > BG** |
| **Our score** | **74.1** | **47.2** | **55.0** | **PL > BG > RO** |

**Where we measure the same thing, we agree.** I1, the indicator closest to open data in general (is the statistic published, and can it be found), orders the three countries exactly as all four external measures do: 3 of 3 pairs. Poland is first everywhere.

**Where we measure what they do not, the order changes.** Our overall score agrees on 2 of 3 pairs: Romania and Bulgaria swap. The swap comes from the parts that are specific to statistics on displaced and stateless people: coherence with Eurostat (D6: Bulgaria 91.7, Romania 33.3), disaggregation (D4: 36.3 against 15.0) and timeliness (D3: 45.1 against 33.7). The swap is not firm: Romania is above Bulgaria in 16% of the 20,000 common scenarios (PILOT_INTERNATIONAL §3b).

**What it shows.** A country can be good at open data in general and still poor at publishing statistics on refugees and stateless people: Romania is 13th in the world in ODIN and in the "follower" group of Open Data Maturity, but scores 47.2 here. General indices cannot see this gap; this is what the dimension adds. The evidence is limited: three countries, and the external values are taken as published, without checking them.

### 9.6 Does the score detect change? Romania two years earlier

A monitoring indicator must move when dissemination changes, and only where it changes. We scored Romania again for a reference date exactly two years earlier, **24 November 2024** (window November 2022 – October 2024), with the same codebook, the same scorer and the same conventions as today (`analysis/v2/trecut/`).

**How the past was reconstructed.** Every change rests on a dated public source:
- the upload date of each IGI file on data.gov.ro, from the portal catalogue (139 weekly and monthly periods);
- the posting date of each IGI press release and annual analysis, from the IGI website's own API;
- Eurostat's current values for 2022 and 2023.

A month counts as released only when every day of it is covered by files uploaded by the reference date. This rule reproduces today's adjudicated codes exactly (24 of 24 months, median lag 14 days) before it is applied to the past. Items we cannot date for the earlier window keep today's code: metadata, findability, the INS table for stateless persons, licences and coverage. Where today's adjudicated sheet made a coding choice, the past follows it. A press release naming the top countries of origin is coded "no" for citizenship, and a cumulative count of permits issued is not compared with an end-of-year stock.

| | Nov 2024 | Nov 2026 | Change | 90% range of the change | Why |
|---|---|---|---|---|---|
| **Score** | **46.5** | **47.2** | **+0.7** | −8.9 to +7.9 | opposite moves underneath cancel out |
| D1 Availability | 58.3 | 75.0 | +16.7 | +16.6 to +16.7 | the stock of international-protection beneficiaries (S4) is published for the first time (IGI, July 2026); none was found for 2022–2024 |
| D3 Timeliness | 18.6 | 33.7 | +15.1 | +11.6 to +24.0 | S4 published and on time (+12.5); the S2 lag is unknown today but was known, and slow, in 2024 (+3.6) |
| D6 Coherence with Eurostat | 75.0 | 33.3 | −41.7 | −41.7 to −41.7 | in 2022–2023 IGI published asylum applications, decisions and a temporary-protection total, matching Eurostat within 3.3%; for 2025 it publishes no decisions and only a cumulative count |
| D2, D4, D5, D7 | same | same | 0 | 0 | same files, same sheets and breakdowns, same pages |

The 90% ranges come from 20,000 paired scenarios (`incertitudine_schimbare.py`). Each scenario uses the same variations as the main Monte Carlo: thresholds, the value of "partial", indicator weights and every unknown cell. It applies them to both dates at once.

**What it shows.**
- **The components detect change, and only where it happened.** D1, D3 and D6 move in the same direction in every scenario, and each move traces to a dated change in what IGI published. The four components whose sources did not change do not move.
- **The headline does not.** The overall score is practically unchanged, and its change is smaller than the method's own uncertainty, because a real gain and a real loss cancel out. This is the strongest argument for reporting the components, not the single number.
- **One real improvement is invisible.** IGI's data files did get more regular: 18 of 24 months were complete by the reference date then, against 24 of 24 now, and the median lag fell from 29.5 to 14 days. This does not show in D3:
  - for S1, the credit is set by the press releases, because the share of applicants the files cover is still unknown;
  - for S5, the files do not contain the stock at all.

  Establishing S1's coverage would let this improvement count.

**Variants.**
- Leaving the S2 lag unknown in 2024, as it is today, gives 47.1.
- Comparing the 2022 permit count with Eurostat's stock gives 48.4. That is the convention today's sheet applies to 2024 but not to 2025; the main variant uses the stricter one.

**Limits.**
- The past codes are AI-assisted from the dated sources and have not yet been checked by a person.
- Items without dated evidence are held at today's code, which can hide changes there.
- Eurostat values are those published today, after any revisions.
- Third-party files are kept in the private snapshot; `trecut/SURSE_trecut.csv` lists each with its URL, posting date and SHA-256 fingerprint.

### 9.7 Can a person find the figures? A findability test

D7 is coded from what the producer offers: a link from the statistics page to the data, the national portal, a release calendar and stable addresses. It does not measure the path a person takes. We therefore tested navigation directly, on the same two questions in the three countries:
- **T1:** how many people applied for international protection in 2025?
- **T2:** how many first-instance decisions were taken in 2025 (positive and negative)?

The answer keys are the national values of the adjudicated sheet: T1 RO 1,200, BG 3,895, PL 13,232; T2 BG 4,662, PL 7,587, and "not published" for Romania.

**Method** (`validare/gasire/`):
- A script starts at the home page of each asylum authority (IGI, SAR, UdSC). It follows every link, breadth-first, inside the authority's site, its own statistics portal and the national open-data portal. It renders pages in a browser when their menus are built by scripts.
- Every page up to 2 clicks deep was opened: 180 pages in Romania, 240 in Bulgaria and 1,078 in Poland, with no failures in Romania and Bulgaria and 2 in Poland. Every file linked from those pages that names 2025 or 2026 was read: 128, 168 and 80 spreadsheets, PDFs and documents. The search is therefore complete up to 3 clicks.
- A number within 2% of the key, next to a word about the task, is a candidate hit. **Every candidate was then read in its context** (`rezultate/verificari_manuale.json`). This matters: in Poland the first automatic hits were residence permits and visas, and in Romania a chart axis tick of "1200".
- Breadth-first search finds the fewest clicks, so the results are a lower bound on a person's effort.

| | Statistics page | 2025 applications (T1) | 2025 decisions (T2) | D7 |
|---|---|---|---|---|
| **Romania** | **not reachable within 3 clicks** | 3 clicks, inside the annual analysis PDF ("1,199 asylum applications") | not published | 80.0 |
| **Bulgaria** | 1 click | 2 clicks, a row in the statistics spreadsheet | 2 clicks, but **not printed**: refugee 62 + humanitarian 897 + refusals 3,703 = 4,662; the file's own "total decisions", 7,090, adds 2,428 discontinued procedures | 60.0 |
| **Poland** | 1 click | 3 clicks, the 2025 annual summary (via the site map; deeper through the menus) | 3 clicks, **not printed**: Geneva 311 + subsidiary 3,357 + tolerated 0 + negative 3,919 = 7,587 | 80.0 |

**What it shows.**
- **D7 misses depth.** Romania's statistics page links to the open data, which is why D7 gives it 80. But the page itself cannot be reached from the home page within 3 clicks, and the 2025 figure is found only on page 9 of a 12-page annual analysis PDF, at 3 clicks. Bulgaria, coded lowest on D7 (60), is the easiest to navigate: statistics page at 1 click, figures at 2. Bulgaria's lower D7 comes from two elements coded "unknown" (its national portal), not from its site.
- **Found is not the same as usable.** In Bulgaria and Poland the decisions total comparable with Eurostat is not printed; a reader must add three or four columns. In Bulgaria the printed total is a trap: it is 52% higher because it counts discontinued procedures. This is a D5 (metadata) problem as much as a D7 one.
- **Romania's figure turns up in unexpected places.** The same 1,199 also appears in three EU-funding guides and a clarification note: easier to meet by accident than to find on purpose.

**Sensitivity.** If D7 had a sixth element, "the statistics page is at most 2 clicks from the home page", D7 would be RO 66.7, BG 66.7, PL 83.3. The scores would be RO 44.9 (−2.3), BG 56.1 (+1.1), PL 74.7 (+0.6). The order and Romania's "low" category do not change. We report this and do not change the official method: the codebook was fixed before the test, and a new element should be validated on more countries first.

**With people.** The same tasks are ready in the Validation Lab (`validare/utilizatori.html?set=tari`). Each participant starts on the authority's home page, may use the site and its own search but no web search engine, and works against a 10-minute timer. The analysis is written (`analiza_gasire.py`); it reports the share of right answers, time, clicks, give-ups, and how many people took Bulgaria's 7,090 for the answer. There are **no participants yet**, so no human results are reported. The protocol is `validare/gasire/PROTOCOL_FINDABILITY_TEST_EN.md`.

**Limits.**
- The crawl measures the shortest path, not the path people take.
- It does not read images or maps, so a figure shown only in an interactive map, as on migracje.gov.pl, is missed.
- It was run once, on 9 December 2026; sites change.
- The hit checks are AI-assisted readings and have not yet been checked by a person.
- A web-search variant was dropped: the search engine flagged our automated queries as bot traffic, and we did not try to get around that.

## 10. What Romania could do

A score is useful only if it points to concrete action. We applied each proposal to Romania's real codes and scored the result again with the same engine. The table gives the exact Shapley value of each proposal (`analysis/incnav_x/results/twin.json`), that is, its average contribution over all the orders in which the proposals could be adopted. The values add up to 52.8 = 100 − 47.2. They are simulations on the coding model, not causal effects. Taken in the order of the policy page, the score goes from 47.2 to 84.6 after the first 12 proposals, 92.9 after 14 and 100 after 18.

| # | Who | Proposal | Type | Shapley (points) |
|---|---|---|---|---|
| 1 | IGI | Temporary-protection stock as open data, labelled as a stock | publish | +10.08 |
| 2 | IGI | Pending asylum cases | publish | +8.80 |
| 3 | IGI | Quarterly, structured first-instance decisions by citizenship | publish | +7.81 |
| 4 | IGI | Asylum applications for all citizenships, with age | publish | +4.00 |
| 5 | IGI | Release calendar | publish | +3.33 |
| 6 | IGI | All tables by sex and standard age classes | publish | +2.71 |
| 7 | IGI | Disability breakdown (Washington Group) | **new collection** | +2.64 |
| 8 | IGI | Stock of beneficiaries of international protection | publish | +2.54 |
| 9 | IGI | County breakdown | new tabulation | +1.94 |
| 10 | IGI | Population and definitions stated correctly in every file | publish | +1.85 |
| 11 | IGI | Methodology notes | publish | +1.85 |
| 12 | INS | Stateless persons: open licence and an up-to-date annual release | publish | +1.84 |
| 13 | IGI | Decisions reconciled with Eurostat | publish | +1.39 |
| 14 | IGI | Pending cases and stocks by citizenship | new tabulation | +1.11 |
| 15 | IGI | Applications reconciled with Eurostat | publish | +0.92 |
| 16 | IGI | Direct links from the statistics page to the files | already in place | 0 |
| 17 | IGI | Stable statistics pages | already in place | 0 |
| 18 | INS | Stateless persons by age | already in place | 0 |
| ! | IGI | Small-cell protection (rounding to 5, secondary suppression) | publish | 0 (removes the flag) |
| – | IGI, INS | Summaries and metadata in Ukrainian and English | publish | 0 (diagnostic C5) |

Most proposals need no new data. Only one proposal needs new data collection, the disability breakdown. Two are new tabulations of data the institutions already hold, and three are already in place (0 points). All the others publish, document or link data that already exist, and most of these data already go to Eurostat. Breakdowns by county, disability, sex and age raise the modelled disclosure risk, so the small-cell protection should come first.

## 11. What the pilot changed in the method

The pilot was not only a test: several things we found in Romania changed the method itself. The table lists each piece of evidence and the change it led to.

| Evidence from the pilot | How the method answers it |
|---|---|
| A structured file silently covers a subpopulation (H1, M1) | D5 scores population and concept as *correct*, not just present; each release is credited by the share of the population it covers (here the file does not state it, so its coverage is coded unknown; `CODEBOOK.md` §0) |
| The same figure has two definitions (H2, E10) | D5 concept = partial; the D6 slot scores 0 as "not comparable", not as an error |
| Small cells published unprotected (H5) | Do-no-harm flag beside D4, outside the score; justified suppression never penalised |
| Disability named in the Task Outline | D4 has 5 breakdowns |
| INS publishes stateless persons (TEMPO POP105B; the 2021 Census by county) | INS counted as a national channel for S6 |
| S3 reaches Eurostat but is not published nationally | D1 counts it as a dissemination gap; the diagnostic separates "produced but not published" |
| Annual statistics judged by a monthly threshold | D3 thresholds by legal periodicity (30/45/90 days) |
| IGI site reachable only on retry | D7 stable site = partial, not 0 |
| Search vocabulary mismatch (MRR 0.38) | Kept as a diagnostic, not scored: search results are not reproducible |
| Fragmented figures in documents (NLP) | The claim audit stays a diagnostic; D6 uses 6 fixed slots so that it can be reproduced |
| Volume ≠ coverage (31 countries) | Coverage is counted on the core statistics, never on dataset counts |
| Tables do not add up (E9) | Reported as a finding; not scored, because rounding is a protection measure |

Some of our first claims did not survive testing, and withdrawing them is part of the method. We first said that **the temporary-protection series is cumulative**; the joint test rejects a purely cumulative series (p = 1.7·10⁻⁸), and the data show net outflows after revisions, not exits as such (H2). We said that **publication became faster after 2024**; the difference is not significant (H3a). We said that **INS publishes nothing** on these populations, which was wrong: INS publishes stateless persons, once a year in TEMPO (POP105B) and in the 2021 Census. We expected **national PDFs to be less accessible**, but they are as good or better on tagging and language (Mann–Whitney p = 0.98).

We also claimed that **recognition rose within citizenships**. That was an artefact of keeping only the top 10 citizenships and of an over-dispersed binomial model; with all 19 citizenships and a quasi-binomial model there is no trend within citizenships (OR 1.00, p = 0.89). Finally, we claimed that **source attribution fell between the two national strategies**, from 56% to 8%. The rule had counted “Responsabil: MAI prin IGI” as a source, as the second coding showed (κ = 0), so the claim was withdrawn (H6).

## 12. Limitations and remaining work

**Coding.** The per-statistic codes were extracted with AI assistance, then coded blind by two team members (lab task V, κ 0.50), and their disagreements were adjudicated at the source on 8–9 December 2026 by two University of Bucharest professors from outside the team; codes on which the two coders agreed were not re-checked from outside. Agreement between the two people is only moderate, so the exact value of the score should be read with caution, even though the category is robust. Some codes need judgement: partial codes are varied in the Monte Carlo between 0.25 and 0.75, and a second coding pass on the NLP sample, AI-assisted rather than done by a second person, gives Cohen's κ = 1.0 on the year, 0.66 on the audit decision and 0.25 on “value correct”, a criterion the two coders read differently. On H6, the second coding invalidated the attribution rule (finding 11). The corrected Data Use rule was then checked on a fresh sample coded blind by two professors from the University of Bucharest (Marian Necula and Viorel Mihăilă) (lab task A, 66 sentences): no false detections, but it finds only 2 of 18 statistical statements, so the Data Use counts in the bonus are lower bounds. A human coder working on fresh samples remains the check we recommend, and ideally the coding would be done or reviewed by UNHCR or EGRISS specialists, who know how each population is recorded.

**Normative choices.** The delay thresholds are conventions set from the legal periodicities. The indicator weights are a normative choice and drive most of the uncertainty for Romania and Poland (Sobol total effect 0.81 and 0.75; for Bulgaria the unknown codes dominate, 0.74). The selection of 6 statistics is also ours (made in close consultation with two University of Bucharest professors), and it adds about 6% of the uncertainty for Romania, after the weights and the unknown codes; an EGRISS or UNHCR statistician should still review it.

**Access to sources.** The codes depend on the producers' websites answering when we checked them. When the sources were first downloaded (23–24 November 2026), the IGI website returned HTTP 502 for about 15 minutes, and its files were retrieved on retry and archived. The official INS TEMPO address (`https://statistici.insse.ro/tempo-online/`) did not respond; the database answered only at `http://statistici.insse.ro:8077`, and its automated export gave table descriptions without values, so the series were read by hand. This is why the release date and licence of S6 stay unknown. Eight context sources (IOM DTM, UNHCR's Annual Overview 2024 and Prioritization Survey, UNHCR's weekly archive, OECD, UNESCO, the GSBPM text and the AMIF monitoring committee) refused automated access (403, 502, 503 or no answer) and are listed as not obtained in `_evidenta/inventar_dovezi.csv`; none of them feeds the score. A failed access is never coded 0 on its own.

**Reproducible, but restrictive.** Reproducibility here is strict: the rules are deterministic, the evidence is archived with SHA-256 fingerprints and the random seed is fixed, so the same coding sheet always gives the same score. The price is that every code is set by hand on a snapshot. Extending the method to many countries, or refreshing it often, would need automated extraction (scraping or an AI model), and that makes the codes probabilistic: each would carry an error rate, to be measured against human coding and reported with the score.

**Data.** The samples are small: 22 months for H1, 27 monthly files and 4 years for H4, which is why we used exact and non-parametric tests. Eurostat values are rounded and may be revised after the access date, so the results hold at the extraction date. The cross-country measures depend on what each country harvests into data.europa.eu, and 8 countries have no matching dataset there. The Census measures statelessness by self-declaration, which differs from the IROSS concept.

**Questions for the institutions.** Some findings need an answer that only the producers can give. IGI could explain why the open asylum sheet covers Ukrainian citizens only and why July–August 2026 follow the total, whether “cumulative” (201,890) is meant as a stock, and the 2024 gap with Eurostat. INS could confirm the release date and the reuse licence of TEMPO matrix POP105B, which would settle the S6 licence and release lag, two of the six unknown codes.

**Transparency.** The NLP extraction uses no large language models: its rules are public and run offline. Separately, the per-statistic codes and the second coding pass were AI-assisted, and we say so wherever they are used. Ukrainian citizenship is never used as a proxy for protection status.

## 13. Reproducing this analysis

The raw data are not in git; `data/team4/DATE_BRUTE.md` explains where they are and how to get them. The random seed is fixed at 2026, and two consecutive full runs give identical values.

| What | Command (from the repository root) | Expected |
|---|---|---|
| Scores | `cd data/team4 && python analysis/v2/metodologie_v2.py` | Romania 47.2, Bulgaria 55.0, Poland 74.1 in `analysis/v2/rezultate_v2.json` |
| Tests, EDA, ML, NLP, 31 countries, validity, accessibility | `bash data/team4/run_all.sh` | outputs in `data/team4/analysis/*/` |
| The app | `python -m http.server 8765 --bind 127.0.0.1`, then open http://127.0.0.1:8765/ | the Analysis page (`pages/analiza.html`) shows the analysis with all charts |

We tested this with Python 3.12.10 on Windows 11; Python ≥ 3.9 is required, and the packages are pinned in `data/team4/analysis/requirements.txt`. The figure files in `analysis/*/` carry Romanian labels, and the Romanian versions of this report are in `ro/`. The full step-by-step guide, including how to apply the method to another country, is the replication documentation (`4_REPLICATION.md`).

| Part | Script | Outputs |
|---|---|---|
| Scores, diagnostics, Monte Carlo, Sobol | `analysis/v2/metodologie_v2.py` | `analysis/v2/` |
| Hypothesis tests H1–H7 | `analysis/statistica.py` | `analysis/statistica/` |
| Exploratory analysis E1–E10 | `analysis/eda.py` | `analysis/eda/` |
| Machine learning M1–M4 | `analysis/ml.py` | `analysis/ml/` |
| Text mining N1–N6 | `analysis/nlp.py` | `analysis/nlp/` |
| 31-country scalability test | `analysis/comparatie_tari.py` | `analysis/tari/` |
| Validity check vs World Bank SPI | `analysis/validitate.py` | `analysis/validitate/` |
| PDF accessibility and portal findability | `analysis/accesibilitate.py` | `analysis/accesibilitate/` |
| Proposal simulations (Shapley) | `analysis/incnav_x/integrate.py` | `analysis/incnav_x/results/twin.json` |

## 14. Glossary

**Codes used in this report**

| Code | Meaning |
|---|---|
| S1–S6 (S7) | The core statistics: S1 asylum applications, S2 first-instance decisions, S3 pending asylum cases, S4 international protection stock, S5 temporary protection, S6 stateless persons; S7 internally displaced persons, only where a country has them |
| D1–D7 | The components: D1 availability, D2 format and licence, D3 timeliness, D4 disaggregation, D5 metadata, D6 coherence, D7 findability |
| I1–I3 | The indicators: I1 availability and findability (D1, D7), I2 open and documented format (D2, D5, D6), I3 timeliness and detail (D3, D4) |
| C1–C5 | The diagnostic outside the score: C1–C4 compare the national and the international channel, C5 the languages |
| H1–H7 | The hypotheses we tested (§8) |
| E1–E8, M1–M4, N1–N6 | Exploratory analyses, machine-learning analyses and text-mining analyses |
| Lab tasks E, P, V, A | Done: two team members coded E, V and P blind (8 Dec 2026), and the 82 disagreements were adjudicated at the source by two professors from the University of Bucharest (Marian Necula and Viorel Mihăilă), 8–9 Dec 2026. The same professors coded task A (is this a statistic?) blind. Still open: a second independent coder on task A, and the NLP extraction check |

**Institutions, sources and standards**

| Term | Meaning |
|---|---|
| IGI | General Inspectorate for Immigration (Inspectoratul General pentru Imigrări), Romania's immigration and asylum authority |
| INS, TEMPO, POP105B | National Institute of Statistics; TEMPO is its online database; POP105B is one of its tables (population by citizenship) |
| data.gov.ro, CKAN | Romania's national open-data portal; CKAN is the software it runs on |
| Eurostat, UNHCR | The statistical office of the European Union; the UN Refugee Agency |
| EGRISS | Expert Group on Refugee, IDP and Statelessness Statistics, which wrote the international recommendations IRRS (refugees), IROSS (stateless persons) and IRIS (internally displaced persons) |
| ODIN | Open Data Inventory, a rating of how open national statistics are |
| SPI | The World Bank's Statistical Performance Indicators |
| Reg. 862/2007 | The EU regulation on statistics on migration and international protection, which sets how often the figures must be produced |
| Temporary protection | The EU status given to people fleeing the war in Ukraine |
| Stock, flow, cumulative | A stock counts people on a given date; a flow counts events in a period (such as applications); a cumulative count adds up all events since a start date |
| Do-no-harm flag | A warning, outside the score, that published tables contain cells of 1–4 persons who could be identified |
| SDMX, MQA, SHA-256 | A standard format for exchanging statistics; the metadata quality rating of data.europa.eu; a digital fingerprint that shows a file has not changed |

**Statistical terms**

| Term | Meaning |
|---|---|
| Monte Carlo simulation | Repeating a calculation many times with randomly varied inputs, to see how much the result moves |
| 90% interval | The range in which the result falls in 90% of the simulated runs |
| Sobol index | The share of the variation of the score that comes from one source, such as the weights; 0.81 means 81% |
| Shapley value | The average gain a proposal brings over all the orders in which the proposals could be adopted |
| p-value, Holm correction, post-hoc | The probability of a result at least this strong by chance; an adjustment that makes each test stricter when several are run; a hypothesis formed after seeing the data |
| CI (confidence interval) | The range of values compatible with the data, here at 95% |
| McNemar, Wilcoxon, Mann–Whitney, Fisher, Kruskal–Wallis, Cochran–Armitage | Standard tests that compare paired or independent groups without assuming a normal distribution |
| CCC, MAE | Lin's concordance coefficient, the agreement between two series (1 = identical); mean absolute error, the average gap between them |
| Cohen's κ, PABAK, balanced accuracy | Measures of agreement between two coders beyond chance (1 = perfect, 0 = chance), with corrections for unbalanced classes |
| OLS, HAC | Ordinary least-squares regression; standard errors that remain valid when monthly errors are correlated |
| Binomial, beta-binomial | Models for counts of events; the beta-binomial allows countries to differ |
| Cliff's δ, Hodges–Lehmann | The size of a difference between two groups; an estimate of the typical difference |
| χ², Cramér's V, HHI | A test of association; its strength from 0 to 1; a concentration index from 0 (spread out) to 1 (one group only) |
| GLM, OR, Kitagawa decomposition | A regression model for rates; the odds ratio (1.00 = no change); a method that splits a change into an effect of composition and an effect of rates |
| Kendall τ, STL | A measure of trend; a method that separates the seasonal pattern of a series |
| PELT, Isolation Forest, KMeans, Ward, PCA, silhouette | Algorithms that find change points, unusual months and groups of similar countries; silhouette measures how well the groups are separated |
| MRR | Mean reciprocal rank: the average of 1 divided by the position of the first useful search result |
| NLP, TF-IDF, NMF | Automatic processing of text; a way to weight words; a method that finds topics in documents |
