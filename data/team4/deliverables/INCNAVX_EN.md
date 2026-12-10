# IncNav-X: from published statistics to effective statistical inclusion

**Research prototype · Statonauts (Team 4) · 1 December 2026, second version · methodological extension of the Data Dissemination dimension**

*English translation of `INCNAVX.md`.*

**What stays unchanged:**
- The dimension's headline score stays the published one: **Romania 47.2**, Bulgaria 55.0, Poland 74.1.
- IncNav-X does not replace it. It adds what a static score cannot see.

> **Update, 9 December 2026 (human-adjudicated codes).** IncNav-X was rerun on the codes coded blind by two team members and adjudicated by two professors from the University of Bucharest (Marian Necula and Viorel Mihăilă) (8–9 Dec 2026). Current values (`analysis/incnav_x/results/summary.json`): modelled access U — Romania 6.4, Bulgaria 11.2, Poland 30.9; SII — Romania 62.4% (bounds 62.4–79.2), Bulgaria 54.0% (54.0–89.0), Poland 47.5% (47.5–81.2); for all three countries the dominant bottleneck in the access chain is now timeliness (T); Romania's inclusion gap is 77.0 points. Digital twin, medium budget: the access-optimal plan is [1, 2, 4, 5, 7, 10, 13, 19] (S 81.3, U 68.8); low budget [1, 4, 5, 13] (U 38.0); the interventions with the largest Shapley value for U are 1, 5, 4, 13 and 7. The benchmarks and the retrospective observatory check were not rerun (they need the raw snapshot and scikit-learn), and the detailed figures further down in this document come from the prototype run of 1 December 2026: read them as an illustration of the method, and the values above as current.

**Where to find everything:**
- The code: `data/team4/analysis/incnav_x/`, documented in `API.md`, with the dependencies in `requirements.txt`.
- The results: `results/`.
- The app: `pages/incnavx.html`, with 15 sections (the 15 the brief asks for, including the D1–D7 indicator lab and the evidence explorer).
- The offline demo: `pages/incnavx_offline.html`.
- The tests: `tests/test_incnavx.py` (35 of 35 pass), plus the end-to-end test on a clean copy (`results/e2e.json`).
- Full reproduction: `python data/team4/analysis/incnav_x/integrate.py`. With `--colectare`, it also queries the live sources.

**Status labels:**

| Label | What it means |
|---|---|
| empirical | from archived evidence |
| AI-assisted | codes or labels that people have not checked |
| simulated | scenarios computed on the real codes |
| hypothetical | costs, durations, risk |
| synthetic | test countries and test cases |
| pending validation | human validation or user experiments not yet done |

**No result has yet been validated by two people.**

## 1. The theory of effective statistical inclusion

**Thesis:** publishing statistics does not automatically mean including a population statistically. A population can be in the administrative databases and be transmitted to Eurostat, yet stay invisible to anyone looking for the figures at home.

**The path:** Production → Publication (A) → Coverage (Cov) → Finding (F) → Access (Acc) → Reuse (R) → Timeliness (T) → Correct interpretation (C) → Effective inclusion.

**Boundaries:**
- Production belongs to Data Production and is reported separately.
- Use in policy belongs to Data Use.
- Participation belongs to Meaningful Participation.

**The space of statistical tasks** (`core.py`). A task combines four elements:
- **the statistic:** the population and the concept;
- **the need:** the current total, the time series (the period), sex, age, citizenship, county (geography) or disability;
- **the user profile,** with four characteristics:
  - language;
  - level of technical skills (low, medium, high);
  - need for automated reuse;
  - accessibility needs;
- **the confidentiality requirement,** for sensitive breakdowns (citizenship, age, county, disability) on monthly statistics.

There are eight profiles: researcher, student, public decision-maker, journalist, local NGO, user without technical skills, displaced person who does not speak the language, user with accessibility needs. They describe requirements, not real populations.

**The conditional probabilistic model.** Each stage has a value v ∈ [0, 1] computed from the codes (1 yes, 0.5 partial or unknown, 0 no), weighted by coverage, as in the score.

> P(A ∩ Cov ∩ F ∩ Acc ∩ R ∩ T ∩ C) = P(A) · P(Cov | A) · P(F | A, Cov) · … · P(C | A, …, T)

- The conditional probabilities are computed empirically over the task space, as ratios of sums of cumulative products. We do not assume the stages are independent.
- **The result for Romania:**
  - P_cond: A 0.66 · Cov 0.72 · F 0.50 · Acc 0.84 · R 0.84 · **T 0.16** · C 0.25;
  - the dominant bottleneck is timeliness.
