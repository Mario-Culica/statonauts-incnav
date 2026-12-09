# Guide for the jury: where each criterion is answered · Statonauts (Team 4)

UNHCR Datathon 2026 · Counted In · IncNav Data Dissemination · Romania pilot · 1 December 2026

This guide follows the official scoring sheet line by line. For each question it points to the evidence in the submission package and states the limitation openly.

All results are an **exploratory test of the indicators and the method**. They are not an official IncNav assessment, classification or ranking of any country.

**Headline.**
- **Romania:** 47.2 / 100, "low" (90% interval 31.3–67.6; P(≥ 50) = 0.38).
- **Three indicators:** I1 Availability and findability 77.5 · I2 Open, documented format 39.6 · I3 Timeliness and detail 24.4.
- **Methodology:** the score weights each release by the share of the population it covers: Romania's structured asylum sheet covers 38.5% of applicants, and the temporary-protection sheet counts permits, not the stock.
- **Finding:** the data exist and are transmitted to Eurostat, but at home they are released late, in fragments and with few breakdowns.

## 1. What the Task Outline asks us to submit

| Task Outline deliverable (section 3) | File in the repository | Notes |
|---|---|---|
| 1. Dimension card: one page with indicators, what they measure, methodology, data sources, scoring approach, key limitations | `data/team4/deliverables/1_DIMENSION_CARD.pdf` | one page; all six fields |
| 2. Methodological rationale (1 page): why appropriate, which frameworks and standards, which alternatives | `data/team4/deliverables/2_METHODOLOGICAL_RATIONALE.pdf` | one page; ODIN, SPI, GSBPM, EGRISS, PARIS21; 5 alternatives rejected |
| 3. Romania pilot: results, data availability, feasibility, limitations; tests the indicator and the method | `data/team4/deliverables/3_FULL_ANALYSIS_EN.pdf` (§0 results, §0b availability, feasibility and limitations) and `3b_STATISTICAL_ANALYSIS_EN.md` | full statistical annex: tests, audit, robustness |
| 4. Replication documentation: sources, definitions, coding rules, steps, code or coding sheets | `data/team4/deliverables/4_REPLICATION.pdf` and `CODEBOOK.md` | process chart of the six phases (Figure 1, also on `pages/reproducere.html`); guide, codebook, reproducibility report, coding sheets (blank and filled), methodology audit |
| 5. Pitch: 15 minutes on indicators, method, pilot, findings, limitations, use elsewhere | `deck/pitch-10min/` | 22 slides in English, timed to 8:10 with the live demo, with speaker notes; English script `SPEECH_EN.md`; Romanian speaking guide `CUM_SA_VORBESTI.md` |
| Bonus (optional): extension to other dimensions | `data/team4/deliverables/5_BONUS_EXTENSION.md` | Data Use piloted; 4 other dimensions read out; formulas for 3 Background-paper factors |

**Ground rules (Task Outline, section 4).**

| Rule | How it is met |
|---|---|
| Public data only | every source is public and logged in a 333-record evidence register with SHA-256 hashes |
| Reproducible | one script reruns everything (exit 0 from a fresh clone); an in-browser reproduction page runs 4 checks (scores and bounds, monotonicity, the coding sheet alone, file fingerprints) |
| Scoring and thresholds justified | codebook §0–3 and methodology audit §2 |
| EGRISS-consistent concepts | populations follow IRRS and IROSS; citizenship is never used as protection status |
| Do no harm | small-cell flag; justified suppression is not penalised; names redacted in text mining |
| Applicable across contexts | same rules applied to Bulgaria and Poland; onboarding protocol; non-EU limits stated |

## 2. The scoring sheet, question by question

### 1. Conceptual validity and coherence (25%)

