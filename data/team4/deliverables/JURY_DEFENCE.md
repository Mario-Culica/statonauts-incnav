# Jury defence · 52 questions

Each answer gives the short reply (say this), the technical detail (if asked again), the evidence file and what **not** to claim. Rapid sheet at the end (one page).

## A. Concept and scope

| # | Question | Short answer | Technical detail | Evidence | Do not claim |
|---|---|---|---|---|---|
| 1 | What exactly do you measure? | Whether official statistics about forcibly displaced and stateless people in Romania are released in a usable, documented, coherent and safe way. | 7 components grouped in 3 indicators (I1 coverage & timeliness = D1+D7; I2 accessibility & documentation = D2+D5+D6; I3 disaggregation & openness = D3+D4) | `CODEBOOK.md` §2 | that we measure inclusion of people themselves |
| 2 | Why 3 indicators and not 7? | The mentor recommended fewer headline indicators; the 7 components stay visible underneath. | score = mean of the 7 components (49.8); mean of the 3 indicators is 50.7 | `CODEBOOK.md` §2 | that grouping changes the score |
| 3 | Why is the language/channel part a “diagnostic” and not an indicator? | It explains *why* scores are low (national channels 48 vs international 66; 0 of 7 in Romanian+English) but would double-count D2–D5. | decision tree §5 | `CODEBOOK.md` §5 | that it is scored |
| 4 | Which populations? | S1–S7: refugees, asylum seekers, temporary protection, subsidiary protection, stateless, returnees; IDPs not applicable to Romania. | IRRS/ISRS concepts; citizenship never used as status | `CODEBOOK.md` §1 | “official EGRISS list” |
| 5 | How is this different from Data Production? | Production asks whether a statistic exists; Dissemination asks whether an existing one is released usably. | S3/S4 are produced (sent to Eurostat) but not released nationally, so D1 penalises dissemination | `CODEBOOK.md` §5 | that there is zero overlap in other countries |
| 6 | Different from Data Use? | Use asks whether released numbers inform decisions; we pilot that separately in the bonus. | document-level indicator, 3 of 4 policy documents contain FDP statistical statements | `5_BONUS_EXTENSION.md` §1 | that use was validated by humans |
| 7 | Does it follow the Background paper definition? | Yes: timely, accessible, documented, disaggregated, confidentiality-protected, each mapped to components. | Background paper p. 2 | `CODEBOOK.md` §4 | — |
| 8 | Why Romania? | Pilot country set by the task; a major host of people under temporary protection from Ukraine. | UNHCR portal series | `registru_surse.md` | — |
| 9 | What would a perfect system score? | 100; tested with a hypothetical system. | 6 scenario tests incl. “nothing national”, “PDF only”, “wrong definition” | `audit.html` | — |
| 10 | Is a low score bad for refugees? | Not directly; it means decision-makers and the public see less. | — | rationale | causal claims on outcomes |

## B. Method and scoring

| # | Question | Short answer | Technical detail | Evidence | Do not claim |
|---|---|---|---|---|---|
| 11 | How is each cell coded? | 0 not published · 1 PDF/text · 2 structured partial · 3 structured complete; reason mandatory. | blank sheet in `recodare/` | `CODEBOOK.md` §2 | — |
| 12 | Why are thresholds 25/50/75? | Conventions, labelled as such; not calibrated. | class C in threshold table | `CODEBOOK.md` §3 | that they are validated |
| 13 | Why equal weights? | No evidence for unequal weights; ODIN and SPI also use unweighted means. | Dirichlet: 90% range 39.7–58.9 | `CODEBOOK.md` §3 | that weights are optimal |
| 14 | Why cap D3 at D1? | ODIN rule: openness of coverage cannot exceed coverage. | SDG 17.18.1 metadata p. 2, p. 4; D3 raw 100 → 66.7 | `team4-engine.js` | — |
| 15 | How uncertain is 49.8? | Monte Carlo 39.7–58.8; P(above the “high” threshold) ≈ 0.50. | JS and Python agree (58.8/58.9) | `audit.html` | a precise rank |
| 16 | What does “nepublicat” vs 0 mean? | Not published is a finding; access failures are bounded: Romania 48.7–51.0. | L1 in codebook | `CODEBOOK.md` L1 | that unknown = 0 is ideal |
| 17 | What is the main finding? | The IGI monthly sheet's scope is undocumented; it diverged from Eurostat in Jul–Aug 2026. | H1: 20 of 22 months consistent; McNemar p_Holm 3.0e-4 | `3_FULL_ANALYSIS_EN.md`, `audit.html` | that IGI is wrong or switched permanently |
| 18 | Is H2 significant? | Yes, jointly (F 25.8, p 1.7e-8); the beta-binomial check is weaker (P 0.13). | both reported | `AUDIT_REPORT.md` | “exits” wording (withdrawn) |
| 19 | And H3b? | Not significant after Holm (p 0.077). | — | `AUDIT_REPORT.md` | that it is confirmed |
| 20 | How much of differences is composition? | About 78% (Kitagawa decomposition). | — | `audit_v2.py` A-section | — |
| 21 | What are the 14 interventions? | Ordered changes that raise the score 49.8 → 88.8 → 97.1 → 100. | monotonicity tested on 16,384 combinations | `audit.html` | costs or timelines |
| 22 | Why do the last two matter? | S2 decisions as open data and reconciled annual asylum totals close the final gaps to 100. | `FIX` list in engine | `team4-engine.js` | — |
| 23 | Did you audit yourselves? | Yes: 34 issues logged, over-strong claims withdrawn. | AUD-01…AUD-34 | `AUDIT_REPORT.md` | that the audit was external |
| 24 | What about EGRISS IROSS? | Used for source-quality concepts (§338–339, p. 108). | — | `CODEBOOK.md` §4 | — |
| 25 | Are the D-components independent? | No; correlations are expected; we avoid double-counting by the decision tree. | — | `CODEBOOK.md` §5 | statistical independence |