- **What these values are NOT:** probabilities calibrated on people. The D1–D7 codes are not probabilities. Calibration comes from the User Testing Lab (§5).

**The multi-state representation.** The same model, read as an absorbing Markov chain: state k moves to k+1 with P_cond(k); otherwise the task is absorbed in the state “blocked at k”. For Romania, tasks are blocked as follows:

| Where the task is blocked | Share |
|---|---|
| at publication | 34.0% |
| at finding | 24.4% |
| at coverage | 18.2% |
| at timeliness | 14.1% |
| at access | 3.9% |
| at reuse | 3.2% |
| at interpretation | 2.1% |
| **reach effective inclusion** | **0.7%** |

The shares sum to 1 (checked automatically). On average, a task passes through 1.78 stages.

**The formal links between modules and indicators** (`core.MODULE_MAP`):

| Module | Stages it measures | Linked D1–D7 components |
|---|---|---|
| Observatory | A, T | D1, D3, D7 |
| Knowledge Graph | Cov, C | D5, D6 |
| Invisibility | all | D1–D5, D7 |
| User Retrieval | F, Acc, C | D7; calibrates U |
| Adversarial | — (tests where S and U diverge) | all |
| Digital Twin | all | all |

## 2. Architecture and the contracts between modules

| Module | Files | Receives | Produces |
|---|---|---|---|
| core | `core.py` | `coduri_v2.json`, `metodologie_v2.py` | the score S (the canonical engine, loaded through `ast`, not copied); U; the labels; `MODULE_MAP`; `RAW` = the raw-data snapshot (`INCNAV_RAW`) |
| VI Observatory | `observatory.py`, `observatory_ext.py`, `observatory_config.json` | the CKAN, Eurostat, SDMX and UNHCR APIs; the IGI website; PDF; XLSX; INS; the evidence links | the register `observatory_registry.jsonl`, the log `observatory_log.jsonl`, the snapshots `snapshots/`, the alerts |
| I Knowledge Graph | `knowledge_graph.py` | coherence, series, NLP, UNHCR from the register, pending cases (Eurostat) | `kg.json`, `kg.jsonld`, `kg_shapes.ttl` |
| II Invisibility | `invisibility.py` | the codes, the KG alerts, the score diagnostics, the archived Eurostat data | `invisibility.json` |
| IV Retrieval | `retrieval.py`, `validare/utilizatori.html` | the archived searches, the participants' answers | `retrieval.json`, the tasks for participants |
| III Adversarial | `adversarial.py`, `benchmarks.py` | S, U, the baselines, real Eurostat series | `adversarial.json`, `benchmarks.json` |
| V Digital Twin | `digital_twin.py`, `twin_ext.py` | S, U, the interventions, the system from the KG | `twin.json`, `twin_ext.json`, the tables for RO, BG, PL |
| international | `international.py` | UNHCR; the non-EU portals | `international.json` |
| sensitivity | `sensitivity.py` | KG, the observatory, U | `sensitivity.json` |
| validation | `validation_items.py`, `validation_items_ext.py` | all | items K, I, O, Q, X, Z, M |
| integration | `integrate.py` | all | `summary.json`, the ablations, the log |

**The full cycle:** Observe → Understand → Measure → Validate → Optimize → Monitor.
- **Observatory → KG:** UNHCR figures enter the graph directly from the observatory register.
- **KG → Twin:** the system graph (institutions, databases, portals, flows) is built from the publishers and producers in the graph and from the coded channels.
- **Twin → Monitor:** `verify_plan()` compares the before and after snapshots and says which interventions are actually visible in the data. It has been tested only on a synthetic demo, because there is no real “after” yet.

## 3. I · Statistical Knowledge Graph

**The graph G = (V, E, W):**
- **V:** 295 real claims, 12 concepts (SKOS), institutions and evidence.
- **E:** 1,965 typed relations:

| Relation | Count | Relation | Count |
|---|---|---|---|
| hasDefinition | 295 | derivedFrom | 115 |
| hasPopulation | 295 | subsetOf | 23 |
| hasReferencePeriod | 295 | contradicts | 16 |
| hasEvidence | 295 | revisedBy | 9 |
| publishedBy | 295 | comparableWith | 8 |
| producedBy | 192 | incompatibleWith | 7 |
| hasConfidentialityRule | 115 | duplicates | 2 |
| | | equivalentTo | 2 |
| | | aggregatesTo | 1 |

- **W:** the confidence of the rule, 1 for declared relations and 0.5–0.9 for inferences. It is not a calibrated probability.

