# Audit task tracker (persistent)

> **Historical record (status on 28 Nov 2026, methodology v1).** The current headline is methodology v2.2: Romania 35.5 (90% interval 19.2–51.4), Bulgaria 43.0, Poland 68.3; see `METHODOLOGY_AUDIT_V2.md`.

Status on 28.11.2026. ✅ done and checked · ◐ partly done · ☐ not done (reason in FINAL_REVIEW.md §5 or OUTSTANDING_VALIDATION.md)

| Phase | Task | Status |
|---|---|---|
| 1 | Inventory, dependency map, issue list (AUDIT_REPORT.md) | ✅ |
| 2.1 | Asylum totals 27,775 vs 27,745 | ✅ legitimate (TOTAL vs FRST + SSEQ) |
| 2.2 | H1 monthly audit table; temporary scope change; 97% (2025) and 44% (Oct 2026) undercounts | ✅ |
| 2.3 | Monte Carlo probabilities 0.68 / 0.70 / 0.50 reconciled | ✅ different simulations, labelled |
| 2.4 | Indicator version history | ◐ D3 versions and the cap documented; full per-component history only in CHANGELOG/legacy |
| 2.5 | 11 vs 13 checks; 8 vs 7 topics; small cells; 3/24; countries without datasets; Holm p-values | ✅ |
| 2.5 | Central results registry | ✅ `analysis/audit/audit_results.json`, `audit_v2_rezultate.json` (tables in reports still copied by hand) |
| 3 | Source check: IRRS/IROSS “core”, Eurostat rounding, GSBPM | ✅ `verificare_surse.json`; texts corrected |
| 3 | Mapping matrix Task Outline → indicators → frameworks | ✅ AUDIT_REPORT §5 |
| 4 | D3 variants (5) and impact | ✅ |
| 4 | D1/D2/D4/D5/D6/D7 rebuilt operationalisations | ☐ need new manual coding |
| 5 | H1 one/two-sided, block bootstrap, temporary change | ✅ |
| 5 | H2 identity, joint test, HAC, diagnostics, beta-binomial | ✅ |
| 5 | H3 batches | ✅ |
| 5 | H4 deterministic bound | ✅ |
| 5 | H5 synthetic privacy–utility | ✅ (synthetic) |
| 5 | H6 fresh annotation protocol | ◐ protocol written; annotation pending |
| 5 | H7 analytical moments, α sensitivity, leave-one-out, alternative aggregations, variance decomposition | ✅ |
| 6 | Test registry with post-hoc labels | ◐ in reports and `teste_primare_holm.csv`; no separate machine-readable registry file |
| 7 | Kitagawa; Little’s law; seasonality wording | ✅ / ✅ / ◐ (publication delays not modelled directly) |
| 8 | M1 alternative change models; M2 contamination; M3 ARI, LOCO | ✅ |
| 8 | Synthetic change-point benchmark | ✅ (rounding-compatibility rule; PELT not benchmarked) |
| 9 | NLP class metrics, PABAK, subgroup-rule circularity, NMF stability | ✅ |
| 10 | Error-injection benchmark | ◐ scope change, coherence discrepancy, stock vs cumulative; other error types not implemented |
| 11 | Portal screening vs full assessment; MQA; SPI | ◐ labelled; worldwide SPI and manual pilots pending |
| 12 | Exact Shapley; Pareto frontier with hypothetical effort | ✅ |
| 13 | Bonus dimensions extensions | ☐ |
| 14 | Evidence status codes and bounds | ☐ |
| 15 | Environment, lock file, run_all on Windows, automated tests | ✅ (Python 3.9 and Linux untested) |
| 16 | App: audit page, links, Python–JS consistency | ✅ |
| 17 | Reports updated (3, 3b, 3_EN, 2b, 4, 1, 1b, docs, juriu, metodologie, deck) | ✅ |
| 18 | FINAL_REVIEW.md | ✅ |

**Next actions:** human recoding (recodare.html); fresh NLP annotation; evidence status codes; worldwide SPI download; one full manual country pilot.
