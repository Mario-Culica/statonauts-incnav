# Final methodological audit and methodology v2.2 · Statonauts (Team 4)

**Version v2.2, 1 December 2026.**

Version history (all versions are kept; none was deleted):

| Version | Date | Romania | What changed | Where it is kept |
|---|---|---|---|---|
| v1 | 24 Nov | 49.8 | mean of 7 components, D3 capped by D1 | `team4-engine.js`, every v1 report |
| v2 | 30 Nov | 45.7 | one defect = one component, 3 indicators | CHANGELOG |
| v2.1 | 1 Dec | 43.7 | D6 on 6 fixed slots; unknown = 0.5 | `METHODOLOGY_AUDIT_V2_1_arhiva.md` |
| **v2.2** | 1 Dec | **47.2** | releases weighted by population coverage; lag thresholds by periodicity; S7 rule for IDPs | this document |

**Code and tests.**
- Scripts: `analysis/v2/metodologie_v2.py` (Python) and `team4-engine-v2.js` (browser). Both read `analysis/v2/coduri_v2.json`, and `reproducere.html` checks they give identical results.
- Tests and benchmarks: `tests/test_v2_proprietati.py` (17 of 17 pass), `analysis/v2/benchmark_injectii.py` (development set), `analysis/v2/benchmark_independent.py` (test set) and `analysis/v2/cautare_portaluri.py` (portal search protocol).

**Guiding question.** We did not ask "what else can we compute?". We asked four things of each formula:
- does it measure one thing, once?
- does it have a defensible denominator?
- does it behave as its meaning requires?
- do its results contradict any other part of the submission?

Nothing was added for complexity. Every rule change in v2.1 and v2.2 was triggered by a written test or an adversarial scenario, and is recorded with that test.

## 1. Measurement space and status of each statistic

**Space.**
- **Statistics:** 6 core statistics S1–S6 per country, plus S7 (internally displaced persons, IDPs) where it applies (§2.4).
- **National channels:** statistics office, producing agency, open-data portal.
- **Reference window:** November 2024–October 2026.
- **Breakdowns:** sex, age in standard classes, citizenship, sub-national location, disability.
- **Evidence:** one archived file, URL and SHA-256 hash per code.

**Status taxonomy** (stored in `rezultate_v2.json → diagnostice_v2`):

| Status | Treatment |
|---|---|
| not applicable | leaves the denominator |
| published · partly published · suppressed by a documented rule | counts as published; justified suppression is never penalised |
| produced, not published (the data reach Eurostat) | 0, reported separately as a dissemination failure |
| not produced | 0, flagged as a production issue (Data Production dimension) |
| not published, production not verified | 0, with that note |
| temporarily inaccessible | retried after 24 hours or more; if it persists, unavailable to users |
| insufficient evidence | unknown: midpoint 0.5, bounds 0 and 1 |

**Unpublished statistics by country:**
- **Romania:** S3 produced, not published (S4 was found in an IGI press release at the source check of 3 December 2026).
- **Bulgaria:** S3 produced, not published; S4 and S5 production not verified.
- **Poland:** S3 produced, not published.

## 2. Formulas (v2.2)

**Notation.**
- Statistic s has availability p_s ∈ {0, 1} and coverage cov_s ∈ [0, 1]. Coverage is the share of the statistic's population that its structured release covers.
- s may also have a separate full-population release ("full", e.g. a PDF press release).
- For property k, q_k(r) ∈ [0, 1] is the quality of release r.

| | Formula | Notes |
|---|---|---|
| credit of s on k | p_s · max(cov_s · q_k(main_s), q_k(full_s)) | each property is credited on the release that has it, times the share of the population it covers |
| D1 Availability | Σ_s p_s · max(cov_s, 1 if a full release exists) / N | any national public release of the statistic's population |
| D2 Format and licence | Σ_s credit[(structured + open licence) / 2] / N | "Copyright" without an open licence = 0 |
| D3 Timeliness | Σ_s credit[½ lag + ½ regularity] / N | lag thresholds by periodicity (§2.3); no release in the window = 0 |
| D4 Disaggregation | Σ_s credit[published applicable breakdowns / applicable breakdowns] / N | any format; "protected" = yes |
| D5 Metadata | 6 elements, each 1 present and correct, 0.5 partial, 0 missing or wrong | correctness tested where a test exists (H1, H2) |
| D6 Coherence | Σ points over 6 fixed slots (S1, S2, S5 × 2024, 2025) / 6 | ≤ 2% = 1, ≤ 5% = 0.5, else 0; see §2.2 |
| D7 Findability | 5 elements: link, portal, calendar, stable site, stable portal | institution-neutral |
| Indicators | I1 = (D1 + D7)/2 · I2 = (D2 + D5 + D6)/3 · I3 = (D3 + D4)/2 | |
| Score | (I1 + I2 + I3) / 3 | |

