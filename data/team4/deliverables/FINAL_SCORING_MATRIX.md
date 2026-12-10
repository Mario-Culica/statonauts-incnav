# Final scoring compliance matrix

Official scoring sheet: *UNHCR Datathon 2026 – Counted in* (2 pages). The sheet gives weights per criterion only (25 / 35 / 20 / 20, bonus up to +5); it does **not** weight the individual questions, so none are invented here. Machine-readable version: `FINAL_SCORING_MATRIX.json`.

**Result:** Romania **47.2** (90% interval 31.3–67.6), Bulgaria 55.0, Poland 74.1; values from `analysis/v2/rezultate_v2.json`. The per-sub-criterion state is also in `JURY_GUIDE_SCORING_MAP.md` §5.

**How evidence was checked:** each “evidence” entry was opened and verified in the repository on 28.11.2026 (file exists, value matches the regenerated outputs, page or test runs). A claim in a document was not accepted as evidence on its own.

Status: ✅ met with direct evidence · ◐ met with stated limitations · ☐ open · 👤 needs human input.

## 1. Conceptual validity and coherence (25%)

| # | Official question | What judges look for | Evidence (verified) | Remaining weakness / risk of losing points | Action | Status |
|---|---|---|---|---|---|---|
| 1.1 | Do the indicators measure what they are intended to measure, namely the inclusion of forcibly displaced and stateless persons in the chosen dimension? | indicators tied to these populations, not generic open-data quality | `CODEBOOK.md` §1 (S1–S7 with EGRISS concepts; citizenship never used as status); §4 mapping to the Background paper definition (p. 2: timely, accessible, documented, disaggregated, confidentiality-protected); scenario tests in `pages/audit.html` (6/6); agreement with general open-data indices (`3_FULL_ANALYSIS_EN.md` §9.5: I1 orders PL > RO > BG exactly as ODIN, Open Data Maturity 2025 and SPI pillar 2; the overall score differs only where it measures refugee-specific dissemination); sensitivity to change (§9.6: Romania in Nov 2024 vs Nov 2026, each component move traced to a dated change in the sources); D7 checked against navigation (§9.7: clicks from each authority's home page to the statistics page and to the 2025 figures) | content validity only; no external expert has reviewed the S1–S7 selection | expert review (mentor) | ◐ 👤 |
| 1.2 | Are the indicators clearly distinguished from the other IncNav dimensions, without overlap or duplication? | explicit boundary with Production, Use, Participation | `CODEBOOK.md` §5 decision tree with Romania examples and the double-counting rule; `5_BONUS_EXTENSION.md` | D1 still penalises statistics not published (S3); for Romania S3 is produced (sent to Eurostat), so the penalty is justified, but this must be said in the pitch | add one line to the rationale | ◐ |

## 2. Methodological robustness and limitations (35%)

| # | Official question | Evidence (verified) | Remaining weakness | Action | Status |
|---|---|---|---|---|---|
| 2.1 | Are definitions, numerator/denominator or coding rules explicit? | `CODEBOOK.md` §0 (rules) and §2 (worked Romania example, component by component); blank sheets `analysis/v2/coding_sheet_v2_blank.csv` and `recodare/` | two blind coders done and every disagreement adjudicated at source (8–9 Dec 2026); agreement only moderate (κ 0.65 D1–D7, 0.50 per statistic, 0.49 pilot) and the coders are team members | an outside coder | ◐ 👤 |
| 2.2 | Are innovative data approaches and alternative open data sources explored and critically assessed? | `pages/metodologie.html#surse-alternative` (UNHCR TPD dashboard, SEIS 2025, UNHCR Microdata Library: 16 licensed survey datasets on Romania, none national, portal series for 6 countries, DGASPC, Government report, ANOFM, MEC); NLP coherence audit; scope detection; automated 31-country screening | NLP validation pending | Lab tasks A–D | ◐ 👤 |
| 2.3 | Are classifications and scoring rules justified? | `CODEBOOK.md` §3: every threshold classified (standard / convention / operational / judgement), none presented as calibrated; consequences reported (A5, D3 variants, Dirichlet α); anchor profiles show what each band separates (`METHODOLOGY_AUDIT_V2.md` §9.2) | categories 25/50/75 are conventions; Romania “low”, P(≥ 50) = 0.38 | say so (already in deck and card) | ✅ |
| 2.4 | Are EGRISS recommendations (e.g. IRRS/ISRS) and other relevant statistical standards applied appropriately? | IRRS concepts for S1–S5; IROSS §338–339 (p. 108); “operational selection, not an official list”; ODIN hierarchical rule (unpublished = 0 on every property); required periodicities (Reg. 862/2007, 2020/851) for the lag thresholds | IRIS (IDPs): S7 rule, not applicable to Romania, Bulgaria or Poland | none | ✅ |
| 2.5 | Are data gaps, missing evidence, and uncertainty acknowledged and handled transparently? | “nepublicat” ≠ 0 everywhere; Monte Carlo 31.3–67.6 and Sobol indices; `AUDIT_REPORT.md` (34 issues); `OUTSTANDING_VALIDATION.md` | unknown = 0.5, bounds 42.1–55.4 (six unknowns (licence of S1 and S6, release lag of S2 and S6, coverage of S1 and S2)) | — | ✅ |
| 2.6 | Are protection/confidentiality issues recognized? | do-no-harm flag (81% of non-zero cells in the IGI asylum sheet are 1–4 persons, Wilson CI 67–90%); synthetic privacy–utility experiment (A4); names redacted automatically in NLP; personal-name image withheld; Lab task G | “protected” code implemented (codebook L2); no Romanian code affected | — | ✅ |
| 2.7 | Does the team avoid claims that exceed the evidence? | `AUDIT_REPORT.md`: over-strong wordings withdrawn (H2 “exits”, H2a, H3b, H1 permanent switch, E5, “no warning”, “official EGRISS list”); `FINAL_REVIEW.md` evidence hierarchy | NLP and Data Use validation not human | Lab | ◐ 👤 |

## 3. Reproducibility and scalability (20%)

| # | Official question | Evidence (verified) | Remaining weakness | Action | Status |
|---|---|---|---|---|---|
| 3.1 | Is appropriate evidence available? | 333-record evidence inventory; `cod/registru_surse.md` (figure by figure, with URLs); archived snapshot (private release, 450 files, SHA-256 manifest); `data/provenance.json` | public redistribution limited (third-party PDFs) | documented | ✅ |
| 3.2 | Can the approach reasonably be applied in other countries? | codebook applied unchanged to **Bulgaria and Poland** (`PILOT_INTERNATIONAL.md` §3b, `pages/pilot.html`: 55.0 and 74.1 vs Romania 47.2); onboarding template `ONBOARDING_NEW_COUNTRY.md`; 31-country automated channel; UNHCR series for 6 countries; what changes outside the EU, component by component (`4_REPLICATION.md` §E) | pilot coding is AI-assisted, then coded blind by two people (κ 0.49) and adjudicated at source on 8–9 Dec 2026 | an outside coder for the pilot cells | ◐ 👤 |
| 3.3 | Is documentation/code/steps sufficient for another analyst to reproduce the result? | fresh clone + release asset + `run_all.sh` → exit 0, identical outputs (28.11.2026); `REPRODUCIBILITY_REPORT.md`; `pages/reproducere.html` 4/4; `pages/audit.html` 3/3; CI on Linux (Python 3.9 and 3.12, Node, Chromium) at every push | macOS only partly tested | — | ✅ |

## 4. Clarity and presentation (20%)

| # | Official question | Evidence (verified) | Remaining weakness | Action | Status |
|---|---|---|---|---|---|
| 4.1 | Is the work communicated clearly and convincingly within the time available? | 10-minute pitch in English (`deck/pitch-10min/`, 22 slides timed to 8:10 with the live demo, speaker notes, English script `SPEECH_EN.md` and a Romanian speaking guide `CUM_SA_VORBESTI.md`); 3 indicators + 1 diagnostic; one-page card (PDF, 1 page) | not rehearsed with a timer | rehearsal | ☐ 👤 |
| 4.2 | Is the narrative of the presentation clear, and are the visuals effective? | central case (undocumented scope, temporary Jul–Aug 2026); map; channel bars; policy path 47.2 → 84.6 (12) → 92.9 (14) → 100 (18) | done: 22-month IGI vs Eurostat chart on slide 12 of the 10-minute pitch, drawn from `deck/pitch-10min/data.js` (generated from the result files) | — | ✅ |

## 5. Bonus (max +5): methodological extension to additional dimensions

| Official element | Evidence (verified) | Remaining weakness | Status |
|---|---|---|---|
| which dimension(s) and why | `5_BONUS_EXTENSION.md`: Data Use (piloted), Meaningful Participation, Data Production, plus short Governance and Financing readouts | — | ✅ |
| data sources, incl. alternative/open | sources mapped per dimension; UNHCR SEIS, RLO factsheet, PSNA, AMIF documents | — | ✅ |
| how the methodology applies or adapts | same basket and coding logic per dimension | Data Use checked by two professors on a fresh sample (task A): no false detections, low recall, so lower bounds | ◐ 👤 |
| why appropriate; assumptions, limitations | limits stated per dimension (citizenship ≠ status; consultation ≠ influence) | — | ✅ |

## Changes after the review of 29.11.2026

| Review item | What was done | Where | Status |
|---|---|---|---|
| 1–3 fresh samples, D1–D7 coding validation, BG/PL verification | Lab: task E covers all 42 D1–D7 codes; new task P (50 items, BG and PL, archived evidence); A no longer overlaps the earlier NLP check; “essential” workload set as default | `validare/`, `docs/echipa/HUMAN_TASKS_START_HERE.md` | ✅ tasks E, V, P coded blind by two people and adjudicated at source, 8–9 Dec 2026 |
| 4 D3* per statistic | computed, reported as robustness | `analysis/robustete/` | ✅ |
| 5 D4 statistic × breakdown | Romania matrix from archived files; one discrepancy (county breakdown for stateless persons) sent to human check | same | ◐ |
| 6 D2 split | machine-readable vs complete | same | ✅ |
| 7 D6 coverage and benchmark | coverage per country; common 3-check benchmark | same | ✅ |
| 8 D7 institution-neutral | computed for 3 countries | same | ✅ |
| 9 weights and aggregation | effective weights stated as normative; 5 rules compared; Poland first under all, Romania and Bulgaria swap | same | ✅ |
| 10–11 inconsistencies and over-claims | p_Holm 0.0003; H1 post-hoc; equal-width cut-offs; D3 change separated from grouping; Python 3.12.10; seasonality, rounding-warning and sex/age wording limited; SPI shows no validity either way; language universe explained; new production vs existing data; single MC upper value 58.8 | card, rationale, analysis, replication, app, notebook | ✅ |
| 12 bonus formulas | Data Use, Data Production, Participation formulas with eligibility and coding examples | `5_BONUS_EXTENSION.md` §6 | ◐ (Participation not computed) |
| 13 jury access | repository to be made public by the team at the end | — | 👤 |
| 15 hard questions | questions 53–57 (confidentiality, UNHCR sources, open-data indices, change over time, findability) | `JURY_DEFENCE.md` §F | ✅ |
| Round 2: D6 stateless check | concept difference stated; asylum-only benchmark added, same order | `VARIANTE_RECENZENT.md` | ✅ |
| Round 2: SPI wording | all categorical “does not predict” statements removed (card, rationale, analysis, full docs, Methodology page) | — | ✅ |
| Round 2: NLP recall | lab task R, 30 whole pages sampled independently of the extractor; recall in `calculeaza_validare.py` | `validare/` | 👤 coding pending |
| Round 2: D2 licence | D2c licence check per structured statistic (Romania), country-level for BG and PL | `VARIANTE_RECENZENT.md` | ◐ INS licence not verified |

## Final grid check

See `JURY_GUIDE_SCORING_MAP.md` §5 : each official sub-criterion with the concrete reason we could still lose points, the evidence and the remedy. Largest single risk: agreement between the two blind human coders is only moderate; all 82 disagreements were adjudicated on 8 Dec 2026. Agreement is measured: κ 0.65 on D1–D7, 0.50 on the per-statistic checks (task V), 0.49 on the pilot codes (task P).