| Official question | Where it is answered | Evidence | Limitation we state |
|---|---|---|---|
| Do the indicators measure what they are intended to measure, namely the inclusion of forcibly displaced and stateless persons in the chosen dimension? | card; methodology audit §7 (correspondence matrix); full analysis §9.5 (agreement with ODIN, Open Data Maturity and SPI) and §9.6 (the score detects change: Romania two years earlier) and §9.7 (findability tested by navigation in RO, BG, PL) | 6 core statistics on IRRS/IROSS populations, scored on national channels. Each Task Outline question maps to a component: *find, open format* → D1, D2, D7; *how often* → D3; *how far disaggregated* → D4. The Background paper's "documented" and "confidentiality-protected" map to D5 and the small-cell flag. | the 6-statistic selection is ours, not an official EGRISS list; no external expert has reviewed it |
| Are the indicators clearly distinguished from the other IncNav dimensions, without overlap or duplication? | rationale ("Boundaries"); codebook §5 (decision tree) | production capacity is excluded from D1. A statistic sent to Eurostat but not published nationally counts as a dissemination gap, reported as "produced, not published", not as Data Production. Use and participation are kept out of the score. | the "metadata correct" test (D5) is close to production quality; the boundary is argued, not tested |

### 2. Methodological robustness and limitations (35%)

| Official question | Where it is answered | Evidence | Limitation we state |
|---|---|---|---|
| Are definitions, numerator/denominator or coding rules explicit? | card (computation table); codebook §0; methodology audit §1–2; coding sheets | each component has a formula, a denominator (6 statistics, or 7 where IDPs exist; 6 fixed coherence slots), a population-coverage weight and an applicability rule. A taxonomy of 9 statuses separates not applicable, produced but not published, suppressed by rule, unknown and others. | every rule is linked to the test or adversarial scenario that justifies it |
| Are innovative data approaches and alternative open data sources explored and critically assessed? | pilot §4–6 (EDA, machine learning, text mining); methodology audit §6 (benchmark); methodology page in the app | the benchmark injects defects into real Eurostat series. Our rules: F1 0.98 with an external reference, 0.79 without, against 0.12–0.32 for availability-, volume- or timeliness-only checks. Alternative sources include the UNHCR dashboard, SEIS, the UNHCR Microdata Library (16 licensed survey datasets on Romania, none national), portal APIs, ANOFM, the Ministry of Education and DGASPC. | an independent test set (Bulgaria, Poland, 3 seeds, 3 noise levels, new scenarios; rules frozen): F1 0.98–0.99, false alarms 0–0.05 with the monthly rule chosen on the development set; both sets are built by us from real series |
| Are classifications and scoring rules justified? | methodology audit §2–3 and §5 | analytic proofs of boundedness, monotonicity, duplicate invariance, unknown bounds and manipulation resistance, with counterexamples where variants fail; 17 of 17 automated property tests pass, including an adversarial coverage scenario. The rejected conditional denominator breaks monotonicity on real data (Bulgaria 58.2 → 57.8). Poland stays first under every rule; Romania and Bulgaria swap places (Romania above under the arithmetic mean, below under the other three), consistent with their difference not being distinguishable. | the 25/50/75 categories and the periodicity-specific lag thresholds are conventions (Sobol: thresholds explain 0% of the variance) |
| Are EGRISS recommendations (e.g. IRRS/ISRS) and other relevant statistical standards applied appropriately? | codebook §4; rationale | IRRS and IROSS populations; stock, flow and cumulative distinguished; required periodicities (Reg. 862/2007, 2020/851) with periodicity-specific lag thresholds; IDPs (S7) added where they apply; ODIN openness elements; ESS coherence | "citizenship not applicable to temporary protection" is our judgement |
| Are data gaps, missing evidence, and uncertainty acknowledged and handled transparently? | card ("Limitations"); methodology audit §3–5, §10–11 | unknown ≠ 0 (midpoint 0.5 with bounds 42.1–55.4); Monte Carlo interval; paired country differences on common scenarios; Sobol: weights explain 75–81% of the variance for Romania and Poland (for Bulgaria the unknown codes explain 74%), the choice of statistics 2–6%; open items listed | **inter-coder reliability is only moderate** (κ 0.49–0.65; all disagreements adjudicated) |
| Are protection/confidentiality issues recognized? | codebook (do-no-harm flag); pilot (H5) | contextual risk flag (small cells × granularity × sensitive combinations × differencing). For Romania, 81% of non-zero cells in the asylum sheet are 1–4 persons, in a monthly table of citizenship × sex × age, so the flag is high. Justified suppression is not penalised (property test) | the threshold of 5 is a convention, not a universal standard; the flag is outside the score |
| Does the team avoid claims that exceed the evidence? | card ("AI use" field); audit report (withdrawn claims); pilot §8; methodology audit §10–11 | withdrawn claims are listed. Post-hoc tests are labelled as such. AI-assisted coding is always labelled. Bulgaria and Poland use the same human-checked, adjudicated codes. | the per-statistic codes are AI-assisted extractions, coded blind by two team members (κ 0.50) and adjudicated; no outside coder yet |