N = 6, or 7 where S7 applies.

**Romania's coded releases with partial coverage** (from archived files):
- **S1:**
  - the structured CA sheet covers 1,122 of 2,915 applications (38.5%, Nov 2024–Oct 2026, Eurostat reference); it is effectively the Ukrainian applicants only;
  - the full population appears only in a press release (20.01.2026: 1,200 applications in 2025) with no series, no breakdowns and no open licence.
  - after the adjudication of 8 Dec 2026 the sheet's coverage is coded unknown, because the sheet does not state whom it covers; the 38.5% is our finding (H1), not a code (rule and sensitivity in `CODEBOOK.md` §0).
- **S5:**
  - the PT sheet counts permits issued per month (a flow), not the stock, so it covers 0% of S5;
  - the stock appears only in the IGI 2024 evaluation PDF (162,147, published 15.04.2025).

### 2.1 Point 1: "one defect, one component" versus nested penalties

The two rules apply to different things.

- **Availability is the object, not a defect among others.** D2–D4 are properties *of a release*. If no release exists, the properties do not exist, so their value is 0. This is the hierarchical structure D_k(s) = availability × coverage × quality_k, as in ODIN (coverage × openness).
  - It is not four penalties for one defect. It is one absence, read on every property that requires the object.
- **The alternative fails a required property.** A conditional denominator (only published statistics) has no nesting. On real data it is not monotone: Bulgaria falls from 58.2 to 57.8 when it publishes one more statistic in PDF (`test_monotonie`). An index in which publishing more data lowers the score cannot be defended to a policy maker.
- **Defects of a published release are each counted once.**

| Defect | Counted only in | Explicitly not counted in |
|---|---|---|
| PDF only | D2 | D4 (breakdowns count in any format) |
| no open licence | D2 | — |
| late or irregular | D3 | D1 |
| breakdown missing | D4 | D2 |
| wrong population or concept label | D5 | D6 (D6 compares only same-concept figures) |
| figure differs from the reference | D6 | D5 |
| not findable | D7 | D1 |

- **Coverage is also availability, not a second defect.** A file covering 40% of applicants is 40% of a release for that statistic.

### 2.2 Point 2: D6 decomposed

| | Slots | Nationally published | Semantically comparable | Checked by us | Numeric coherence on checked slots | D6 |
|---|---|---|---|---|---|---|
| Romania | 6 | 5 | 4 | 4 | 50% | 33.3 |
| Bulgaria | 6 | 6 | 6 | 5 (1 unknown) | 100% | 91.7 |
| Poland | 6 | 6 | 6 | 5 (1 unknown) | 100% | 91.7 |

- **Romania's D6 has three separate parts:**
  - S2 2025 is not published nationally;
  - S5 2025 publishes a cumulative count, not a stock, so the required statistic with that concept is missing;
  - of the 4 comparable slots, one agrees within 2% (S1 2025), two within 5% (S1 2024 and S2 2024, both 2.8%), and one differs by 9.8% (S5 2024). Numeric coherence is 2 of 4 possible points, 50%.
- **Re-penalisation check:**
  - The unpublished and non-comparable slots are 0 by the same hierarchical rule as §2.1. The required figure, with the required concept, is absent for that year.
  - The cumulative-labelled-as-stock *label* is a D5 defect (H2) and is counted there only.
  - S2 2025's absence is not counted in D1, because D1 counts the statistic, and S2 is published for 2024.
  - No defect enters two components.

