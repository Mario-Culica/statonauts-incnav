# Test execution report · 28 November 2026

> **Historical record (methodology v1, 28 Nov 2026).** The tests listed here were run on v1. The current tests are listed in `REPRODUCIBILITY_REPORT.md`. The current headline is methodology v2.2: Romania 47.2 (90% interval 31.3–67.6, after the source check of 3 December and the human check of 6 December 2026), Bulgaria 55.0, Poland 74.1; see `METHODOLOGY_AUDIT_V2.md`.

**Environment:** Windows 11 Pro, Python 3.12.10 (installed with winget), virtual environment at a short path, packages from `analysis/requirements.txt` (exact versions in `analysis/requirements-lock-py312-windows.txt`: numpy 2.0.2, scipy 1.13.1, pandas 2.2.3, statsmodels 0.14.6, scikit-learn 1.5.2, ruptures 1.1.10, PyMuPDF 1.26.5). Browser checks: Microsoft Edge (headless) and the app's built-in browser, local server on port 8769.
**Data:** archived snapshot of 24.11.2026, unchanged. The raw folders were linked read-only into a short-path working folder because of the Windows 260-character path limit.

## 1. Scripts executed

| Step | Script | Result | Time |
|---|---|---|---|
| 1 | `_evidenta/build_inventar.py` | OK | 7 s |
| 2 | `analysis/pipeline.py` | OK (first attempt failed: UnicodeEncodeError on the cp1252 console; fixed with UTF-8 mode, AUD-21) | 8 s |
| 3 | `analysis/statistica.py` | OK | 29 s |
| 4 | `analysis/eda.py` | OK | 6 s |
| 5 | `analysis/ml.py` | OK | 78 s |
| 6 | `analysis/nlp.py` | OK (after the patch, the names topic is redacted automatically) | 20 s |
| 7 | `analysis/comparatie_tari.py` | OK | 5 s |
| 8 | `analysis/accesibilitate.py` | OK (live data.gov.ro queries; same results as the archive) | 24 s |
| 9 | `analysis/validitate.py` | OK | 31 s |
| 10 | `analysis/validare_kappa.py` | OK | 10 s |
| 11 | `analysis/audit_v2.py` (new) | OK, no section errors | ~2 min |
| 12 | `analysis/build_app.py` | OK | 4 s |
| 13 | `analysis/build_notebook.py` | OK after registering the `incnav-venv` kernel (first attempt: NoSuchKernel) | ~1 min |
| 14 | `python -m nbconvert` | OK (`jupyter-nbconvert.exe` is blocked by an Application Control policy) | — |
| 15 | `scripts/build_analysis.py` | OK (32 modules, 27 charts) | — |
| 16 | `scripts/build_deck.sh` (removed 9 Dec 2026 with the earlier decks) | OK (17 slides RO, 17 EN) | — |
| 17 | `bash run_all.sh` (updated) end to end | **exit 0** (log: `analysis/audit/run_all_2026-11-28.log`) | ~6 min |
| 18 | `scripts/run_audit.sh` (headless browser) | OK, 15/15 tests | ~20 s |

## 2. Reproduction against the archived outputs

`analysis/audit/reproducere_comparatie.json` (tolerance 1e-6 relative):

| Output | Identical values | Different | Explanation of differences |
|---|---|---|---|
| out/results.json | 1,071 | 37 | the `sensitivity` block: the archive held the uncapped run (AUD-01); 8 keys of the manual `sensitivity_capped_odin` block are restored for compatibility |
| statistica/rezultate.json | 231 | 12 | H7 now uses the capped D3 (AUD-01) |
| eda/eda_rezultate.json | 156 | 0 | — |
| ml/ml_rezultate.json | 138 | 0 | — |
| nlp/nlp_rezultate.json | 382 | 2 | floating-point noise in NMF (4th decimal) |
| tari/tari_rezultate.json | 59 | 0 | — |
| validitate/validitate_rezultate.json | 60 | 0 | — |
| accesibilitate/accesibilitate_rezultate.json | 84 | 0 | — |

Two consecutive full runs gave the same values: the pipeline is deterministic.

## 3. Automated tests (browser, `audit.html`)

| Test | Result |
|---|---|
| Components in [0, 100] | pass |
| ODIN cap D3 ≤ D1 | pass |
| Score = mean of the 7 components | pass (49.843) |
| Indicators = mean of their components | pass (I1 58.4, I2 45.2, I3 48.4) |
| Invariance to the order of coherence checks | pass |
| D6 changes when a check is duplicated (inputs must be deduplicated) | pass (documents a limitation) |
| Each intervention does not lower the score | pass |
| Monotonicity over all 16,384 combinations (14 interventions) | pass |
| Dirichlet mean: Monte Carlo vs analytical (±0.2) | pass (49.78 vs 49.84) |
| Dirichlet SD: Monte Carlo vs analytical (±3%) | pass (5.69 vs 5.67) |
| Shapley efficiency (sum = combined gain) | pass (50.157 = 50.157) |
| H1 Eurostat values in the CSV = raw extract | pass (22 months) |
| H1 McNemar one-sided 6.06·10⁻⁵, two-sided 1.21·10⁻⁴ | pass |
| H2 slope and intercept reproduce statistica.py | pass |
| Base score = 49.8 | pass |

Plus: Python–JavaScript consistency of D1–D7 and the score (A10): identical. The existing reproduction page (`reproducere.html`): 11/11 checks pass.

## 4. Failures and blockers

| Item | Status |
|---|---|
| cp1252 console encoding (Windows) | fixed in `run_all.sh` |
| venv layout `Scripts/` vs `bin/` | fixed in `run_all.sh` |
| `jupyter-nbconvert.exe` blocked by policy | worked around with `python -m nbconvert` |
| missing kernel `incnav-venv` | registered (`ipykernel install --user`) |
| 260-character path limit | documented; run from a short path |
| Python 3.9 | not tested |
| Linux/macOS run of the updated `run_all.sh` | not tested |
| worldwide SPI comparison | blocked: data not in the snapshot |

No test was reported as passing without being executed.
