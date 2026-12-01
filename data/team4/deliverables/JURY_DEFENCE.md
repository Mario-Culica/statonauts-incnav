# Jury defence · 73 questions

Each answer gives the short reply (say this), the technical detail (if asked again), the evidence file and what **not** to claim. Rapid sheet at the end (one page).

Current method: **v2.2** (Romania 35.5; values from `analysis/v2/rezultate_v2.json`). Sections A–F state v2.2 scores; v1 figures (49.8) appear only as the labelled baseline. Section G records the review of 29.11.2026, which was answered on v1.

## A. Concept and scope

| # | Question | Short answer | Technical detail | Evidence | Do not claim |
|---|---|---|---|---|---|
| 1 | What exactly do you measure? | Whether official statistics about forcibly displaced and stateless people in Romania are released in a usable, documented, coherent and safe way. | 7 components grouped in 3 indicators (I1 Availability and findability = D1 + D7; I2 Open, documented format = D2 + D5 + D6; I3 Timeliness and detail = D3 + D4) | `CODEBOOK.md` §0, §2b | that we measure inclusion of people themselves |
| 2 | Why 3 indicators and not 7? | The mentor recommended fewer headline indicators; the 7 components stay visible underneath. | v2.2: score = mean of the 3 indicators (58.4, 36.8, 11.4) = 35.5, so weights do not depend on component counts. v1 baseline: mean of the 7 components, 49.8 | `CODEBOOK.md` §2b | that the aggregation rule does not matter |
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
| 11 | How is each cell coded? | v2.2, per statistic: published (yes/no), structured format, open licence, lag and regularity, each breakdown, and the share of the population the release covers; reason and archived evidence mandatory. | blank sheet `analysis/v2/coding_sheet_v2_blank.csv`; v1 used levels 0–3 per statistic × channel (`recodare/`) | `CODEBOOK.md` §0, §2b | — |
| 12 | Why are thresholds 25/50/75? | Conventions, labelled as such; not calibrated. | class C in threshold table | `CODEBOOK.md` §3 | that they are validated |
| 13 | Why equal weights? | No evidence for unequal weights; ODIN and SPI also use unweighted means. | v2.2: equal weights on the 3 indicators; Dirichlet(1) 90% range 19.2–51.4. The weights drive most of the variance (Sobol total effect 0.90) | `CODEBOOK.md` §3, `METHODOLOGY_AUDIT_V2.md` §5 | that weights are optimal |
| 14 | Why was D3 capped at D1? | In v1 it was (ODIN rule: openness cannot exceed coverage). From v2 the cap is gone: D3 is measured per statistic with the fixed denominator, so an unpublished statistic already gives 0 and D3 cannot exceed D1. | v2.2 D3 = 12.5, with lag thresholds by periodicity (30 / 45 / 90 days); v1: D3 raw 100 → 66.7 | `CODEBOOK.md` §2b | — |
| 15 | How uncertain is the score? | v2.2: Monte Carlo 19.2–51.4, P(≥ 50) = 0.07; bounds for the one unknown 35.1–36.0. v1 baseline: 39.7–58.8. | Python and the browser engine agree | `METHODOLOGY_AUDIT_V2.md` | a precise rank |
| 16 | What does “nepublicat” vs 0 mean? | Not published is a finding and scores 0. What we could not measure is unknown: it takes 0.5, with bounds. Romania has one unknown (S6 licence): 35.1–36.0. | v1 bounds for access failures were 48.7–51.0 | `CODEBOOK.md` L1, `rezultate_v2.json` | that unknown = 0 is ideal |
| 17 | What is the main finding? | The IGI monthly sheet's scope is undocumented; it diverged from Eurostat in Jul–Aug 2026. | H1: 20 of 22 months consistent; McNemar p_Holm 3.0e-4 | `3_FULL_ANALYSIS_EN.md`, `audit.html` | that IGI is wrong or switched permanently |
| 18 | Is H2 significant? | Yes, jointly (F 25.8, p 1.7e-8); the beta-binomial check is weaker (P 0.13). | both reported | `AUDIT_REPORT.md` | “exits” wording (withdrawn) |
| 19 | And H3b? | Not significant after Holm (p 0.077). | — | `AUDIT_REPORT.md` | that it is confirmed |
| 20 | How much of differences is composition? | About 78% (Kitagawa decomposition). | — | `audit_v2.py` A-section | — |
| 21 | What are the interventions? | 18 ordered proposals, each naming who acts. Under v2.2 they take Romania 35.5 → 86.3 (first 12) → 92.7 (14) → 100 (18). | full path 38.3, 42.2, 49.6, 57.0, 66.3, 69.7, 73.0, 74.9, 77.8, 81.0, 82.7, 86.3, 91.8, 92.7, 96.3, 97.4, 98.1, 100.0; v1 baseline had 14 proposals, 49.8 → 100 | `rezultate_v2.json → interventii_RO_v2`, `METHODOLOGY_AUDIT_V2.md` §4 | costs or timelines; a forecast |
| 22 | Why do the last ones matter? | 13 (decisions quarterly, structured, by citizenship) and 14 (asylum totals reconciled) take 86.3 to 92.7. 15–18 add breakdowns that Eurostat mostly already receives and reconcile decisions with Eurostat, closing the gap to 100. | sex and age for the protection stock would be a new tabulation | `rezultate_v2.json` | that all 18 are free |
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
| 43 | Another country? | Yes: the same rules give Bulgaria 43.0 and Poland 68.3 under v2.2; Romania is 35.5 (v1 baseline: 53.4, 76.5 and 49.8). | same 6 statistics, 3 national channels, same rules; Python and browser engines read the same codes | `PILOT_INTERNATIONAL.md`, `pilot.html` | that the pilot codings are human or a ranking |
| 44 | What does a new country need? | Its source list, the 7-step template and two coders; roughly 2.5–4 hours per country for one coder. | onboarding template | `ONBOARDING_NEW_COUNTRY.md` | a measured cost for a coder without AI |
| 45 | Inter-coder reliability? | Not established yet; Lab ready for two blind coders. | κ, weighted κ, α, AC1, bootstrap by document | `validare/`, `calculeaza_validare.py` | a κ value before it exists |
| 46 | Is the sample locked? | Yes: seed 20261128, document-level splits, hashes. | `cadru_esantionare.json` | `validare/date/` | — |