**Each claim** has the fields: value, unit, population, legal status, citizenship, sex, age, disability, geography, period, **publication date**, concept, type (stock, flow, cumulative), the declared label, **methodology**, producer, publisher, source, **version**, rounding, confidentiality rule, uncertainty interval, provenance, extraction confidence, location and status.

**Standards:**
- JSON-LD with PROV-O, SKOS, DCAT and the SDMX measure;
- SHACL shapes, checked in Python;
- RDF Data Cube (W3C 2014, built on the SDMX model), as the reference for extending to cubes.

We did not introduce a triple store: at 295 claims it would be needless infrastructure.

**Inference rules:**

| Rule | What it detects |
|---|---|
| R1 | comparability |
| R2 | undeclared subpopulation |
| R3 | change of definition |
| R4 | confusion of stock, flow and cumulative |
| R5 | duplicates |
| R6 | aggregation (Σ monthly = annual) |
| R7 | temporal mismatch: the reference year is after the document's year |
| R8, R9 | Eurostat rounding, treated as an uncertainty interval |
| R10 | possible revisions or conflicts between documents for the same year |
| R11 | equivalence |

The absence of a relation does not mean falsity.

**Results for Romania:**
- **The CA sheet:** it is labelled “asylum applications”, but matches the Ukrainians. In July–August 2026 it matches the total, and from September it returns to the Ukrainians (R2, R3).
- **Temporary protection:** the same figure is “cumulative” at IGI and a “stock” at Eurostat (R4, R5).
- **Stateless persons:** 61 in the census, 297 sent by INS to Eurostat and 316 at UNHCR. They are different concepts.
- **Pending cases:** UNHCR and Eurostat differ by −34% to +18%, depending on the year. IGI does not publish this figure.
- **The NLP claims:** 9 possible revisions, 7 conflicts between documents and one temporal mismatch. All must be checked by a person, because a revision cannot be told apart from a subtotal automatically.

**Validation:**

| Component | Result | Note |
|---|---|---|
| claim extraction (N6) | value precision 0.85 (CI 0.71–0.93), year 0.93 | recall is measured in task R |
| concept classification | 8 of 8 | trivial: the concepts were assigned at construction, so the test shows only consistency |
| establishing comparability | 13 of 13 | |
| detecting inconsistencies | KG: F1 0.98, false alarms 0.09; numeric comparison: F1 0.94, 0.18 | problem type: 24 of 24 for the KG, 1 of 24 for numeric comparison |

- On Bulgaria and Poland, the KG gives 0 false alarms out of 10 pairs.
- **The limit:** this is the development set. The independent test is §6 (the three-set benchmark) and human validation (task K).

## 4. II · Statistical Invisibility Index

**The tensor:** V[s, n, u, k], that is, statistic × need (including the period, as a time series, and the geography) × profile × type of invisibility.

**The 10 types:** 1 production (separate) · 2 publication · 3 coverage · 4 semantic · 5 discovery · 6 accessibility · 7 temporal · 8 granularity · 9 reuse · 10 interpretation.

**The masks:**
- applicability;
- confidentiality: the “protected” code leaves granularity;
- insufficient evidence, treated through bounds.

**SII** = the share of information needs that are completely blocked (at least one dissemination type has visibility 0).

| Country | SII | Bounds | Dominant type | Blocked tasks, by population |
|---|---|---|---|---|
| Romania | 62.4% | 62.4–79.2 | granularity | see `invisibility.json` → `harta_pe_populatii` |
| Bulgaria | 54.0% | 54.0–89.0 | granularity | |
| Poland | 47.5% | 47.5–81.2 | temporal | |

Values of 9 December 2026, on the human-adjudicated codes.

**The population map** (population × type) is in the app and in `invisibility.json`.

**Persons not covered** (only where a valid denominator exists):
- **Asylum applications:** 1,793 of 2,915 (61.5%) are not in the structured file.
- **Temporary protection:** the stock (226,710) is completely missing from the open data.
- **Stateless persons:** bounds only, [0, 236].

**Statistical Inclusion Gap (Romania):** nominal 66.7 → coverage-adjusted 66.7 → access up to reuse 16.8 → correct interpretation 0.7 (model).

**Added value, sensitivity, stability:**
- **Correlations:** Spearman S–SII = −0.76 and **index without coverage–SII = −0.80**.
- **Discrimination:** in 35% of the pairs with |ΔS| ≤ 1, SII differs by at least 10 points.
- **The value of a “partial” code** (0.25 / 0.5 / 0.75) does not change SII. Proof: SII depends only on the zeros.
- **Without one profile at a time,** SII stays between 75.0 and 80.9. Without one statistic at a time, between 74.7 and 86.7.

