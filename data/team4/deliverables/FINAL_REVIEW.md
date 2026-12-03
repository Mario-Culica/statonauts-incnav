# Final critical review · after the audit of 28 November 2026

> **Historical record (methodology v1, 28 Nov 2026).** The scores below (49.8 and its components) are the v1 baseline. The current headline is methodology v2.2: Romania 42.5 (90% interval 29.2–58.6), Bulgaria 43.0, Poland 68.3; see `METHODOLOGY_AUDIT_V2.md`.

Written as an attempt to falsify our own conclusions, not to defend them.

## 1. Updated Romania profile

| | Value | Category |
|---|---|---|
| **Score** (mean of 7 components, equal weights) | **49.8** | low, on the threshold with high |
| I1 Availability and findability (D1 66.7, D7 50) | 66.7 | high |
| I2 Open, documented format (D2 25, D5 64.3, D6 46.2) | 45.2 | low |
| I3 Timeliness and detail (D3 66.7 capped from 100, D4 30) | 48.4 | low |
| Methodological uncertainty interval (5–95%) | 39.7–58.9 (Python), 39.7–58.8 (JS) | — |
| P(score ≥ 50) | 0.50 (weights, thresholds, partial codes); 0.51 (weights only) | — |
| Dirichlet analytical check | mean 49.84, SD 5.67 (simulated 5.69) | — |
| Alternative aggregations | geometric mean 46.9; median 50; minimum 25; mean of the 3 indicators 50.7 | — |
| D3 variants | 100 (original) → 66.7 capped; 97.2 per release; 50 over all 6 series (score 47.5) | all “low” |
| Diagnostic | channel 48 national vs 66 international (gap 18, range 17–41); language 0 of 7 | — |

The corrected result is the same as before the audit. That is not a choice: no rule was changed to keep it. The category sits on the 50 threshold, so we report the profile, not the category alone.

## 2. Questions we asked ourselves

| Question | Answer after the audit |
|---|---|
| Do the indicators measure dissemination or broader statistical capacity? | Mostly dissemination, but D1 also penalises statistics that are not produced at all (S3 pending stock, S4 refugee stock). Those are dissemination failures only if the statistics exist; IGI does report them to Eurostat, so for Romania the penalty is justified, but in another country it could double-count Data Production. |
| Are the scoring rules justified? | Equal weights and the ODIN cap are justified; the 0/0.5/1 partial codes and the 2%/5% tolerances are team choices, tested in sensitivity. The 5-person threshold is a screening rule, not a standard. |
| Can two evaluators obtain similar results? | Not yet shown. The second coding pass was AI-assisted; the human recoding kit is ready but unused. |
| Does the method penalise missing evidence unfairly? | Partly: “not found” is coded 0, not “unknown”. Inaccessible pages (intermittent 502 errors) were retried before coding, but evidence statuses (confirmed / unknown / temporarily inaccessible) are not yet separate codes. |
| Are conclusions stronger than the evidence? | Several were, and were corrected: H2 “exits”, H2a “rare”, H3b “borderline”, H1 “switch from July”, E5 “composition”, “no warning in the metadata”, “official EGRISS list”. |
| Are the statistical tests appropriate? | H1 (exact McNemar, block bootstrap), H2 (joint test, HAC), H4 (deterministic bound) now are. H5’s binomial and H6’s Fisher test are not informative and are labelled so. All hypotheses H1–H6 were formulated after a first look at the data: they are post-hoc, and Holm does not remove that bias. |
| Are temporal dependencies addressed? | Yes for H1 (block bootstrap), H2 (HAC, Ljung–Box) and H3 (batches). Not for the 31-country comparison. |
| Are international comparisons comparable? | Only as portal screening. Volume and coverage on data.europa.eu are not full national assessments; eight countries have no harvested dataset (CZ, EE, FI, HU, MT, PT, IS, NO), which does not mean zero dissemination. |
| Are privacy claims proportionate? | The small-cell finding is descriptive. The synthetic experiment shows why primary suppression alone is insufficient and rounding is cheaper on large tables; it does not show that any real person can be re-identified. |
| Are NLP results independently validated? | No. The validation sample predates the current rules and used an AI-assisted second coder. |
| Do the ML methods detect reporting failures or unusual observations? | Unusual observations. M2 alerts include real events (August 2026). M1’s PELT finds the July 2026 break but misdescribes a temporary episode; the rounding-compatibility rule describes it correctly. |
| Are recommendation gains consistent? | Yes: exact Shapley values add up to the combined gain (50.16 over 14 interventions); gains are nearly additive except for one overlap (definitions and reconciliation both act on D6, −0.83). 100 is a counterfactual under the current rules, not a forecast. |
| Does the app reproduce the Python results? | Yes, component by component. |
| Can another researcher reproduce the pilot? | Yes, from the archived snapshot, on Windows with Python 3.12 (exit 0). Not tested on Linux or Python 3.9. |
| Can another country apply the codebook? | The coding sheet and protocol are generic, but no second full national assessment has been done. |