## F. Presentation and impact

| # | Question | Short answer | Technical detail | Evidence | Do not claim |
|---|---|---|---|---|---|
| 47 | One sentence for a minister? | The first 12 proposals take Romania from 35.5 to 86.3, mostly by publishing and documenting statistics that are already produced. | v2.2 path; all 18 reach 100 | `rezultate_v2.json → interventii_RO_v2` | that it is free |
| 48 | What is the first step? | Document the IGI sheet's scope and publish it as open data. | — | action plan | — |
| 49 | Why should UNHCR adopt this? | It is short, reproducible and separates dissemination from production and use. | — | card | that it is adopted |
| 50 | What is your biggest weakness? | One human coder so far; we built the tool to fix that. | R1 | `POINT_LOSS_REGISTER.md` | — |
| 51 | What would change your score most? | Under v2.2, publishing the temporary-protection stock as a labelled stock (exact Shapley value +10.19), then the protection stock and pending cases (+8.79 each) and structured quarterly decisions (+5.94). | simulated on Romania's real codes, not a causal effect | `incnav_x/results/twin.json`, `incnavx.html` | causal effects; real costs |
| 52 | How does Romania compare? | Under v2.2, Poland (68.3) is above both Romania (35.5) and Bulgaria (43.0) in every common scenario. Romania and Bulgaria are not ranked: Romania − Bulgaria = −7.5, 90% interval −14.8 to 3.0. Against Bulgaria, Romania is lower on coherence (D6 33.3 vs 91.7), timeliness (D3 12.5 vs 32.6) and disaggregation (D4 10.3 vs 20.0); against Poland, on every component. | pilot codings preliminary, AI-assisted | `rezultate_v2.json → diferente_intre_tari`, `PILOT_INTERNATIONAL.md` §3b | a ranking; that two countries are a sample |

## G. Questions from the review of 29.11.2026

