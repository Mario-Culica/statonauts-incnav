# Changelog

*English translation of `CHANGELOG.md`. Each entry describes the state at its date: scores in older entries (for example v1 49.8, v2 45.7, v2.1 43.7) are historical. The current method is v2.2: Romania 47.2, after the source check of 3 December, the human check of 6 December and the full human adjudication of 8–9 December 2026.*

## 2026-12-10 · Pitch PDF restored
- `submission/Statonauts_Pitch.pdf` is back (22 slides, with the new limitations slide), next to the one-file HTML pitch.

## 2026-12-10 · One pitch only
- `submission/Statonauts_Pitch.pdf` removed: the pitch is the 10-minute deck (`deck/pitch-10min/`), sent as one file, `submission/Statonauts_Pitch_interactive.html`.

## 2026-12-10 · Bibliography; codebook brought up to v2.2 (no score changed)
- New `6_BIBLIOGRAPHY.md` (Romanian: `ro/6_BIBLIOGRAFIE.md`), printed as `submission/Statonauts_Bibliography.pdf`: organiser materials, EGRISS standards, comparative indices, legal acts, statistical methods, and the data sources for Romania, the reference channels and Bulgaria and Poland. Only works cited in the documents are listed.
- The Romanian codebook described method v1; it now matches the English one (v2.2, Romania 47.2). The English codebook's file paths, double-counting rule and task V size (108 items) corrected.

## 2026-12-10 · Final review: inconsistencies fixed, one font in every PDF (no score changed)
- Each submitted document was read against the adjudicated codes and the results file. Fixed: the replication guide's worked examples (D5 66.7, D7 80.0, not 58.3 and 70.0), the full analysis's D5 population code (partial) and IGI site stability (stable after retry), the Sobol shares by country (0.81 Romania, 0.75 Poland; for Bulgaria the unknown codes, 0.74) and the rank of the choice of statistics (third, about 6%), the bonus count of AMIF claims with a source (1 of 8), and the dates (adjudication 8–9 Dec; access errors at the first download, 23–24 Nov). Romanian versions fixed the same way.
- Every PDF is printed through `print.html` in one face (Times New Roman; Consolas for code); the card and the rationale stay on one page; the process figure uses the document face; the complete project book is rebuilt. `data/provenance.json` updated for the five edited documents.

