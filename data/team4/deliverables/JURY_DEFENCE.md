# Jury defence · 57 questions

Each answer gives the short reply (say this), the technical detail (if asked again), the evidence file and what **not** to claim. Rapid sheet at the end (one page).

Romania 47.2; values from `analysis/v2/rezultate_v2.json`.

## A. Concept and scope

| # | Question | Short answer | Technical detail | Evidence | Do not claim |
|---|---|---|---|---|---|
| 1 | What exactly do you measure? | Whether official statistics about forcibly displaced and stateless people in Romania are released in a usable, documented, coherent and safe way. | 7 components grouped in 3 indicators (I1 Availability and findability = D1 + D7; I2 Open, documented format = D2 + D5 + D6; I3 Timeliness and detail = D3 + D4) | `CODEBOOK.md` §0, §2 | that we measure inclusion of people themselves |
| 2 | Why 3 indicators and not 7? | The mentor recommended fewer headline indicators; the 7 components stay visible underneath. | score = mean of the 3 indicators (77.5, 39.6, 24.4) = 47.2, so weights do not depend on component counts | `CODEBOOK.md` §2 | that the aggregation rule does not matter |
| 3 | Why is the language/channel part a “diagnostic” and not an indicator? | It explains *why* scores are low (national channels 49 vs international 66; 0 of 8 in Romanian+English) but would double-count D2–D5. | decision tree §5 | `CODEBOOK.md` §5 | that it is scored |
| 4 | Which populations? | S1–S7: refugees, asylum seekers, temporary protection, subsidiary protection, stateless, returnees; IDPs not applicable to Romania. | IRRS/ISRS concepts; citizenship never used as status | `CODEBOOK.md` §1 | “official EGRISS list” |
| 5 | How is this different from Data Production? | Production asks whether a statistic exists; Dissemination asks whether an existing one is released usably. | S3 is produced (sent to Eurostat) but not released nationally, so D1 penalises dissemination | `CODEBOOK.md` §5 | that there is zero overlap in other countries |
| 6 | Different from Data Use? | Use asks whether released numbers inform decisions; we pilot that separately in the bonus. | document-level indicator, 3 of 4 policy documents contain FDP statistical statements | `5_BONUS_EXTENSION.md` §1 | that use was validated by humans |
| 7 | Does it follow the Background paper definition? | Yes: timely, accessible, documented, disaggregated, confidentiality-protected, each mapped to components. | Background paper p. 2 | `CODEBOOK.md` §4 | — |
| 8 | Why Romania? | Pilot country set by the task; a major host of people under temporary protection from Ukraine. | UNHCR portal series | `registru_surse.md` | — |
| 9 | What would a perfect system score? | 100; tested with a hypothetical system. | 6 scenario tests incl. “nothing national”, “PDF only”, “wrong definition” | `pages/audit.html` | — |
| 10 | Is a low score bad for refugees? | Not directly; it means decision-makers and the public see less. | — | rationale | causal claims on outcomes |

## B. Method and scoring