## C. Data and innovation

| # | Question | Short answer | Technical detail | Evidence | Do not claim |
|---|---|---|---|---|---|
| 26 | Are any data synthetic? | Only labelled benchmark/test material (privacy experiment, task G tables); no result uses synthetic data. | — | `AUDIT_REPORT.md` AUD-09 | — |
| 27 | Which alternative sources? | UNHCR TPD dashboard, SEIS 2025, 6-country portal series, DGASPC, Government report, ANOFM, MEC. | — | `metodologie.html` | — |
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
| 36 | Do you reward publishing small cells? | No; small cells are flagged. | 81% of non-zero cells in the IGI asylum sheet are 1–4 persons (Wilson CI 67–90%) | `3_FULL_ANALYSIS_EN.md` | demonstrated re-identification risk |
| 37 | What is the privacy–utility experiment? | A synthetic test of suppression vs usefulness. | A4 | `AUDIT_REPORT.md` | real-data results |
| 38 | Are personal names in outputs? | No; automatic redaction, one image withheld. | hashed term list | `analysis/input/redactare_termeni_sha256.txt` | — |
| 39 | Is suppression penalised? | No: a “protected” code counts as full when suppression follows a documented rule. | L2 | `CODEBOOK.md` L2, `team4-engine.js` | that Romania suppresses (it does not) |
| 40 | Was AI used? | Yes for coding assistance and the second pass; disclosed. | — | `FINAL_REVIEW.md` | that the second pass was human |

## E. Reproducibility and scale

| # | Question | Short answer | Technical detail | Evidence | Do not claim |
|---|---|---|---|---|---|
| 41 | Can I rerun it? | Clone, add the snapshot, run one script: exit 0 in ~6 minutes. | tested from a fresh clone | `REPRODUCIBILITY_REPORT.md` | Linux tested |
| 42 | Tests? | 25/25 browser tests; 11/11 values on the reproduction page. | — | `audit.html`, `reproducere.html` | — |
| 43 | Another country? | Yes: we applied the unchanged codebook to Bulgaria (53.4) and Poland (76.5); Romania is 49.8. | same 6 statistics, 3 national channels, same rules; scores from the same engine | `PILOT_INTERNATIONAL.md`, `pilot.html` | that the pilot codings are human or a ranking |
| 44 | What does a new country need? | Its source list, the 7-step template and two coders; roughly 2.5–4 hours per country for one coder. | onboarding template | `ONBOARDING_NEW_COUNTRY.md` | a measured cost for a coder without AI |
| 45 | Inter-coder reliability? | Not established yet; Lab ready for two blind coders. | κ, weighted κ, α, AC1, bootstrap by document | `validare/`, `calculeaza_validare.py` | a κ value before it exists |
| 46 | Is the sample locked? | Yes: seed 20261128, document-level splits, hashes. | `cadru_esantionare.json` | `validare/date/` | — |

## F. Presentation and impact

| # | Question | Short answer | Technical detail | Evidence | Do not claim |
|---|---|---|---|---|---|
| 47 | One sentence for a minister? | The first group of interventions takes Romania from 49.8 to 88.8, mostly by publishing and documenting statistics properly. | phase 1 | simulator | that it is free |
| 48 | What is the first step? | Document the IGI sheet's scope and publish it as open data. | — | action plan | — |
| 49 | Why should UNHCR adopt this? | It is short, reproducible and separates dissemination from production and use. | — | card | that it is adopted |
| 50 | What is your biggest weakness? | One human coder so far; we built the tool to fix that. | R1 | `POINT_LOSS_REGISTER.md` | — |
| 51 | What would change your score most? | The interventions with the largest exact Shapley values (see `audit.html`). | 14 interventions | `audit.html` | — |
| 52 | How does Romania compare? | On the same rules Romania (49.8) is below Bulgaria (53.4) and Poland (76.5), mostly on open format (D2), disaggregation (D4) and coherence (D6). | pilot codings preliminary | `pilot.html` | a ranking; that two countries are a sample |

## Rapid sheet (one page)

- **Score 49.8** (mean of 7 components); interval 39.7–58.8; indicators I1 58.4 · I2 45.2 · I3 48.4.
- **Main finding:** IGI monthly scope undocumented; diverged from Eurostat Jul–Aug 2026 (temporary). Never say “IGI is wrong”.
- **Path:** 49.8 → 88.8 → 97.1 → 100 with 14 interventions; first phase alone reaches 88.8.
- **Diagnostic:** national 48 vs international 66; language 0 of 7.
- **Standards:** IRRS/ISRS concepts, IROSS §338–339, ODIN cap (SDG 17.18.1).
- **Pilot:** Bulgaria 53.4, Poland 76.5 on the same rules (AI-assisted coding, to be checked by a human).
- **Honest limits:** one human coder; NLP unvalidated; thresholds are conventions; pilot codings not yet human-checked.
- **Never claim:** official EGRISS list; validated NLP; κ values; institutional endorsement; synthetic results as findings.
