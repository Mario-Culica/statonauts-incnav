# Reproducibility report · 28 November 2026, updated 1 December 2026

Everything below was executed, not planned. Step-by-step log of the full run: `analysis/audit/run_all_2026-11-28.log`. Script-by-script timings of that run: `TEST_EXECUTION_REPORT.md`.

## 1. What was reproduced

| Test | How | Result |
|---|---|---|
| Full pipeline, working copy | `bash run_all.sh` (Windows 11, Python 3.12.10, `requirements-lock-py312-windows.txt`) | exit 0, ~6 min |
| Scores | `python data/team4/analysis/v2/metodologie_v2.py` | writes `coduri_v2.json` and `rezultate_v2.json`: Romania 47.2, Bulgaria 55.0, Poland 74.1 |
| Determinism | two consecutive full runs | identical values |
| Archived outputs | `analysis/audit/reproducere_comparatie.json`, tolerance 1e-6 relative | all differences explained (capped D3, AUD-01; NMF noise at the 4th decimal) |
| **Fresh clone** | `git clone` of the repository + release asset `statonauts_instantaneu_complet_2026-11-24.zip` (SHA-256 `106516f1…d723464`, checked after download) + `run_all.sh` | exit 0, identical outputs. The NLP corpus has 113 instead of 116 documents when the 3 UNHCR documents are not downloaded; they are public on data.unhcr.org (identical SHA-256, checked 29.11.2026) and `analysis/input/descarca_documente_unhcr.py` fetches them |
| Browser tests | `scripts/run_audit.sh` (headless Edge) → `pages/audit.html` | 3/3 data checks pass (H1 and the other data checks on the published files). Until 1 Dec 2026 the page also ran 22 checks of the earlier engine; they were removed with the earlier versions from the app on 2 Dec 2026 |
| Reproduction page | `pages/reproducere.html` | 4/4 checks pass: the scores of the three countries with their bounds, monotonicity, the scores recomputed from the coding sheet alone, Python = JavaScript, and the SHA-256 fingerprints of 93 files |
| Property tests | `python tests/test_v2_proprietati.py` (local server on port 8770) | 17/17 pass |
| **IncNav-X, clean copy** | `python scripts/e2e_incnavx.py`: copies the inputs to a short temporary path without any IncNav-X results, runs `integrate.py` in full and the tests | exit 0, identical results for RO, BG and PL, identical integration, 35/35 tests (`incnav_x/results/e2e.json`) |
| Errors on every page | `python scripts/check_pages_errors.py` (local server on port 8770) | 25 pages, 48 map counties and 15 IncNav-X tabs: no JavaScript error, no console error, no failed request |
| Figures shown in the app | `python scripts/verify_app_figures.py` (local server on port 8770) | 20 pages: every headline figure matches `rezultate_v2.json`; no older value shown without a version label; no page errors |
| **Continuous integration, Linux** | `.github/workflows/checks.yml` (GitHub Actions, every push and pull request): Ubuntu 24.04 with Python 3.9 and 3.12; Node 20; Chromium | all 4 jobs pass (1 Dec 2026): every Python file compiles; the scores are recomputed and identical to the committed files; coding-sheet scorer 5/5; IncNav-X 35/35; `node --test tests/team4.test.cjs` 5/5, including the SHA-256 register; app figures, page errors and properties 17/17 in Chromium |
| macOS (local) | Python 3.9.6, Chrome (`VERIFY_BROWSER=chrome`) | every Python file compiles; `metodologie_v2.py` reproduces `rezultate_v2.json` byte for byte; IncNav-X 35/35; coding-sheet scorer 5/5; page errors 0; app figures 0 problems; properties 17/17 |
| English charts | the 28 analysis charts were regenerated with English labels in an isolated copy | the 30 JSON and CSV results written by the scripts were byte-identical to the repository's |
| Validation metrics | `analysis/validare/calculeaza_validare.py` on a throw-away test file | Cohen κ 0.7528 and weighted κ 0.7343 identical to scikit-learn; test file deleted |

## 2. What is needed to reproduce

1. The repository (code, outputs, documents produced by the team).
2. The raw-data snapshot (private release; 450 files with SHA-256 in `MANIFEST_instantaneu.csv`). It is not public because it contains third-party PDFs. IncNav-X finds it through the `INCNAV_RAW` variable.
3. Python 3.12 and the locked package versions (for IncNav-X: `incnav_x/requirements.txt`). On Windows, a short working path (260-character limit), although the IncNav-X scripts and the local server handle long paths themselves; `run_all.sh` sets UTF-8 mode itself.

## 3. Not tested (stated, not hidden)

- The full pipeline with the raw data (`run_all.sh`) on Linux or macOS: CI runs everything that needs no raw data (scores, tests, every page), but the raw-data snapshot is not in the repository.
- Reproduction by a person outside the team (the colleague handover in `docs/echipa/FOR_COLLEAGUE_EN.md` is the first such test).
- The 3 UNHCR documents in the NLP corpus were first received from the UNHCR team; all three are also public on data.unhcr.org (documents 99537, 119560, 124993; identical SHA-256, checked 29.11.2026), so anyone can reproduce the full 116-document corpus.

## 4. Data refresh workflow (for a later edition or another country)

1. Download the same sources again (`cod/registru_surse.md` lists every URL), into a new dated snapshot; never overwrite the old one.
2. Run `_evidenta/build_inventar.py` to rebuild the evidence inventory and hashes.
3. Re-code the channel cells that changed (blank sheet in `recodare/`; two coders, as in the Validation Lab, task E).
4. `bash run_all.sh` and `python data/team4/analysis/v2/metodologie_v2.py`; compare with the previous run (`reproducere_comparatie.json` logic) and record every changed value in `CHANGELOG_EN.md`.
5. For continuous monitoring, the IncNav-X observatory (`observatory.py collect`, `observatory_ext.py --colectare`; scheduling in `INCNAVX_EN.md` §8) versions the observations and keeps snapshots for reproduction at a historical date.
6. After changing any app file, run `scripts/verify_app_figures.py` and refresh the fingerprints with `data/team4/analysis/audit/refresh_provenance_en.py`.
7. Unknown evidence stays “unpublished / unknown”, never 0 by default before a retry.