### 3. Reproducibility and scalability (20%)

| Official question | Where it is answered | Evidence | Limitation we state |
|---|---|---|---|
| Is appropriate evidence available? | evidence register; pilot §0b | every figure traces to a public source with URL, date, HTTP status and SHA-256; 93 project files are fingerprinted and checked in the browser | the licence and release lag of S6 in INS TEMPO are unverified |
| Can the approach reasonably be applied in other countries? | `07_Supporting/` (Bulgaria and Poland; onboarding); methodology audit §6 | the same rules give Bulgaria 55.0 and Poland 74.1. Paired differences: Poland is above both (P = 1.00); Bulgaria is ahead of Romania, but not firmly (Romania − Bulgaria −7.5, 90% interval −17.6 to 5.4; P = 0.16 that Romania is higher); about 2.5–4 hours per country for one coder; what can be automated is listed | pilots are AI-assisted, checked blind by two people and adjudicated; outside the EU the coherence check needs another external reference (UNHCR Refugee Data Finder) |
| Is documentation/code/steps sufficient for another analyst to reproduce the result? | `04_Replication/`; in-browser reproduction page | Python and browser engines give identical results (checked automatically); coding sheets; fresh-clone run tested | tested on Windows only; the code repository becomes public at submission |

### 4. Clarity and presentation (20%)

| Official question | Where it is answered | Evidence | Limitation we state |
|---|---|---|---|
| Is the work communicated clearly and convincingly within the time available? | `deck/pitch-10min/` with speaker notes | 22 slides timed to 8:10: one number, how we measure, where it goes, what we built, the way home | room for questions; to be rehearsed with a timer |
| Is the narrative of the presentation clear, and are the visuals effective? | slides; interactive application | one message per slide; the map, the 22-month IGI vs Eurostat chart, a simulator from 47.2 to 100 with 18 proposals, each naming who acts | — |

### Bonus (max +5): extension to additional dimensions

| What the sheet asks | Where |
|---|---|
| Which dimension(s) could be explored and why | `06_Bonus/` §1–5: Data Use (piloted), Meaningful Participation, Data Production, Governance and Standards, Data Financing |
| What data sources could be used, including alternative or open data sources | each section lists its sources (national strategies, the National AMIF Programme, the statistical programme, SEIS, the UNHCR participatory assessment and others) |
| How the methodology could be applied or adapted | same evidence register, coding scale and statistical toolkit; §6 gives formulas, denominators and coding rules for three Background-paper factors |
| Why the approach is appropriate: considerations, assumptions, limitations | "Key assumptions" and per-section limits; Data Use is illustrative until human coding; Participation is not computed (no records collected) |

## 3. Strengths and weaknesses, as we see them

**Strengths.**
- Each indicator is tied to a Task Outline question and a published standard.
- One defect is scored in one component only, and the score's properties are tested.
- The method detects problems that availability or timeliness checks miss: an undeclared subpopulation, a cumulative count shown as a stock, definition changes.
- Everything is public, fingerprinted and reproducible in the browser.

**Weaknesses.**
- Two-person coding agrees only moderately (κ 0.49–0.65); six Romanian codes stayed unknown after adjudication.
- The per-statistic codes and the Bulgaria and Poland pilots are AI-assisted, checked blind by two people and adjudicated.
- Weights and thresholds are normative.
- The method was revised three times in the last days, for documented reasons; all versions are kept and labelled.