| # | Question | Short answer | Technical detail | Evidence | Do not claim |
|---|---|---|---|---|---|
| 11 | How is each cell coded? | Per statistic: published (yes/no), structured format, open licence, lag and regularity, each breakdown, and the share of the population the release covers; reason and archived evidence mandatory. | blank sheet `analysis/v2/coding_sheet_v2_blank.csv` | `CODEBOOK.md` §0, §2 | — |
| 12 | Why are thresholds 25/50/75? | Conventions, labelled as such; not calibrated. | class C in threshold table | `CODEBOOK.md` §3 | that they are validated |
| 13 | Why equal weights? | No evidence for unequal weights; ODIN and SPI also use unweighted means. | equal weights on the 3 indicators; Dirichlet(1) 90% range 31.3–67.6. The weights drive most of the variance (Sobol total effect 0.81) | `CODEBOOK.md` §3, `METHODOLOGY_AUDIT_V2.md` §5 | that weights are optimal |
| 14 | Can timeliness be high when little is published? | No. D3 is measured per statistic with the fixed denominator, so an unpublished statistic gives 0 and D3 cannot exceed availability (the ODIN rule: openness cannot exceed coverage). | D3 = 33.7, with lag thresholds by periodicity (30 / 45 / 90 days) | `CODEBOOK.md` §2 | — |
| 15 | How uncertain is the score? | Monte Carlo 31.3–67.6, P(≥ 50) = 0.38; bounds for the six unknowns (licence of S1 and S6, release lag of S2 and S6, coverage of S1 and S2) 42.1–55.4. | Python and the browser engine agree | `METHODOLOGY_AUDIT_V2.md` | a precise rank |
| 16 | What does “nepublicat” vs 0 mean? | Not published is a finding and scores 0. What we could not measure is unknown: it takes 0.5, with bounds. Romania has six unknowns (licence of S1 and S6, release lag of S2 and S6, coverage of S1 and S2): 42.1–55.4. | — | `CODEBOOK.md` L1, `rezultate_v2.json` | that unknown = 0 is ideal |
| 17 | What is the main finding? | The IGI monthly sheet's scope is undocumented; it diverged from Eurostat in Jul–Aug 2026. | H1: 20 of 22 months consistent; McNemar p_Holm 3.0e-4 | `3_FULL_ANALYSIS_EN.md`, `pages/audit.html` | that IGI is wrong or switched permanently |
| 18 | Is H2 significant? | Yes, jointly (F 25.8, p 1.7e-8); the beta-binomial check is weaker (P 0.13). | both reported | `AUDIT_REPORT.md` | “exits” wording (withdrawn) |
| 19 | And H3b? | Not significant after Holm (p 0.077). | — | `AUDIT_REPORT.md` | that it is confirmed |
| 20 | How much of differences is composition? | About 78% (Kitagawa decomposition). | — | `audit_v2.py` A-section | — |
| 21 | What are the interventions? | 18 ordered proposals, each naming who acts. They take Romania 47.2 → 84.6 (first 12) → 92.9 (14) → 100 (18). | full path 49.0, 52.8, 55.3, 62.8, 71.9, 71.9, 75.2, 77.1, 79.6, 81.4, 81.4, 84.6, 92.0, 92.9, 96.5, 98.1, 98.1, 100.0 | `rezultate_v2.json → interventii_RO_v2`, `METHODOLOGY_AUDIT_V2.md` §4 | costs or timelines; a forecast |
| 22 | Why do the last ones matter? | 13 (decisions quarterly, structured, by citizenship) and 14 (asylum totals reconciled) take 84.6 to 92.9. 15–18 add breakdowns that Eurostat mostly already receives and reconcile decisions with Eurostat, closing the gap to 100. | sex and age for the protection stock would be a new tabulation | `rezultate_v2.json` | that all 18 are free |
| 23 | Did you audit yourselves? | Yes: 34 issues logged, over-strong claims withdrawn. | AUD-01…AUD-34 | `AUDIT_REPORT.md` | that the audit was external |
| 24 | What about EGRISS IROSS? | Used for source-quality concepts (§338–339, p. 108). | — | `CODEBOOK.md` §4 | — |
| 25 | Are the D-components independent? | No; correlations are expected; we avoid double-counting by the decision tree. | — | `CODEBOOK.md` §5 | statistical independence |

## C. Data and innovation

| # | Question | Short answer | Technical detail | Evidence | Do not claim |
|---|---|---|---|---|---|
| 26 | Are any data synthetic? | Only labelled benchmark/test material (privacy experiment, task G tables); no result uses synthetic data. | — | `AUDIT_REPORT.md` AUD-09 | — |
| 27 | Which alternative sources? | UNHCR TPD dashboard, SEIS 2025, 6-country portal series, DGASPC, Government report, ANOFM, MEC. | — | `pages/metodologie.html` | — |
| 28 | What does NLP add? | Screens coherence of figures across 116 documents (113 without the 3 UNHCR team documents). | names redacted automatically | `nlp.py` | validated extraction |
| 29 | How good is the NLP extraction? | Not validated yet; 0 of 113 sampled sentences were extracted, which we report as a finding. | Lab tasks A–D | `validare/` | accuracy figures |
| 30 | Is the snapshot reproducible? | Yes, 450 files with SHA-256; private because of third-party PDFs. | release asset | `REPRODUCIBILITY_REPORT.md` | public availability |
| 31 | What is the series break? | “Recorded” UNHCR series jumps July 2024 (80,654 → 162,180); 5 of 6 countries have one-month jumps above 20%. | — | `audit/input` | the cause of the break |
| 32 | What did SEIS 2025 show? | Official websites are an information channel for 12%; Telegram 67%. | — | `registru_surse.md` | representativeness beyond the survey |
| 33 | How many want to stay? | Transitioning report: 80,504 of 183,516 (44%) in Romania. | — | `registru_surse.md` | a forecast |
| 34 | Do you use places of worship as sources? | No: do-no-harm. | — | `CODEBOOK.md` | — |
| 35 | Did you contact institutions? | Requests drafted; no reply expected before submission. | action plan | `POINT_LOSS_REGISTER.md` §3 | institutional endorsement |