### 2.3 Point 7: timeliness thresholds by periodicity

A single 30-day threshold is wrong for annual data. For v2.2, the lag thresholds are 1, 2 and 3 base delays D (score 1, ⅔, ⅓, then 0), with D set by the required periodicity:

| Periodicity | D | Thresholds (days) | Statistics (EU: Reg. 862/2007 as amended by 2020/851) |
|---|---|---|---|
| monthly | 30 | 30 / 60 / 90 | S1, S3, S5 |
| quarterly | 45 | 45 / 90 / 135 | S2 |
| annual | 90 | 90 / 180 / 270 | S4, S6, S7 |

- **Regularity** is the share of required periods in the window with a national release.
- **Outside the EU** the required periodicity is taken from:
  - the country's statistical programme or law, if it sets one;
  - otherwise the UNHCR reporting cycle, which is annual (mid-year figures where reported). The default is "annual", D = 90, and it is stated in the country's coding sheet.
- **These are conventions, not calibrated values.** The global sensitivity analysis (§5) shows that lag thresholds shifted by ±5 days explain 0% of the variance for all three countries. This choice does not drive the conclusions.

### 2.4 Point 8: internally displaced persons (S7)

- **Where it applies:** S7 (IDP stock) is added where the country has IDPs according to UNHCR or IDMC. The denominator is then 7 instead of 6.
- **Comparability:** the score on the common 6-statistic core is reported next to it (`core6`), so countries with and without IDPs stay comparable.
- **Our pilot:** S7 does not apply to Romania, Bulgaria or Poland, so their scores do not change.
- **Tests:**
  - a country with IDPs that does not publish S7 scores 91.3 instead of 100, while its core-6 score stays 100;
  - where S7 does not apply, nothing changes.

### 2.5 Point 9: confidentiality as contextual risk

The threshold of 5 is a convention, not a universal standard. Agencies use different rules (thresholds of 3, 5 or 10, rounding, cell suppression, noise; see the ESS Handbook on Statistical Disclosure Control). The risk depends on context, so we do not score a single threshold. We record a **flag outside the score** with four factors:

1. **Small cells:** share of non-zero cells below the agency's own threshold. If the agency has none, 1–4 is used as a screening value and stated as such.
2. **Granularity:** sub-national geography or single-month periods.
3. **Sensitive combinations:** citizenship × sex × age in one table, for small nationalities.
4. **Differencing:** overlapping tables (for example monthly and cumulative) from which a suppressed cell can be recovered.

- **Romania:** in the CA sheet 81% of non-zero cells are 1–4 (Wilson 95% 67–90%). The sheet is monthly and combines citizenship × sex × age. Factors 1–3 are present, so the flag is **high**.
- **Score treatment:** justified suppression is never penalised (D4 "protected" = yes, test §3).
- **Recommendation:** choose a rule appropriate to the context, not "5 everywhere".

## 3. Properties: analytic proofs and automated tests

### 3.1 Proofs

All arguments use the formulas in §2 with a fixed unknown value u ∈ [0, 1].

- **P1 Boundedness.**
  - Each credit is a product and maximum of numbers in [0, 1], so it lies in [0, 1].
  - Each D_k is a mean of N such terms (D5–D7 are means of elements in [0, 1]), so D_k ∈ [0, 100].
  - Indicators and the score are convex combinations, so they lie in [0, 100].
  - Score = 0 iff every component is 0; score = 100 iff every component is 100.
- **P2 Monotonicity.** Each claim follows from the one before:
  1. Credit is non-decreasing in each of p, cov, q(main) and q(full), because products of non-negative numbers and the max preserve order.
  2. D_k is a non-negative weighted sum of credits with a **fixed** denominator, so it is non-decreasing too.
  3. The indicators and the score are non-negative combinations of the D_k, so they are non-decreasing.
  4. Therefore an improvement in any element never lowers the score.
- **Where P2 fails (counterexamples, which is why those variants were rejected):**
  - **(a) Data-dependent imputation (v2: unknown = mean of measured elements).** A new weak element lowers the imputed value of the others. Found in 39 of 600 random test countries.
  - **(b) Conditional denominator.** Adding a weak statistic lowers the mean. Real case: Bulgaria, 58.2 → 57.8.