**Alternative aggregates** (real Eurostat data, 2025; we measure the utility kept, not the risk, because Eurostat already rounds):

| Variant | Cells under 10 | Total attributed to a citizenship |
|---|---|---|
| monthly × citizenship (as now) | 62% | 100% |
| quarterly × citizenship | 48% | 100% |
| annual × citizenship | 35% | 100% |
| monthly, top 10 citizenships + “other” | 47% | 86% |

## 5. IV · User-Centric Statistical Retrieval

**The task benchmark:** 14 tasks with the key written from the evidence, including the answer “not available”. The key is checked in task Q.

**Automatic search evaluation** (archived):

| Portal | MRR | nDCG@10 | success@10 |
|---|---|---|---|
| Romania (data.gov.ro) | 0.50 | 0.83 | 0.50 |
| Poland (dane.gov.pl) | 0.08 | 0.16 | 0.33 |
| Bulgaria | API 403, not measured | | |

**User Testing Lab** (`validare/utilizatori.html`):
- consent, a random code, no name, e-mail or IP;
- the task order is random for each participant, and the time limit is 10 minutes;
- it records the answer, the source, the clicks, the steps, the difficulties, the confidence and drop-out, plus whether the participant downloaded data, recomputed a total or asked for help.

**Metrics computed automatically:**
- success, correct answer, interpretation errors and drop-out;
- time to finding (Kaplan–Meier, drop-out = censored) and **time to correct interpretation**;
- clicks, with their **distributions** (min, Q1, median, Q3, max);
- **download success** and **reproduction success**;
- semantic interpretation error (U05, U06, U11);
- the **learning effect** (first and second half of the tasks);
- accessibility barriers.

**Empirical results are not available: no participants yet.**

## 6. III · Adversarial Dissemination Audit

**Definitions:** S = the score, U = modelled access, T = the attack. Manipulation means ΔS > 1 with ΔU ≤ 0. U is a model, not an independent measurement.

**Attacks and controls:**
- 15 attacks and 6 negative controls (including N6, an explained methodological change);
- run on two states: the real state and an intermediate state.

**Results:**
- **The score cannot be manipulated by any attack in the list.** The baselines and the index without coverage fail on 11 attack × indicator combinations.
- **Counterexample search:** S can rise by 5.6 without U rising. This is the price of compensatory aggregation.
- **Documented vulnerabilities:**
  - **A08 (parsability):** this led to intervention P26, machine-readable files;
  - **A12:** a temporary change of definition, which the static score does not see;
  - **A15:** excessive publication, which raises both the score and the risk.

**The three-set benchmark** (`benchmarks.py`). Defects are injected into real Eurostat series; the “national” series are synthetic.

| Set | Precision | Recall (95% CI) | F1 | False alarms | Misses | Locating the temporary change |
|---|---|---|---|---|---|---|
| development (Romania) | 1.00 | 0.74 | 0.85 | 0 | 0.26 | exact, 60 of 60 |
| validation (Bulgaria) | 1.00 | 0.95 | 0.98 | 0 | 0.05 | exact |
| test (Poland) | 1.00 | 0.88 | 0.94 | 0 | 0.12 | exact |
| numeric comparison (on test) | 0.72 | 0.63 | 0.67 | 0.25 | 0.37 | — |

- **Without an external reference,** the detectors are unusable (false alarms 1.0).
- **By defect type:**
  - the undeclared subpopulation and the temporary change are caught in 100% of cases on all sets;
  - numeric errors only in 53% on Poland, because an error that crosses two calendar years is split between them;
  - on Romania, the “cumulative as stock” case cannot be tested, because the flow is approximated from the stock.
- **A procedural deviation, declared:**
  - the first run also displayed the validation and test results;
  - after that we corrected the order of the rules, the treatment of documented changes and the construction of the “cumulative” case;
  - the first run is kept (`benchmarks_rularea1_inainte_de_corecturi.json`);
  - the validation and test sets are therefore no longer strictly “unseen”.

**Analytical proofs for U and SII** (for S, see `METHODOLOGY_AUDIT_V2.md` §3.1):