## D. Protection and ethics

| # | Question | Short answer | Technical detail | Evidence | Do not claim |
|---|---|---|---|---|---|
| 36 | Do you reward publishing small cells? | The score alone can: in the adversarial test, publishing more small cells adds up to +5 (through D4). That is why protection is a separate flag shown beside every score, and why justified suppression or rounding is never penalised. | 81% of non-zero cells in the IGI asylum sheet are 1–4 persons (Wilson CI 67–90%) | `3_FULL_ANALYSIS_EN.md` | demonstrated re-identification risk |
| 37 | What is the privacy–utility experiment? | A synthetic test of suppression vs usefulness. | A4 | `AUDIT_REPORT.md` | real-data results |
| 38 | Are personal names in outputs? | No; automatic redaction, one image withheld. | hashed term list | `analysis/input/redactare_termeni_sha256.txt` | — |
| 39 | Is suppression penalised? | No: a “protected” code counts as full when suppression follows a documented rule. | L2 | `CODEBOOK.md` L2, `assets/js/team4-engine.js` | that Romania suppresses (it does not) |
| 40 | Was AI used? | Yes for coding assistance and the second pass; disclosed. A person re-coded the 42 D1–D7 codes blind on 6 Dec: 71% agreement, κ 0.63; after checking every disagreement at source, the AI-assisted codes were right on 39 of 42 and the person found the one error that mattered (42.5 → 45.8). | — | `FINAL_REVIEW.md` | that the second pass was human |

## E. Reproducibility and scale

| # | Question | Short answer | Technical detail | Evidence | Do not claim |
|---|---|---|---|---|---|
| 41 | Can I rerun it? | Clone, add the snapshot, run one script: exit 0 in ~6 minutes. | tested from a fresh clone | `REPRODUCIBILITY_REPORT.md` | Linux tested |
| 42 | Tests? | In the browser: reproduction 4/4, audit 3/3 data checks. In Python: IncNav-X 35/35, properties 17/17, coding sheet 5/5; all of them, and the Node tests, run on GitHub at every push. | — | `pages/reproducere.html`, `pages/audit.html`, `.github/workflows/checks.yml` | that a human checked the codes |
| 43 | Another country? | Yes: the same rules give Bulgaria 55.0 and Poland 74.1 ; Romania is 47.2. | same 6 statistics, 3 national channels, same rules; Python and browser engines read the same codes | `PILOT_INTERNATIONAL.md`, `pages/pilot.html` | that the pilot codings are human or a ranking |
| 44 | What does a new country need? | Its source list, the 7-step template and two coders; roughly 2.5–4 hours per country for one coder. | onboarding template | `ONBOARDING_NEW_COUNTRY.md` | a measured cost for a coder without AI |
| 45 | Inter-coder reliability? | Two team members coded blind. D1–D7: 71.4%, κ 0.65 (95% CI 0.49–0.80); per-statistic checks: 55.6%, κ 0.50; Bulgaria–Poland codes: 56.0%, κ 0.49. All 82 disagreements were adjudicated at the source on 8 Dec 2026. AC1 (0.68, 0.53, 0.51) is close to κ, so the disagreement is real, not a category artefact. It matters: with one coder's codes alone Romania would score 55.8 (A) or 49.2 (B), against 47.2 adjudicated; the published result rests on the adjudication at the source, and the next step is an outside coder. | κ, weighted κ, α, AC1, bootstrap by document; score per coder through the published pipeline | `validare/rezultate/RAPORT_VALIDARE.md`, `calculeaza_validare.py`, `validare/scor_pe_codor.py`, methodology audit §9.1 | that the codes are now certain (six Romanian codes stay unknown) or that the category does not depend on the coder |
| 46 | Is the sample locked? | Yes: seed 20261128, document-level splits, hashes. | `cadru_esantionare.json` | `validare/date/` | — |

