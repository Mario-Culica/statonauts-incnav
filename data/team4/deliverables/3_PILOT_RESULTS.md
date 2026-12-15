# Romania pilot: results
**UNHCR Datathon 2026 · Statonauts (Team 4) · IncNav – Data Dissemination**

Short report (the full analysis, 24 pages, is [`3_FULL_ANALYSIS_EN.md`](3_FULL_ANALYSIS_EN.md) and sits with the supporting files). Every figure here comes from `analysis/v2/rezultate_v2.json`.

## 1. The indicator we tested, and why

We tested the whole Data Dissemination score on Romania, with its three indicators:

- **I1 Availability and findability**: is the statistic published nationally, and can a user get to it?
- **I2 Open, documented format**: is it machine-readable, openly licensed, correctly described and consistent with Eurostat?
- **I3 Timeliness and detail**: does it come out on time and regularly, and with which breakdowns?

These three answer the questions the Task Outline asks for this dimension: findable in an open format, how often updated, how far disaggregated. They are built from seven components (D1–D7), each checked on six core statistics about forcibly displaced and stateless people: asylum applications (S1), first-instance decisions (S2), pending cases (S3), international protection (S4), temporary protection (S5) and stateless persons (S6).

We tested all three together rather than one, because a design is only useful if it works on a real country from start to finish. Romania was the pilot. Bulgaria and Poland were then coded with the same sheet to see whether the method tells countries apart.

## 2. Data sources and evidence

**Period.** Evidence collected 24–30 November 2026, sources checked again on 3 December 2026, the codes re-coded blind by two team members, and their disagreements adjudicated at source on 8–9 December 2026 by two professors from the University of Bucharest (Marian Necula, formerly at INS, and Viorel Mihăilă). The result describes the system at that extraction date.

**Coverage.** Only the national channels earn points:

- **IGI** (General Inspectorate for Immigration): statistics pages, the monthly asylum Excel files on data.gov.ro, the IGI Evaluation 2024 (PDF) and press releases.
- **INS** (National Institute of Statistics): TEMPO matrix POP105B (stateless persons, 2014–2025) and the 2021 Census, table 1.18.

Eurostat and UNHCR are used only as references, to check national figures and for the channel diagnostic. Internally displaced persons (S7) do not apply to Romania.

**Evidence.** Every file and page was archived and fingerprinted with SHA-256, giving a public register of 333 records. Each code in the coding sheet points to its file and gives a one-line reason.

## 3. Results and how they were calculated

**Romania scores 47.2 out of 100, in the “low” band.**