| | Statement | Proof or counterexample |
|---|---|---|
| U1 | U ∈ [0, 100] | Each stage v_k ∈ [0, 1], so the product is in [0, 1], and the mean over tasks is also in [0, 1]. |
| U2 | Monotonicity: improving a code does not lower U | v_k is non-decreasing in each code (maximum of non-negative products, means with positive weights). The product of non-decreasing non-negative factors is non-decreasing, and so is the mean. The counterexample search (300 states) found none. |
| U3 | Non-compensation | If one stage is 0 for a task, the product is 0, whatever the others are. The counterexample for S: with no findability at all, S > 80, while U = 0 (test). |
| SII1 | SII ∈ [0, 100], non-decreasing under degradation | It is a mean of 0/1 indicators. A code that rises from 0 cannot create a new 0. |
| SII2 | SII is invariant to the value of a “partial” ∈ (0, 1) | SII depends only on the events v = 0. Checked numerically. |
| U4 | Stability under irrelevant changes | The producer and the number of files do not enter U. Checked. |

**The report per indicator D1–D7** is in `adversarial.json → pe_indicator`.

## 7. V · Statistical Dissemination Digital Twin (prototype: a scenario simulator)

**The modelled system** (from the KG and the codes):
- institutions: IGI, INS;
- the IGI administrative database;
- portals and websites: data.gov.ro, igi.mai.gov.ro, INS;
- international publishers: Eurostat, UNHCR;
- the flows per statistic;
- the users.

**Romania's bottlenecks:**
- S3 reaches Eurostat, but not the public; S4 reaches the public only as one figure in a press release;
- S1 is published as structured data for only 38% of the population;
- S5 is published as structured data for 0% of the population.

**The interventions:**
- the existing 18;
- P19 (translation) and P20 (small-cell protection);
- P21–P26: API, improved search, accessible PDFs, alternative aggregates, automating the flow, machine-readable files.

Each has a type (dissemination, new tabulation, new collection), an institution, and a hypothetical cost and duration.

**Exact computation for 18 + 2 levers:** 2^18 plans (1,048,576 with P19 and P20), exact Shapley values (efficiency is checked), Banzhaf interactions, dependencies, the Pareto frontier (16 plans) and an exact optimum under a budget.

**Approximate computation for 26 levers:**
- Shapley by sampling permutations (Castro, Gómez and Tejada 2009), with a standard error;
- optimum by local search (greedy + add, remove, swap);
- **checking the approximation:** on the 20-lever problem, local search finds exactly the optimum of the enumeration (difference 0).

**Results:**
- **P1, correct definitions:** φ_U 27.1 against φ_S 2.8. The score undervalues it about 10 times. It appears in 100% of the optimal plans over 400 cost draws.
- **P26, machine-readable files:** φ_U 3.5 (± 0.2).
- **Synergies:** P1 + P10 7.0. **Dependency:** P17 needs P10.

**Optimum at the average budget (8 hypothetical units):**

| Optimal plan | S | U | Risk |
|---|---|---|---|
| by score | 79.4 | 13.9 | 45.5 |
| by access | 77.8 | **52.6** | 18.2 |

- **Opportunity cost:** the score-optimal plan loses 38.7 points of access.
- **Distributions** (the “partial” value between 0.35 and 0.65): U of the access-optimal plan has P5–P95 between 50.8 and 54.3. That of the score-optimal plan, between 9.8 and 18.4. The access-optimal plan is better in 100% of draws.
- **Constraints:**
  - limited capacity (IGI ≤ 4 interventions) or time (≤ 12 months of work per institution) lowers the optimal U to 27.9;
  - the optimal plan then becomes P1, P3, P5, P7, P10, P17.
- **Shocks and scenarios:**
  - portal down, delays, change of definition, stricter confidentiality: the access-optimal plan stays better in each;
  - a sudden rise in applications (+30 days of delay, hypothetical): U 51.3;
  - a new statistic becomes mandatory: S 71.4, U 44.9.
- **The interface:**
  - choice of country (RO, BG, PL; for BG and PL the interventions are applied mechanically);
  - budget and priorities;
  - the Pareto frontier;
  - comparing scenarios A and B;
  - bottlenecks and dependencies;
  - exporting the plan.

**What it does not do:** it has no calibrated dynamics, it uses no real costs and it does not show causal effects.

## 8. VI · Continuous Statistical Observatory

**Connectors:**
- CKAN (IGI, 144 datasets);
- Eurostat (JSON-stat);
- **SDMX 2.1** (the dataflow structure);
- UNHCR;
- **the IGI website;**
- **the 2024 Evaluation PDF** (HEAD request);
- **the latest IGI XLSX** (sheets, headers, structure fingerprint);
- **the INS census table;**
- **checking the evidence links.**