## F. Presentation and impact

| # | Question | Short answer | Technical detail | Evidence | Do not claim |
|---|---|---|---|---|---|
| 47 | One sentence for a minister? | The first 12 proposals take Romania from 47.2 to 84.6, mostly by publishing and documenting statistics that are already produced. | the path; all 18 reach 100 | `rezultate_v2.json → interventii_RO_v2` | that it is free |
| 48 | What is the first step? | Document the IGI sheet's scope and publish it as open data. | — | action plan | — |
| 49 | Why should UNHCR adopt this? | It is short, reproducible and separates dissemination from production and use. | — | card | that it is adopted |
| 50 | What is your biggest weakness? | Moderate agreement between the two blind human coders on the per-statistic checks (κ 0.50), although every disagreement was adjudicated at the source; and the national-channel recoding still has no second coder. | R1 | `POINT_LOSS_REGISTER.md` | — |
| 51 | What would change your score most? | Publishing the temporary-protection stock as a labelled stock (exact Shapley value +10.08), then pending cases (+8.80) and structured quarterly decisions (+7.81). | simulated on Romania's real codes, not a causal effect | `incnav_x/results/twin.json`, `pages/incnavx.html` | causal effects; real costs |
| 52 | How does Romania compare? | Poland (74.1) is above Romania (47.2) in every common scenario and above Bulgaria (55.0) in 99.8% of them. Bulgaria is ahead of Romania, but not firmly: Romania − Bulgaria = −7.5, 90% interval −17.6 to 5.4. Against Bulgaria, Romania is lower on coherence (D6 33.3 vs 91.7), disaggregation (D4 15.0 vs 36.3) and timeliness (D3 33.7 vs 45.1), level on availability (D1 75.0 vs 75.0) and higher on metadata and findability (D5 66.7 vs 58.3, D7 80 vs 60); against Poland, lower or level on every component. | pilot codings AI-assisted, checked by two people (κ 0.49) | `rezultate_v2.json → diferente_intre_tari`, `PILOT_INTERNATIONAL.md` §3b | a ranking; that two countries are a sample |
| 53 | Why is confidentiality not in the score, when the Background paper's definition includes it? | Protection is deliberately kept out of the score. Otherwise the index would trade protection against data: a country could raise its score by suppressing useful data, or by publishing small cells. The protection flag is shown beside every score; in Romania, 34 of the 42 non-zero cells in the IGI asylum sheet hold 1–4 persons. Our adversarial test shows exactly this case (publishing more small cells adds up to +5 to the score), and we report it. | — | `2b_METHODOLOGICAL_RATIONALE_EXTENDED.md` (boundaries), `incnav_x/results/adversarial.json` (A15) | that the score alone guards against disclosure |
| 54 | Did you use UNHCR's microdata, the Operational Data Portal and the SEIS dashboard? | Yes, as context outside the score. The portal's temporary-protection dashboard gives permits by county (IGI data), and SEIS 2025 gives employment, disability and information channels. The Microdata Library lists 16 survey datasets on Romania (2022–2024), all with licensed access and none from a Romanian public body: survey data also sit abroad, which supports the channel diagnostic. | the score counts national releases only, so these sources cannot raise or lower it | `cod/registru_surse.md` (8 Dec 2026), `docs/incnav_data_dissemination_en.md` | that we analysed the microdata themselves: we listed them, we did not request them |
| 55 | Does your score agree with existing open-data indices? | Where we measure the same thing, yes: our I1 (availability and findability) orders Poland > Romania > Bulgaria exactly as ODIN, the EU's Open Data Maturity 2025 and SPI pillar 2 do. The overall score swaps Romania and Bulgaria (not firmly), because of coherence with Eurostat, disaggregation and timeliness, which general indices do not measure. That gap is what the dimension adds. | three countries: an agreement of ranking, not a correlation; external values taken as published | `3_FULL_ANALYSIS_EN.md` §9.5, `analysis/validitate_indici_generali.py` | — |
| 56 | Would the score notice if things changed? | Yes, in the components. Romania scored for November 2024 with the same rules: 46.5, against 47.2 today. Availability +16.7 (the protection stock is now published), timeliness +15.1, coherence with Eurostat −41.7 (decisions and the temporary-protection total no longer published); each holds in all 20,000 scenarios. The headline barely moves because the gain and the loss cancel: that is why we report the components. | past codes AI-assisted, not yet human-checked; undated items held at today's code; the more regular data files do not show in D3 while S1 coverage is unknown | `3_FULL_ANALYSIS_EN.md` §9.6, `analysis/v2/trecut/` | — |
| 57 | Is "findable" (D7) checked against reality? | Yes, by navigation. From each authority's home page we opened every page within 2 clicks and read every file linked from them, then read each hit in context. Romania's statistics page is not reachable within 3 clicks, and its 2025 figure sits inside an annual PDF at 3 clicks. Bulgaria shows its figures at 2 clicks, but its printed total of decisions (7,090) counts discontinued procedures; the Eurostat-comparable 4,662 must be added up. D7 misses depth: adding it gives RO 44.9 instead of 47.2, with no change in ranking or category. | shortest path, not people's path; one run; maps and images not read; the people test has no participants yet | `3_FULL_ANALYSIS_EN.md` §9.7, `validare/gasire/` | — |
| 58 | Has a person checked what counts as a statistic? | Yes. Two professors from the University of Bucharest coded 66 sentences blind in the Validation Lab (task A): Marian Necula, who worked at the National Institute of Statistics and publishes on official statistics, and Viorel Mihăilă, who teaches social research methods and works on migration. Result: 18 of 61 are statistical statements. The Data Use rule makes no false detections (2 of 2, all 43 non-statistical sentences rejected), but it finds only 2 of the 18 (11%): it reads Romanian only and misses survey percentages. So the Data Use counts are lower bounds, and Data Use stays a bonus extension. | one annotator file (C), so no agreement between two independent coders; 66 sentences; the rule's recall CI is wide (3–33%) | `5_BONUS_EXTENSION.md` §1, `validare/rezultate/A_profesor_vs_regula.json` | — |

