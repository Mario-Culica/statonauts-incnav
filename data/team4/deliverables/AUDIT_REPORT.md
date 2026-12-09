# Audit report · IncNav Data Dissemination · Statonauts (Team 4)

> **Historical record (methodology v1, 27–28 Nov 2026).** This audit was run on the v1 version (49.8). The current headline is methodology v2.2: Romania 47.2 (90% interval 31.3–67.6, after the source check of 3 December and the human check of 6 December 2026), Bulgaria 55.0, Poland 74.1; see `METHODOLOGY_AUDIT_V2.md`.

**Audit date:** 27–28 November 2026. **Scope:** the working version of the project (score 49.8 with the ODIN cap on D3; the 7 components D1–D7 grouped into 3 indicators I1–I3; channel and language diagnostic C1–C5).
**Data:** the original snapshot accessed on 24.11.2026 (unchanged). **Execution:** Python 3.12.10 on Windows 11 (all 13 scripts of `run_all.sh`) and the browser audit `audit.html` (JavaScript, same engine as the app).

> **In short.** We reproduced the whole project from the raw data and checked every important figure. Most figures reproduce exactly. We found and corrected 33 issues: outdated p-values (0.051 instead of 0.077), a wrong rounding bound (±30 instead of ±24), over-strong interpretations (H2 “419 exits a month”, H2a, the “permanent” switch in H1, “all the rise in the recognition rate is composition”), wrong statements about sources (“no warning in the metadata”, “the official EGRISS list”, the one-to-one mapping to GSBPM) and a confidentiality risk on re-running (names of persons in the NMF topic). The v1 score stays **49.8**, and its classification (“low, on the threshold”) is robust to every corrected D3 variant.

---

## 1. How the audit was done

1. **Full reproduction.** All analysis scripts were rerun on the archived snapshot, and every numeric value in the regenerated JSON outputs was compared with the archived outputs (`analysis/audit/compara_reproducere.py` → `analysis/audit/reproducere_comparatie.json`).
2. **Independent recomputation in the browser.** `audit.html` + `analysis/audit/audit.js` recompute H1, H2, H4, H5, the Dirichlet moments, the D3 variants, exact Shapley values and the Pareto frontier from the published files, and run 15 property tests (`analysis/audit/audit_results.json`, produced by `scripts/run_audit.sh`).
3. **Corrected and extended analyses in Python.** `analysis/audit_v2.py` (A1–A10) adds the analyses the original scripts did not have, without changing them (`analysis/audit/audit_v2_rezultate.json`).
4. **Source check.** `analysis/audit/verifica_surse.py` searched the archived IRRS, IROSS and Eurostat metadata PDFs for the passages behind our methodological claims (`analysis/audit/verificare_surse.json`).
5. **Preservation.** Before anything was regenerated, all outputs, notebooks, the evidence inventory and the deliverables were copied to `data/team4/_legacy/2026-11-27_inainte_de_audit/`.

## 2. Dependency map

```
Raw snapshot (24.11.2026; SHA-256 in DATE_BRUTE_manifest.csv)
  eurostat_RO/ · IGI/ · INS_TEMPO/ · UNHCR/ · data_gov_ro/ · DATA_USE/ · comparatie_tari/ · Surse_complementare/ · EGRISS/
      │
      ├─ _evidenta/build_inventar.py ──────────────► _evidenta/inventar_dovezi.csv (333 evidence records)
      ├─ analysis/input/coding_sheet_core_statistics.csv (manual coding, evidence per cell)
      │
      ├─ analysis/pipeline.py ─────────────────────► analysis/out/results.json  (D1–D7, coherence C01–C13, Monte Carlo, series)
      │      └─ read by: team4-engine.js (app score, I1–I3, 14 interventions) · statistica.py · build_app.py · build_notebook.py
      ├─ analysis/statistica.py ───────────────────► statistica/rezultate.json, teste_primare_holm.csv (H1–H7, Holm family of 8)
      ├─ analysis/eda.py · ml.py · nlp.py ─────────► eda/, ml/, nlp/ (E1–E10, M1–M4, N1–N6)
      ├─ analysis/comparatie_tari.py · validitate.py · accesibilitate.py · validare_kappa.py ─► tari/, validitate/, accesibilitate/, kappa
      ├─ analysis/audit_v2.py (new) ───────────────► audit/audit_v2_rezultate.json (A1–A10)
      │
      ├─ analysis/build_app.py ────────────────────► analysis/app/index.html (supplied Team 4 app)
      ├─ analysis/build_notebook.py + nbconvert ───► notebooks/IncNav_Dissemination_Romania.{ipynb,html}
      └─ scripts/build_analysis.py ────────────────► analiza.html (website, "Analiza completă")

Website (static): index · explorator (explorer.js, C1–C4 channel index, map) · laborator (laborator.js + team4-engine.js)
  · metodologie · politici · juriu · reproducere (JS re-run of the engine) · audit.html (audit.js) · assistant.js
Deck: deck/pitch-10min/index.html (the only pitch since 9 Dec 2026; the earlier decks and build_deck.sh were removed)
Deliverables: data/team4/deliverables/*.md (+ PDFs rendered from print.html)
```