**How it works:**
- Requests are made through curl, with retries with backoff and a pause between them. Authentication is not bypassed.
- **Incremental run:** the frequency of each source is in `observatory_config.json`, and recently checked sources are skipped (`--force` checks them anyway).
- **Run log and error handling:** in `observatory_log.jsonl`.
- **The latest run:** 10 sources, all HTTP 200, no errors, all links working.

**The temporal register** keeps for each observation: URL, timestamp, HTTP status, hash, bytes, the schema (periods, licences, datasets, sheets and headers) and the differences from the previous observation. The differences tracked are: content, status, licences, new or vanished datasets, new periods, file structure, Last-Modified, size, broken link.

**The Eurostat checks:** missing periods (none; the latest is 2026-10) and values changed between observations (revisions).

**Reproduction at a past date:**
- the snapshots of the codes and results are saved with hashes;
- `evaluate_at(date)` rebuilds the scores from the latest snapshot before that date and checks the hashes (intact);
- the register observations available at that date are counted.

**Retrospective walk-forward evaluation** of the CA sheet change, without leakage of information from the future:

| Detector | Detected | Delay | False alarms |
|---|---|---|---|
| membership (R3) | yes | 0 | 0 |
| Isolation Forest (the existing method from ml.py) | yes | 0 | 0 |
| robust z | no | — | 0 |
| CUSUM | no | — | 1 |
| EWMA | no | — | 1 |
| BOCPD (Adams and MacKay 2007) | no | — | 0 |

- **Sensitivity:** the membership rule detects the change without false alarms in all 9 combinations of window (4, 6, 8 months) and threshold (5, 10, 20).
- **Conclusion:** we keep the membership rule and Isolation Forest. EWMA and BOCPD bring no gain on these data.

**The alerts** have all the required fields and states (new, under review, confirmed, legitimate revision, false positive, resolved, insufficient evidence). They are checked in task O.

**Scheduled monitoring (since 1 Dec 2026):** `scripts/observator_zilnic.py` reuses these connectors and is scheduled on GitHub by `.github/workflows/observatory.yml` every day at 05:15 UTC; it commits `observator/` (latest.json, registry.jsonl, an RSS feed) only when a source changes, and the app shows it on `pages/observator.html`. **State on 3 Dec 2026:** a first run by hand on 1 Dec 2026 at 17:40 UTC, then the first scheduled runs on 3 Dec 2026 at 05:00 UTC, completed successfully (the scheduled run of 2 Dec did not start). data.gov.ro still does not answer GitHub's servers, so the IGI catalogue is watched only from local runs; Eurostat and UNHCR answer. The local commands below remain available.

**How to schedule it** (run from the repository root; the frequencies per source are in `observatory_config.json`, so a daily run only queries the sources that are due):
- **Collect and version the evidence:** `python data/team4/analysis/incnav_x/observatory.py collect`, then `python data/team4/analysis/incnav_x/observatory_ext.py --colectare` (the extended connectors, Eurostat checks, snapshot and historical reproduction). Add `--force` to query every source regardless of its frequency.
- **Recompute everything downstream** (graph, invisibility, twin, integration): `python data/team4/analysis/incnav_x/integrate.py`.
- **Windows (Task Scheduler):**
  `schtasks /Create /SC DAILY /ST 06:00 /TN IncNavX /TR "python data\team4\analysis\incnav_x\observatory.py collect"`
- **Linux or macOS (cron):**
  `0 6 * * * cd <repo> && python data/team4/analysis/incnav_x/observatory.py collect >> observatory.log 2>&1`
- **Where to look afterwards:** new observations and their differences in `results/observatory_registry.jsonl`, errors and retries in `results/observatory_log.jsonl`, alerts in `results/observatory.json`.
- **Not tested locally:** the cron and `schtasks` lines; the scheduled run is the GitHub one above.

## 9. Integration, ablations, comparisons

12 real problems of Romania; detection is checked automatically from each module's results.

| | Problems detected |
|---|---|
| the score alone | 7 of 12 |
| the integrated system | **12 of 12** |

**Gain over the score, by module:** KG +2, Invisibility +2, Digital Twin +2, Observatory +1, Adversarial +1, User Retrieval +0 (participants are still missing).

**The “remove one at a time” ablation:** P11 is lost without Adversarial, and P8 without Digital Twin.

**Comparisons:** the index without coverage, the availability, format, volume, timeliness and metadata baselines, numeric comparison and keyword search.

## 10. Validation by level