## 2026-12-10 · The pitch as one file that opens without a server; README brought up to date (no figure changed)
- `submission/Statonauts_Pitch_interactive.html` (18.5 MB) is the 10-minute pitch as a single file: every script, stylesheet, image and the demo video are inside it, so it opens with a double-click on any laptop, with the animations, and can be sent as an attachment. Built by `scripts/build_pitch_offline.py` from `deck/pitch-10min/`. Checked from disk (file://) in Edge: 22 slides, animations, the 3D background and the video load; the three GSAP warnings are the same as in the served version. Only the web fonts and the live-app windows (key D, which now open the published site) need the internet.
- README: the raw data are now described as published (GitHub Release `date-brute-2026-11-24`), the provenance note says 66 of the 93 files differ from the archive (it said 13), the Bulgaria–Poland line names who adjudicated, and the one-file pitch is listed. `JURY_START.md` and `submission/README.md` point to the one-file pitch; `JURY_START.md` has a row for who checked the coding by hand.

## 2026-12-10 · Limitations made concrete: access to sources, reproducibility, who should annotate (no score changed)
- Every limitations list now carries the same three real limits: (1) access to sources: during collection the IGI website returned HTTP 502, the official INS TEMPO address did not respond (values read by hand at port 8077, hence two unknown S6 codes) and eight context sources refused automated access; a failed access is never coded 0; (2) reproducible, but restrictive: the rules are deterministic, so the same coding sheet always gives the same score, but only for an archived snapshot coded by hand; automating the coding for many countries would make the codes probabilistic, to be reported with error rates; (3) annotation: ideally done or reviewed by UNHCR or EGRISS specialists.
- Updated: dimension card (shortened elsewhere to stay one page at the same size), methodological rationale, 3-page pilot report (still 3 pages), full analysis §12, replication guide §E, README, the Analysis page, the Romanian card, full analysis and replication guide, and the pitch limitations slide (new tiles “502” and “1 sheet”; the speech and speaking guide follow). PDFs and the pitch PDF rebuilt.

## 2026-12-10 · Limitations rewritten with what actually happened during collection (no score changed)
- 3-page pilot report §5 and full analysis §12: new “Access to sources” limitation. During collection the IGI website returned HTTP 502 for about 15 minutes (files retrieved on retry); the official INS TEMPO address did not respond (the database answered only on port 8077, values read by hand), which is why S6's licence and release lag are unknown; eight context sources refused automated access (403, 502, 503 or no answer) and feed no score.
- The other limitations are now tied to Romania's figures: which unknowns come from which source, why the weights matter (indicators 77.5, 39.6, 24.4), who adjudicated the codes and what was not re-checked, and that sources change without notice (the IGI asylum sheet followed the full total only in July–August 2026). The pilot report stays at 3 pages.

## 2026-12-10 · Consultation on the choice of statistics stated (no score changed)
- The six core statistics and the indicators were chosen in close consultation with the two University of Bucharest professors who also adjudicated the codes (Marian Necula, formerly at INS, and Viorel Mihăilă). Stated in the dimension card, the methodological rationale, the 3-page pilot report and the full analysis; the recommendation that an EGRISS or UNHCR statistician review the selection stays. PDFs rebuilt.

## 2026-12-10 · Disaggregation floor for “very high”; D6 and disability boundaries stated (no score changed)
- The mean of the three indicators is compensatory: open, timely, documented totals with no breakdowns scored 83.3, “very high”. EGRISS treats breakdowns as essential, so “very high” now also needs D4 ≥ 25; below that the band is “high”. The floor changes the band only, never the score, and changes no band of Romania (47.2, low), Bulgaria (55.0, high) or Poland (74.1, high).
- Implemented in `score_coding_sheet_v2.py` and `assets/js/team4-sheet-scorer.js` (the browser scorer), with a new test in `tests/test_score_coding_sheet_v2.py`; `profiluri_ancora.py` rerun (the 83.3 profile is now “high”).
- Methodological rationale: D6 is a dissemination check (the figure released at home against the figure the same producer sends to Eurostat), not a production one; disability stays in D4 because IRRS and IROSS recommend it, and the limit is stated.
- Dimension card, replication guide, methodology audit §9.2, documentation page and speaking guide updated; card and rationale PDFs rebuilt (one page each).

## 2026-12-10 · Fixes after the jury review (no score changed)
- Pilot report (3 pages): Bulgaria's band corrected to “high” (55.0 ≥ 50); added that Romania and Bulgaria fall in different bands but cannot be told apart statistically (Romania above Bulgaria in 16% of scenarios); explained why S1's coverage is coded “unknown” although we measured 38.5% (score 48.4 with our estimates); the adjudication by two University of Bucharest professors is now named; the 2.5–4 hours are a first coding, followed by a blind second coding.
- Dimension card: the mean is compensatory, so open, timely totals with no breakdowns still reach “very high” (83.3); a band is always reported with D4.
- Replication: `run_all.sh` now stops with a clear message on Python 3.13 or newer (the pinned packages, e.g. scipy 1.13.1, have no builds for it) and accepts `PYBOOT=python3.12`; the guide says Python 3.9–3.12 for the full pipeline and records the AI-assisted rerun on Linux of 10 December 2026 (results identical).
- Pitch: the Data Use figure now says “of the twenty-four statistical statements our rule could find” and “a lower bound” (the rule finds 2 of 18 in the professors' sample).
- `METHODOLOGY_AUDIT_V2.md` §4: an old sentence (“None has yet been checked by two people”) replaced by the current state.
- `submission/`: the pitch exported as `Statonauts_Pitch.pdf`; card, pilot and replication PDFs rebuilt (`scripts/book/build_book.py` renderer).

## 2026-12-10 · The validators are named; limitations rewritten (no score changed)
- The human validation (adjudication of the 82 disagreements in tasks E, V and P, and the coding of lab task A) was done by two professors from the Faculty of Administration and Business, University of Bucharest: Marian Necula, who worked at the National Institute of Statistics (INS) and publishes on official statistics, and Viorel Mihăilă, who teaches research methods in the social sciences and works on migration and behavioural economics. Earlier entries call them "a professor (annotator C)".
- Their profiles and where each fits best are in `OUTSTANDING_VALIDATION.md`. Named in the bonus §1 and §6.1, the Data Use card and metadata, the full analysis, the handout, defence question 58, the README, the IncNav-X update note, the coding-sheet instructions and the Analysis, Methodology and Lab pages.
- Limitations brought up to date: the full-analysis table and `OUTSTANDING_VALIDATION.md` still listed the adjudication of tasks V and P as missing, the README said the Data Use validation was pending, the scoring matrix said "Data Use human validation pending" and the Lab page said a new sample was needed. They now say what was done and what is still open (a second independent coder on task A, the NLP extraction check).

## 2026-12-10 · Lab task A: the professor's corrected answers (no score changed)
- The professor (annotator C) sent a corrected file for lab task A on 9 Dec 2026; it replaces `validare/adnotari/C.json`. Of the 66 counted sentences, 7 changed from statistical to not statistical (for example a footnote number, a legal reference, a transit capacity of 104 places, a questionnaire scale), 1 changed to unsure, several values were corrected (for example 24% → 21%, 59% → 16%), and several reasons were made more precise (irrelevant population, calendar date, sum of money).
- New result: 18 of 61 decided sentences are statistical (30%; 95% CI 20–42%), 5 unsure. The Data Use rule keeps precision 2 of 2 and all 43 non-statistical sentences rejected; recall is 2 of 18 (11%; 95% CI 3–33%): English 0 of 10, Romanian 2 of 8. The conclusion does not change: the Data Use counts are lower bounds.
- The results are now computed by a saved script, `validare/calculeaza_A_profesor.py` (checked: with the previous file it reproduces the previous results exactly). The validation report was regenerated with A, B and C; the agreement between A and B is unchanged.
- Updated: 5_BONUS_EXTENSION §1 and §6.1, Data Use card (md, html) and metadata, OUTSTANDING_VALIDATION, full analysis §12, handout, defence q58, analysis and methodology pages; PDFs and book rebuilt.

## 2026-12-10 · Direct links for AIDA and the API extracts (no figure changed)
- The 8 AIDA reports pointed to the AIDA country page, not to the PDFs. The manifest, the evidence inventory and `build_inventar.py` now give the direct PDF links, taken from the country page saved on 24.11.2026; each one downloads a file with the same SHA-256 as the manifest.
- The UNHCR Refugee Data Finder extracts (4 files) and the World Bank SPI extract gave only the base address of the API (one of them was not a valid URL, the other returned 404). They now give the exact query, which returns the same number of rows as the file (570, 590, 562, 11 and 1302).
- The 207 rows of the open-data package say so in the manifest's `note` column; `DATE_BRUTE.md` explains that `in_repo = no` only means the file is not tracked in git.
- Every URL in the manifest was opened on 10 Dec 2026: 315 of 319 answer; 4 refuse automated downloads (403: IOM DTM, two UNHCR PDFs, UNECE GSBPM) and must be opened in a browser. Three reports received from the UNHCR team had `UNKNOWN` in place of a URL; they now have an empty URL and a note (no public URL found).
- The inventory note on stateless persons (`migr_pop1ctz_RO_apatrizi.csv`) is aligned with `build_inventar.py`, which already had the text corrected at the source check of 3 Dec 2026 (INS publishes the figure in TEMPO, POP105B). A full rebuild of the inventory and a full run of `pipeline.py` with the institutions' PDFs now reproduce the files in the repository.

## 2026-12-10 · Manifest notes and data-only run (no figure changed)
- The manifest has a new last column, `note`. The 22 rows without a URL that are not sources now say so: 4 team notes, the withheld team figure, the generated app `analysis/app/index.html` (rebuilt by `run_all.sh`, so its fingerprint differs from the one of 24.11.2026), and 16 captures that failed on 24.11.2026. `descarca_surse.sh` reports them as `nu_e_sursa`. Three more source URLs were found (the two ODIN methodology guides and the Eurostat compilers' manual); every manifest row that is a source now has a URL.
- `run_all.sh` now works with the open-data package alone. When the institutions' PDFs are missing, it skips the three steps that read only those PDFs (evidence inventory, corpus NLP, PDF accessibility), keeps their saved outputs, and `pipeline.py` and `statistica.py` reuse the Data Use counts saved in `analysis/out/results.json`. Tested on a clean copy of the repository with only the package unzipped. `pipeline.py` also keeps two blocks of `results.json` that no script produced, so a full run no longer drops them: `sensitivity_capped_odin` (computed by `scripts/sensibilitate_plafon_odin.js`) is carried over, and `data_use_note` now says that the Data Use counts corrected by hand on 3 Dec 2026 are reproduced by the script from the PDFs (checked: identical). After this, a data-only run gives the same `results.json`, statistics, audit, v2 scores, figures and tables as the repository.

## 2026-12-10 · Raw data package published
- `statonauts_date_brute_2026-11-24.zip` (207 open-data files, 63.7 MB) is published as the GitHub Release `date-brute-2026-11-24` of razvanalecse/statonauts-incnav, with the same file mirrored on the public repository Mario-Culica/statonauts-incnav. The downloaded file has the SHA-256 recorded in `DATE_BRUTE.md` (fa7dd9d6…d377). The PDFs of other institutions are still not redistributed.
- The download commands are written out in `DATE_BRUTE.md`, `4_REPLICATION.md` and `JURY_START.md`: `curl -LO …` and then `unzip -o … -x DATE_BRUTE_manifest.csv`. The archive holds an older copy of the manifest, so plain `unzip` stopped at an overwrite prompt, and `-o` alone would have replaced the newer copy.
- 88 of the 113 manifest rows that were neither in the archive nor had a URL now have their source URL, so `descarca_surse.sh` can download them. The 25 left are listed in `DATE_BRUTE.md`. The jury page no longer says the package is unpublished.

## 2026-12-10 · Consistency check after the merge (no score changed)
- `JURY_DEFENCE.md`: the title said 52 questions and `JURY_START.md` said 54; there are 57. Question 50 still said "one human coder so far"; it now names the real weakness (κ 0.50 between the two blind coders on the per-statistic checks; no second coder yet for the national-channel recoding).
- `FINAL_SCORING_MATRIX.md`: the hard-questions row pointed to questions 53–64 in a §G that does not exist; it now lists questions 53–57 in §F.
- Analysis page (and `scripts/build_analysis.py`): the D3 card said the score caps D3 at D1 = 66.7, which was the v1 rule; it now says so and gives the current D3 (33.7).
- `AUDIT_REPORT.md` and `TEST_EXECUTION_REPORT.md`: the deck pipeline and `build_deck.sh`, removed on 9 Dec 2026, are marked as removed.
- Checked and consistent: scores, indicators and D1–D7 for the three countries; back-test and findability figures; links between files.
## 2026-12-09 · Statistics checked by a professor: lab task A (no score changed)
- Annotator C (a professor) coded lab task A blind on 7 Dec 2026: "does this sentence contain a statistical statement?", 66 sentences (6 calibration, 60 final; 4 training items not counted). The file is `validare/adnotari/C.json`.
- Result (after the professor's corrections of 9 Dec 2026, see the entry above): 18 of 61 decided sentences are statistical (30%), 5 unsure. The Data Use rule (`analysis/data_use_rules.py`) has precision 2 of 2 and recall 2 of 18 (11%): English 0 of 10, Romanian 2 of 8. The misses are survey percentages and counts of foreigners in general. The NLP extractor extracted none of the task A sentences, so it is not scored on them. Details in `validare/rezultate/A_profesor_vs_regula.json`.
- Consequence: the Data Use counts (U1, U, U+) are lower bounds. This is written into `5_BONUS_EXTENSION.md` §1 and §6.1, `DATA_USE_CARD.md` and its HTML version, `DATA_USE_METADATA.md`, `OUTSTANDING_VALIDATION.md`, `3_FULL_ANALYSIS_EN.md` §12, the jury handout, and `JURY_DEFENCE.md` question 58.
- `calculeaza_validare.py` crashed when a coding-sheet coverage was empty (a comparison with `None`); fixed. The validation report was regenerated with annotators A, B and C. Agreement between A and B is unchanged. The per-coder rescoring of task V is now computed on the current scoring engine (it had last run before the adjudication).

## 2026-12-09 · Findability test: can a person find the 2025 figures? (no score changed)
- New `validare/gasire/`:
  - `crawl_gasire.py` opens every page up to 2 clicks from the home page of each asylum authority (RO IGI, BG SAR, PL UdSC; 1,498 pages) and lists every file they link to that names 2025 or 2026;
  - `analiza_gasire.py` reads those files (376), finds candidate hits for the 2025 applications and decisions, and combines them with any people's results and with D7;
  - every candidate hit was read in context (`rezultate/verificari_manuale.json`); false hits are listed.
- Result:
  - **Romania:** statistics page not reachable within 3 clicks; 2025 applications only in the annual analysis PDF (3 clicks); decisions not published.
  - **Bulgaria:** statistics page 1 click; both figures 2 clicks, but the Eurostat-comparable decisions total (4,662) is not printed and the printed total (7,090) adds discontinued procedures.
  - **Poland:** statistics page 1 click; both figures 3 clicks (decisions to be added up from four columns).
- D7 sensitivity with a depth element: RO 44.9, BG 56.1, PL 74.7 (reported only; no official score changed).
- People part ready: `validare/utilizatori.html?set=tari` (6 tasks, saved as `gasire_<code>.json`, separate from the Romanian benchmark) and `PROTOCOL_FINDABILITY_TEST_EN.md`. There are no participants yet.
- The web-search variant was dropped after the search engine flagged automated queries.
- Added to `3_FULL_ANALYSIS_EN.md` §9.7 and §3 (D7 note), the jury handout, `JURY_DEFENCE.md` question 57, `FINAL_SCORING_MATRIX.md` 1.1, `JURY_GUIDE_SCORING_MAP.md` and the Methodology page (`#gasire`).

## 2026-12-09 · Romania two years earlier: does the score detect change? (no current score changed)
- New: `analysis/v2/trecut/build_past_sheet.py` builds Romania's coding sheet for 24 Nov 2024 (window Nov 2022–Oct 2024) from dated public sources: the data.gov.ro catalogue (`weekly_calendar.py`), IGI website post and PDF dates, and Eurostat. It scores the sheet with the unchanged scorer and writes `comparatie_2024_2026.json`. The month-release rule reproduces today's codes exactly before it is applied to the past.
- Result: 46.5 in Nov 2024 against 47.2 today. D1 +16.7 (S4 published from 2026), D3 +15.1 (S4 +12.5, S2 lag unknown today +3.6), D6 −41.7 (decisions and the TP total no longer published); D2, D4, D5, D7 unchanged. Variants: 47.1 with the S2 lag unknown, 48.4 if the 2022 permit count is compared with the stock.
- `incertitudine_schimbare.py`: 20,000 paired scenarios (the main Monte Carlo's variations, applied to both dates, with shared draws for unknown cells). D1, D3 and D6 move the same way in every scenario; the score change has a 90% range of −8.9 to +7.9.
- Revised the same day after a second review, before the first version was pushed:
  - citizenship of the 2022–2024 press releases coded "no", as in today's adjudicated sheet (was "partial");
  - the 2022 temporary-protection figure is a count of permits issued, so it is not comparable with the stock (as S5 2025 today);
  - months counted only when complete;
  - the D3 explanation corrected: the rise comes from S4, not from the monthly files, whose improvement the score does not capture while S1 coverage is unknown.
- Past codes are AI-assisted and not yet human-checked; undated items keep today's code. Third-party files (two IGI analyses, six press releases) are in the private snapshot; `trecut/SURSE_trecut.csv` lists URL, posting date and SHA-256.
- Added to `3_FULL_ANALYSIS_EN.md` §9.6, the jury handout, `JURY_DEFENCE.md` question 56, `FINAL_SCORING_MATRIX.md` 1.1, `JURY_GUIDE_SCORING_MAP.md` and the Methodology page (`#schimbare`).

## 2026-12-09 · Agreement with general open-data indices (no score changed)
- New check, `analysis/validitate_indici_generali.py`: the three hand-coded countries compared with ODIN (database of 9 Dec 2026), the EU's Open Data Maturity 2025 and World Bank SPI 2024 pillar 2. Values, sources and access dates in `analysis/validitate/V2_indici_generali_surse.csv`; result in `V2_indici_generali.json`.
- Result: our I1 orders Poland > Romania > Bulgaria exactly as all four external measures (3 of 3 pairs); the overall score agrees on 2 of 3 pairs (Romania and Bulgaria swap, because of D6, D4 and D3, which general indices do not measure).
- Added to `3_FULL_ANALYSIS_EN.md` §9.5, the jury handout, `FINAL_SCORING_MATRIX.md` 1.1, `JURY_GUIDE_SCORING_MAP.md`, `JURY_DEFENCE.md` question 55 and the Methodology page (`pages/metodologie.html#validitate-externa`).

## 2026-12-09 · Process chart in the app, the pitch and the jury material (no score changed)
- The process chart is now where the jury looks: the Reproduction page (`pages/reproducere.html`, below the check), the jury handout (§2), and the "feasible" slide of both pitch decks (`deck/pitch-scurt-final`, `deck/pitch-10min`) as a one-row version (`img/process_flow_wide.svg`, from the same script).
- `JURY_HANDOUT_EN.md`: the D1–D7 table still had the values from before the adjudication (D1 83.3, D3 33.3, D5 58.3, D7 70.0); now 75.0, 33.7, 66.7, 80.0, as in `rezultate_v2.json`. The Validation Lab entry no longer says only task E is done. The coverage-rule example uses a neutral 40%.
- `JURY_GUIDE_SCORING_MAP.md`: deliverable 4 names the process chart; the "claims vs evidence" question points to the card's AI-use field; self-evaluation rows 2g and 3b marked answered (tasks E, V, P done by two people and adjudicated), with an external coder as what would remove the remaining doubt.
- `APP_GUIDE_EN.md`: the Reproduction entry mentions the chart.

## 2026-12-09 · The 10-minute pitch is the final pitch
- `deck/pitch-10min/` is the only pitch. Removed: the 15-minute deck (`deck/pitch-scurt-final/`), the earlier decks (`deck/en/`, `deck/ro/`, `deck/wow/`), their rehearsal and IncNav-X annex notes, and the scripts that built them (`build_deck.sh`, `deck_pdf.py`, `build_fig_h1.py`). README, jury page, team guides, compliance matrix, IncNav-X documents, data builder, page checks and CI now point to the 10-minute pitch. They remain in the git history.

## 2026-12-09 · After an outside review: coding rule stated, claims tightened, jury entry page (no score changed)
- **Coverage, licence and release date** are coded from what the release, its metadata page or catalogue entry establishes; our own estimate (the asylum file: 38.5% over 22 months, 3.1% in 2025, Ukrainians only) is a finding, not a code. The rule is now written in `CODEBOOK.md` §0 with its sensitivity: with our estimates instead, Romania scores 48.4 (single changes 46.8–49.2). Card, rationale, pilot, codebook, replication guide, lab page, assistant and figures page aligned to the adjudicated codes (S1 coverage and licence, S2 release date and regularity: unknown).
- **D1 definition** corrected wherever it read "statistics with any national public release / 6": D1 sums the coverage of the national release (a full-population release counts 1, unknown 0.5), which gives 75.0.
- **Claims in the 10-minute pitch and its guides:** the 44% of 2025 applicants in groups of 1–4 is an estimate (90% interval 39–48%); suppressing cells under 5 keeps about 99% of the detail with primary suppression only, and secondary suppression is also needed; 2.5–4 hours is one person's first coding, before the blind second coding and adjudication.
- **Weights:** the card, the rationale and pitch slide 8 report, next to the main result (any weights: 31.3–67.6, 62% below 50), the result with the three questions weighted about equally (40.6–54.7, 72% below 50). The Romanian card said "high or better in 7%" (an old value); it is 38%.
- **Bands:** anchor profiles (`analysis/v2/profiluri_ancora.py`, methodology audit §9.2) show what each band separates: late PDF reports 37.5 (low), timely PDF reports 72.2 (high), open timely totals 83.3 (very high).
- **Outside the EU:** `4_REPLICATION.md` §E lists, component by component, what changes without Eurostat (D3 periodicity, D6 reference UNHCR) and states that no non-EU pilot has been run. PARIS21 (SDG 17.18.2–17.18.3) placed in the rationale. Card: secondary suppression stated; validity 24 Nov–9 Dec 2026; "three runs out of five".
- **`JURY_START.md`**: one page with the five deliverables, how to check the score in two minutes and where each hard question is answered; linked from the README. The README question no longer promises "how they live".
- New CI steps: anchor profiles reproduced; the stale-figure test also catches the old P(≥ 50) = 0.07. Figure 1: missing space after "Reproduce:" fixed.

## 2026-12-09 · Process chart and AI-use statement (no score changed)
- `4_REPLICATION.md`: new Figure 1, the process for one country in six phases (scope, collect, code, score, test, report), each step marked by who does it: a person, the AI assistant (checked by two people) or a script. Drawn by `scripts/build_process_diagram.py` into `img/process_flow.svg`.
- `1_DIMENSION_CARD.md`: new fields "Collection method" and "AI use" (what the AI proposed, the blind re-coding by two people with κ 0.65 / 0.50 / 0.49, adjudication at source, the score uses only adjudicated codes). The AI part of "Limitations" moved there; the card stays on one page.
- `1_DIMENSION_CARD.md`, checked against "Does the team avoid claims that exceed the evidence?": three statements now match the adjudicated unknown codes: the delay of the decisions PDF is not stated (it said ~105 days); the open asylum file does not state whom it covers (2025: 37 of 1,185 applications, 3.1%, as on pitch slide 12; coded unknown); the confidence line no longer says the per-statistic codes await a human check.

## 2026-12-09 · Consistency check after the adjudication (no score changed)
- Later the same day: slide 8 of the 10-minute pitch simplified (four bars: question weights 80.9%, unsettled codes 12%, choice of the six statistics 6.3%, our four technical rules 0.9%; the overlapping “chance of 50” label moved); the scoring matrices (EN, RO, JSON) and the jury guides no longer say the two-coder test or the pilot coding is pending, and they point to the 10-minute pitch.
- Pitch (10 min): the points per statistic on the basket slide now come from the adjudicated codes (S1 8.1, S2 3.0; they add up to 47.2, before they added up to 48.3); the Sobol chart uses the current total effects (weights 81%, unknown codes 12%, choice of statistics 6%, Eurostat comparisons 0.6%, half credit 0.3%; before: the values of 30 November); the S1 and S2 cards no longer state as facts the coverage, licence and lag that the adjudication left unknown; the three app screenshots (Lab, Score a country, Report) were taken again and show 47.2; the date line reads “checked at source 24 Nov–9 Dec 2026”; `CUM_SA_VORBESTI.pdf` re-rendered from its Markdown.
- `Statonauts_IncNav_Data_Dissemination_complete_project_EN.pdf` rebuilt (it still had the AI-assisted 45.8, 43.0, 68.3); `JURY_HANDOUT_EN.pdf` and `3_FULL_ANALYSIS_EN.pdf` re-rendered.
- Stale status lines corrected (README, methodology page, lab page, report footer, JURY_DEFENCE, JURY_HANDOUT, CODEBOOK, 2b, INDICATOR_METADATA, FINAL_SCORING_MATRIX, JURY_GUIDE_SCORING_MAP, POINT_LOSS_REGISTER and the Romanian versions): the 82 disagreements are adjudicated, the pilot and per-statistic codes are human-checked.
- Policy path: proposals 6 (direct link), 11 (stable pages) and 17 (stateless persons by age) add 0 points because they are already in place in the adjudicated codes; marked so in the analysis and the methodology audit.
- Poland is above Romania in every common scenario and above Bulgaria in 99.8% (was “in every scenario” for both).
- Analysis app (`analysis/app`): the v2.2 sentence gave Romania 42.5 (29.2–58.6); now 47.2 (31.3–67.6). 15-minute decks: national channel “8 of 13”, not 7. `tests/team4.test.cjs` reads the adjudicated sheet (it failed on the AI-assisted one). Provenance register updated.
- Later the same day, three robustness checks: (1) the score with each coder's codes alone, through the published pipeline (`validare/scor_pe_codor.py`): Romania 55.8 (A) and 49.2 (B) against 47.2 adjudicated, Bulgaria 47.7 and 49.1 against 55.0, Poland 67.5 and 57.9 against 74.1; the coder can change the category for Romania and Bulgaria (methodology audit §9.1); (2) Gwet's AC1 reported next to κ: 0.68, 0.53, 0.51 for tasks E, V, P; (3) the Monte Carlo with weights closer to equal (Dirichlet α = 2, 5, 10, `ponderi_in_jurul_egalitatii` in `rezultate_v2.json`): Romania below 50 in 63%, 68%, 72% of scenarios (61% with α = 1). The main results are unchanged. New CI checks: no superseded figure presented as current (`tests/test_cifre_vechi.py`), the pitch data file is regenerated from the results (the per-statistic credits and Sobol values are no longer typed in the decks), and the per-coder scores are reproduced.

## 2026-12-09 · Scores on the human-adjudicated codes: Romania 47.2, Bulgaria 55.0, Poland 74.1
- A professor (annotator C) adjudicated at the source all 82 disagreements between the two blind coders (12 in task E, 48 in task V, 22 in task P), on 8 December 2026. The adjudicated sheet is `analysis/v2/coding_sheet_v2_RO_BG_PL_human_adjudicated.csv`; the earlier AI-assisted sheet stays next to it for comparison. The adjudicators' decisions are kept as they were.
- 9 December: the reference-window rule used everywhere else in the method (latest release within the window) was applied to three Romanian items whose adjudication had not used it. Each change is noted in the sheet. Bulgaria's and Poland's items were checked against the same rule and needed no change (their 2021 census is the latest census release).
- Results (`analysis/v2/rezultate_v2.json`): Romania 47.2 “low” (I1 77.5, I2 39.6, I3 24.4; D1 75.0, D2 18.8, D3 33.7, D4 15.0, D5 66.7, D6 33.3, D7 80.0), 90% interval 31.3–67.6, P(≥ 50) = 0.38, bounds for its six unknown codes 42.1–55.4; Bulgaria 55.0 “high” (44.0–65.2, P = 0.78); Poland 74.1 “high” (56.6–87.6, P = 0.99). Order Poland, Bulgaria, Romania under every aggregation; Romania − Bulgaria −7.5 (90% interval −17.6 to 5.4, so not firm). Sobol: for Romania, weights 0.81, unknown codes 0.12, choice of statistics 0.06; for Bulgaria the unknown codes dominate (0.74).
- Romania's six unknown codes: licence of S1 and S6, release lag of S2 and S6, coverage of S1 and S2. The adjudication left S1 coverage and licence unknown, although the project had measured 38.5% coverage (Ukrainian applicants only) and a CC-BY-4.0 licence on data.gov.ro; the human codes were kept as adjudicated.
- Engine changes (Python, JavaScript, sheet scorer; identical results): “unknown” is accepted for coverage, licence and other numeric fields and takes 0.5 with bounds 0 and 1. Policy path re-checked: 47.2 → 84.6 after 12 proposals → 92.9 after 14 → 100 after 18; three interventions now also settle S1 licence, S2 coverage and S5 citizenship.
- IncNav-X rerun on the adjudicated codes: U 6.4 / 11.2 / 30.9, SII 62.4 / 54.0 / 47.5, dominant bottleneck timeliness. Benchmarks and the retrospective observatory check were not rerun (raw snapshot and scikit-learn not available here).
- Updated: app pages, assistant, translations (RO, UA), all deliverables (EN, RO), jury guides, pitch decks and speaking notes, README, the offline IncNav-X demo, the analysis app and the provenance register.

## 2026-12-08 · Annotator B done; agreement between two people measured
- Annotator B locked tasks E (42), V (108), P (50) and M (6). Both annotators' answers are now in git (`validare/adnotari/A.json`, `B.json`).
- Human–human agreement (`validare/rezultate/RAPORT_VALIDARE.md`): E 71.4%, κ 0.647 (95% CI 0.49–0.80, substantial); V 55.6%, κ 0.495; P 56.0%, κ 0.487 (moderate). Disagreements: 12 (E), 48 (V), 22 (P), all for adjudication by the third member. Task M has one annotator only.
- Updated every text that said the agreement was "computed next" or that inter-coder reliability was "not established": home page, methodology, evaluation, the in-app jury guide, the assistant, README, the cards, the full analyses, the jury defence, the jury guide and scoring matrix, the extended rationale, the international pilot, the codebook, outstanding validation and the pitch guides.
- No score changed: scores are recomputed only from adjudicated codes. The scores in the automatic validation report use the old engine and are not reported.

## 2026-12-08 · UNHCR portal, SEIS dashboard and Microdata Library as context sources
- Three UNHCR links shared by the organisers are now listed wherever sources are: the Operational Data Portal page for Romania, the SEIS 2025 dashboard and the UNHCR Microdata Library. The first two were already used; the Microdata Library is new.
- The Microdata Library lists 16 survey datasets on refugees in Romania (5 Romania only, 11 regional; 2022–2024), all with licensed access, none from a Romanian public body (`cod/registru_surse.md`). One sentence added to the channel diagnostic: survey data on Romania also sit abroad.
- Updated: dimension card (EN, RO), extended cards, full analysis (EN, RO), replication guides (EN, RO), jury defence (question 54; RO question 74), indicator metadata, scoring matrix (EN, RO), jury guide (EN, RO), bonus extension (Data Production; EN, RO), `docs/incnav_data_dissemination_*.md`, `SURSE.md`, `metodologie.html`, `explorator.html`, `juriu.html`, a new assistant answer on microdata (`assistant.js`), the pitch guides' likely questions, a 10-minute human check in `HUMAN_TASKS_START_HERE*.md`; the complete project book rebuilt; fingerprints updated in `data/provenance.json`.
- No score changed: the score counts national releases only.

## 2026-12-07 · Task V and P locked by Annotator A; figure fixes
- Human Validation Lab: Annotator A has locked tasks V (108 per-statistic codes for Romania) and P (50 Bulgaria–Poland codes), after task E. Only counts are shared (`validare/rezultate/progres.json`); the answers stay out of git until Annotator B locks the same tasks. Team split: A and B code E, V, P; C codes A, then R, Q, K, U, B, and adjudicates.
- The chance that Romania reaches 50 is 0.34 (66% of Monte Carlo runs below 50) after the 6 Dec correction; decks, rehearsal notes and analysis updated.
- Proposals page: intervention #11 shows +1.67 (as in `twin.json`; it showed +1.66), and the Shapley values add up to 54.2 = 100 − 45.8 (the text still said 57.5, the total for the old score 42.5). Same fix in `3_FULL_ANALYSIS_EN.md`.
- No score changed.

## 2026-12-06 · Human check of the D1–D7 codes (task E): Romania 42.5 → 45.8
- One team member re-coded blind the 42 D1–D7 items for Romania in the Human Validation Lab; the AI-assisted codes stayed hidden until all answers were locked (`validare/adnotari/A.json`). Agreement 30/42 = 71.4%, Cohen's κ 0.633 (bootstrap 95% CI 0.46–0.79); by part: cells 18/24, D4 2/5, D5 7/7, D7 3/6.
- The 12 disagreements were checked at source (`validare/adnotari/adjudecare_E.json`): AI-assisted code right 9, the person right 1, neither 1, borderline 1. Accuracy against the adjudicated codes: AI-assisted 39/42 (92.9%, Wilson 95% CI 81.0–97.5%), the person 31/42 (73.8%, 58.9–84.7%); both assume the 30 agreed codes are correct (`validare/rezultate/E_A_vs_model.json`).
- **Correction:** the IGI “Statistici” page does link to its datasets: its first content link, “Date deschise”, goes to IGI on data.gov.ro, and it is in our archived copy of 24.11.2026. D7 link no → yes: D7 50 → 70, I1 66.7 → 76.7, **Romania 42.5 → 45.8** (still “low”). 90% interval 29.8–66.3; P(≥ 50) 0.34; bounds for unknowns 44.0–47.7; Sobol share of weights 0.90. Intervention 6 (direct links) is already in place and adds 0; the path is now 48.6, 52.5, 55.0, 62.4, 71.7, …, 87.0 after 12. Romania − Bulgaria +2.8 [−10.3, 18.6] (not distinguishable; the two swap places across aggregation rules); Poland − Romania 22.6 [10.2, 35.9]. IncNav-X rerun.
- **New automatic link check** (`validare/verificare_automata_D7.py`): reads each producer's statistics page (rendered in headless Edge when a plain read finds nothing) and proposes the D7 link code. Romania yes and Bulgaria yes agree with the sheet; Poland: no direct link (only sub-menus), against the sheet's yes. Flagged for a person in `OUTSTANDING_VALIDATION.md`, not applied.
- The v1 score (49.8) is kept frozen as the historical method; it carried the same wrong link code (about 52.6 if corrected).
- Not yet checked by a person: the per-statistic codes (task V), the Bulgaria–Poland codes (task P), the extraction tasks.

## 2026-12-05 · Methodology page: how we chose the indicators
- New section on `metodologie.html` (“How we chose the indicators”): the Background paper's definition of dissemination, word by word, mapped to the components and the three indicators; why D5 and D6 exist; where the six statistics come from (EGRISS IRRS, IROSS); what each framework contributes; and the five rejected alternatives with the reason for each. Every statement comes from `2_METHODOLOGICAL_RATIONALE.md`. The app guide in the book mentions it.

## 2026-12-04 · The / key opens only the assistant
- On pages with the assistant, / opened both the assistant and the quick search. Now / opens the assistant there, and the quick search only on pages without it; Ctrl K (⌘K) still opens the search everywhere (`palette.js`). The shortcut list (`product.js`, EN/RO/UA) and the app guide in the book say so.

## 2026-12-04 · Project book: a guided tour of the application
- New `APP_GUIDE_EN.md` with 30 screenshots (`deliverables/app_guide/`, taken on 4 Dec 2026 in English): the features on every page (languages, quick search, shortcuts, reading aids, the assistant) and every page of the app, in menu order, with what it does. It is Part 5 of the project book (180 pages).
- `data/provenance.json`: the SHA-256 fingerprints of `1_DIMENSION_CARD.md`, `3_FULL_ANALYSIS_EN.md` and `4_REPLICATION.md` brought up to date after the channel change (49, gap 17); the reproduction page again passes 4 of 4 checks.

## 2026-12-04 · Project book: finished documents only
- `Statonauts_IncNav_Data_Dissemination_complete_project_EN.pdf` is rebuilt without the pitch, the IncNav-X presentation notes, the changelog, the point-loss register and the two human-task guides: 159 pages in 8 parts (was 234). `scripts/book/build_book.py` lists the new parts. The English documents were checked with the text-hygiene tools: no hidden Unicode characters, AI-style density low in all 23, so no text was rewritten; the PDF carries no AI or C2PA metadata.

## 2026-12-04 · Data Use card in the same layout as the Dimension card
- `DATA_USE_CARD.pdf` is now rendered from `DATA_USE_CARD.md` with the print page used for `1_DIMENSION_CARD.pdf` (one A4 page, same type and table style). Text and figures unchanged; checked against `analysis/statistica/U1_U4_data_use.json`. The earlier designed layout can still be produced from `data_use_card.html`.

## 2026-12-04 · Channel diagnostic: S4 counted as a national release (48 → 49, gap 18 → 17)
- The explorer still coded the stock of persons with protection (S4) as unpublished. Following the source check, it is now a text release: IGI press release of 17.07.2026 (score 1, not machine-readable, metadata 3 of 4 checks: population, reference date, publication date, no licence; occasional; delay 10 days), in `explorer.js` and `cod/codare_echipa_RO_2026.csv`. The release is in Romanian only, and the figure is not on IGI's English site (checked 04.12.2026).
- Recomputed with the explorer engine: national channel **49** (C1 62, C2 50, C3 54, C4 32; was 48), international 66 (unchanged), gap **17** points (was 18). Sensitivity: national 25–52 (was 25–50; “focus on access” now gives 52, “high”), gap 15–41 (was 17–41). Nationally published statistics: 8 of 13 (was 7), so the language diagnostic is 0 of 8 (was 0 of 7). The dimension score is unchanged (42.5): it already counted S4.
- Updated in `analysis/v2/diagnostic_channel_RO.json` and everywhere the figures are cited: the site (home, Lab, methodology, jury page, UA page, assistant, downloads, report builder, translations), the pitch (channel slide and chart, 8 of 13, 50 against 100) and its two explorer screenshots, the older decks, the deliverables in EN and RO (PDFs rebuilt) and the docs. Historical notes (meeting notes, the tour video, earlier changelog entries, “from 43 to 48”) are left as they were.

## 2026-12-04, 17:00 · Project book rebuilt from the current main
- `Statonauts_IncNav_Data_Dissemination_complete_project_EN.pdf` is rebuilt from the current `main`: every English document re-rendered with the current print style, the four deliverables, the current pitch (30 slides) and the Data Use material. 234 pages; the cover gives Romania 42.5 (90% interval 29.2–58.6; I1 66.7 · I2 36.8 · I3 23.9). The “out of date” page is no longer needed. 35.5 now appears only where the changelog and the methodology audit describe the history.

## 2026-12-04 · Lab table and pitch screenshots brought up to the source check
- **Lab** (`laborator.html`, “Statistic by statistic”): the S4 row still said “none (sent to Eurostat)”. It now gives the IGI press release of 17.07.2026 (one figure, 4,634 beneficiaries, text, no open licence, lag 10 days, regularity 0.5, no breakdowns), as coded in `coduri_v2.json`. Scores do not change.
- **Pitch screenshots** (`deck/wow/img/`): nine app screenshots still showed 35.5 (Explorer, scenario studio, the scoring form, the Lab, the report builder, the Explorer's statistics table). They are recaptured from the current app, at the same size and on the same sections.
- **Submission package** rebuilt from the current deliverables and pitch (Romania 42.5).

## 2026-12-04 · Project check: user-test key U02 and the project book
- User-test key, task U02 (international protection stock at the end of 2025): the answer “not available” stands, but its evidence still said S4 is not published nationally. It now says that the source check of 03.12.2026 found no national figure for the end of 2025 and that the only national figure in the window is the IGI press release of 17.07.2026 (4,634 at 7 July 2026). Changed in `incnav_x/retrieval.py`, `results/retrieval.json`, lab item Q-U02, `incnavx.html` and `incnavx_offline.html`. No answers had been recorded for Q.
- `Statonauts_IncNav_Data_Dissemination_complete_project_EN.pdf` was built before the source check and still gives Romania 35.5 and S4 as not published. It now opens with an “out of date” page that gives the current figures and points to the four deliverables; the other pages are unchanged.

## 2026-12-04 · Data Use on new documents (task U, prepared, not coded)
- The Data Use rule was tuned on the national strategies and the AMIF documents. For an out-of-sample test, 6 new public documents were archived (government explanatory notes on the plan for people displaced from Ukraine and reports of the Ombudsman; `data/team4/_evidenta/data_use_nou/`, SHA-256 in `manifest.csv`; DU03 left out as another version of DU02). `analysis/validare/pregateste_data_use_nou.py` takes every sentence with a target-population term and a digit (84, all coded) and hides the rule's decision until the task is locked (`validare/date/cadru_esantionare_U.json` freezes the set). In the lab: task U; `calculeaza_validare.py` reports coder agreement and the rule's precision and recall. The rule flags 7 sentences as statistical and 0 as attributed; no result is reported until people have coded them.

## 2026-12-04 · Weights survey (prepared, no answers yet)
- The indicator weights drive about 87% of the uncertainty and are a team convention. `validare/ponderi.html` asks a respondent to share 100 points among I1, I2 and I3 (random order, no country values shown, no personal data; team members kept apart). `analysis/v2/ponderi_elicitate.py` reports the mean and median weights with bootstrap intervals, agreement (Kendall's W), the scores of Romania, Bulgaria and Poland under the elicited weights and P(score ≥ 50) when only the weights vary. Below 5 respondents outside the team the output is marked as a pilot. Tested on synthetic inputs only; no answers have been collected, so no result is reported.

## 2026-12-04 · Pitch corrected; Romanian pilot and replication guide rewritten
- **Pitch** (`deck/wow`, `deck/wow-short`): it still said 4 of 6 statistics are published and that the protection stock (S4) never reaches the public. Now 5 of 6; S4 appears as one figure in the IGI press release of 17.07.2026; S6 is described from INS TEMPO (POP105B). The per-statistic credits on the “six statistics” slide now match the codebook, so the points add up to 42.5 (8.0 + 4.3 + 0.0 + 4.9 + 2.8 + 7.6 + 14.8). Speaker notes updated in both decks.
- **Romanian pilot and replication guide** (`ro/3_PILOTUL_ROMANIEI_ANALIZA_COMPLETA.md`, `ro/4_GHID_REPLICARE.md`) are now translations of the rewritten English reports; the v1 tables they still carried are gone (v1 stays documented in `AUDIT_METODOLOGIC_V2.md`). Section references in the jury defence updated. The print view also renders documents in `ro/`.

## 2026-12-04 · Supporting documents: S4 is published
- The codebook (inputs table and decision-tree example), the jury defence, the point-loss register, the scoring matrix and the IncNav-X description still said S4 is “produced, sent to Eurostat, not published nationally”. S4 is published, as one figure (4,634 beneficiaries) in the IGI press release of 17.07.2026; only S3 is produced but not published. Fixed in English and Romanian. Scores do not change (D1 = 83.3 already counted 5 of 6).

## 2026-12-04 · Deliverables 1–4 rewritten for readers
- **Romania pilot** (19 pages) is now a continuous report: introduction, how to read it, the method step by step (statistics assessed, evidence, coding, scoring, uncertainty), what Romania publishes, the results with the full D1–D7 calculation, data availability, feasibility, findings, recommendations, limitations and a glossary. **Replication guide** (8 pages): reproducing Romania with checks, eleven steps for a new country with timings and Romania examples, refreshing the data, the statistical tests, limits and a glossary. The dimension card and the rationale explain each abbreviation in place.
- Figures, file paths and AI-use disclosures do not change; the only reference dropped is the stale S4 row (`migr_resvalid`), already corrected above. Print style: tables in the booktabs style (three thin rules), long reports in 11 pt with wider margins and page numbers.

## 2026-12-04 · Deliverables 1–4 as PDF
- All four deliverables are now PDFs: the dimension card and the rationale (one page each), the Romania pilot (8 pages) and the replication guide (4 pages). The print style (`print.html`) is plain: black text, no coloured rule under the title, no lines or shading in tables. The text does not change.

## 2026-12-04 · Romania pilot: figures left from before the source check
- S4 (international protection stock) is published, as one figure in an IGI press release (17.07.2026), so 5 of 6 statistics have a national release, not 4. Fixed in the full analysis (EN), the RO pilot (§0b) and the app. "Produced but not published" is now S3 only.
- In the full analysis (EN): the choice of statistics explains 9% of the variance (Sobol total index 0.089), not 7%; the unverified licence is that of S6 in INS TEMPO, not of the census table; the S6 release lag is unknown. Scores do not change.

## 2026-12-03 · Full check: stale figures left in the Romanian documents
- **Full analysis (RO).** The opening note and the “updated scores” section still gave 49.8 (I2 45.2, I3 48.4) and the interval 39.7–58.8. Now: 42.5 (I1 66.7 · I2 36.8 · I3 23.9), interval 29.2–58.6, P(≥ 50) = 0.21, bounds 40.6–44.3. “46 AMIF statements, 3 sourced” could not be reproduced and was replaced by the corrected rule's value (AMIF Programme: 8 statements, 1 sourced). The link to the N5 RO figure, withheld because it contains personal names, was replaced by a note.
- **Statistical analysis (RO), H7.** The table row and the H7 section still described the old Dirichlet simulation (P = 0.51); they now translate the English version (Sobol, weights ~87%, choice of statistics ~9%). The methodology note of the English version was added.
- **Other.** The earlier full document in `docs/` (RO) now carries the same historical-record note as the EN one; the jury page no longer presents it as current; `recodare/README.md` points to the current cards; the RO replication guide also gives the bounds for the unknowns.

## 2026-12-03 · Indicators checked against UNHCR's *Building indicators* criteria (the scores do not change)
- **Stale statements fixed.** After the source check, Romania has two unknown codes, the licence and the release lag of S6 in INS TEMPO, with bounds 40.6–44.3. About twenty places still said “one unknown, the census licence”, and six gave the old bounds 35.1–36.0, including a slide of the full pitch. The S6 row of the full analysis, the codebook and the laboratory page now names INS TEMPO (POP105B) instead of the census. Validity dates read 24 Nov–3 Dec 2026.
- **Unknown list completed.** `metodologie_v2.py` now also lists the D6 slots we did not check: Bulgaria and Poland each have one (S5 2024). The bounds were already computed with it; only the list changes, so no score, interval or bound changes.
- **Recoding form.** A statistic with a release but no confirmed date now shows “lag unknown” instead of “no release in the window”.
- **Metadata sheet.** `INDICATOR_METADATA.md` states that the mean compensates (a single severe defect still leaves 83.3–85.2 on synthetic countries) and points to the less compensatory aggregations; dates and S6 sources updated.
- **Data Production (§6.2).** The 2021 Census is coded 1 for stateless persons, because “Apatrid” is a category of the citizenship question, as IROSS recommends; it stays 0.5 for refugees.

## 2026-12-03 · Data Use: U+, U2 and U3 corrected
- **Why.** A hand check of all 24 statistical statements, made after reading UNHCR's *Building indicators* criteria (AI-assisted), found two errors. The rule missed “Conform EUROSTAT, în 2020 în RO au fost înregistrate 6155 cereri azil” in the AMIF Programme. The earlier “INS 2, Eurostat 0” counted words anywhere in a document: INS appears in the 2026–2030 Strategy only in lists of institutions, and the case-sensitive count missed “EUROSTAT”.
- **Corrected values.** U+ 25% → **50%** (2 of 4); U2 12.5% → **16.7%** (4 of 24: IGI 3, Eurostat 1); U3 8.3% → **4.2%** (1 of 24: Eurostat 1, INS 0). U, U1 and U4 do not change. “None cites Eurostat” was wrong and is removed everywhere.
- **Rule.** `analysis/data_use_rules.py` also accepts “conform/potrivit” followed by a named producer; on the 50-sentence sample the result is the same (50 of 50), and the H6 comparison of the two strategies does not change. `pipeline.py` now counts citations inside statements (`eurostat_in_statements`, `ins_in_statements`) and mentions case-insensitively; `out/results.json` was corrected by hand, because the pipeline needs the source PDFs. The notebook's printed outputs predate the fix; a note under them gives the corrected figure.
- **Updated:** the Data Use card (markdown, HTML, PDF, LaTeX), `5_BONUS_EXTENSION.md`, `ro/5_EXTENSIE_BONUS.md`, the analysis page, the laboratory page, the app, the notebook text, the codebooks, the full analyses and the extended rationale.

## 2026-12-03 · Data Use: U1 and U4 computed
- **U1 statistical grounding = 3.8** statistical statements per 10,000 words (24 statements in 63,395 words; 0.5, 7.6, 4.6 and 0 by document). The statements are the same 24 found by `analysis/data_use_rules.py`.
- **U4 monitoring link = 26.7%** (4 of 15): of the AMIF Programme's 15 result indicators, all with a 2029 target, 4 name a data source (SIMS 3, Eurostat 1). Only the AMIF Programme is covered: the 2021–2024 action plan has no target or data-source field, and the 2026–2030 plan (Annex 2) is not yet collected. The coding is AI-assisted; a human check is pending.
- Evidence: `analysis/statistica/U1_U4_data_use.json`, `analysis/statistica/U4_AMIF_indicatori_rezultat.csv`. Updated: `5_BONUS_EXTENSION.md`, `ro/5_EXTENSIE_BONUS.md`, the Data Use card (markdown, HTML, PDF, LaTeX). The Data Dissemination score does not change.

## 2026-12-03 · Source check: two codes corrected, Romania 35.5 → 42.5
- **What was checked.** An AI-assisted audit of the coding sheet against the sources (not blind; 24 rows, 75% agreement, kappa 0.543; human recoding planned) left 6 disagreements. Each was checked by us on the official source. Two were confirmed and applied; four were rejected (proxies, or no effect on the score).
- **S4 (international protection stock), Romania: now published.** The IGI press release of 17.07.2026 gives 4,634 beneficiaries of international protection with a valid right of residence at 7 July 2026. Coded as text, no table, no breakdowns, no open licence, annual, lag 10 days, regularity 0.5.
- **S6 (stateless persons), Romania: structured, in INS TEMPO.** Matrix POP105B (resident population by citizenship) has the category “Apatrid”: 296 (2024), 293 (2025), an annual series 2014–2025 updated on 19.10.2026, read through the TEMPO API. Coded structured, sex, age and location yes; licence and lag stay unknown (no release date and no licence statement on the TEMPO page), regularity 0.5.
- **Result.** Romania 42.5 (was 35.5): I1 66.7, I2 36.8, I3 23.9; D1 83.3, D3 33.3, D4 14.4. 90% interval 29.2–58.6; P(≥ 50) = 0.21; bounds 40.6–44.3. Romania − Bulgaria −0.5 (−11.1 to 11.0): practically level, not ranked. Poland − Romania 25.9 (17.0 to 36.9). The order PL > BG > RO holds under every aggregation rule. Intervention path 42.5 → 87.0 (12 proposals) → 93.4 (14) → 100 (18). Bulgaria (43.0) and Poland (68.3) do not change.
- **Corrected findings.** “INS does not publish the stateless count in TEMPO” was wrong: a search of table names missed a category inside a table. The inconsistency stays (61 in the 2021 census, 296 in TEMPO, 316 at UNHCR, with no note explaining the gap). “S3 and S4 produced but not published” now reads S3 only.
- **Everything regenerated** from the corrected sheet: `analysis/v2/rezultate_v2.json`, `coduri_v2.json`, IncNav-X results, the app, the analysis page, the decks, the notebook outputs, the validation reference files; documents and pages updated where they state the current result. Older entries below keep the figures of their date.

## 2026-12-03 · Pitch exported for the submission; claims on the slides checked
- The animated pitch (`deck/wow/`) is exported slide by slide to `Statonauts_pitch_EN.pdf` (30 slides) and replaces the 30 Nov PDF in the submission.
- Corrected on the slides, in both copies (`deck/wow/`, `deck/wow-short/`): “the same 13 statistics for every country” and “Fill the 13 statistics” now say the 6 core statistics (13 is the channel diagnostic, not the score); “a person checks every code” now says that every code links to its evidence for a person to check, and that a second coder *can* recode in the app (no human check has been done yet); the knowledge-graph result 24/24 is marked as a development set; “the code and the data are public” now says open to reuse (the repositories are private).
- Observatory: the scheduled runs on GitHub started on 3 Dec 2026 at 05:00 UTC and completed; data.gov.ro still does not answer GitHub's servers (`INCNAVX_EN.md` §8 and limitation 9).

## 2026-12-03 · Indicator metadata sheets, following UNHCR's *Building indicators* session
- New `INDICATOR_METADATA.md`: one metadata sheet per indicator (I1–I3 and the score) with the fields of the UNHCR Global Data Service presentation of 27 Nov 2026 (what is measured, how it is produced, when and where it applies, how it should be used), the form of each measure, and our answer to its seven selection criteria with the evidence. Its examples of dissemination indicators are mapped to our components; the “planned releases within the scheduled timeframe” rate cannot be computed for Romania because there is no release calendar (D7 = 0 on that element).
- After a second, slide-by-slide reading of the presentation: the question each indicator answers; the three families of data sources, with ours placed in each; what the indicators enable (clarify commitments, track progress and disparities, inform decisions, strengthen accountability) and how they are used (compare, disaggregate, interpret, communicate); the adjustments (unknown = 0.5, rounding) stated in the metadata.
- Referenced from the dimension card and the methodological rationale (both still one page). The scores do not change.

## 2026-12-03 · Claims checked against the evidence (the scores do not change)
- The submitted documents (card, rationale, pilot, replication, codebook, bonus) were searched for absolute claims (“never”, “always”, “cannot”, “confirms” and similar), and each was checked against its evidence. One was too strong: the one-page rationale said only that small cells are “never added”; it now also says that the score alone rises by up to +5 when more small cells are published, which is why the flag is shown beside every score.
- **Rounding declared** (`CODEBOOK.md` §2, `4_REPLICATION.md`): components are rounded first, then the indicators are computed from them. From unrounded components I1 would be 58.3 and I2 36.9; the score is 35.5 either way.

## 2026-12-03 · Conceptual boundaries made explicit (the scores do not change)
- **Scope rule** (`2_METHODOLOGICAL_RATIONALE.md`, `2b_…_EXTENDED.md`, `CODEBOOK.md` §5): a statistic is in scope only if it identifies an EGRISS population by status; tables by citizenship or country of birth do not, and whether mainstream statistics can identify status is the Data Production question named in the Background paper. Evidence checked in TEMPO on 3 Dec 2026: of 418 national sustainable-development tables, 3 concern these populations (reception centres TCF0311 and TTP1733, aid paid TLA1013) and none counts them; the poverty tables (e.g. SAR114D) use citizenship and country of birth.
- **Boundary table** with all six IncNav dimensions (Financing and Participation added), with a Romanian example for each; why D6 belongs to Dissemination; why protection is a signal, not a component.
- **Adversarial evidence** added to the validity section, including the four attempts that do move the score.
- **Prepared answer on confidentiality** (`JURY_DEFENCE.md` #53, `deck/REHEARSAL_EN.md`). `JURY_DEFENCE.md` #36 corrected: it said that small cells are not rewarded, but the adversarial test shows that the score alone rises by up to +5 when more small cells are published; the separate flag is what catches it.

## 2026-12-02, 20:30 · Information loss and privacy (new page and analysis)
- **New page `informatie.html`** (menu: Method → Information loss and privacy), drawn from `analysis/informatie/rezultate_informatie.json`, which `analysis/informatie/informatie.py` computes from two Eurostat files downloaded on 2 Dec 2026 (`migr_asyappctzm`, Romania, first-time applicants, citizenship × sex × age × month, 2022-01 to 2026-10; SHA-256 in the results file).
- **A · statistical invisibility, in bits.** Information is counted as produced only where independent evidence shows the full table exists (Romania sends it to Eurostat under Reg. 862/2007). Of the 7.91 bits per 2025 applicant in the full table, 2.0% reach national publication, 1.0% are findable and 1.0% machine-readable. Reading the Ukrainian-only sheet as the total misses 96.9% of applicants (Jensen-Shannon divergence 0.78 bits).
- **B · information loss by form of publication**, measured as the share of information a reader can rebuild (1 − KL divergence, relative to knowing nothing), over 200 simulated plausible unrounded tables: one-way tables keep 88.9%, rounding to 5 keeps 70.9%, rounding to 10 keeps 26.0%, top-10 citizenships keep 87.5%. Delay is measured with mutual information: a figure 3 months late carries 54.6% of what a one-month-late figure carries. Suppression of small cells is counted as protection, not as a gap.
- **C · privacy-utility frontier** over 72 publishing policies. Suppressing cells below 5 keeps 99.0% of the information and leaves no published cell of 1 to 4 people; Eurostat's rounding to 5 keeps 70.9% for the same protection. Primary suppression only (stated on the page).
- **D and E** link to what the app already does: the observatory and the adversarial checks (automated auditing) and the scenario studio, the comparator and the policy proposals (counterfactual dissemination).
- Tests: `tests/test_informatie.py` (19 checks), added to CI.
- Explorer: the headline score block no longer pushes the page wider than the screen between 761 and 860 px.

## 2026-12-02, 18:10 · Explorer: the published score is the headline
- `explorator.html` opened with two large figures, 48 and 66, which are the channel diagnostic (C1–C4), not the dimension score. The page now opens with the published score read from `analysis/v2/rezultate_v2.json` (Romania 35.5, interval 19.2–51.4, I1 58.4 · I2 36.8 · I3 11.4; Bulgaria and Poland marked preliminary), with one sentence saying that the two figures below are a different measure. The figures themselves did not change.

## 2026-12-02, 17:30 · Prepared answer to “why 35.5?”; documents brought up to date after the night's changes
- **“Why 35.5?”** now has one prepared answer, used the same way everywhere: Romania releases at home only part of what it produces, and a release gets credit only for the share of the population it covers. It is on the jury page (`juriu.html#de-ce-35`), in the assistant (EN and RO), in `deck/REHEARSAL_EN.md` and on the rapid sheet of `JURY_DEFENCE.md`. The earlier figures (49.8, 43.7) are an answer only if the jury asks.
- **Counts brought up to date** after the earlier versions were removed from the app: reproduction page 4 checks and audit page 3 data checks (`REHEARSAL_EN.md`, `REPRODUCIBILITY_REPORT.md`, `JURY_GUIDE_SCORING_MAP.md`, `JURY_DEFENCE.md`, `FINAL_SCORING_MATRIX.md`, `POINT_LOSS_REGISTER.md`, `incnavx.html`).
- **Observatory, as it is:** scheduled daily on GitHub since 1 Dec 2026, one run so far (by hand, 1 Dec 17:40 UTC); the first scheduled run (2 Dec 05:15 UTC) did not start. `INCNAVX_EN.md` §8 and its register of limitations say so instead of “never run”.
- **Dates corrected:** the entries of the night of 2 Dec 2026 were dated 3–5 Dec; they now carry the date and time of their commits.

## 2026-12-02, 03:13 · Interactive charts in the analysis; the new pages in Romanian and Ukrainian

- `analiza.html` (`analiza-charts.js`, new): the 11 charts that have a clean data file (H1, H2, H4, M2, M3, N4, T1, T3, V1, A1, A2) open as interactive charts: line and grouped bars with values on hover or focus, ranked bars with a choice of measure, scatter plots with Romania marked, a heat table; the original image is one click away. Charts without a data file keep their image.
- `scripts/build_analysis.py` now writes the site scripts into `analiza.html` (theme, contents, shortcuts, glossary and the charts); a rebuild had dropped them.
- `audit.html` now has the site's header and menu (it was a dead end) and shows only the data checks (H1, H2); the checks of the first scoring engine and the raw JSON dump are no longer shown, so the page names no method version. Tables scroll inside the page on phones.
- `validare/` (Human Validation Lab): the task texts no longer name method versions.
- Legibility: the “Rule”, “Romania”, “Numerator” and “Denominator” labels on the methodology cards are 11 px (Impeccable detector).
- `explorator.html`: the side menu follows the order of the sections on the page (Compare countries was third, its section is near the end); the links to other pages sit under “Elsewhere on the site”.
- The mentor pages (`mentor/`) are internal meeting material, not linked from the site, and were left unchanged.
- Romania in 3D, the scenario studio, the comparator, the report builder and the downloads page are now fully in Romanian and Ukrainian (static texts in `data/lang/ro.json` and `uk.json`; sentences built with numbers in each page's script; the key figures in the brief use their translations from `data/cifre.json`).

## 2026-12-02, 02:51 · Type system, an interactive series chart, a warmer page for refugees

- **Type and colour** (`modern.css`; Archivo now loads its width axis): wide headings and narrow figures were tried and set back to normal width at the team's request; one family, no new font. What is missing (“not published”, gaps) uses the warm colour everywhere.
- **Interactive series chart** (`chart-hover.js`, Lab, “Compare the series”): a crosshair follows the pointer or the arrow keys and shows the month's three values and the IGI vs Eurostat gap; the legend turns each series on and off. The month labels at the end of the axis no longer overlap.
- **For refugees** (`ua.html`): two new sections in Ukrainian, in plain words: what the numbers mean for you (226,710 people with temporary protection at the end of September 2026, counted as valid permits; 0 of 7 national publications in Ukrainian; pending applications sent to Eurostat but not published), and where to find official information and help (help.unhcr.org/romania, dopomoha.ro, igi.mai.gov.ro, protectieucraina.gov.ro, 112), with an English summary.

## 2026-12-02, 02:41 · Design review with the Impeccable, taste-skill and frontend-design guidance

- Nothing fades in on scroll any more (`reveal.js`): the three design guides name a fade-in on every card or section as a sign of a generated page, and it had hidden panels in the explorer. One moment per page stays: the home title's entrance and the figures that count up.
- No decorative light following the pointer on every card; no pulsing status dots.
- Touch screens: every control outside running text is at least 44 px tall (menu, language and theme buttons, filter chips, layer and comparison buttons, inputs).
- Heading order: no jump from H1 to H3 on the scenario studio and the comparator.
- taste-skill's own checker scripts need Node 22, which is not installed on this machine; its checklist was applied by hand.

## 2026-12-02, 02:22 · Smooth page transitions, county search, legibility

- `index.html`: a moving 3D hero map was tried and removed at the team's request; the home page keeps its county map. The 3D map stays on its own page (Tools → Romania in 3D).
- Legibility (Impeccable detector): no functional text under 11 px on the main pages; the link on the dark score panel of the Lab is readable.
- `harta3d.html?county=…` opens the map at a county.
- Smooth transitions between pages (cross-document view transitions; the header stays still); off with reduced motion and in browsers without support.
- Search (`Ctrl K`): the 42 counties, each with its permits, open the 3D map at the county.

## 2026-12-02, 02:13 · The explorer has the site menu; the header fits medium screens

- `explorator.html`: the site's main menu (Home · Results · Tools · Evidence · Method · For refugees) is in the explorer's top bar, so every page can be reached from the explorer without going back to Home. It uses the explorer's own colours, including its dark theme; `scripts/site_nav.py` keeps it in step with the other pages.
- Header on medium screens (761–1180 px, a laptop window or a side panel): the language, theme and search buttons no longer push the page wider than the screen; the menu moves to its own row. Checked on every page at 760, 761, 820, 990, 1100, 1180, 1200 and 1280 px: no horizontal overflow.

## 2026-12-02, 02:05 · Application features: 3D map, scenario studio, comparator, report builder, alerts

- **Romania in 3D** (`harta3d.html`, `harta3d.js`, `data/harta3d.json`): the 42 counties rise with the official figure of the chosen layer (temporary protection permits, employment contracts, people registered with ANOFM, IGI centres); counties with no published figure stay flat and hatched, so the gaps are visible. Drag to turn, Shift-drag to tilt, scroll to zoom, click or search a county to fly to it, a guided tour of the five highest counties, keyboard control, light and dark themes. Plain canvas, no library. Shapes and values are copied from the explorer map, with the same sources.
- **Scenario studio** (`scenarii.html`, `scenarii.js`): the 18 interventions on a 2027–2030 board (drag or choose a year); the score path is recomputed at once with the app engine on Romania's codes; presets; the plan is kept in the link. With the proposals preset the path is 86.3, 92.7 and 100, as in the Lab.
- **Comparator** (`compara.html`, `compara.js`): two or three of Romania, Bulgaria, Poland, Romania after 12 or 18 proposals, or your own plan, side by side: score cards, a radar of the 7 components, the 3 indicators and a table of differences; the choice is kept in the link.
- **Report builder** (`raport.html`, `raport.js`): a one-page brief for a mayor, an NGO, a journalist or a ministry, with a county, the score, the channel gap, the chosen key figures (with source and warning), the proposals path and your plan; print or save as PDF.
- **Alerts on key figures**: “Follow” and “Add to report” on each key figure card. When the daily observatory records a change at the source of a followed figure, the site says so on the next visit (and sends a browser notification if allowed).
- `scripts/check_pages_errors.py` now also opens the new pages. Checks: figures 0 problems, page errors 0 problems, properties 17/17, reproduction 4/4, no horizontal overflow at 390 px on 18 pages; the explorer has no invisible block at 1440, 800 and 390 px.

## 2026-12-02, 01:42 · New features: dark theme, page contents, shortcuts, figure images, glossary, visit notice, commands

- **Dark theme** on every page (`theme.css`, switch in the header next to the language; the choice is remembered). The explorer keeps its own switch.
- **“On this page”** (`product.js`): on long pages a list of the sections follows you and marks where you are (left margin on wide screens, a button on smaller ones); a **back-to-top** button appears after scrolling.
- **Keyboard shortcuts**: `?` lists them; `T` switches the theme; `G` then `H` / `F` / `L` opens Home, Key figures or the Lab; `J` / `K` jumps to the next or previous section; `Ctrl K` and `/` search as before. In EN, RO and UA.
- **Key figures as images**: each card has “Image (PNG)”, a 1200 × 675 picture with the question, the number, the period, the warning and the source, ready for a report or a post.
- **Glossary** (`glossary.js`): on the English pages, the first mention of a technical term in each section (D1–D7, I1–I3, Shapley, Sobol, Monte Carlo, EGRISS, IRRS, IROSS, ODIN, IGI, INS, PSNA) has a dotted underline and a short definition on hover, focus or tap.
- **New since your last visit**: a short notice when the daily observatory recorded changes in the sources since the visitor's previous visit, with a link to them.
- **Commands in the search** (`Ctrl K`): switch theme, change language, copy the page link, print or save as PDF, show the shortcuts.
- **Explorer fixed**: the colour variables added for the language switch overrode the explorer's own colours (buttons and the active menu item became unreadable), and 35 panels stayed invisible because the fade-in never fired in the explorer's views. The variables are removed, the explorer no longer fades anything in, and on the other pages anything on screen is shown even if the fade-in missed it. Back-to-top is not shown in the explorer (it covered the side menu).
- **Open data downloads** (`downloads.html`, `downloads.js`, new; in the menu under Evidence and in the search): the main datasets with a description, and every file in `data/provenance.json` with type, size and SHA-256 (searchable, copy the fingerprint).
- The explorer no longer loads `theme.css`: it has its own dark theme, and the two overlapped. Every one of its 22 sections was checked in both themes: no error, no missing image, no invisible block, no horizontal overflow.
- Checks: figures 0 problems, page errors 0 problems, properties 17/17, reproduction 4/4, no horizontal overflow at 390 px on 13 pages, no invisible block on 15 pages after scrolling.

## 2026-12-02, 01:19 · Design: Key figures, Lab, Score a country, Observatory, Proposals, Explorer, Jury, Sources, Reproduction, Pilot, Methodology

- `cifre.html` (`cifre.js`): the 8 figures at a glance beside the title, with a colour per warning type; filter chips by warning type (with counts); each warning has an icon; where sources give the same unit, bars show this figure against the other sources, so a disagreement is visible at once.
- `laborator.html` (`lab-viz.js`, new): three rings for I1–I3 beside the title and the score scale (categories, 90% interval, score) in the dark panel, both read from `rezultate_v2.json`; the score panel stays in view while the components scroll; every bar shows the 25 / 50 / 75 category thresholds.
- `evaluare.html`: the toolbar is grouped (start from · country code · load and download), the start choice is a segmented control that shows which sheet is loaded; the result panel has the score scale, a category label coloured by category, and the score flashes when it changes.
- `observator.html`: a status board beside the title (how many sources answer today, one line per source); the HTTP column shows a coloured label, with “no answer” when a source did not respond.
- The score scale ticks sit exactly on the track ends on every page.
- `politici.html`: each step of the path (35.5 → 86.3 → 92.7 → 100) has a bar and an arrow to the next; each proposal's Shapley contribution has a bar scaled to the largest one; the first column is wider.
- `pilot.html`: the three countries on one 0–100 scale beside the title; a bar in every cell of the comparison table, the best value per row in bold; scores always shown with one decimal (43.0); the note on Romania's coding now says the per-statistic codes are AI-assisted.
- `metodologie.html` (`metodo-viz.js`, new): the structure of the score beside the title (score → 3 indicators → 7 components, with Romania's values from `rezultate_v2.json`).
- `juriu.html`: the scoring sheet at a glance beside the title (the four criteria as a weighted bar, each a link to its section); weights shown as labels.
- `surse.html` (`surse-viz.js`, new): the composition of the 333 evidence records beside the title (by status, as a bar and a legend that filters the list; the five largest sources).
- `reproducere.html`: a pass or fail badge on the result; on phones the values wrap under the check instead of widening the page.
- `explorator.html`: the language switch and search sit in the top bar instead of floating over the side menu, and the selected language is visible (the explorer did not define the brand colours; `modern.css` now does).
- Checks: figures 0 problems, page errors 0 problems, properties 17/17, no horizontal overflow at 390 px.

## 2026-12-02, 00:41 · Only the published method in the app and the reports

- The app and the reports no longer name method versions or show earlier scores. Every page and report describes one method and one result: Romania 35.5 (90% interval 19.2–51.4), Bulgaria 43.0, Poland 68.3.
- `metodologie.html`: the component cards now show the published rules and Romania's values (they showed the first specification). `analiza.html` (rebuilt by `scripts/build_analysis.py`): part II, the H7 sensitivity and part VI now use the published method; the old aggregation table and recommendation gains were removed.
- `reproducere.html` runs 4 checks (scores and bounds for three countries, monotonicity, the coding sheet alone, SHA-256); the checks of the first engine were removed. `pilot.html`, `audit.html`, `incnavx.html`, the assistant and the country sheets were cleaned the same way.
- Reports cleaned: 1b, 2b, 3, 3b (EN and RO), 4, 5, CODEBOOK (the first specification, §2, removed; the worked example is now §2), JURY_DEFENCE (52 questions), JURY_GUIDE_SCORING_MAP, FINAL_SCORING_MATRIX, PILOT_INTERNATIONAL, POINT_LOSS_REGISTER, REPRODUCIBILITY_REPORT, ONBOARDING, INCNAVX (EN and RO), README.
- Kept unchanged, because they are dated records: this changelog, `CHANGELOG.md`, `METHODOLOGY_AUDIT_V2*.md`, `AUDIT_REPORT.md`, `FINAL_REVIEW.md`, `TEST_EXECUTION_REPORT.md`. File and script names (`analysis/v2/`, `metodologie_v2.py`, `team4-engine-v2.js`) are unchanged so that every command still runs.
- Checks: figures 0 problems, page errors 0 problems, reproduction 4/4, sheet scorer 5/5, IncNav-X 35/35, properties 17/17.

## 2026-12-02, 00:22 · Design refresh of the site (no change to content or figures)

- `modern.css`: the decorative layer (animated gradient borders, glows, hover lifts, blurred reveal, pill menu) is replaced by a quieter style: flat surfaces with hairline borders, 8–10 px corners, tabular figures, a plain text menu with an underline marker.
- `reveal.js`: reading-progress line under the header, big figures count up to their printed value when they come into view (the final text is the original text), a faint pointer light on cards. All of it is off with reduced motion.
- Home page: the county map draws itself and each county lights up under the pointer; a 0–100 scale shows the score, its 90% interval and the four categories; two bars show the national and international channel with the gap marked; line icons on the three paths (`home.js`).
- Mobile: no page is wider than the screen any more (`laborator.html`, `evaluare.html`, `observator.html` overflowed at 390 px); on phones the header scrolls away.
- `scripts/verify_app_figures.py` reads figures with reduced motion, so it checks the final values.
- Checks: figures 0 problems, page errors 0 problems.

## 2026-12-01, 19:43 · Third check of the UNHCR pages and the IGI press releases; AUD-34 corrected
- **AUD-34 corrected:** the July 2024 break in the UNHCR “recorded” series does have a published reason, in the “Population Movement Trends” dashboard on the Romania page (data.unhcr.org/en/dataviz/399): since Schengen accession for air and sea travel, the number of refugees present can no longer be calculated from border crossings. The note gives no date and is not linked to the series. Corrected in `AUDIT_REPORT.md` and on the methodology page.
- **IGI press releases of 14.09 and 28.10.2026** (asylum applications Jan–Aug 935 and Jan–Sep 1,369) are now in the source text of the RO S1 full-population release. They are year-to-date totals, so, as for the January release, they add no monthly period: **the score stays 35.5** (an earlier estimate of +0.2 counted them under a looser rule and was wrong).
- **RO S6 licence:** the INS website declares reuse under the open government licence, but the census website that hosts table 1.18 declares none; the code stays unknown, with the new evidence in its source text.
- **Source register (`cod/registru_surse.md`):** new section with the UNHCR temporary-protection breakdowns by age, sex and top non-Ukrainian nationalities (from IGI data, not published nationally), the Border Police movement figures, the regional table, and the PDFs not read yet.
- **Bug fixed:** `metodologie_v2.py` could not open the coding sheet on Windows when the path is longer than 260 characters and silently used the embedded codes; it now reads the sheet (0 codes differ; `rezultate_v2.json` byte-identical). `tests/test_score_coding_sheet_v2.py` had the same path problem on Windows and now passes there too (5 of 5).

## 2026-12-01, 14:22 · Errors on every page; county names linked to the sources
- **New check:** `scripts/check_pages_errors.py` loads the 25 pages of the site, clicks every county on the explorer map (48 shapes) and every IncNav-X tab (15), and reports JavaScript errors, console errors and failed requests. Result: 0 problems.
- **Fixed:** the missing site icon (`favicon.ico`, a 404 on the first page loaded) and the adjudication page, which asked for a saved adjudication that does not exist yet; it now checks the file list first.
- **County names:** kept in their official Romanian form (București, Iași, Constanța…), as in ISO 3166-2:RO and Eurostat NUTS, so each figure can be matched to the IGI, INS and UNHCR files; a note under the map says so. Only the generic word is translated (“Ilfov County”).

## 2026-12-01 (late evening) · Final check of every request
- **Historical labels:** six older English documents that still gave 49.8 without saying it was v1 now open with a note (`FINAL_REVIEW.md`, `AUDIT_REPORT.md`, `TEST_EXECUTION_REPORT.md`, `AUDIT_TASKS.md`, `METHODOLOGY_AUDIT_V2_1_arhiva.md`, `docs/incnav_data_dissemination_en.md`). The Romanian summary inside `AUDIT_REPORT.md` is now in English.
- **`REPRODUCIBILITY_REPORT.md`** brought up to date: v2.2 script, `reproducere.html` 13/13, property tests 17/17, the IncNav-X clean-copy test (rerun after the code translation: identical results, 35/35), the app figure check, the English charts, and Node.js stated as not installed.
- **`deck/REHEARSAL_EN.md`:** the English rehearsal guide for the pitch (timings, demo, jury questions). Stale figures in the Romanian guide were not carried over: the reproduction page has 13 checks, not 10, and the score is the mean of the 3 indicators since v2.
- **Deck:** the section label “D1–D4 and the protection gate” in `deck/en/project/deck.json` now reads “D1–D7 in three indicators”.

## 2026-12-01 (evening) · IncNav-X gap check against the master prompt, sections 0–21
- **App:** `incnavx.html` now has the 15 sections the brief asks for. New: the **D1–D7 indicator lab** (components, indicators, Monte Carlo interval, bounds and unknowns for RO, BG and PL, read from `analysis/v2/rezultate_v2.json`) and the **evidence explorer** (the 295 Knowledge Graph claims, searchable, with source and location). The offline demo embeds the v2.2 results too and works with the network blocked.
- **Code:** docstrings and comments of the 17 IncNav-X modules are in English; `API.md` is regenerated in English from them, and the manual `API_EN.md` (named in earlier entries) is removed. Behaviour is unchanged: 35 of 35 tests pass and the 17 results files are byte-identical.
- **Presentation:** English presentation materials in `deck/INCNAVX_PITCH_EN.md` (short version, live demo, offline backup, hard questions, academic version); the ×3.8 figure was re-checked in `twin.json` (U 52.6 against 13.9).
- **Observatory:** the scheduling instructions (Task Scheduler, cron, what to run and where to look) are now written out in `INCNAVX_EN.md` §8. No periodic run has happened.
- **Human-validation guides (English):** removed the Romanian button labels that no longer exist in the translated lab.
- **Privacy:** personal fields of dataset maintainers removed from the archived Ukrainian and Serbian portal responses; `international.py` now redacts them on save.

## 2026-12-01 · A simpler menu
- The main menu had 11 links in a row. It now has Home, four groups and one link: **Results** (Key figures, Statonauts Lab, Proposals), **Tools** (Score a country, Explorer, Daily observatory, IncNav-X), **Evidence** (Analysis, Sources, Reproduction), **Method** (Methodology, International pilot, For the jury) and **For refugees · UA** (the plain-language summary in Ukrainian and English, which was the confusing "UA · EN" link next to the language switch). Groups are `<details>` menus, so they work without JavaScript; on narrow screens they open in place.
- One source for the menu: `scripts/site_nav.py` writes it into every page and `build_analysis.py` uses it for `analiza.html`. Menu labels are translated (RO, UA); `ua.html` is no longer marked "English only" in Ukrainian mode.

## 2026-12-01 · Three languages, embeddable figures, quick search
- **EN / RO / UA language switch** on every page (`lang.js`, `data/lang/ro.json`, `data/lang/uk.json`; the choice is remembered, or set with `?lang=ro|uk`). Fully translated: Home, Key figures (including the figures' titles, questions, definitions and warnings in `data/cifre.json`), Score a country and the Daily observatory; elsewhere the menu and footer are translated and a note says the page is in English. It answers the project's own finding that none of the 7 national statistics is available in Ukrainian or English.
- **Embed a key figure** (`cifra-embed.html?id=…`, "Embed" button on each card): a compact card with the value, the reading warning and the source, for NGO or newsroom websites, in the chosen language.
- **Quick search** (`palette.js`): Ctrl+K, ⌘K or "/" opens a search over pages, tools and key figures, in the chosen language.
- `observator/`: the first scheduled run on GitHub recorded that data.gov.ro does not answer GitHub's servers (HTTP 0), while it answers from Romania.

## 2026-12-01 · Key figures and the daily observatory
Built after a short review of what users report about statistics portals (statistics.gov.scot user research, the UK Office for Statistics Regulation, the European Data Portal user analysis, a study of 41 national open-data portals): they cannot find the number with everyday words, they meet jargon, they cannot tell whether a figure is current and what it covers, and they have no way to report a problem to the producer.
- **Key figures** (`cifre.html`, `data/cifre.json`, in the main navigation): eight figures for Romania (asylum applications in 2025 and in the latest month, temporary protection, stateless persons, positive decisions, pending applications, protection holders, small cells), each with its source, the competing official figures, the definition, a reading warning, a permanent link, a ready citation and a draft message to IGI or INS (in Romanian, opened in the user's email app or copied; nothing is sent automatically). Values from `cod/registru_surse.md` and the coherence checks.
- **Daily observatory** (`observator.html`, `scripts/observator_zilnic.py`, `.github/workflows/observatory.yml`): every day at 05:15 UTC a GitHub job reuses the IncNav-X connectors to ask IGI's catalogue on data.gov.ro, four Eurostat series and UNHCR whether a user-visible change happened (new period, HTTP status, datasets, licences, Romania's UNHCR figures); it commits `observator/` only when something changed, with an RSS feed. First observation recorded on 1 Dec 2026.
- The page checks cover the new pages; the figure check requires every key figure to be shown.

## 2026-12-01 · New app tools
- **Score a country** (`evaluare.html`, new page, in the main navigation): the v2.2 coding sheet as a form. Start from a blank sheet or from Romania, Bulgaria or Poland, or load a CSV; the components, indicators, category and the bounds for unknowns update as you type; the sheet (CSV) and the result (JSON) can be downloaded. Romania, Bulgaria and Poland give exactly 35.5, 43.0 and 68.3.
- **Shared scorer** `team4-sheet-scorer.js`: the same rules as `metodologie_v2.py`, used by `evaluare.html` and `reproducere.html`; a new Node test checks it against `rezultate_v2.json` (scores, components, bounds).
- **Lab, three tools** (`laborator.html#instrumente`, code in `lab-extra.js`): sliders for the I1–I3 weights that rescore Romania, Bulgaria and Poland live (with I3 at zero, Romania 47.6 stays low while Bulgaria becomes high); a live check that asks the Eurostat API for the latest period of four core series for any of the 31 countries and compares it with the 24 November snapshot; links to the country sheets.
- **Country sheet** (`fisa.html?tara=RO|BG|PL`): one printable A4 page per country (score, interval, indicators, components, per-statistic coding, metadata, findability, coherence; for Romania the top proposals by Shapley value and the channel diagnostic), read from the result files.
- `reproducere.html`: clicking "Run" while the automatic check is running no longer duplicates the list.
- The page checks (`check_pages_errors.py`, `verify_app_figures.py`) cover the new pages; the figure check requires each country sheet to show that country's score and components.

## 2026-12-01 · Code review, second part: one source for the codes, wider figure check, English code comments
- **The coding sheet is the authority for the codes.** `metodologie_v2.py` now reads `coding_sheet_v2_RO_BG_PL_ai_assisted.csv` (`apply_sheet`); where a code differs from the embedded value, the sheet wins and the change is printed. Today they agree (0 differences) and `rezultate_v2.json` and `coduri_v2.json` are byte-identical. Checked the other way: setting Romania's "method" metadata to "yes" in the sheet moves the score to 37.4, as expected (not committed). `export_fisa_codare_v2.py` now writes the regularity share at full precision and LF line endings, so the sheet is an exact copy of the codes.
- **Wider figure check:** `scripts/verify_app_figures.py` also requires, page by page, values read from the result files: the D1–D7 components and the 48 / 66 / 18 channel figures on the Lab page, the channel figures on Methodology, all 18 non-zero Shapley values on Proposals, and the score, interval and P(≥ 50) on the jury page. Result: 0 problems.
- **Code comments in English:** 284 comments and docstrings in 37 files (analysis scripts, engines, validation lab, build scripts) translated; code, data keys and outputs unchanged. Checked: every Python file compiles, `metodologie_v2.py` output identical, `analiza.html` identical, IncNav-X 35/35, properties 17/17, page errors 0.
- **Rationale:** the compensatory nature of the mean is stated (one severe defect alone still leaves 83–89 on synthetic test countries), with the non-compensatory safeguards; the one-page PDF is regenerated and still one page.

## 2026-12-01 · Code review: Python 3.9 fix, cross-platform checks, continuous integration
- **Bug:** `scripts/build_analysis.py` used an f-string valid only from Python 3.12 (PEP 701), although the documents require Python ≥ 3.9. Fixed; every Python file now compiles on 3.9, and the rebuilt `analiza.html` is byte-identical.
- **Cross-platform browser checks:** `scripts/check_pages_errors.py` and `tests/test_v2_proprietati.py`, like `verify_app_figures.py`, take `VERIFY_BROWSER` (Edge by default; Chrome or Chromium on macOS and Linux).
- **Continuous integration:** `.github/workflows/checks.yml` (GitHub Actions, every push and pull request; no raw data needed). Python 3.9 and 3.12 on Ubuntu 24.04: all files compile, the v2.2 scores are recomputed and must equal the committed files, coding-sheet scorer, IncNav-X tests. Node 20: `tests/team4.test.cjs`, run for the first time. Chromium: app figures, page errors, v2.2 properties. All 4 jobs pass.
- **Node test fixed:** the SHA-256 test hashed raw bytes, while the register and `reproducere.html` normalise CRLF to LF in text files; the test now uses the same rule (it failed on CSV files saved on Windows).
- `REPRODUCIBILITY_REPORT.md`, `README.md` and `4_REPLICATION.md`: the "not tested on Linux / Python 3.9 / Node" statements replaced by what CI and the macOS run now cover; the full pipeline with raw data remains tested on Windows only.

## 2026-12-01 · App reviewed against the revised chapters
- Checked first: all 20 pages pass `scripts/verify_app_figures.py` (v2.2 values, no unlabelled older value, no page error) and no internal link is broken.
- `politici.html`: the proposals table showed v1 gains; it now shows the v2.2 Shapley contribution of the interventions in each proposal (`incnav_x/results/twin.json`; values add up to 64.5 = 100 − 35.5), with a table of all 20 interventions.
- `laborator.html`: the Sobol result (about 90% of the uncertainty from the weights) added next to the interval; version history removed from the score badge; new table "How Romania was coded", statistic by statistic.
- `metodologie.html`: Sobol added to the uncertainty card; source file of the channel diagnostic named; new section "Apply it to another country" (blank sheet, instructions, filled example, `score_coding_sheet_v2.py`).
- `reproducere.html`: new check, the v2.2 scores recomputed in the browser from the coding sheet alone (passes for RO, BG, PL with the bounds).
- `juriu.html`: answers updated to the revised chapters (Task Outline questions and the Background paper definition, the Production boundary, the coding sheet, Sobol); two outdated statements corrected ("0–3 coding scale", "D3 ≤ D1 cap" and "category on the threshold", which described v1) and the small-cell figure aligned with H5 (34 of 42).
- Notebook (`notebooks/IncNav_Dissemination_Romania.*`): §35 link to a private app replaced by the repository app.
- `data/provenance.json`: SHA-256 updated for the edited deliverables and notebook, each with a note.
- `scripts/verify_app_figures.py`: browser selectable with `VERIFY_BROWSER` (Edge by default; Chrome or Chromium on macOS and Linux). Re-run after the changes: 0 problems.

## 2026-12-01 · Bonus extension reviewed (chapter 5)
- `5_BONUS_EXTENSION.md`, no new data collected:
  - Each proposed dimension now says why it is proposed; a no-double-counting rule added (one fact is scored once per dimension, against that dimension's question).
  - Participation: the AMIF Monitoring Committee is recorded under Governance, as §6.3 already required (the two sections contradicted each other).
  - Production: the §6.2 ratios (P-SURV, P-ADM) are the proposal; the first P1/P2 version, which counted INS TEMPO as a source, is marked as superseded.
  - Data Use: the link between the document-level U and the statement-level U1–U4 explained; U2 = 3 of 24 (12.5%) and U3 = 2 of 24 (8.3%) stated, U1 and U4 marked as not computed.
  - Governance and Financing coded on the 6 core statistics (the 13 of the channel diagnostic as an extended variant); "same 0–3 scale" replaced by the v2.2 coding logic and Sobol.

## 2026-12-01 · Replication documentation reviewed (chapter 4)
- **New tool:** `analysis/v2/score_coding_sheet_v2.py` scores any country from a filled v2.2 coding sheet (CSV), without editing code, and reports the bounds for unknown values. On the filled Romania, Bulgaria and Poland sheet it reproduces `rezultate_v2.json` exactly (35.5, 43.0, 68.3, every component and both bounds). Test: `tests/test_score_coding_sheet_v2.py` (5 of 5 pass, including a perfect country = 100 and an empty one = 0).
- `4_REPLICATION.md`: part B ("apply to another country") rewritten on v2.2; it described v1 (D3 capped at D1, one 30-day threshold, licence in D5, D6 with 0.25 points, D7 with "the NSO publishes"). Each step now gives the v2.2 formula, the coding-sheet columns and a Romania example. The structure line corrected (score = mean of the 3 indicators). Pipeline table completed with the v2.2 and other scripts; expected v2.2 results stated. Test table aligned (H4 deterministic bound, H7 Sobol on v2.2). The reference to an "Assess a country" app section, which does not exist in this app, removed.
- `ONBOARDING_NEW_COUNTRY.md`: aligned with the v2.2 coding sheet and the new scorer; timings kept.

## 2026-12-01 · Romania pilot reviewed (chapter 3)
- `3_FULL_ANALYSIS_EN.md` reorganised on v2.2; no test, finding or score changed. Every new value is read from `analysis/v2/rezultate_v2.json`, `coduri_v2.json`, `diagnostic_channel_RO.json` and `incnav_x/results/twin.json`.
  - v2.2 result first; v1, v2 and v2.1 moved to Appendix A (development history), with a version table.
  - New §2: how each core statistic was coded (release, format and licence, coverage, lag and regularity, breakdowns) and the country-level D5, D6 and D7 elements.
  - New feasibility table, component by component (what can be automated, what needs a person).
  - Recommendations now use the exact v2.2 Shapley values for all 20 proposals (sum 64.5 = 100 − 35.5) instead of the v1 gains.
  - "What the pilot changed in the method" rewritten to match v2.2 (it described v1 elements that no longer exist).
  - H2 withdrawal reworded ("net outflows, not exits as such"); H6 added to the withdrawn claims; H7 row on v2.2 (Sobol).
  - The dead link to a private app replaced by the repository app; reproduction commands corrected (`data/team4/run_all.sh`, `analysis/v2/metodologie_v2.py`) with expected results.
- `3b_STATISTICAL_ANALYSIS_EN.md`: methodology note rewritten (H1–H6 are method-independent; H7 points to the v2.2 sensitivity).

## 2026-12-01 · Methodological rationale reviewed (chapter 2)
- `2_METHODOLOGICAL_RATIONALE.md` and its one-page PDF revised; method and values unchanged (checked against `analysis/v2/rezultate_v2.json`).
  - Opens with the Background paper definition (p. 2) and maps each of its words to a component.
  - D5 and D6 anchored in the standards (Background paper "documented", IROSS §338); the IGI file is now the illustration, not the justification.
  - The v2 history paragraph replaced by the four v2.2 scoring rules and their reasons, including thresholds by periodicity.
  - Equal weights justified: other aggregations (geometric 29.0, Mazziotta–Pareto 25.1) keep Romania "low".
  - Added: the Production boundary (S3 and S4 are produced but not published nationally), why protection is a flag, IRIS and the S7 rule.
- `2b_METHODOLOGICAL_RATIONALE_EXTENDED.md`: the aggregation sentence no longer reads as a ranking.

## 2026-12-01 · Dimension card reviewed (chapter 1)
- `1_DIMENSION_CARD.md` and its one-page PDF revised; the method and every v2.2 value are unchanged.
  - The three Task Outline questions are quoted and mapped to I1–I3.
  - Version history removed from the card (it stays in this changelog).
  - The channel diagnostic (48 national vs 66 international, gap 18, 17–41) now has a source file: `analysis/v2/diagnostic_channel_RO.json`, read from the explorer engine.
  - Data sources split into those in the score and context-only sources (ANOFM, Ministry of Education).
  - Added: Sobol result (about 90% of the uncertainty comes from the indicator weights), a justified confidence statement, the Romania small-cell result (34 of 42 non-zero cells, 81%), the status of the 25/50/75 bands as conventions, and the BG/PL comparison as differences with intervals instead of an order.

## 2026-12-01 (afternoon) · Method documents brought to v2.2; English versions
- **The documents that describe the current method are now on v2.2**, in English and in Romanian. All values come from `analysis/v2/rezultate_v2.json`, `analysis/v2/coduri_v2.json` and `analysis/incnav_x/results/` (`twin.json`, `international.json`). No new figure was computed.
  - `1b_DIMENSION_CARD_EXTENDED.md` / `ro/1b_FISA_DIMENSIUNII_EXTINSA.md` and `2b_METHODOLOGICAL_RATIONALE_EXTENDED.md` / `ro/2b_JUSTIFICARE_METODOLOGICA_EXTINSA.md`: rewritten on v2.2 (coverage rule, 30/45/90 thresholds, S7 rule, mean of the 3 indicators); v1, v2 and v2.1 stay in a history paragraph; the “historical result (v1)” label removed.
  - `CODEBOOK.md` / `ro/CODEBOOK.md`: §2 labelled as the v1 baseline; new §2b, the v2.2 worked Romania example, component by component (35.5).
  - `PILOT_INTERNATIONAL.md` (EN and RO): new §3b, the v2.2 D1–D7 and I1–I3 table for RO, BG, PL; the v1 table stays as the baseline.
  - `JURY_DEFENCE.md` / `ro/APARAREA_IN_FATA_JURIULUI.md`, sections A–F: answers that state scores moved to v2.2; the interventions (#21, #22, #47) on the v2.2 path 35.5 → 86.3 (12) → 92.7 (14) → 100 (18); #51 with the v2.2 Shapley values from `twin.json`; #52 with the paired differences.
  - `FINAL_SCORING_MATRIX.md` / `ro/MATRICEA_CONFORMITATE_SCOR.md` and `POINT_LOSS_REGISTER.md` / `ro/REGISTRU_RISCURI_PUNCTAJ.md`: current-score statements moved to v2.2.
  - `3_FULL_ANALYSIS_EN.md` / `ro/3_PILOTUL_ROMANIEI_ANALIZA_COMPLETA.md`: §1, §6b-bis and §6c labelled v1; the v2.2 path and v2.2 Shapley values added to §6c.
- **New English versions** (the Romanian originals stay unchanged): `INCNAVX_EN.md`, `INCNAVX_RESEARCH_EN.md`, `3b_STATISTICAL_ANALYSIS_EN.md`, `analysis/robustete/ROBUSTNESS_VARIANTS_EN.md`, `HUMAN_TASKS_START_HERE_EN.md`, `START_HERE_HUMAN_VALIDATION_EN.md`, `CHANGELOG_EN.md`, `analysis/incnav_x/API_EN.md`.
- **Unchanged (historical records):** `TEST_EXECUTION_REPORT.md`, `AUDIT_REPORT.md` and their Romanian versions, `VARIANTE_RECENZENT.md`. No annotation in `validare/adnotari/` was touched.

## 2026-12-01 (afternoon) · IncNav-X, second version: the gaps from the original prompt, 1 to 21
- **Theory:**
  - the task space now has the period (time series), geography, the level of technical skills, the “student” profile and the confidentiality requirement;
  - we added the multi-state representation (where tasks get blocked) and the formal map modules ↔ stages ↔ D1–D7.
- **Knowledge Graph:**
  - new fields: publication date, methodology, version;
  - new relations: equivalentTo, derivedFrom, revisedBy, hasPopulation;
  - new rules: R7 (temporal mismatch), R10 (revisions or conflicts), R11 (equivalence);
  - UNHCR figures enter from the observatory register: pending cases differ from Eurostat by −34% to +18%, and IGI does not publish them;
  - validation is split by component (extraction, concepts, comparability, inconsistencies).
- **Invisibility:** the period; the population map; comparison with v2.1 (Spearman −0.80); sensitivity and stability; the utility of alternative aggregates, measured on Eurostat data.
- **Adversarial:**
  - negative control N6;
  - the three-set benchmark (development RO, validation BG, test PL) with Wilson CIs, miss rate, delay and localisation;
  - **the procedural deviation is declared**, and the first run is kept;
  - proofs for U and SII; tests of compensability, extreme cases and stability.
- **Retrieval:** time to correct interpretation, download, reproduction, distributions, learning effect, barriers; new fields in the User Testing Lab.
- **Digital Twin:**
  - the institutional system (flows, bottlenecks), built from the KG;
  - levers P21–P26, including P26, machine-readable files, from vulnerability A08;
  - Shapley by permutations, with the approximation checked on the exact case (difference 0);
  - capacity and time constraints, opportunity cost, new scenarios, distributions;
  - tables for Bulgaria and Poland.
- **Observatory:**
  - SDMX, IGI website, PDF, XLSX (sheets and headers), INS and link-checking connectors;
  - configuration and incremental runs, a log;
  - missing periods and revisions;
  - EWMA, BOCPD, Isolation Forest in walk-forward;
  - snapshots and reproduction at a past date;
  - the post-intervention loop (`verify_plan`), demonstrated synthetically.
- **International:** non-EU screening (Ukraine, Serbia, Moldova) with UNHCR and archived searches in the national language.
- **Lab:** tasks X (21), Z (18), M (6); the page, table and link for K; new exercises; Gwet's AC2.
- **App:** evaluation by country, benchmark and international sections, a simulator for three countries with scenarios A and B, bottlenecks and dependencies, a presentation mode; an accessibility check, with two labels fixed; the offline demo `incnavx_offline.html`.
- **Code:** `API.md` generated automatically, `requirements.txt` with pinned versions, `INCNAV_RAW` for the raw data, the end-to-end test on a clean copy, sensitivity for the new modules.
- **Documents:** `INCNAVX.md` rewritten (phases with acceptance criteria, the grid by sub-criterion, the register of limitations, 12 reviewers); `INCNAVX_RESEARCH.md` with verified sources; `deck/INCNAVX_PITCH.md` (the short version, the demos, hard questions).
- **Tests:** 35 of 35 (IncNav-X), 17 of 17 (v2.2 properties).

## 2026-12-01 (morning) · IncNav-X: prototype of the six modules (extension; the headline score stays v2.2, 35.5)
- **New code** in `data/team4/analysis/incnav_x/`, with a shared core (`core.py`): the score comes from the functions in `metodologie_v2.py`, loaded, not copied. The modules, with their main results:
  - **Knowledge Graph:** 276 real claims, 1,430 relations, 26 alerts; JSON-LD (PROV-O, SKOS, DCAT) and SHACL. The problem type is correct in 24 of 24 cases (numeric comparison: 1 of 24), on the development set; 0 false alarms on Bulgaria and Poland.
  - **Invisibility Index:** 10 types, masks for applicability, confidentiality and unknown. SII: RO 76.3%, BG 74.0%, PL 55.3%. Persons not covered, where a denominator exists: 61.5% of asylum applications; 100% of the temporary-protection stock.
  - **Adversarial Audit:** 15 attacks and 5 negative controls, on the real state and an intermediate state. v2.2 holds; v2.1 and the baselines fail. Documented vulnerabilities: parsability (D2), a temporary change of definition, excessive publication.
  - **User Retrieval:** 14 tasks with an answer key from the evidence; automatic search evaluation (RO MRR 0.50, nDCG@10 0.83); User Testing Lab (`validare/utilizatori.html`). No participants yet.
  - **Digital Twin** (scenario simulator): exact enumeration of 2^18 plans, exact Shapley values, Banzhaf interactions, dependencies, Pareto, shocks, hypothetical costs. At the same budget, the access-optimal plan gives U 47.4 against 13.9 for the score-optimal plan.
  - **Observatory:** CKAN, Eurostat and UNHCR connectors, with a temporal register. Walk-forward: the membership rule sees the CA sheet change in the month of publication, without false alarms; robust z and CUSUM fail.
- **Corrections found along the way** (and documented):
  - the coverage change of the CA sheet is temporary (Jul–Aug 2026), not permanent;
  - the first form of the SII saturated;
  - the adversarial criterion was degenerate at U ≈ 0;
  - U did not recompute timeliness;
  - synthetic attacks are not counted as detections in the ablation.
- **Integration** (`integrate.py`): 12 of 12 real problems detected, against 7 of 12 for v2.2 alone; the “remove one” and “add one” ablations.
- **Human validation:**
  - new lab tasks: K (35), I (30), O (3), Q (14), with separate exercises;
  - `calculeaza_validare.py` computes agreement for them;
  - the steps are in `START_HERE_HUMAN_VALIDATION.md`.
- **Tests:** `tests/test_incnavx.py`, 23 of 23.
- **App:** `incnavx.html`, with 10 sections and a link in the navigation; an annex slide in the deck (EN, RO), which does not change the pitch time.
- **Documents:** `INCNAVX.md` (theory, formulas, results, validation by level, the grid, limits, simulated reviewers) and `INCNAVX_RESEARCH.md` (literature, originality, hypotheses, the paper).

## 2026-12-01 (night) · Methodology v2.2: population coverage, thresholds by periodicity, IDPs, independent validation
- **Release coverage.** A structured release is credited only for the share of the statistic's population that it covers. A separate full release (for example a PDF press release) is credited on its own properties: credit = max(coverage × quality, quality of the full release).
  - Romania: the CA sheet covers 38.5% of applications (1,122 of 2,915), and the PT sheet counts permits issued, not the stock (coverage 0).
  - The adversarial scenario that found the problem: perfect files for 2% of the population came out “high” in v2.1. In v2.2 they give 29.0.
- **Lag thresholds by periodicity:** 30/45/90 days for monthly, quarterly and annual data. For non-EU countries, the periodicity from the national statistical programme is used, otherwise annual.
- **S7 (internally displaced persons):** added only where there are IDPs; the denominator becomes 7, and the score on the core of 6 is reported separately.
- **v2.2 results:** Romania 35.5 (19.2–51.4; P(≥ 50) = 0.07), Bulgaria 43.0, Poland 68.3 (unchanged). The path: 86.3 after 12 proposals, 92.7 after 14, 100 after 18. v1, v2 and v2.1 stay documented (`METHODOLOGY_AUDIT_V2_1_arhiva.md`).
- **Differences between countries on common scenarios:** Poland above both (P = 1.00); Romania − Bulgaria −7.5 (−14.8 to 3.0), so we do not rank them.
- **D6 decomposed:** published, semantically comparable, checked, numeric coherence. The hierarchical rule is explained in audit §2.1; no defect enters two components.
- **Independent benchmark** (`benchmark_independent.py`): Bulgaria and Poland, 3 seeds, 3 noise levels, new scenarios, frozen rules.
  - The 27% false alarms came from multiple testing over 58 months, not from small months.
  - The v2.2 monthly rule was chosen on the development set. On the test set: F1 0.98–0.99, false alarms 0–0.05.
- **Portal search protocol** (`cautare_portaluri.py`, diagnostic, not in the score):
  - RO MRR 0.50, PL 0.08, identical results on repeat, raw JSON archived;
  - BG cannot be measured (403).
- **Analytical proofs** of the properties, with counterexamples. Property tests: 17 of 17 pass.
- **Confidentiality:** a contextual risk flag with 4 factors; the threshold of 5 is a convention, not a universal standard.
- **Lab:**
  - the “Next unanswered” button and key N;
  - remaining items and estimated minutes in the progress bar.
- **Jury guide §5:** an adversarial assessment of each official sub-criterion (reason, evidence, remedy), without claiming the maximum for any category.

## 2026-12-01 (evening) · The simulator on v2.1, with 18 proposals
- **The simulator and the assistant** now compute with the v2.1 engine. Interventions are always applied in the same order. Python and the app round the same way (half up).
- **Four new proposals** cover the gaps left after the 14:
  - all tables by sex and by Eurostat age classes;
  - pending cases and protection stocks by citizenship;
  - stateless persons by age;
  - decisions reconciled with Eurostat for 2024 and 2025.

  For S2, S3 and S5 the data already exist at Eurostat, by citizenship, sex and age. The protection stock (S4, `migr_resvalid`) has no sex and age, so it would be a new tabulation. The age of stateless persons is not in our extract.
- **The path:** 85.8 after 12 proposals, 92.7 after 14, 100 after 18.

## 2026-12-01 · Methodology v2.1, property tests, global sensitivity, the benchmark
- **D6 on 6 fixed slots** (S1, S2, S5 × 2024, 2025).
  - Not published or not comparable = 0; not checked by us = unknown.
  - Duplicates are counted once.
  - Before, a country with few checks could be advantaged. Romania: D6 50.0 → 33.3.
- **Unknown = 0.5** (the midpoint), not the mean of the measured elements. The property test found 39 violations of monotonicity in 600 test countries with the old rule.
- **v2.1 results:** Romania 43.7 (32.4–54.1; P(≥ 50) = 0.18), Bulgaria 43.0, Poland 68.3. The policy path: 85.8 after 12 proposals and 92.7 after 14. v1 and v2 stay documented.
- **New files:**
  - `tests/test_v2_proprietati.py`: 12 of 12 tests pass;
  - `analysis/v2/benchmark_injectii.py`: problems injected into real Eurostat series, with hard cases, noise, negative controls and the variant without an external reference;
  - Sobol global sensitivity and aggregations with limited compensation, in `metodologie_v2.py`;
  - the status taxonomy (produced but not published, not produced, and so on) and the D1/D2 diagnostics, with the test on the real files.
- **The lab:**
  - on each item: the criterion assessed, the passage with its page, the explanation of each option;
  - Eurostat exercises with the answer shown immediately (task V).
- **`calculeaza_validare.py`:**
  - confusion matrices, P/R/F1 by class, the Wilson precision of each sample;
  - the v2 score recomputed for each annotator: “unknown” stays unknown, it does not take the AI code.
- **Documents:** `METHODOLOGY_AUDIT_V2.md` rewritten: the correspondence matrix, the original contributions, the remaining work by type A–D, the risk register, the self-assessment by category and the adversarial simulations (marked as simulations).
- **No annotation** was filled in by AI; the test profiles were deleted, and `A.json` stayed untouched.

## 2026-11-30 (evening) · The final methodological audit: methodology v2 becomes primary
- **New rule: one defect, one component.**
  - D2 = format + licence; completeness leaves D2.
  - D3 and D4 are measured per statistic. D3 uses the Eurostat legal periodicity, and the cap D3 ≤ D1 disappears.
  - D5 scores presence and correctness; the licence moves to D2.
  - D6 = comparable core (S1, S2, S5, 2024–2025, same concept); the 13-check audit stays a diagnostic.
  - D7 is institution-neutral.
  - The score = the mean of the 3 indicators.
- **The denominator stays 6** (as in ODIN), for monotonicity. The variant on published statistics can lower the score when something new is published (52.9 → 51.2).
- **v2 results:** Romania 45.7 (33.2–55.3; P(≥ 50) = 0.30), Bulgaria 44.0, Poland 69.8. v1 (49.8; 53.4; 76.5) stays the baseline everywhere.
  - The v2 policy path: 86.7 after 12 proposals, 93.1 after 14.
- **Checks from the archived evidence:**
  - the IGI 2024 evaluation: a PDF from 15.04.2025, decisions by type only;
  - the IGI website: “Copyright © DGCTI”, no open licence;
  - the IGI 2025 analysis: no asylum applications by citizenship;
  - census table 1.18: stateless persons by county.
- **Not adopted:**
  - MRR and Recall@k, because there is no reproducible measurement;
  - effective accessibility in the score; it stays a diagnostic.
- **New files:**
  - `analysis/v2/metodologie_v2.py`, `coduri_v2.json`, `rezultate_v2.json`;
  - `team4-engine-v2.js`;
  - `METHODOLOGY_AUDIT_V2.md`, with the check against the official grid;
  - task V in the lab (96 items, `pregateste_v2.py`).
- **What needs a person:** task V (the v2 codes), the INS and GUS licences, the timeliness of S4 and S5 in Poland. No validation is complete.

## 2026-11-30 · The review, second round
- D6: the stateless check (census vs UNHCR) compares different concepts; we also report the benchmark on the two asylum checks only (RO 75, BG 100, PL 100; scores 54.0 · 55.2 · 79.3; same order). The RO–BG tie on the 3-check benchmark comes only from the stateless check.
- D3: the headline score is written explicitly as the optimistic end of the interval 45.1–49.8.
- SPI: all categorical statements “general capacity does not predict dissemination” were removed (extended card, rationale, analysis, the full RO and EN documents, the Methodology page).
- NLP: new lab task R (30 whole pages, chosen by vocabulary strata, independently of the extractor, seed 20261130); recall is computed in `calculeaza_validare.py`. No page is annotated yet.
- D2: the licence check (D2c). Romania: S1 and S5 have CC-BY-4.0 on data.gov.ro (from the CKAN catalogue), S6 (the INS table) not verified; Bulgaria and Poland only at country level.
- Deleted a validation report left over from a test with trial annotators (`validare/rezultate/`, it had not been committed).

## 2026-11-29 (night) · Response to the STATON_2 review
- **Human validation (items 1–3):** new lab task P (checking Bulgaria and Poland, 50 items, archived evidence served locally, the AI code shown only after locking); E references completed for D4, D5, D7; a passage from A that overlapped the earlier NLP validation was removed, and the exclusion rule went into `pregateste_validare.py`; the “essential” workload (E + P + A) is the default; `calculeaza_validare.py` reports human vs AI coding by country. The guide `HUMAN_TASKS_START_HERE.md` splits the remaining work into automatic, my annotation, the second person and external evidence. No annotation was filled in by AI.
- **Robustness (items 4–9):** `analysis/robustete/variante_recenzent.py` → per-statistic D3* (33.3–66.7; score 45.1–49.8), D2 split (50 / 0), D6 with coverage and a common benchmark, institution-neutral D7, five aggregation rules (same order PL > BG > RO), the D4 statistic × breakdown matrix. The headline score stays 49.8. A finding sent to the human check: census table 1.18 gives stateless persons by county.
- **Inconsistencies (items 10–11):** p_Holm 0.0003 everywhere; H1 marked post-hoc (app, analysis, notebook); fixed, equal cut-offs, not quartiles; the D3 change separated from the grouping into 3 indicators; Python 3.12.10; wording limited on seasonality, on the rounding warning and on sex/age; the SPI comparison is no longer presented as discriminant validity; the universe of the language diagnostic explained (7 of 13); the recommendations separate new production (disability only) from disseminating existing data; a single Monte Carlo upper bound in headlines, 58.8. Earlier versions stay in the audit history.
- **Bonus (item 12):** formulas for three Background-paper factors (Data Use, Data Production, Participation), with denominator, eligibility, coding examples and application only where we have evidence.
- **Jury (items 14–15):** the compliance matrix has a “Changes after the review” section; the defence has 10 new questions (53–62).

## 2026-11-29 (evening) · Interoperability layers and data flows
- Methodology, section “The data are produced for Eurostat”: the diagnostic on layers T · S · O · L (the hypothesis in S. Fierăscu's course, 27.11.2026, was T · L; the evidence from Romania shows S · O) and the interactive map of the 16 documented data flows (3 structured ones to Eurostat and UNHCR; 6 to the public in Romania, 3 of them incomplete; 1 internal, unpublished).
- Proposals: the column “Layer · possible ally” (the National Working Group on Data, a CIVITAS-type shared taxonomy, a Living Lab with refugee-led organisations), worded as a proposal, not a commitment.

## 2026-11-29 (noon) · Sources: all public
- The 3 UNHCR documents in the NLP corpus (the GBV plan, the RLO/CBO factsheet, Building Bridges) are public on data.unhcr.org (99537, 124993, 119560); downloaded and compared: SHA-256 identical to the copies received. No figure changes. Links: `analysis/input/documente_unhcr_publice.csv`; automatic download: `analysis/input/descarca_documente_unhcr.py`.
- The app's test table aligned with the audit (H2 exploratory, H4 bound ±24, H5 descriptive); the H4 chart redrawn with the deterministic bound (`H4_limita_determinista.png`).

## 2026-11-29 · The pilot in the documents, limits L1 and L2
- The card and the rationale (1 page each, PDFs rebuilt) mention the pilot: Bulgaria 53.4, Poland 76.5 (preliminary). Text shortened to stay on one page; fingerprints updated in `data/provenance.json`.
- The slide “Any country, any year” (RO and EN): the pilot card. The jury page and the page footers: links to the pilot and to the validation lab.
- L1: bounds for temporarily inaccessible elements (Romania 48.7–51.0; the score stays 49.8). L2: the “protected” code in the engine (it does not change Romania). `audit.html` 25/25.

## 2026-11-28 (evening) · International pilot and the H1 figure
- Pilot on Bulgaria and Poland with the unchanged codebook (`analysis/pilot/pilot_tari.json`, `pilot.html`, `PILOT_INTERNATIONAL.md`): 53.4 and 76.5 (Romania 49.8). Coding **AI-assisted, preliminary**, to be checked by a person. 57 official files downloaded, with SHA-256 in `manifest_dovezi.csv`; the Eurostat and UNHCR references in `analysis/pilot/input/`.
- Template for a new country: `ONBOARDING_NEW_COUNTRY.md`.
- `audit.html`: 2 new tests for the pilot (23/23).
- The “trust” slide (RO and EN): the 3-month table replaced by the chart of the 22 months IGI vs Eurostat (total and Ukrainians), generated by `scripts/build_fig_h1.py`. The speaker notes now say “July and August 2026”.
- The scoring matrix, the register, the jury questions and the README updated.

## 2026-11-28 (afternoon) · Final stage: human validation and defence
- Human Validation Lab (`validare/`, `run_annotation.sh`, `HUMAN_TASKS_START_HERE.md`): tasks A–G, two blind annotators, locked answers, adjudication, local saving; a locked sample (seed 20261128, split by document).
- `calculeaza_validare.py`: Cohen's kappa (also weighted), Krippendorff's alpha, Gwet's AC1, bootstrap by document; checked against scikit-learn.
- `audit.html`: 6 hypothetical systems (21/21 tests).
- New documents: `CODEBOOK.md`, `FINAL_SCORING_MATRIX.md` (+ JSON), `JURY_DEFENCE.md` (52 questions), `POINT_LOSS_REGISTER.md` (with simulated adversarial reviews and an institutional plan), `REPRODUCIBILITY_REPORT.md`.
- The results did not change: the score stays 49.8.

## 2026-11-28 (night) · A second inspection of the UNHCR links
- The same “recorded” series for BG, CZ, HU, PL, SK (audit A12): jumps > 20% in one month in 5 of 6 countries.
- Extracts with source, page and SHA-256: “Transitioning from temporary protection” (Romania: 80,504 of 183,516 would stay, 44%, a scenario) and “Lives on hold #7” (Romania: 46% / 29% / 9% / 17%). Used in proposal 2, the methodology, the documents, the register and the assistant (a new question on intentions).
- The UNHCR portal series “Refugees from Ukraine recorded in Romania” (JSON) archived and compared with Eurostat (audit A11): an unflagged break in July 2024 (AUD-34).
- The SEIS 2025 dashboard (Romania) read page by page: employment, disability (Washington Group), children's education, information channels (Telegram 67%, official websites 12%).
- Added to the source register, the methodology, proposal 8, the RO/EN documents and the assistant (a new question on SEIS).

## 2026-11-28 (evening) · The simulator reaches 100
- Two new interventions in the engine (publication only): 13. first-instance decisions as open data (closes D2: 83.3 → 100); 14. reconciling the annual asylum totals with Eurostat (closes D6: 96.2 → 100). All 14 give 100; the first 12 stay at 97.1.
- The plan phases (variant A, the publication steps in phase 1): 49.8 → 88.8 → 97.1 → 100. Proposal 2 (+16.7, with the decisions) and proposal 3 (+11.8, with the reconciliation).
- The simulator in the Lab shows which component is still missing to reach 100 and which interventions reach it.
- Updated: policies, assistant, jury, README, the RO/EN presentation, the RO/EN documents, the card (1, 1b), the analyses, 4_REPLICATION, reproducere.html, audit.js, tests/team4.test.cjs.

## 2026-11-28 · Scientific audit (see AUDIT_REPORT.md)

**Preserved first:** all outputs, notebooks, the evidence inventory and the deliverables as they were on 27.11.2026 are in `data/team4/_legacy/2026-11-27_inainte_de_audit/`.

### Execution
- Installed Python 3.12.10 and the pinned requirements; ran all 13 steps of `run_all.sh` on the archived snapshot (exit 0), twice, with identical results.
- Added `analysis/requirements-lock-py312-windows.txt` (exact environment).
- `run_all.sh`: UTF-8 mode, `bin/` or `Scripts/` venv layout, kernel registration, `python -m nbconvert`, new audit step.

### Regenerated from scripts (values changed)
- `analysis/out/results.json`: `sensitivity` now holds the capped run (49.8, [39.7; 58.9], P(high) 0.501); the older manual block `sensitivity_capped_odin` is kept with a note.
- `analysis/statistica/rezultate.json` and figures: H7 with the capped D3 (P 0.506; D2 ρ −0.585; D3 ρ 0.382).
- `analiza.html`, `analysis/app/index.html`, `notebooks/IncNav_Dissemination_Romania.{ipynb,html}`: rebuilt; only corrected values and floating-point noise differ.
- `data/provenance.json`: 53 regenerated files re-fingerprinted; previous hashes kept in `sha256_inainte_de_audit`.

### Code changes (original logic kept)
- `analysis/nlp.py`: automatic redaction of any topic made of personal names (hashed list `analysis/input/redactare_termeni_sha256.txt`).
- `analysis/build_notebook.py`: rounding bound ±24; “stock-to-cumulative-grants ratio”; H2 wording.
- `analysis/app/template.html`: p_Holm values, temporary H1 exception, ±24.
- `scripts/build_analysis.py`: H7 narrative.
- `reproducere.html`: the “without cap” check reads `sensitivity.d3_cap_odin`; 11/11 checks pass.

### New
- `analysis/audit_v2.py` (A1–A10): change-point models for H1; joint test, HAC and diagnostics for H2; batch bootstrap for H3; synthetic privacy–utility experiment; uncertainty decomposition; Kitagawa decomposition; Little's-law check; ML sensitivity; NMF stability; Python–JS consistency.
- `audit.html` + `analysis/audit/audit.js` + `scripts/run_audit.sh`: browser audit with 15 property tests, H1 monthly table, D3 variants, exact Shapley values, Pareto frontier (hypothetical effort), synthetic error-injection benchmark.
- `analysis/audit/verifica_surse.py`, `compara_reproducere.py`, `actualizeaza_provenance.py`.
- Reports: AUDIT_REPORT, TEST_EXECUTION_REPORT, OUTSTANDING_VALIDATION, FINAL_REVIEW, AUDIT_TASKS.

### Text corrections
- H1: one-sided p labelled; p_Holm 3.0·10⁻⁴; temporary exception (Jul–Aug 2026) instead of a permanent switch; post-hoc status.
- H2: joint test, HAC; “≈419 exits a month” replaced by the net difference; beta-binomial for “never falls”; “retention” renamed.
- H3: p_Holm 0.077 (was 0.051); batch-level test; non-significance not read as equality.
- H4: deterministic bound ±24 (was ±30); z-test kept as historical.
- H5: descriptive; binomial against 0 labelled uninformative.
- H7: capped results; D3 no longer dominant.
- E5: composition explains about 78% of the rise in the crude recognition rate, not all of it.
- Eurostat metadata does state rounding to 5; “6 core statistics” are an operational selection, not an official EGRISS list; GSBPM is a frame, not a one-to-one map; 13 (not 11) coherence checks; NLP validation limits.

## 2026-11-27 · Indicators regrouped
- D1–D7 grouped into 3 indicators (I1 D1+D7, I2 D2+D5+D6, I3 D3+D4); score unchanged at 49.8; C1–C5 presented as one diagnostic (channel + language).
- ANOFM updated to the 31.10.2026 report; map layer “Contracte de muncă (Guvern)” (“Employment contracts (Government)”) for all 42 counties.

## 2026-11-26 · ODIN cap
- D3 capped at D1 (ODIN rule): score 54.6 → 49.8.