**Two scoring implementations exist** (Python `pipeline.py` and JavaScript `team4-engine.js`). A10 and the browser test confirm they give identical components (D1 66.7, D2 25, D3 66.7, D4 30, D5 64.3, D6 46.2, D7 50) and the same score (49.843). The channel index C1–C4 is a third, separate implementation (`explorer.js`), used only as a diagnostic.

## 3. Issues

Severity: **critical** = a headline result was wrong or stale; **high** = a reported statistic or interpretation was wrong; **medium** = a claim was stronger than the evidence or a reproducibility failure; **low** = labelling or consistency.
Status: **resolved** = corrected and checked against regenerated outputs; **documented** = the difference is legitimate and is now explained; **pending** = needs human work or unavailable resources.

| ID | Sev. | Files | Original claim / implementation | Problem and evidence | Correction implemented | Impact | Status |
|---|---|---|---|---|---|---|---|
| AUD-01 | critical | `analysis/out/results.json` (`sensitivity`), `statistica/rezultate.json` (H7), 3b, 3, 3_EN, analiza.html | Monte Carlo block and H7 run without the ODIN cap: 54.6, [41.5; 69.2], P(high) 0.68; H7 P = 0.6985, “D3 dominates (ρ = 0.715)” | The archived outputs predated the ODIN cap in `pipeline.py`; the cap had only been added as a manual block. Regenerated outputs differ in 37 + 12 values (`reproducere_comparatie.json`). | Reran pipeline.py and statistica.py: 49.8, [52.8; 58.9], P(high) 0.501; H7 P = 0.506, [40.0; 58.7], D2 most influential (ρ = −0.585), D3 ρ = 0.382. Old block kept as `sensitivity_capped_odin` with a note. Texts corrected. | Classification unchanged (“low, on the threshold”); the “D3 dominates” finding is withdrawn for the capped score | resolved |
| AUD-02 | high | 3b, 3, 3_EN, `analysis/app/template.html` | H3b p_Holm = 0.051 (“borderline”) | `statistica/teste_primare_holm.csv` gives 0.0771 (Fisher 0.0257 × 3 in the 8-test Holm family). 0.051 came from an older, smaller family. | Corrected to 0.077, “not significant after Holm”. | H3b downgraded | resolved |
| AUD-03 | high | 3b, 3, 3_EN, app | H1 McNemar p_Holm = 2.4·10⁻⁴ (and Wilcoxon 1.3·10⁻⁴); p = 6.1·10⁻⁵ not labelled | CSV gives 3.03·10⁻⁴ and 1.57·10⁻⁴. The exact p = 6.06·10⁻⁵ is **one-sided** (254/2²²); two-sided = 1.21·10⁻⁴. Direction chosen after inspecting the data. | Values corrected; one-sided/two-sided stated; H1–H6 labelled post-hoc. Block bootstrap (blocks 3 and 6) for temporal dependence: share of Ukrainian-compatible months 0.91, 95% CI [0.73; 1.00]. | Conclusion holds, wording weaker | resolved |
| AUD-04 | high | 3, 3_EN, 3b | “The coverage switches in July 2026”; PELT finds “the switch” | Month-by-month table (`audit_results.json`, H1): July and August 2026 match the total; **September and October 2026 match Ukrainians again**. A single PELT break describes a temporary episode as permanent. | A1: no-change / permanent / temporary-window / two-break models (BIC), binary “closer to total” indicator (only Jul–Aug = 1), PELT penalty × minimum-segment grid. Texts say “temporary”. | H1 reformulated: Ukrainians 20/22 months, temporary exception Jul–Aug 2026 | resolved |
| AUD-05 | high | 3b, 3, 3_EN, 2b, 4_REPLICATION, app, notebook | H4: maximum rounding error ±30 a year; z-test p = 6·10⁻⁴¹ | With integer true values rounded to the nearest 5, each month is off by at most 2, so a year by at most **±24**; ±30 is the continuous approximation. Under the rounding model, |gap| > 24 has probability exactly 0, so normal p-values of 10⁻³⁰–10⁻⁴¹ are meaningless. | Deterministic argument replaces the z-test (kept as historical). 2023 (+57) and 2024 (+67) exceed 24; 2022 (+9) and 2025 (+14) do not. Notebook and app texts changed. | Conclusion unchanged, now certain rather than probabilistic | resolved |
| AUD-06 | high | 3b, 3_EN, notebook | H2: “the intercept shows about 420 exits a month”; “retention 93%” | Stock–flow identity S_t = S_{t−1} + G_t − E_t + A_t: aggregates identify only G_t − ΔS_t = E_t − A_t ≈ 419 − 0.02·G_t. No joint test of a = 0, b = 1 had been run. “Retention” implies following persons. | Joint F(2, 52) = 25.8, p = 1.7·10⁻⁸; HAC Newey–West (lags 1, 3, 6) p < 10⁻¹²; DW 1.85, Ljung–Box p = 0.97, Breusch–Pagan p = 0.69; robust to dropping the first 3 months and influential points; sup-F (Chow) 9.2 < 11.7. Renamed to “stock-to-cumulative-grants ratio”. | “Not a pure cumulative” confirmed; “exits” withdrawn | resolved |
| AUD-07 | high | 3b, 3_EN, notebook | H2a: zero falls in 54 months, binomial p = 0.001 | The pooled binomial assumes all countries share one fall probability; country shares are overdispersed. Beta-binomial: P = 0.25 (method of moments, JS) and 0.13 (ML, Python). | H2a reclassified as exploratory. | Finding weakened | resolved |
| AUD-08 | medium | 3b, 3_EN | H3a: Mann–Whitney on 83 weekly vs 27 monthly files | 83 weekly files were uploaded on 22 dates: file-level tests are pseudoreplicated. | A3: batch-level Mann–Whitney p = 0.13; batch bootstrap of the median difference 7 days, 95% CI [−8; +18]. Non-significance no longer read as equality. | “Inconclusive” | resolved |
| AUD-09 | medium | statistica.py (H5), 3_EN, 3b | H5 exact binomial against p₀ = 0, p = 1·10⁻¹¹⁰, inside the Holm family | A null of exactly 0 is rejected by any small cell; the test carries no information. CA vs PT also differ hugely in population size, so the Fisher test (p = 1.1·10⁻¹⁸) does not show different protection policies. Holm on the 6 tests without H4-z and H5 gives the same adjusted p for the remaining tests. | H5 reported descriptively (81% of non-zero CA cells; Wilson CI 67–90%); A4 adds a **synthetic** privacy–utility experiment. Original test kept, labelled. | H5 now a screening flag | resolved |
| AUD-10 | medium | 3_EN, 3 | “No warning appears in the metadata” about rounding | The Eurostat ESMS files for migr_asyapp and migr_asytp say “Data are rounded to the nearest 5” (p. 1; `verificare_surse.json`). They do not state that parts may not add up. | Claim corrected: rounding documented at dataset level, non-additivity not stated. | Weaker D5 critique of Eurostat | resolved |
| AUD-11 | medium | 1, 1b, 2b, docs RO/EN, juriu, metodologie, deck method slide | “The 6 EGRISS core statistics” | IRRS presents “an extensive list of stock and flow statistics … that countries are encouraged to produce”; “core” in IRRS refers to survey topics and integration indicators. No official exhaustive core list for dissemination exists in the archived sources. | Rephrased as “an operational selection by Statonauts, informed by IRRS and IROSS”. | Content-validity claim made accurate | resolved |
| AUD-12 | medium | 2b | “One indicator per GSBPM 7 sub-process” | 7 components cannot map one-to-one onto 5 sub-processes (7.1–7.5). | Rewritten as a conceptual frame with a partial mapping. | — | resolved |
| AUD-13 | medium | 3, 3_EN, N6 files | NLP: “precision validated manually: 85% extraction, 97.5% decision” | The validation sample’s verdicts (8 “difference > 5%”) do not match the current rules (0 of 10 comparable figures above 5%), so it was coded on an earlier rule version; the second coder is AI-assisted; 28 of 40 cases are one class; κ = 0.25 at 87.5% agreement is the prevalence paradox (PABAK 0.75). | Texts now state these limits; balanced accuracy and PABAK reported. Fresh human annotation prepared as pending (OUTSTANDING_VALIDATION.md). | NLP validation downgraded to “awaiting independent validation” | pending |
| AUD-14 | medium | nlp.py, nlp_rezultate.json | Topic T7 (RO) redacted by hand | Rerunning nlp.py regenerates T7 with **personal names** from an author list. | Automatic redaction in nlp.py using SHA-256 hashes of the name tokens (`analysis/input/redactare_termeni_sha256.txt`; no names in clear). Regenerated outputs scanned: no name tokens. `N5_topicuri_ro.png` still withheld. | Do-no-harm guaranteed on rerun | resolved |
| AUD-15 | medium | nlp.py lines 170–172 | Values below 20% of the annual total flagged as “possible sub-total” | Circular for H1: a genuine undercount would be classified as a subpopulation by size alone. | Interpretation corrected (flag is a triage signal; scope decided from the sentence text, column `scope_specific`). Code unchanged to keep results comparable. | — | documented |
| AUD-16 | low | 3, 3_EN, analiza | 27,775 vs 27,745 asylum applications | Not an error: 27,775 = Eurostat TOTAL; 27,745 = FRST (27,065) + SSEQ (680); each cell rounded to 5 independently (`audit_results.json`, cereri_totaluri). | Both kept, with the definition. | — | documented |
| AUD-17 | low | nlp.py vs reports | 8 NMF topics vs 7 reported | 8 computed; one Romanian topic withheld (names). Stability across seeds (random init) 0.91–0.97; UMass coherence reported (A9). | Labelled. | — | documented |
| AUD-18 | low | 3 | “11 manual coherence checks” | The current list has 13 (C01–C13). | Corrected. | — | resolved |
| AUD-19 | low | docs, deck, registru vs 3b | Small cells “5 of 38” vs “34 of 96” | Different universes: 5/38 = non-zero cells under 5 in the latest IGI files (Aug–Oct 2026) used by the explorer’s protection gate; 34/96 = H5 over all 54 + 54 cells of the CA and PT sheets. | Explained here and in the registry. | — | documented |
| AUD-20 | low | Data Use texts | “3 of 24 statements have a source” vs H6 “3/15 and 0/1” | 24 = four documents (SNI 2026, SNI 2021, PN AMIF, AMIF report: 15 + 1 + 8 + 0); H6 compares only the two strategies (16). Comparing strategies statistically with n = 1 is not meaningful (H6 withdrawn). | Explained. | — | documented |
| AUD-21 | medium | run_all.sh, scripts | run_all.sh fails on Windows | (a) cp1252 console: UnicodeEncodeError on diacritics; (b) `open()` without encoding; (c) venv uses `Scripts/` not `bin/`; (d) `jupyter-nbconvert.exe` blocked by an Application Control policy; (e) missing kernel `incnav-venv`; (f) MAX_PATH (260) for deep folders. | run_all.sh sets PYTHONUTF8, detects bin/Scripts, registers the kernel, calls `python -m nbconvert`, runs audit_v2. (f) documented: run from a short path. | Reproducible on Windows | resolved |
| AUD-22 | low | requirements.txt | Python 3.9 assumed | Tested on 3.12.10 only. openpyxl not needed (pipeline reads XLSX itself; xlrd for .xls). | `requirements-lock-py312-windows.txt` added. 3.9 marked untested. | — | resolved / pending (3.9) |
| AUD-23 | low | docs vs results.json | Interval 39.7–58.8 | Python pipeline gives 58.9, the JS check 58.8 (different random generators, same procedure). | Published value kept at 58.8 (what reproducere.html checks); Python value stated in the analysis reports. | — | documented |
| AUD-24 | medium | pipeline.py, team4-engine.js | D3 = 100 before the cap | D3 is computed on the only structured monthly series (median delay 14 days, 24/24 months). Variants (`audit_results.json`, D3): per release 97.2; over the 6 applicable series with missing = 0: 50 (score 47.5); conditional on produced series: 100 (54.6 without cap). | Scoring rule unchanged (decision fixed before the audit); all corrected variants keep Romania “low”. | Classification robust | documented |
| AUD-25 | low | laborator.html | “combined effects do not add up simply” | Exact Shapley over 4,096 subsets (12 interventions): individual gains 47.17 vs combined 47.23. After adding interventions 13–14 (28.11.2026, 16,384 subsets): individual 50.93 vs combined 50.16, because definitions (0) and reconciliation (13) overlap on D6 (interaction −0.83). | Text corrected; Shapley table on audit.html. | — | resolved |
| AUD-26 | high | 3, 3_EN | E5: “the rise in the crude recognition rate is a composition effect” | A non-significant GLM year coefficient does not show that all of the change is composition. Kitagawa 2022→2025: +0.29 = 0.23 composition (78%) + 0.07 within citizenships (95% CI 0.04–0.09). | Texts say “mainly composition”, with the decomposition. | Finding refined | resolved |
| AUD-27 | low | eda.py, notebook | Backlog “months of inflow” | Not an observed waiting time; Little’s law needs stationarity (CV of monthly inflow 0.94 over 24 months). | Named “pending stock / mean monthly inflow”; assumption stated (A7). | — | documented |
| AUD-28 | low | ml.py | M2 contamination 0.01; M3 k = 3 clusters | Contamination 0.005–0.05 gives 5–10 alerts (Jaccard 0.63–1.0 vs 0.01); M3 bootstrap ARI median 0.87 (90% 0.38–1.0), leave-one-country-out ARI ≥ 0.76; strongly correlated features (volatility–drawdown 0.94). | A8 added; clusters labelled descriptive. | Exploratory | documented |
| AUD-29 | low | audit_v2 A9 | NMF stability | First check used a deterministic initialisation (stability trivially 1.0). | Re-run with random initialisation: 0.91–0.97. | — | resolved |
| AUD-30 | medium | validitate.py | SPI validity vs worldwide variability | The worldwide SPI series is not in the snapshot, so the same SPI variable cannot be compared between Europe and the world offline. | Not done; listed as pending. | Convergent validity remains not demonstrated | pending |
| AUD-31 | low | team4-engine.js vs pipeline.py | Two scoring implementations | Identical (A10 and browser test). | Test added. | — | resolved |
| AUD-32 | low | analiza.html, analysis/app, notebook | Generated pages could hold hand edits | Regenerated from scripts and diffed: only corrected values and floating-point noise (≤ 1e-13) differ. | Regenerated pages installed. | — | resolved |
| AUD-33 | low | team4-engine.js | D6 and duplicate checks | D6 is invariant to the order of checks but not to duplicated checks (property test). | Rule documented: deduplicate the coherence list before scoring. | — | documented |
| AUD-34 | medium (new finding) | international channel; `audit_v2.py` A11 | — | The UNHCR portal series “Refugees from Ukraine recorded in Romania” (Government, UNHCR; JSON on the Romania page) doubles in July 2024 (80,654 → 162,180). Before, it differs from the Eurostat TP stock by up to −50% (median −28%) and falls in 11 months; after, it follows Eurostat within 2.5% (within 0.8% from 2025). No break note next to the series; the portal explanatory note dates from June 2023. **Correction (1 Dec 2026):** the “Population Movement Trends” dashboard on the same Romania page (https://data.unhcr.org/en/dataviz/399; data source: General Inspectorate for Border Police) does state the likely reason: since Romania joined the Schengen area for air and sea travel, the number of refugees present can no longer be calculated from border crossings, because air traffic to and from Schengen countries is no longer recorded. The note gives no date and is not linked to the series, so a reader of the series itself still sees no break note. 14 months are missing. The same series for BG, CZ, HU, PL and SK (A12) shows one-month jumps above 20% in 5 of 6 countries (PL −38% and CZ −34% in June 2023, HU +49% in April 2023, BG several; SK none); since 2025 Romania is the closest to Eurostat (≤ 0.8%), Hungary differs by up to 66%. UNHCR’s “Lives on hold #7” weights its survey on this series (p. 28). | Documented as a coherence finding on the international channel; added to metodologie, docs and the source register. Not scored (the score measures national channels). | Strengthens the D5/D6 argument: undocumented definition changes occur on both channels | documented |

## 4. Before and after

| Result | Before | After | Reason | Interpretation |
|---|---|---|---|---|
| Score | 49.8 | **49.8** | — | unchanged |
| Indicators | I1 58.4, I2 45.2, I3 48.4 | same | — | unchanged |
| Monte Carlo (pipeline) | 54.6, [41.5; 69.2], P(high) 0.68 in `results.json` | 49.8, [52.8; 58.9], P(high) 0.50 | AUD-01 | the file now matches the published score |
| H7 | P 0.6985, D3 ρ 0.715 | P 0.506, D2 ρ −0.585, D3 ρ 0.382 | AUD-01 | D3 no longer dominates |
| H1 | “Ukrainians only”, switch from July 2026, p_Holm 2.4·10⁻⁴ | Ukrainians 20/22, temporary exception Jul–Aug 2026, p_Holm 3.0·10⁻⁴ (one-sided) | AUD-03/04 | holds, worded precisely |
| H2 | “~420 exits a month”, binomial p 0.001 | net difference 419 − 0.02G; joint test p 1.7·10⁻⁸; beta-binomial P 0.13 | AUD-06/07 | “not a pure cumulative” holds; “never falls” is exploratory |
| H3a / H3b | p 0.27 / p_Holm 0.051 borderline | inconclusive / p_Holm 0.077 not significant | AUD-02/08 | weaker |
| H4 | z 11–13, bound ±30 | bound ±24, deterministic | AUD-05 | stronger and correct |
| H5 | binomial p 10⁻¹¹⁰ | descriptive 81%; synthetic privacy–utility | AUD-09 | screening flag |
| E5 | “composition effect” | 78% composition, 22% within-citizenship | AUD-26 | refined |
| NLP validation | 85% / 97.5% | same numbers, now with limits; pending fresh validation | AUD-13 | awaiting validation |

## 5. Framework mapping (official requirement vs project decision)

| Source (archived) | Requirement | How IncNav implements it | Type |
|---|---|---|---|
| IncNav Task Outline | three questions: find in open format; how often updated; how disaggregated | I1 (find), I2 (open format), I3 (how often, how detailed) | direct |
| IncNav Background paper | illustrative indicators: (1) official statistics publicly available; (2) accessible, machine-readable formats with metadata | I1 ⊃ D1; I2 ⊃ D2, D5 | direct |
| IRRS (2018) and IRRS 2024 summary | stock and flow statistics countries are encouraged to produce; disaggregation by sex and age | the 6 core statistics (operational selection); D4 breakdowns | adapted |
| IROSS (2023) §338–339 | publish statelessness statistics online with detailed metadata at regular intervals; otherwise share with UNHCR | national vs international channel (C1–C4); D5, D7 | adapted |
| ODIN (SDG 17.18.1 metadata) | openness elements; 0–100; quality elements not above coverage | D2, D7; the cap D3 ≤ D1 | adapted |
| World Bank SPI pillar 2 | data services | validity check (validitate.py) | context |
| GSBPM v5.1 phase 7 | disseminate (7.1–7.5) | conceptual frame only | adapted |
| Eurostat ESMS (migr_asyapp, migr_asytp) | “Data are rounded to the nearest 5” | H4 bound; D5 rounding element | direct |
| SDC practice | small-cell protection | do-no-harm flag; threshold 5 is a screening rule chosen by the team | original |
| Washington Group short set | disability questions | D4 disability element; intervention 11 | adapted |

## 6. Files added by the audit

`audit.html` · `scripts/run_audit.sh` · `data/team4/analysis/audit/{audit.js, audit_results.json, audit_v2_rezultate.json, reproducere_comparatie.json, verificare_surse.json, compara_reproducere.py, verifica_surse.py, input/* with SHA256SUMS.txt}` · `data/team4/analysis/audit_v2.py` · `data/team4/analysis/input/redactare_termeni_sha256.txt` · `data/team4/analysis/requirements-lock-py312-windows.txt` · `data/team4/_legacy/2026-11-27_inainte_de_audit/` · `data/team4/deliverables/{AUDIT_REPORT, CHANGELOG, FINAL_REVIEW, TEST_EXECUTION_REPORT, OUTSTANDING_VALIDATION, AUDIT_TASKS}.md`.
