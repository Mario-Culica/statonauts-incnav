# Final scoring compliance matrix

Official scoring sheet: *UNHCR Datathon 2026 – Counted in* (2 pages). The sheet gives weights per criterion only (25 / 35 / 20 / 20, bonus up to +5); it does **not** weight the individual questions, so none are invented here. Machine-readable version: `FINAL_SCORING_MATRIX.json`.

**Current method:** v2.2 (1 Dec 2026), Romania **35.5** (90% interval 19.2–51.4), Bulgaria 43.0, Poland 68.3; values from `analysis/v2/rezultate_v2.json`. Score statements below were updated to v2.2 on 1 Dec 2026; v1 figures (Romania 49.8) are labelled as the baseline. The per-sub-criterion state for v2.2 is also in `JURY_GUIDE_SCORING_MAP.md` §5.

**How evidence was checked:** each “evidence” entry was opened and verified in the repository on 28.11.2026 (file exists, value matches the regenerated outputs, page or test runs). A claim in a document was not accepted as evidence on its own.

Status: ✅ met with direct evidence · ◐ met with stated limitations · ☐ open · 👤 needs human input.

## 1. Conceptual validity and coherence (25%)

| # | Official question | What judges look for | Evidence (verified) | Remaining weakness / risk of losing points | Action | Status |
|---|---|---|---|---|---|---|
| 1.1 | Do the indicators measure what they are intended to measure, namely the inclusion of forcibly displaced and stateless persons in the chosen dimension? | indicators tied to these populations, not generic open-data quality | `CODEBOOK.md` §1 (S1–S7 with EGRISS concepts; citizenship never used as status); §4 mapping to the Background paper definition (p. 2: timely, accessible, documented, disaggregated, confidentiality-protected); scenario tests in `audit.html` (6/6) | content validity only; no external expert has reviewed the S1–S7 selection | expert review (mentor) | ◐ 👤 |
| 1.2 | Are the indicators clearly distinguished from the other IncNav dimensions, without overlap or duplication? | explicit boundary with Production, Use, Participation | `CODEBOOK.md` §5 decision tree with Romania examples and the double-counting rule; `5_BONUS_EXTENSION.md` | D1 still penalises statistics not produced (S3, S4); for Romania they are produced (sent to Eurostat), so the penalty is justified, but this must be said in the pitch | add one line to the rationale | ◐ |

## 2. Methodological robustness and limitations (35%)

| # | Official question | Evidence (verified) | Remaining weakness | Action | Status |
|---|---|---|---|---|---|
| 2.1 | Are definitions, numerator/denominator or coding rules explicit? | `CODEBOOK.md` §0 (v2.2 rules) and §2b (v2.2 worked Romania example, component by component); §2 (v1 baseline specification); blank sheets `analysis/v2/coding_sheet_v2_blank.csv` and `recodare/` | two-coder test not done | Human Validation Lab, task E | ◐ 👤 |
| 2.2 | Are innovative data approaches and alternative open data sources explored and critically assessed? | `metodologie.html#surse-alternative` (UNHCR TPD dashboard, SEIS 2025, portal series for 6 countries, DGASPC, Government report, ANOFM, MEC); NLP coherence audit; scope detection; automated 31-country screening | NLP validation pending | Lab tasks A–D | ◐ 👤 |
| 2.3 | Are classifications and scoring rules justified? | `CODEBOOK.md` §3: every threshold classified (standard / convention / operational / judgement), none presented as calibrated; consequences reported (A5, D3 variants, Dirichlet α) | categories 25/50/75 are conventions; v2.2: Romania “low”, P(≥ 50) = 0.07 (v1 sat on the threshold) | say so (already in deck and card) | ✅ |
| 2.4 | Are EGRISS recommendations (e.g. IRRS/ISRS) and other relevant statistical standards applied appropriately? | IRRS concepts for S1–S5; IROSS §338–339 (p. 108); “operational selection, not an official list”; ODIN hierarchical rule (unpublished = 0 on every property); required periodicities (Reg. 862/2007, 2020/851) for the v2.2 lag thresholds | IRIS (IDPs): S7 rule in v2.2, not applicable to Romania, Bulgaria or Poland | none | ✅ |
| 2.5 | Are data gaps, missing evidence, and uncertainty acknowledged and handled transparently? | “nepublicat” ≠ 0 everywhere; v2.2 Monte Carlo 19.2–51.4 and Sobol indices; `AUDIT_REPORT.md` (34 issues); `OUTSTANDING_VALIDATION.md` | v2.2: unknown = 0.5, bounds 35.1–36.0 (one unknown: S6 licence); v1 bounds were 48.7–51.0 | — | ✅ |
| 2.6 | Are protection/confidentiality issues recognized? | do-no-harm flag (81% of non-zero cells in the IGI asylum sheet are 1–4 persons, Wilson CI 67–90%); synthetic privacy–utility experiment (A4); names redacted automatically in NLP; personal-name image withheld; Lab task G | “protected” code implemented (codebook L2); no Romanian code affected | — | ✅ |
| 2.7 | Does the team avoid claims that exceed the evidence? | `AUDIT_REPORT.md`: over-strong wordings withdrawn (H2 “exits”, H2a, H3b, H1 permanent switch, E5, “no warning”, “official EGRISS list”); `FINAL_REVIEW.md` evidence hierarchy | NLP and Data Use validation not human | Lab | ◐ 👤 |