## 4. Evidence still missing (and who can provide it)

| Missing | Why it matters | Who |
|---|---|---|
| Two independent human codings (lab tasks V, E, P, A) | reliability (criterion 2) | the team |
| Licence of the INS and GUS census tables | D2 for S6 (Romania, Poland) | anyone, from the INS and GUS websites |
| Timeliness of Polish S4 and S5 | D3 for Poland | anyone, from release dates |
| IGI confirmation of the scope of the asylum open-data sheet | confirms H1 institutionally | IGI |
| Expert review of the 6-statistic selection | conceptual validity (criterion 1) | an EGRISS or UNHCR statistician |

## 5. Adversarial self-evaluation per official sub-criterion

For each sub-criterion, the table gives:
- the most likely reason a juror would deduct points;
- our evidence;
- what would remove the doubt.

**We do not claim the maximum for any line.** Every line still has a named gap.

| Sub-criterion | Likely reason for a deduction | Evidence we have | What would remove it | Status |
|---|---|---|---|---|
| 1a · indicators measure inclusion | "6 statistics chosen by the team" | correspondence matrix; IRRS/IROSS populations; S7 rule | review by an EGRISS or UNHCR statistician | open (external) |
| 1a · indicators measure inclusion | "a file for Ukrainians only was scored as full availability" | coverage weight; adversarial test (2% coverage → 29.0) | — | fixed |
| 1b · distinct from other dimensions | "D5 correctness is production quality" | decision tree; produced-not-published status | external review | argued, not tested |
| 2a · explicit rules | "nested penalties double-count" | audit §2.1: hierarchical structure, defect-to-component table; the conditional alternative fails monotonicity | — | answered |
| 2b · innovative approaches | "the benchmark is self-made" | independent test set with frozen rules; limits stated | a benchmark on real, independently found defects | partly answered |
| 2c · justified scoring | "thresholds are arbitrary" | periodicity-specific thresholds; Sobol 0% for thresholds | — | conventions, stated |
| 2c · justified scoring | "weights are arbitrary" | weights explain 75–81% of the variance for Romania and Poland; Poland first under 4 rules | — | stated |
| 2d · EGRISS standards | "citizenship not applicable to temporary protection is a judgement" | stated as our judgement | expert review | open |
| 2e · uncertainty | **"no inter-coder reliability"** | two people coded tasks E, V and P blind: κ 0.65, 0.50 and 0.49 (`validare/rezultate/RAPORT_VALIDARE.md`) | an external coder | **closed: agreement measured (moderate), all 82 disagreements adjudicated on 8 Dec 2026** |
| 2f · confidentiality | "a threshold of 5 is not a standard" | contextual flag with 4 factors; justified suppression not penalised | — | answered |
| 2g · claims vs evidence | "AI-assisted coding" | labelled everywhere; "AI use" field on the card; two people re-coded tasks E, V and P blind and every disagreement was settled at the source; the score uses only the adjudicated codes | an external coder | answered |
| 3a · evidence | "INS TEMPO (S6) licence and release date, GUS census licence unverified" | treated as unknown, with bounds | ask INS; check the GUS site (10 minutes) | open |
| 3b · other countries | "Bulgaria and Poland are AI-assisted" | same rules; paired differences; the Bulgaria–Poland codes (task P) re-coded blind by two people (κ 0.49) and adjudicated | an external coder | answered |
| 3b · other countries | "outside the EU there is no Eurostat reference" | non-EU periodicity default; UNHCR reference | a non-EU pilot | open |
| 3c · reproducible | "Windows only; repository private" | in-browser reproduction; identical Python and JS results | make the repository public; one Linux run | open (user, at submission) |
| 4a · clear within time | "too many numbers" | one headline, one interval, one path | rehearse with the final numbers | open (team) |
| Bonus | "Participation not computed" | stated: no records collected | — | stated |