- **P3 Duplicate invariance.**
  - D6 is a function of the *set* of fixed slots; a repeated check maps to the same slot and is ignored.
  - The unit of D1–D4 is the statistic, not the file, so splitting a release into several files changes nothing.
- **P4 Bounds for unknown values.** By P2, the score is non-decreasing in u, so score(u = 0) ≤ score(u = 0.5) ≤ score(u = 1). It is not linear in u, because of the max in the credit. The midpoint need not be the centre of the bounds; we report both bounds.
- **P5 Manipulation.**
  - Publishing an empty file (p = 1, all quality terms 0, cov = 1) raises only D1, by 100/N.
  - The score therefore rises by at most 100/(2·3·N) = 2.78 points (N = 6).
- **P6 Coverage, and its residual.**
  - D1–D4 credits are at most cov for a partial-coverage release.
  - D5 and D7 are channel-level, and do not depend on cov. For a country whose files are perfect but cover a share c, with D5 = D7 = 1 and D6 = 0 (the national total is not published), the score is (1/3)[(c + 1)/2 + (c + 0 + 1)/3 + c] = (11c + 5)/18.
  - At c = 0.02 this gives **29.0**, exactly what the automated test returns.
  - At c = 0 the maximum is 27.8, or 38.9 if a full-population release makes D6 = 1.
  - **Residual risk:** good metadata and findability are rewarded even when coverage is negligible. This is accepted, because they are real properties of the channel. The score is still "low", below 50 at any c < 0.36.

### 3.2 Automated tests (17 of 17 pass)

Test countries are constructed and labelled; they are not data.

| Property | Result |
|---|---|
| empty country = 0 · perfect country = 100 | pass |
| justified suppression not penalised | pass (100) |
| each single defect: 0 < score < 100 | pass: PDF-only 88.9, open but semantically wrong 85.2, unfindable 83.3, late and irregular 83.3 |
| open but wrong ≤ correct PDF-only | pass |
| invariance to duplicated D6 checks, producer, file splitting | pass |
| bounded (600 random test countries) | pass, 0 violations |
| monotone (600) | pass, 0 violations |
| score between the unknown bounds | pass |
| empty file gains ≤ 2.8 points | pass (2.8) |
| **coverage, adversarial:** perfect files covering 2% of the population score < 50 | pass: 2% → 29.0, 10% → 33.9, 38% → 51.0, 50% → 58.3, 90% → 82.8, 100% → 100 |
| coverage is monotone | pass |
| a full PDF release guarantees D1, not D2 | pass |
| IDP: S7 applicable but unpublished < 100, core-6 = 100 · not applicable = unchanged | pass (91.3 / 100) |

## 4. Results (v2.2)

| | Romania | Bulgaria* | Poland* |
|---|---|---|---|
| D1 · D2 · D3 · D4 | 75.0 · 18.8 · 33.7 · 15.0 | 75.0 · 20.8 · 45.1 · 36.3 | 100.0 · 79.2 · 53.5 · 41.7 |
| D5 · D6 · D7 | 66.7 · 33.3 · 80.0 | 58.3 · 91.7 · 60.0 | 83.3 · 91.7 · 80.0 |
| I1 · I2 · I3 | 77.5 · 39.6 · 24.4 | 67.5 · 56.9 · 40.7 | 90.0 · 84.7 · 47.6 |
| **Score v2.2** | **47.2** | **55.0** | **74.1** |
| 90% interval (20,000 draws) · P(≥ 50) | 31.3–67.6 · 0.38 | 44.0–65.2 · 0.78 | 56.6–87.6 · 0.99 |
| bounds for unknowns | 42.1–55.4 | 39.2–72.4 | 65.1–83.1 |
| v2.1 · v1 | 43.7 · 49.8 | 55.0 · 53.4 | 74.1 · 76.5 |

\* AI-assisted codes, checked blind by two people and adjudicated. Romania's per-statistic codes started as AI-assisted extractions from archived files; all of them were then coded blind by two team members, and their disagreements were adjudicated at source by two University of Bucharest professors (8–9 December 2026).