## 3. Evidence hierarchy

| Finding | Status |
|---|---|
| The IGI open-data asylum sheet follows Ukrainian applications 20 of 22 months, undocumented; temporary exception Jul–Aug 2026 | **strongly supported** (exact match under rounding, IGI’s own 2025 report) |
| Annual IGI and Eurostat asylum totals differ beyond any rounding in 2023 and 2024 | **strongly supported** (arithmetic bound) |
| The temporary-protection series is not a pure cumulative count | **strongly supported** (joint test, HAC) |
| The same TP figure is called cumulative by IGI and a stock by Eurostat | **strongly supported** (documents) |
| The UNHCR portal series for Romania changes definition in July 2024 without a note | **supported** (series and Eurostat comparison; the same series has one-month jumps above 20% in 5 of 6 countries checked; the absence of a note was checked on the country pages only) |
| Refugees prefer Telegram (67%) to official websites (12%) for information | **supported with limitations** (UNHCR SEIS 2025 survey; methodology not in the dashboard) |
| Data reach the public better through Eurostat/UNHCR than national channels (gap 18) | **supported with limitations** (coding judgement; sensitivity 17–41) |
| 0 of 7 national statistics in Ukrainian or English | **supported** (checked at source) |
| Small cells (1–4) published in the IGI asylum sheet | **supported**, descriptive |
| Romania’s TP stock never falls, unusually | **exploratory** (beta-binomial P = 0.13) |
| Monthly files are faster or more regular than weekly | **inconclusive** |
| Recognition-rate rise mainly from composition | **supported with limitations** (78%; within-citizenship rise also present) |
| Country clusters | **exploratory** |
| NMF topics | **exploratory** |
| NLP coherence audit (all comparable figures within 5%) | **awaiting independent validation** |
| Data Use attribution trend (H6) | **withdrawn** |
| Score 49.8 and category | **supported with limitations** (on the threshold; awaiting human recoding) |

## 4. Remaining human work

See OUTSTANDING_VALIDATION.md: human recoding of the national channel; fresh NLP and Data Use annotation; institutional clarifications (IGI, INS, Government); worldwide SPI data; two full manual country assessments; external expert review; Linux and Python 3.9 runs.

## 5. Not done in this audit (and why)

- **Evidence status codes** (confirmed / partial / unknown / absent / not applicable / temporarily inaccessible) and lower–upper score bounds: designed in the audit brief, not implemented, because they require recoding every cell with evidence; doing it without a second coder would add judgement, not rigour.
- **Rebuilt D1–D7 operationalisations** (per-release D3, statistic-by-breakdown D4 matrix, extended D5 codebook, graph-based D6): only D3 variants were computed; the others need new manual coding of the evidence and are left as proposed extensions. The original scoring system remains the baseline.
- **Bonus dimensions** (Data Use U1–U4 extensions, participation evidence matrix, Data Production identification matrix): unchanged; extending them needs new annotation.
- **Full manual pilots for other countries:** not done.

## 6. Preservation

Nothing was deleted. Previous outputs, notebooks, inventory and deliverables: `data/team4/_legacy/2026-11-27_inainte_de_audit/`. Superseded numbers are kept and labelled in the reports (for example the uncapped Monte Carlo, the z-test for H4, the binomial for H2a and H5, Data Use rule v1). Regenerated files keep their previous SHA-256 in `data/provenance.json`.

## 7. What the project contributes (defensible version)

- **Evidence-driven assessment of dissemination:** 3 indicators with 7 explicit components, each coded from linked evidence, for the populations EGRISS covers.
- **Detection of undocumented population scope:** a simple rule (compatibility with a reference under known rounding) found that a national open-data file reports a subpopulation, and that the scope changed temporarily; a synthetic benchmark shows the rule also catches one-month changes.
- **Semantic coherence auditing:** checking whether the published definition matches the published number (stock vs cumulative; IGI vs Eurostat beyond rounding).
- **Honest uncertainty:** analytical and simulated sensitivity; the category is reported as borderline.
- **Reproducibility:** the full pipeline reruns from an archived snapshot; the app and the Python code give identical scores; a browser audit page reruns the key checks.
- **Scalability:** the international channel runs automatically for 31 countries, clearly labelled as screening.
- **Responsible dissemination:** small-cell screening, automatic redaction of personal names, a privacy–utility comparison on synthetic data.
- **Intervention prioritisation:** exact Shapley contributions and a Pareto frontier under hypothetical effort; publishing what already exists reaches 88.8 under the current rules, and all 14 interventions reach 100.