| # | Question | Short answer | Evidence | Where | What we do not claim |
|---|---|---|---|---|---|
| 53 | Isn't H1 post-hoc? | Yes. We formulated it after looking at the data, so we report it as a post-hoc test inside the Holm family; IGI's own 2025 report confirms the Ukrainian-only scope independently. | McNemar p_Holm 0.0003 | `3_FULL_ANALYSIS_EN.md` §3 | a pre-registered confirmation |
| 54 | Isn't D3 inflated by measuring only two series? | Timeliness was measured only for S1 and S5. Per statistic, D3* is 33.3–66.7 depending on how the two untimed series count; the cap we use (66.7) is the upper bound, so 49.8 is the optimistic end of the range 45.1–49.8. | D3* table | `analysis/robustete/VARIANTE_RECENZENT.md` | that 49.8 is a lower bound or a central estimate |
| 55 | Does D2 hide two things? | Yes: machine-readable (Romania 50) and complete (0). D2 is their mean; as separate components the score would be 46.7. | D2 split | same | — |
| 56 | Are D6 values comparable across countries? | Not fully: coverage differs (3 of 6 statistics checked in Romania, 4 in Bulgaria and Poland). On a common 3-check benchmark Romania and Bulgaria tie (50.4), but only because of the stateless check, which compares different concepts. On the two asylum checks the order holds (54.0, 55.2, 79.3). | D6 benchmark | same | a precise ranking of Romania vs Bulgaria |
| 57 | Is D7 biased towards an NSO model? | The “NSO publishes” item is. Without it D7 is unchanged for Romania and Bulgaria and rises for Poland (75 → 80). | D7 neutral | same | — |
| 58 | Why these weights? | Equal weights on 7 components, which gives the indicators 2/7, 3/7 and 2/7. This is a normative choice. Mean of 3 indicators, geometric means and the minimum all keep the order Poland > Bulgaria > Romania. | aggregation table | same | that the weights are optimal |
| 59 | Is D4 right at country level? | The statistic × breakdown matrix gives 18.3 (all 6) or 36.7 (structured only), against 30 used. It also shows that census table 1.18 gives stateless persons by county, while our country code says location = no; this goes to the human check. | D4 matrix | same | that D4 is final before the human check |
| 60 | Does the SPI comparison validate the indicator? | No. No pillar correlates clearly, all intervals include zero, so it shows neither convergent nor discriminant validity. | ρ table | `3_FULL_ANALYSIS_EN.md` §6b | external validation |
| 61 | Are the bonus indicators measurable? | Three Background-paper factors now have formulas, denominators and coding rules. Data Use: Romania 75% (strict 25%), illustrative. Data Production: administrative systems 33–67%, surveys incomplete. Participation: not computed, records not collected. | formulas | `5_BONUS_EXTENSION.md` §6 | measured values for Participation |
| 62 | Were Bulgaria and Poland checked by a person? | Not yet. The codes are AI-assisted; lab task P (50 items with archived evidence) is ready for two independent human coders. | task P | `validare/`, `HUMAN_TASKS_START_HERE.md` | that the pilot codes are validated |
| 63 | Does the NLP validation measure recall? | Task A starts from sentences the extractor found, so it mainly measures precision. Task R (30 whole pages sampled by vocabulary strata, independently of the extractor, seed 20261130) lets two coders list every statistical claim; recall is then computed against the extractor, weighted by inclusion probability. | task R | `validare/`, `pregateste_recall.py` | a recall figure before the coding is done |
| 64 | Open format, but can it be reused? | We check the licence separately (D2c): in Romania the two IGI monthly datasets are CC-BY-4.0 on data.gov.ro; the INS census table's licence is not verified. The licence already counts in D5. | catalogue licence field | `VARIANTE_RECENZENT.md` | that every national file has an open licence |

## H. Questions on methodology v2 (30 Nov 2026) and v2.2 (1 Dec 2026)