## 3. Reproducibility and scalability (20%)

| # | Official question | Evidence (verified) | Remaining weakness | Action | Status |
|---|---|---|---|---|---|
| 3.1 | Is appropriate evidence available? | 333-record evidence inventory; `cod/registru_surse.md` (figure by figure, with URLs); archived snapshot (private release, 450 files, SHA-256 manifest); `data/provenance.json` | public redistribution limited (third-party PDFs) | documented | ✅ |
| 3.2 | Can the approach reasonably be applied in other countries? | codebook applied unchanged to **Bulgaria and Poland** (`PILOT_INTERNATIONAL.md` §3b, `pilot.html`: v2.2 43.0 and 68.3 vs Romania 35.5; v1 baseline 53.4 and 76.5 vs 49.8); onboarding template `ONBOARDING_NEW_COUNTRY.md`; 31-country automated channel; UNHCR series for 6 countries | pilot coding is AI-assisted and not yet human-checked | human check of the pilot cells | ◐ 👤 |
| 3.3 | Is documentation/code/steps sufficient for another analyst to reproduce the result? | fresh clone + release asset + `run_all.sh` → exit 0, identical outputs (28.11.2026); `REPRODUCIBILITY_REPORT.md`; `reproducere.html` 11/11; `audit.html` 25/25 | Linux and Python 3.9 not tested | — | ✅ |

## 4. Clarity and presentation (20%)

| # | Official question | Evidence (verified) | Remaining weakness | Action | Status |
|---|---|---|---|---|---|
| 4.1 | Is the work communicated clearly and convincingly within the time available? | 15-minute deck RO/EN (17 slides with timings and speaker notes, `deck/REHEARSAL_EN.md`); 3 indicators + 1 diagnostic; one-page card (PDF, 1 page) | not rehearsed with a timer | rehearsal | ☐ 👤 |
| 4.2 | Is the narrative of the presentation clear, and are the visuals effective? | central case (undocumented scope, temporary Jul–Aug 2026); map; channel bars; v2.2 policy path 35.5 → 86.3 (12) → 92.7 (14) → 100 (18) | done: 22-month IGI vs Eurostat chart on the “trust” slide (RO and EN), built by `scripts/build_fig_h1.py` | — | ✅ |

## 5. Bonus (max +5): methodological extension to additional dimensions

| Official element | Evidence (verified) | Remaining weakness | Status |
|---|---|---|---|
| which dimension(s) and why | `5_BONUS_EXTENSION.md`: Data Use (piloted), Meaningful Participation, Data Production, plus short Governance and Financing readouts | — | ✅ |
| data sources, incl. alternative/open | sources mapped per dimension; UNHCR SEIS, RLO factsheet, PSNA, AMIF documents | — | ✅ |
| how the methodology applies or adapts | same basket and coding logic per dimension | Data Use human validation pending | ◐ 👤 |
| why appropriate; assumptions, limitations | limits stated per dimension (citizenship ≠ status; consultation ≠ influence) | — | ✅ |