| Level | Status |
|---|---|
| conceptual | the path, the taxonomy, the boundaries; to be reviewed by an expert |
| mathematical | proofs for S (methodology audit §3.1) and for U and SII (§6) |
| software | 35 IncNav-X tests; 17 property tests; 13 reproduction checks; the end-to-end test on a clean copy; Python = JS in the simulator |
| semantic | SHACL; KG on new countries: 0 false alarms |
| statistical | the three-set benchmark; walk-forward without leakage; sensitivity (§13) |
| experimental | User Testing Lab ready; **no participants** |
| human | tasks E, V, P, A, R, Q, K, I, O, X, Z, M: **not started** |
| international | BG, PL; 31 EU countries (existing screening); **non-EU: Ukraine, Serbia, Moldova** (§11) |
| institutional | the questions to IGI and INS (`OUTSTANDING_VALIDATION.md`) |
| longitudinal | the register has 14 observations; it is not yet a series |

## 11. International validation

Four levels, kept separate:
1. **Automatic screening:** 31 EU/EEA countries (existing), plus 3 non-EU countries.
2. **Full national audit:** Romania; Bulgaria and Poland (adjudicated).
3. **Human validation:** not started.
4. **External validation:** not started.

**The non-EU screening** (the UNHCR reference and the search protocol in the national language, with the raw responses archived):

| Country | UNHCR reference, 2025 | S7 (IDPs) applies | Search result |
|---|---|---|---|
| Ukraine (data.gov.ua, CKAN, search in Ukrainian) | 3,712,000 IDPs | yes | success@10 0.50; the IDP statistic found in first place |
| Serbia (data.gov.rs, uDATA, search in Serbian) | 209,453 IDPs, 40,863 refugees | yes | no statistic found |
| Moldova (data.gov.md) | 149,324 refugees | no | the API does not answer with JSON; not measured |

- For Ukraine, the “stateless persons” result is a false positive of the relevance rule: a list of organisations.
- **Adaptability:** other languages and alphabets, no Eurostat (the reference is UNHCR), other formats (CKAN, uDATA), annual periodicity by default, IDPs with denominator 7 and the score on the core of 6.
- A search with no result means “not found by the protocol”, not “does not exist”.

## 12. Human Validation Lab

**The tasks:**
- existing: E, V, P, A, R, B, C, D, G, F;
- **new:**
  - K (38 items, with the table or page and the link for each figure);
  - I (32);
  - O (4);
  - Q (15);
  - X (21, adversarial audit);
  - Z (18, Data Production);
  - M (6, Meaningful Participation).

**What each item has:** the question, the criterion, the context, the source, the options with explanations, “insufficient evidence” and a mandatory reason.

**The calibration exercises** are separate from the final sample; for K, I, O and Q we added one or two each.

**The analysis** computes: raw agreement, Cohen's κ, weighted κ, Krippendorff's α, Gwet's AC1 and **AC2** (quadratic, for ordinal codes), bootstrap intervals and human–system agreement.

The exact steps are in `docs/echipa/START_HERE_HUMAN_VALIDATION.md` (English: `docs/echipa/START_HERE_HUMAN_VALIDATION_EN.md`).

## 13. Sensitivity analyses (the new modules)

- **The KG thresholds** (1.5/3, 2/5, 3/7 %): 31 alerts in all variants, F1 0.98. Stable.
- **The observatory:** 9 parameter combinations, detection in all, 0 false alarms.
- **U against the “partial” value** (0.35 / 0.5 / 0.65): RO 0.45–0.95, BG 3.5–7.3, PL 15.4–21.8. The country order stays the same.
- **SII:** §4. **The simulator:** §7. **The score:** Monte Carlo and Sobol (methodology audit).

## 14. Phases, deliverables, acceptance criteria

| Phase | Deliverables | Acceptance criterion | Status |
|---|---|---|---|
| 1 audit and architecture | `core.py`, the contracts | a single scoring engine, equal to the published score | met (test) |
| 2 KG and observatory | `knowledge_graph.py`, `observatory*.py` | valid SHACL shape; walk-forward detection without leakage | met |
| 3 invisibility and search | `invisibility.py`, `retrieval.py`, the test page | SII with bounds; the protocol archived | met; user data missing |
| 4 adversarial and benchmark | `adversarial.py`, `benchmarks.py` | three separate sets; negative controls without alarms | met, with the declared deviation |
| 5 twin | `digital_twin.py`, `twin_ext.py` | efficient Shapley; the approximation checked on the exact case | met |
| 6 integration | `integrate.py` | automatic ablations | met |
| 7 validation | items K, I, O, Q, X, Z, M; AC2 | items with separate exercises; tested analysis | prepared; human codes: 0 |
| 8 app, documents, presentation | `pages/incnavx.html` (15 sections), the offline demo, the page `pages/incnavx.html` | no JS errors; no network for the offline version | met |
| 9 final audit | §15–16 | each sub-criterion has a reason, evidence and a remedy | met |