| # | Question | Short answer | Evidence | Where | What we do not claim |
|---|---|---|---|---|---|
| 65 | Why change the method so late? | A final audit found one defect scored up to three times (the Ukrainian-only sheet in D2, D5 and D6), licence counted as metadata, timeliness measured on one series, a wrong country-level D4 code, and weights that depended on component counts. Each fix is conceptual; the choices were made before looking at country results. v1 is kept as the baseline. | audit §1–2 | `METHODOLOGY_AUDIT_V2.md` | that v2 is final before the human check |
| 66 | Isn't an unpublished statistic penalised several times? | Yes, on purpose, as in ODIN. Not publishing means failing every property. The alternative denominator (published statistics only) lets a minimal new publication lower the score (on real data: Bulgaria 53.7 → 51.2). This is a hierarchical structure (availability × coverage × quality), not a second penalty: defects of a published release are each counted in one component only (table in audit §2.1). | monotonicity test, analytic proof P2 | same, §2.1 and §3 | — |
| 67 | Did the score go down to look rigorous? | The choices were made before the results; the score fell because per-statistic timeliness was measured (decisions: 1 PDF in 8 required quarters). Bulgaria and Poland fell too. | v1 vs v2 table | same, §4 | — |
| 68 | Why not MRR or Recall@k for findability? | We built a reproducible protocol (fixed queries and relevance rules, raw JSON archived, repeated): Romania MRR 0.50, Poland 0.08, identical on repeat; Bulgaria's portal API returned 403. It stays a diagnostic because it measures the portal only (D7 must be institution-neutral), keyword relevance needs a human check, and one country cannot be measured. | `cautare_portaluri.json` | same, §7 | that portal search equals findability |
| 69 | Why did Romania fall again, from 43.7 to 35.5? | An adversarial test showed that perfect files covering a small share of the population were credited as full availability. Romania's open asylum sheet covers 38.5% of applicants, and the temporary-protection sheet counts permits, not the stock. v2.2 credits each release for the share it covers. Bulgaria and Poland do not change, because their structured releases cover the full population. | coverage test (2% → 29.0) | same, §2 and §4 | that 35.5 is final before the human check |
| 70 | Is Romania below Bulgaria? | Probably, but we do not rank them: on 20,000 common scenarios the difference is −7.5, with a 90% interval from −14.8 to 3.0 (positive in 13% of scenarios). Poland is above both in every scenario. | paired differences | same, §4 | a ranking |
| 71 | Your benchmark detects what you designed. | Partly true. The independent test set uses other countries, seeds, noise levels and scenario types, with the rules frozen: F1 0.98–0.99. The 27% false alarms in the development set came from multiple testing over 58 months; the corrected monthly rule was chosen on the development set only. | `benchmark_independent.json` | same, §6 | performance on real, unseen defects |
| 72 | Is a threshold of 5 for small cells a standard? | No. It is a convention; agencies use 3, 5, 10, rounding or noise. We flag contextual risk on four factors (small cells, granularity, sensitive combinations, differencing), outside the score. | H5 | same, §2.5 | a universal threshold |
| 73 | What about internally displaced persons? | S7 is added where IDPs exist (denominator 7), and the core-6 score is reported for comparability. It does not apply to Romania, Bulgaria or Poland. | property test | same, §2.4 | — |

## Rapid sheet (one page)

- **Score 35.5** (methodology v2.2, mean of 3 indicators, releases weighted by population coverage); interval 19.2–51.4; I1 58.4 · I2 36.8 · I3 11.4. Kept: v1 49.8, v2 45.7, v2.1 43.7.
- **Main finding:** IGI monthly scope undocumented; diverged from Eurostat Jul–Aug 2026 (temporary). Never say “IGI is wrong”.
- **Path (v2.2):** 35.5 → 86.3 (12 proposals) → 92.7 (14) → 100 (18: more breakdowns, mostly already at Eurostat; decisions reconciled). v1 path: 49.8 → 100.
- **Diagnostic:** national 48 vs international 66; language 0 of 7.
- **Standards:** IRRS/ISRS concepts, IROSS §338–339, ODIN cap (SDG 17.18.1).
- **Pilot (v2):** Bulgaria 43.0, Poland 68.3 (AI-assisted, to be checked). Romania and Bulgaria cannot be ranked.
- **Honest limits:** one human coder; NLP unvalidated; thresholds are conventions; pilot codings not yet human-checked.
- **Never claim:** official EGRISS list; validated NLP; κ values; institutional endorsement; synthetic results as findings.