| | Value | How it is computed |
|---|---|---|
| D1 Availability | 75.0 | 4.5 of 6 statistics released nationally (S3 is not; S2's coverage is unknown) |
| D7 Findability | 80.0 | 4 of 5 checks met; no release calendar |
| **I1** | **77.5** | mean of D1 and D7 |
| D2 Format and licence | 18.8 | weighted by the share of the population each release covers |
| D5 Metadata | 66.7 | 4 of 6 elements present *and correct* |
| D6 Coherence with Eurostat | 33.3 | 2 of 6 fixed comparisons within tolerance |
| **I2** | **39.6** | mean of D2, D5 and D6 |
| D3 Timeliness | 33.7 | half delay score, half regularity over 24 months |
| D4 Disaggregation | 15.0 | share of applicable breakdowns, weighted by coverage |
| **I3** | **24.4** | mean of D3 and D4 |
| **Score** | **47.2** | (77.5 + 39.6 + 24.4) / 3 |

An unpublished statistic scores 0 on every element, so the denominator is always 6 and publishing more can never lower the score. A release gets credit only for the share of the population it covers.

**Why the score is low.** Five of six statistics exist nationally in some form, so availability is good. Almost everything after that is weak. The open asylum file counts Ukrainian applicants only (1,122 of 2,915, or 38.5%) and does not say so. The 38.5% is our own finding: the code for S1's coverage stays “unknown” because the release itself does not state what it covers. With our estimates instead of “unknown”, the score is 48.4, in the same band. The temporary-protection file counts permits issued, not the people currently protected. Decisions appear only in a yearly PDF. On paper these files look good, but they earn little because they cover only part of the population.

**Same method, two more countries:** Bulgaria 55.0 (high), Poland 74.1 (high). Poland is clearly above both. Romania and Bulgaria fall in different bands but cannot be told apart statistically: Romania is above Bulgaria in 16% of the 20,000 common scenarios. This is why we report probabilities, not only bands.

**Beside the score.** Judged through the national channel, the same 13 statistics score 49; through Eurostat and UNHCR they score 66. A user learns more about Romania from international sources than from Romanian ones.

## 4. Data availability

| What | Finding |
|---|---|
| Core statistics published nationally | 5 of 6; S4 only as one figure in a press release (17.07.2026) |
| Produced but not published | S3 pending cases, sent to Eurostat only |
| Structured (machine-readable) | 3 of 6 |
| Reusable without manual cleaning | 0 of 3: the asylum series is split across 156 files with two tables per sheet |
| Open licence | data.gov.ro files CC BY 4.0; IGI site states only “Copyright”; INS TEMPO licence not verified |
| In Ukrainian or English | 0 of 8 nationally published statistics |

**Easy to find:** the monthly IGI files, which are listed on data.gov.ro and linked from the IGI statistics page. **Hard to find:** decisions and the temporary-protection stock, which sit inside a PDF report, and the IGI statistics page, which is more than 3 clicks from the IGI home page. **Gaps:** pending cases are not published nationally at all, and there is no release calendar.

The method itself was feasible: everything is public and needs no login, and one coder needed about 2.5–4 hours for a first coding of each country in the Bulgaria and Poland pilots. A second person then coded it blind and the differences were settled at source, which took longer.

## 5. Limitations and confidence

- **Access to sources.** When the sources were first downloaded (23–24 November 2026), the IGI website returned HTTP 502 for about 15 minutes (files retrieved on retry), and the official INS TEMPO address did not respond, so its values were read by hand at port 8077. Eight context sources refused automated access; none feeds the score. A failed access is never coded 0.
- **Unknown codes.** Six codes stay unknown: licence of S1 and S6, release lag of S2 and S6, coverage of S1 and S2. The two for S6 follow from the TEMPO problem; the other four, from releases that do not state them. At 0.5 they give 47.2; at 0 or 1, 42.1 or 55.4.
- **Weights.** Romania's indicators are far apart (77.5, 39.6, 24.4), so the weights explain about 80% of the spread in the simulations (Sobol total index 0.81). We weight them equally, so that no question counts more because it has more components.
- **Coding.** Codes were extracted with AI assistance, coded blind by two team members (κ 0.50, moderate) and their disagreements adjudicated at source by two University of Bucharest professors; codes on which the coders agreed were not re-checked from outside. Ideally the coding would be done or reviewed by UNHCR or EGRISS specialists.
- **A snapshot.** The codes describe the sources on 24–30 November 2026, and the sources change without notice: the IGI asylum sheet followed the full total only in July–August 2026. Eurostat rounds its figures to 5 and revises them.
- **Reproducible, but restrictive.** The rules are deterministic, so the same coding sheet always gives the same score, but only for a snapshot coded by hand. Automating the coding for many countries would make the codes probabilistic, to be reported with error rates.
- **Selection.** The six statistics are our selection, informed by IRRS and IROSS and made in close consultation with the same two professors; EGRISS publishes no official list, so an EGRISS or UNHCR statistician should still review it.

**Our confidence.** Across 20,000 simulations that vary these choices, the score falls in 31.3–67.6 in 90% of runs and stays below 50 in about 62% of them (P(score ≥ 50) = 0.38). We are fairly confident that Romania is in the low band, but not certain. This is an exploratory test of the method, not an official IncNav assessment of Romania.
