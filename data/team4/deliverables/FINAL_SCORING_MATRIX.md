# Final scoring compliance matrix

Official scoring sheet: *UNHCR Datathon 2026 – Counted in* (2 pages). The sheet gives weights per criterion only (25 / 35 / 20 / 20, bonus up to +5); it does **not** weight the individual questions, so none are invented here. Machine-readable version: `FINAL_SCORING_MATRIX.json`.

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
| 2.1 | Are definitions, numerator/denominator or coding rules explicit? | `CODEBOOK.md` §2 (definition, numerator, denominator, applicability, period, coding rule, formula, worked Romania example for each component); `recodare/` blank sheet | two-coder test not done | Human Validation Lab, task E | ◐ 👤 |
| 2.2 | Are innovative data approaches and alternative open data sources explored and critically assessed? | `metodologie.html#surse-alternative` (UNHCR TPD dashboard, SEIS 2025, portal series for 6 countries, DGASPC, Government report, ANOFM, MEC); NLP coherence audit; scope detection; automated 31-country screening | NLP validation pending | Lab tasks A–D | ◐ 👤 |
| 2.3 | Are classifications and scoring rules justified? | `CODEBOOK.md` §3: every threshold classified (standard / convention / operational / judgement), none presented as calibrated; consequences reported (A5, D3 variants, Dirichlet α) | categories 25/50/75 are conventions; Romania is on the threshold | say so (already in deck and card) | ✅ |
| 2.4 | Are EGRISS recommendations (e.g. IRRS/ISRS) and other relevant statistical standards applied appropriately? | IRRS concepts for S1–S5; IROSS §338–339 (p. 108); “operational selection, not an official list”; ODIN cap verified (SDG 17.18.1 metadata p. 2, 4) | IRIS (IDPs) only as “not applicable” | none | ✅ |
| 2.5 | Are data gaps, missing evidence, and uncertainty acknowledged and handled transparently? | “nepublicat” ≠ 0 everywhere; Monte Carlo + analytical moments; `AUDIT_REPORT.md` (34 issues); `OUTSTANDING_VALIDATION.md` | unknown evidence scored 0 after retry (bounds not implemented) | documented as L1 in the codebook | ◐ |
| 2.6 | Are protection/confidentiality issues recognized? | do-no-harm flag (81% of non-zero cells in the IGI asylum sheet are 1–4 persons, Wilson CI 67–90%); synthetic privacy–utility experiment (A4); names redacted automatically in NLP; personal-name image withheld; Lab task G | no “protected” code for justified suppression | codebook L2 | ◐ |
| 2.7 | Does the team avoid claims that exceed the evidence? | `AUDIT_REPORT.md`: over-strong wordings withdrawn (H2 “exits”, H2a, H3b, H1 permanent switch, E5, “no warning”, “official EGRISS list”); `FINAL_REVIEW.md` evidence hierarchy | NLP and Data Use validation not human | Lab | ◐ 👤 |

## 3. Reproducibility and scalability (20%)

| # | Official question | Evidence (verified) | Remaining weakness | Action | Status |
|---|---|---|---|---|---|
| 3.1 | Is appropriate evidence available? | 333-record evidence inventory; `cod/registru_surse.md` (figure by figure, with URLs); archived snapshot (private release, 450 files, SHA-256 manifest); `data/provenance.json` | public redistribution limited (third-party PDFs) | documented | ✅ |
| 3.2 | Can the approach reasonably be applied in other countries? | codebook applied unchanged to **Bulgaria and Poland** (`PILOT_INTERNATIONAL.md`, `pilot.html`: 53.4 and 76.5 vs Romania 49.8); onboarding template `ONBOARDING_NEW_COUNTRY.md`; 31-country automated channel; UNHCR series for 6 countries | pilot coding is AI-assisted and not yet human-checked | human check of the pilot cells | ◐ 👤 |
| 3.3 | Is documentation/code/steps sufficient for another analyst to reproduce the result? | fresh clone + release asset + `run_all.sh` → exit 0, identical outputs (28.11.2026); `REPRODUCIBILITY_REPORT.md`; `reproducere.html` 11/11; `audit.html` 23/23 | Linux and Python 3.9 not tested | — | ✅ |

## 4. Clarity and presentation (20%)

| # | Official question | Evidence (verified) | Remaining weakness | Action | Status |
|---|---|---|---|---|---|
| 4.1 | Is the work communicated clearly and convincingly within the time available? | 15-minute deck RO/EN (17 slides with timings and speaker notes, `deck/REPETITIE.md`); 3 indicators + 1 diagnostic; one-page card (PDF, 1 page) | not rehearsed with a timer | rehearsal | ☐ 👤 |
| 4.2 | Is the narrative of the presentation clear, and are the visuals effective? | central case (undocumented scope, temporary Jul–Aug 2026); map; channel bars; phases 49.8 → 88.8 → 97.1 → 100 | done: 22-month IGI vs Eurostat chart on the “trust” slide (RO and EN), built by `scripts/build_fig_h1.py` | — | ✅ |

## 5. Bonus (max +5): methodological extension to additional dimensions

| Official element | Evidence (verified) | Remaining weakness | Status |
|---|---|---|---|
| which dimension(s) and why | `5_BONUS_EXTENSION.md`: Data Use (piloted), Meaningful Participation, Data Production, plus short Governance and Financing readouts | — | ✅ |
| data sources, incl. alternative/open | sources mapped per dimension; UNHCR SEIS, RLO factsheet, PSNA, AMIF documents | — | ✅ |
| how the methodology applies or adapts | same basket and coding logic per dimension | Data Use human validation pending | ◐ 👤 |
| why appropriate; assumptions, limitations | limits stated per dimension (citizenship ≠ status; consultation ≠ influence) | — | ✅ |

## Conservative assessment (team judgement, not an official score)

These are our own cautious estimates of how a demanding judge might score the project. They are not predictions and the organisers' scoring may differ.

| Criterion | Before the audit (27.11) | Now (28.11) | What would raise it further |
|---|---|---|---|
| Conceptual validity (25) | 18–21 | 20–23 | expert review of S1–S7; one line on the D1/Production boundary in the pitch |
| Methodological robustness (35) | 24–28 | 27–31 | two independent human codings (task E) and NLP validation |
| Reproducibility and scalability (20) | 14–16 | 17–19 | human check of the Bulgaria and Poland pilot codings |
| Clarity and presentation (20) | 14–17 | 15–18 | timed rehearsal (the H1 figure is now in the deck) |
| Bonus (5) | 3–4 | 3–4 | human-validated Data Use indicator |