## 15. Alignment with the UNHCR grid, by sub-criterion

| Official sub-criterion | IncNav-X contribution | Risk | How it is handled |
|---|---|---|---|
| 1a · the indicators measure inclusion | the full path; coverage; invisibility by population | “a model, not a measurement” | labelled; User Testing Lab |
| 1b · distinct from the other dimensions | production separate (Z); participation (M) only prepared; Data Use not measured here | overlap with Data Production | type 1 is outside SII; task Z is separate |
| 2a · explicit rules | formulas, proofs, contracts, API | complexity | the 6-step cycle; a single engine |
| 2b · innovative approaches critically assessed | KG, the three-set benchmark, Shapley, walk-forward | “self-built” | new countries; declared deviation; limits |
| 2c · classification rules justified | thresholds with sensitivity | arbitrary | §13 |
| 2d · EGRISS and other standards | IRRS, IROSS, IRIS (S7); PROV-O, SKOS, DCAT, SDMX, SHACL; ESS SDC | — | — |
| 2e · gaps and uncertainty | bounds, distributions, alert states | human validation missing | the list of human tasks |
| 2f · confidentiality | risk in the simulator; P20, P24; alternative aggregates | utility not quantified at IGI | Eurostat as an approximation, declared |
| 2g · no claims beyond the evidence | labels; “prototype”; declared deviations | — | — |
| 3a · evidence | the temporal register, hashes, snapshots | — | — |
| 3b · other countries | BG, PL, 3 non-EU countries | interventions applied mechanically | declared |
| 3c · reproducible | `integrate.py`, the end-to-end test, pinned dependencies, offline | only Windows tested | long paths handled; curl |
| 4a · clear in the time available | the pitch stays on the score; IncNav-X is in the annex | overload | the page `pages/incnavx.html`, if the jury asks |
| 4b · narrative and visuals | the Romania case in 6 steps; the presentation mode | — | — |
| Bonus | methodological extension; Z and M prepared | overlaps | explicit boundaries |

## 16. Register of limitations

1. U is an uncalibrated model; the Shapley value of P1 depends on its structure.
2. Costs, durations, capacities and risk are hypothetical.
3. The KG labels and the problem list are AI-assisted. Concepts: 8 of 8, but trivial.
4. There is no human validation and there are no participants.
5. The procedural deviation in the benchmark (§6).
6. On Poland, numeric errors are caught in only 53% of cases. On Romania, the “cumulative as stock” case cannot be tested.
7. The interventions are applied mechanically for Bulgaria and Poland.
8. The non-EU screening is not a national audit. Relevance is judged by keywords.
9. The observatory runs daily on GitHub (scheduled runs since 3 Dec 2026), but data.gov.ro does not answer GitHub's servers, so the IGI catalogue is watched only from local runs; the post-intervention loop is demonstrated only synthetically.
10. We did not run a systematic literature search.
11. We tested only on Windows.

## 17. Simulated reviewers: criticisms and answers

| Reviewer | Criticism | Resolved now | Remains |
|---|---|---|---|
| mathematical statistician | “U is not a probability” | named a model; proofs U1–U4 | calibration |
| UNHCR expert | “stateless persons, pending cases” | separate concepts; alerts with alternatives | UNHCR confirmation |
| EGRISS expert | “IDPs” | S7; Ukraine and Serbia tested | a national pilot with IDPs |
| official statistician | “rounding” | intervals; negative controls without alarms | — |
| knowledge-graph expert | “it is not RDF” | JSON-LD, SHACL, Data Cube as the reference | SPARQL, at scale |
| ML researcher | “the test is not independent” | three sets; the deviation declared | a new, unseen set |
| IR specialist | “relevance” | graded relevance; raw JSON archived | human judgement |
| optimisation expert | “costs” | intervals, robustness; the approximation checked | real costs |
| data-protection specialist | “risk” | P20, P24, alternative aggregates | the IGI rule |
| reproducibility reviewer | “does it run elsewhere?” | the end-to-end test; `requirements.txt`; `INCNAV_RAW` | Linux |
| public decision-maker | “what do I do on Monday?” | the access plan, with limited capacity: P1, P3, P5, P7, P10, P17 | real costs |
| user without technical skills | “I do not understand” | the 6-step presentation mode | the user test |