**Why Romania fell from 43.7 to 35.5** (before the source check of 3 December 2026, which raised it to 42.5, then to 45.8 after the human check of 6 December, and to 47.2 after the full human adjudication of 8–9 December)**.**
- v2.1 credited the CA and PT sheets as if they covered all of S1 and S5. They do not: 38.5% and 0% respectively (§2).
- Bulgaria's and Poland's structured releases cover their full populations, so their scores do not change.
- This is a correction of a validity error, made after an adversarial scenario exposed it ("perfect files for 2% of the population" scored high in v2.1). It is not tuning.

**Paired country differences** (point 11): 20,000 common methodological scenarios are applied to all countries at once; unknowns are drawn per country.

| | Mean | 90% interval | P(difference > 0) |
|---|---|---|---|
| Romania − Bulgaria | −7.5 | −17.6 to 5.4 | 0.16 |
| Poland − Romania | 26.5 | 15.2 to 39.3 | 1.00 |
| Poland − Bulgaria | 19.1 | 8.8 to 27.6 | 1.00 |

- Poland is clearly above both other countries.
- Bulgaria is ahead of Romania in 84% of scenarios; the interval still includes 0, so the gap is **not firm**.
- Coding uncertainty beyond the unknown codes is not included; all three countries use the adjudicated codes.

**Policy path (Romania, 18 proposals):** 12 proposals → 84.6; 14 → 92.9; all 18 → 100. Full path: 49.0, 52.8, 55.3, 62.8, 71.9, 71.9, 75.2, 77.1, 79.6, 81.4, 81.4, 84.6, 92.0, 92.9, 96.5, 98.1, 98.1, 100.0.
- Three steps add 0 points: proposal 6 (a direct link from the IGI statistics page to the files), 11 (stable statistics pages) and 17 (stateless persons by age). After the human adjudication of 8–9 December these are already in place in Romania's codes, so they are kept in the list for completeness but are not asks.
- Proposal 2 (publish applications for all citizenships) and proposal 5 (publish the temporary-protection stock, labelled as a stock) raise coverage to 1.
- Eurostat already receives decisions, pending cases and temporary protection by citizenship, sex and age. The protection stock (`migr_resvalid`) has citizenship only, so sex and age there would be new tabulations. The age of stateless persons was not verified.

**Diagnostics (outside the score).**

| | Romania | Bulgaria | Poland |
|---|---|---|---|
| D1 conditional on production | 83.3 | 100.0 | 100.0 |
| full-population coverage of structured releases | 33.3 | 33.3 | 83.3 |

## 5. Aggregation and global sensitivity

| | Mean of 3 (headline) | Geometric | Mazziotta–Pareto | Minimum |
|---|---|---|---|---|
| Romania | 47.2 | 42.1 | 36.6 | 24.4 |
| Bulgaria | 55.0 | 53.9 | 52.8 | 40.7 |
| Poland | 74.1 | 71.3 | 69.3 | 47.6 |

- **Order:** Poland, Bulgaria, Romania under every rule.
- **Romania's uneven profile:** I1 77.5 against I3 24.4. Rules that limit compensation therefore lower Romania most (Mazziotta–Pareto −10.6, against −2.2 for Bulgaria). The arithmetic mean stays the headline for transparency, and it is the *most favourable* rule for Romania.

**Sobol total-effect indices** (N = 4,096 per matrix):

| Source | Romania | Bulgaria | Poland |
|---|---|---|---|
| indicator weights | 0.81 | 0.26 | 0.75 |
| selection of statistics | 0.06 | 0.06 | 0.02 |
| value of a "partial" code | 0.00 | 0.00 | 0.03 |
| unknown values | 0.12 | 0.74 | 0.28 |
| D6 slot selection | 0.01 | 0.00 | 0.00 |
| lag thresholds · D6 tolerance | 0.00 | 0.00 | 0.00 |

- For Romania and Poland most uncertainty is normative (the weights), most of all for Romania, where the indicators are far apart. For Bulgaria the unknown codes dominate (0.74): many of its breakdowns and lags stayed unknown after adjudication.
- Coding uncertainty is a separate source; only two-person validation can measure it.

## 6. Benchmarks: development set and independent test set