## Rapid sheet (one page)

- **Score 47.2** (mean of 3 indicators, releases weighted by population coverage); interval 31.3–67.6; I1 77.5 · I2 39.6 · I3 24.4.
- **Why 47.2, in one sentence:** Romania releases at home only part of what it produces, and a release gets credit only for the share of the population it covers (the open asylum sheet covers 38.5% of applicants; the temporary-protection sheet counts permits, not people; pending applications and the protection stock are sent to Eurostat but not published nationally).
- **Main finding:** IGI monthly scope undocumented; diverged from Eurostat Jul–Aug 2026 (temporary). Never say “IGI is wrong”.
- **Path:** 47.2 → 84.6 (12 proposals) → 92.9 (14) → 100 (18: more breakdowns, mostly already at Eurostat; decisions reconciled).
- **Diagnostic:** national 49 vs international 66; language 0 of 8.
- **Standards:** IRRS/ISRS concepts, IROSS §338–339, ODIN cap (SDG 17.18.1).
- **Pilot:** Bulgaria 55.0, Poland 74.1 (AI-assisted, checked blind by two people and adjudicated). Bulgaria is ahead of Romania, but not firmly (P = 0.16 that Romania is higher).
- **Honest limits:** two blind human coders (κ 0.65 on D1–D7, 0.50 on the per-statistic checks, 0.49 on the pilot codes), with all 82 disagreements adjudicated at source on 8–9 Dec 2026; NLP unvalidated; thresholds are conventions.
- **Never claim:** official EGRISS list; validated NLP; κ values; institutional endorsement; synthetic results as findings.