## Changes after the review of 29.11.2026

| Review item | What was done | Where | Status |
|---|---|---|---|
| 1–3 fresh samples, D1–D7 coding validation, BG/PL verification | Lab: task E covers all 42 D1–D7 codes; new task P (50 items, BG and PL, archived evidence); A no longer overlaps the earlier NLP check; “essential” workload set as default | `validare/`, `HUMAN_TASKS_START_HERE.md` | 👤 coding pending |
| 4 D3* per statistic | computed, reported as robustness | `analysis/robustete/` | ✅ |
| 5 D4 statistic × breakdown | Romania matrix from archived files; one discrepancy (county breakdown for stateless persons) sent to human check | same | ◐ |
| 6 D2 split | machine-readable vs complete | same | ✅ |
| 7 D6 coverage and benchmark | coverage per country; common 3-check benchmark | same | ✅ |
| 8 D7 institution-neutral | computed for 3 countries | same | ✅ |
| 9 weights and aggregation | effective weights stated as normative; 5 rules compared, same order | same | ✅ |
| 10–11 inconsistencies and over-claims | p_Holm 0.0003; H1 post-hoc; equal-width cut-offs; D3 change separated from grouping; Python 3.12.10; seasonality, rounding-warning and sex/age wording limited; SPI shows no validity either way; language universe explained; new production vs existing data; single MC upper value 58.8 | card, rationale, analysis, replication, app, notebook | ✅ |
| 12 bonus formulas | Data Use, Data Production, Participation formulas with eligibility and coding examples | `5_BONUS_EXTENSION.md` §6 | ◐ (Participation not computed) |
| 13 jury access | repository to be made public by the team at the end | — | 👤 |
| 15 hard questions | 12 new questions (53–64) | `JURY_DEFENCE.md` §G | ✅ |
| Round 2: D6 stateless check | concept difference stated; asylum-only benchmark added, same order | `VARIANTE_RECENZENT.md` | ✅ |
| Round 2: D3 optimistic | v1 headline stated as the optimistic end (45.1–49.8); superseded in v2 by per-statistic D3 (v2.2 D3 = 12.5) | analysis §6b-bis, jury 54 | ✅ |
| Round 2: SPI wording | all categorical “does not predict” statements removed (card, rationale, analysis, full docs, Methodology page) | — | ✅ |
| Round 2: NLP recall | lab task R, 30 whole pages sampled independently of the extractor; recall in `calculeaza_validare.py` | `validare/` | 👤 coding pending |
| Round 2: D2 licence | D2c licence check per structured statistic (Romania), country-level for BG and PL | `VARIANTE_RECENZENT.md` | ◐ INS licence not verified |

## Final grid check after methodology v2 (30 Nov 2026)

See `JURY_GUIDE_SCORING_MAP.md` §5 (updated for v2.2, 1 Dec 2026): each official sub-criterion with the concrete reason we could still lose points, the evidence and the remedy. Largest single risk: inter-coder reliability is not established. The v2 per-statistic codes are AI-extracted and must be checked in lab task V.

## Conservative assessment (team judgement, not an official score)

These are our own cautious estimates of how a demanding judge might score the project. They are not predictions and the organisers' scoring may differ.

| Criterion | Before the audit (27.11) | Now (28.11) | What would raise it further |
|---|---|---|---|
| Conceptual validity (25) | 18–21 | 20–23 | expert review of S1–S7; one line on the D1/Production boundary in the pitch |
| Methodological robustness (35) | 24–28 | 27–31 | two independent human codings (task E) and NLP validation |
| Reproducibility and scalability (20) | 14–16 | 17–19 | human check of the Bulgaria and Poland pilot codings |
| Clarity and presentation (20) | 14–17 | 15–18 | timed rehearsal (the H1 figure is now in the deck) |
| Bonus (5) | 3–4 | 3–4 | human-validated Data Use indicator |