**Development set** (`benchmark_injectii.py`, Romania's real Eurostat series, seed 20261201, about 1.5% noise; unchanged from v2.1):
- Our rules: precision 0.95, recall 1.00, F1 0.98, false alarms on negative controls 0.15.
- Without an external reference: F1 0.79 and false alarms 1.00.

**Analysis of the 27% false alarms (point 5).**
- The false alarms on legitimate rounding and revisions are *not* caused by small months; Romania's series has none below 50.
- The cause is **multiple testing**. The monthly rule applies one test to each of 58 months. A rare per-month exceedance (≈ 0.6%) gives about 30% of clean files at least one flagged month (101 flagged months in 300 clean files).
- The v2.2 monthly rule tolerates the larger of twice the rounding limit (5) and 10%. It was chosen **on the development set only**.

**Independent test set** (`benchmark_independent.py`). Everything differs from the development set:
- **Countries:** Bulgaria and Poland, from archived Eurostat JSON.
- **Seeds and noise:** 101, 202 and 303; noise 0.5%, 1.5% and 3%.
- **New scenario types:** first-time/total mix, partial-period file, real cumulative series (asytpfm), real shock in both series.

Detectors are frozen; nothing was tuned on this set.

| Detector | F1 (noise 0.5 / 1.5 / 3%) | False alarms (0.5 / 1.5 / 3%) |
|---|---|---|
| our rules, v2.1 monthly rule (frozen) | 0.99 / 0.98 / 0.83 | 0 / 0.07 / 0.84 |
| our rules, v2.2 monthly rule | 0.99 / 0.99 / 0.98 | 0 / 0 / 0.05 |
| availability only · volume only | 0.18 | 0 |
| timeliness only | 0.33 | 0 |

**Limits.**
- The v2.1 rule collapses at 3% noise; the v2.2 rule does not.
- First-time/total mixes are the hardest case (recall 0.77–0.90).
- Both sets were built by us from real series. They show that the rules detect what they specify, on unseen countries and noise. They are not evidence of performance on unseen *real* defects.

## 7. D7: reproducible portal search protocol (point 4)

**Protocol** (`cautare_portaluri.py`):
- Queries are fixed per statistic in the national language, and relevance rules (keywords; producer for Romania) are fixed before running.
- k = 10. Raw JSON is archived for every query (`analysis/v2/cautare/2026-11-30T1009/`), and the search is repeated.

| | Success@1 | Success@10 | MRR | Identical on repeat |
|---|---|---|---|---|
| Romania (data.gov.ro) | 0.50 | 0.50 | 0.50 | yes |
| Poland (dane.gov.pl) | 0.00 | 0.33 | 0.08 | yes |
| Bulgaria (data.egov.bg) | not measurable: the API returned 403 | | | |

**Decision: diagnostic, not scored.** The reasons:
1. It measures only the open-data portal, not the producer's site, so it is not institution-neutral, which D7 must be.
2. Keyword relevance is crude, so a human must judge the archived results (human task 6).
3. One of the three countries cannot be measured, so it cannot be used to compare countries.

The results are reported as supporting evidence for D7's "portal" element.

## 8. Correspondence matrix

| Organisers' requirement | Standard | Component | Evidence |
|---|---|---|---|
| "publicly available" | ODIN coverage, SPI P2, GSBPM 7.1 | D1 (with coverage) | coding sheet, evidence register |
| "machine-readable formats with appropriate metadata" | ODIN openness | D2 | catalogue, file tests |
| "timely" | ESS timeliness and punctuality; required periodicity | D3 | release dates |
| "appropriately disaggregated" | IRRS/IROSS, SDG 17.18.1 | D4 | sheets CA, PT; census 1.18 |
| "documented" | ESMS/SIMS | D5 | H1, H2 |
| (implicit) can the figure be trusted | ESS coherence | D6 | Eurostat series |
| "can users find" | FAIR findable, GSBPM 7.4 | D7 (+ search protocol, diagnostic) | site checks, archived search JSON |
| "confidentiality-protected" | ESS SDC handbook, do no harm | contextual flag (§2.5) | H5 |
| IDPs (IRIS/EGRISS) | IRIS | S7 where it applies | §2.4 |

## 9. Human validation: what is ready, what is not

**Ready.**
- The lab has tasks E, V, P, A, R, B, C, D, G and F, coded independently by two annotators.
- Each item shows:
  - the criterion;
  - the exact passage and page;
  - the archived file and the official link;
  - an explanation of every option;
  - "unknown" and "temporarily inaccessible";
  - notes.
- References appear only after the coder locks the task.
- Navigation added in v2.2, to save time without reducing the sample:
  - "next unanswered" (button and key N);
  - remaining items and minutes in the progress bar;
  - resume at the first unanswered item;
  - Alt+← and Alt+→, Enter, S, U and 1–9.
- Adjudication (`adjudecare.html`) works only after both coders lock. Original answers stay unchanged.
- The analysis script `calculeaza_validare.py` computes κ, α, AC1, confusion matrices and Wilson precision, and recomputes the score per coder.

**Not done:** no two-person coding yet. Inter-coder reliability is therefore **not established**. *Update, 8 Dec 2026:* two team members have since coded tasks E, V and P blind; agreement between them is κ 0.65, 0.50 and 0.49, and all disagreements were adjudicated at the source on 8 December 2026; the scores use the adjudicated codes (`OUTSTANDING_VALIDATION.md`).

### 9.1 How much the coder, the agreement measure and the weights matter (added 9 Dec 2026)

**Score with each coder's codes alone** (`validare/scor_pe_codor.py`, output `validare/rezultate/scor_pe_codor.json`). The same pipeline as the published result (final codes of tasks E, V, P → `fisa_din_coduri_umane.py` → coding sheet → scorer), run three times. The script first checks that the adjudicated codes rebuild the published sheet exactly.

| Country | Coder A only | Coder B only | Adjudicated (published) | Spread | Categories |
|---|---|---|---|---|---|
| Romania | 55.8 | 49.2 | 47.2 | 8.6 | high, low, low |
| Bulgaria | 47.7 | 49.1 | 55.0 | 7.3 | low, low, high |
| Poland | 67.5 | 57.9 | 74.1 | 16.2 | high in all three |

- **The choice of coder moves the score by 7 to 16 points, and for Romania and Bulgaria it can change the category.** Coding uncertainty is therefore of the same order as the uncertainty from the weights; the adjudication at the source is what the published result rests on.
- Romania: coder A credited structured national releases that the adjudication did not keep (the IGI open-data sheet for S3 and, under the reference-window rule of 9 December, S4) and coded the S1 file as covering the whole population; coder B is close to the adjudicated result. Of the 23 Romanian items with a disagreement or a correction, the final code is B's in 15, A's in 3, and neither in 5 (3 window corrections, 2 adjudications).
- These spreads are not in the Monte Carlo interval, which varies the unknown codes but takes the adjudicated codes as given. They are reported here, next to it.
- An earlier per-annotator recomputation in `raport_validare.json` (task V only, on the codes before adjudication) gave Romania 41.6 and 42.2; the figures above use all three tasks and the published pipeline, and replace it.

**Agreement measures side by side** (`validare/rezultate/raport_validare.json`, all options, nominal):

| Task | Items | Raw agreement | Cohen's κ | Gwet's AC1 | Krippendorff's α |
|---|---|---|---|---|---|
| E · D1–D7, Romania | 42 | 71.4% | 0.65 | 0.68 | 0.65 |
| V · per-statistic checks | 108 | 55.6% | 0.50 | 0.53 | 0.49 |
| P · Bulgaria and Poland | 50 | 56.0% | 0.49 | 0.51 | 0.49 |

AC1 is only slightly above κ, so the moderate agreement is not an artefact of skewed categories (the case AC1 corrects): the two coders genuinely read part of the evidence differently.

**Weights closer to equal** (`rezultate_v2.json` → `ponderi_in_jurul_egalitatii`). The main Monte Carlo draws the three weights from Dirichlet(1), where any split is as likely as equal thirds. The same 20,000 scenarios with Dirichlet(α, α, α):

| α | a weight lies in (90%) | Romania: 90% interval | Romania: share below 50 | Bulgaria: share below 50 | Poland: share below 50 |
|---|---|---|---|---|---|
| 1 (main analysis) | 0.03–0.78 | 31.2–67.7 | 61% | 21% | 1% |
| 2 | 0.08–0.66 | 34.7–62.4 | 63% | 16% | 0% |
| 5 | 0.15–0.54 | 38.3–57.2 | 68% | 10% | 0% |
| 10 | 0.20–0.48 | 40.6–54.7 | 72% | 7% | 0% |

For a reader who accepts that the three questions matter about equally, Romania is "low" in about 7 of 10 scenarios instead of 6; the interval still crosses 50, because the six unknown codes remain. The main result stays α = 1.

### 9.2 What the bands mean: anchor profiles (added 9 Dec 2026)

The bands (very low < 25 ≤ low < 50 ≤ high < 75 ≤ very high) are IncNav conventions, not calibrated thresholds. Since 10 December 2026 “very high” also needs D4 ≥ 25 (the disaggregation floor): a score of 75 or more with D4 below 25 is reported as “high”. The floor changes no score and no band of Romania, Bulgaria or Poland. To show what they separate, `analysis/v2/profiluri_ancora.py` writes synthetic coding sheets for typical publishing practices and scores them with the published scorer (output `rezultate_profiluri_ancora.json`). The profiles come from the rules alone, not from Romania.

| Profile (6 core statistics) | Score | Band |
|---|---|---|
| nothing published nationally (data sent to Eurostat only) | 0.0 | very low |
| two of six statistics, in PDF reports, late and irregular, little metadata | 21.1 | very low |
| all six, but only as PDF reports, late and irregular, no breakdowns | 37.5 | low |
| all six as open structured files, late (within 2× the deadline), totals only | 64.6 | high |
| all six as PDF reports, on time and regular, totals only, documented | 72.2 | high |
| all six as open structured files, on time, totals only, documented | 83.3 | high (disaggregation floor; very high without it) |
| all six as open structured files, on time, with every breakdown, documented | 100.0 | very high |

Read this way: **very low** means almost nothing reaches the public at home; **low** means the statistics exist nationally but mostly as late, irregular reports; **high** means all of them are published either on time or as open data; **very high** means open, structured, timely and documented. Romania (47.2) sits between the "late PDF reports" and the "timely PDF reports" profiles, which matches its mix: one open timely file, the rest in reports or unknown. The profiles also showed a limit stated in §5: the arithmetic mean is compensatory, so a country with timely open totals and no breakdowns at all reached "very high" (83.3). For EGRISS, breakdowns are essential, so the band now has a floor: "very high" needs D4 ≥ 25, and this profile is "high". The score is unchanged, and the user measure U and D4 are still reported beside it.

## 10. Residual risks

| Risk | Effect | Mitigation | Owner |
|---|---|---|---|
| No inter-coder reliability | validation criterion | tasks V and E, about 1.5 hours per person | team |
| Methodology changed four times (v1 → v2.2) | "moving target" objection | each change tied to a test or adversarial scenario; all versions kept and shown | team |
| v2.2 lowers Romania by 8 points | "late change" | §4: a validity correction, with the scenario that exposed it | team |
| Channel-level D5 and D7 give a residual 29 at 2% coverage | over-credit for negligible coverage | proved and stated (P6); score stays < 50 | — |
| AI-assisted extraction of codes | "AI did the coding" | stated everywhere; task V | team |
| moderate agreement between the two coders (κ 0.49–0.65, AC1 0.51–0.68) | reliability; with one coder's codes alone Romania would score 49.2 or 55.8 (§9.1) | tasks E, V, P, adjudicated at source; per-coder scores published | an external coder |
| Benchmarks built by us | "self-fulfilling" | independent test set, frozen rules, limits stated | — |
| Weights drive 75–81% of the variance (Romania, Poland) | arbitrariness | Poland is first under 4 aggregation rules | — |

## 11. Final adversarial evaluation per official sub-criterion (point 14)

The full per-criterion table, with the reason for each possible point loss, its evidence and the remedy, is in `JURY_GUIDE_SCORING_MAP.md §Adversarial`. **We do not claim the maximum for any category.** Every category still has a named gap, and the largest, shared by all of them, is the absence of two-person validation.
