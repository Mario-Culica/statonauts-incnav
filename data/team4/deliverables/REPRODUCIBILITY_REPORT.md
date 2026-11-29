# Reproducibility report · 28 November 2026

Everything below was executed, not planned. Step-by-step log of the full run: `analysis/audit/run_all_2026-11-28.log`. Script-by-script timings: `TEST_EXECUTION_REPORT.md`.

## 1. What was reproduced

| Test | How | Result |
|---|---|---|
| Full pipeline, working copy | `bash run_all.sh` (Windows 11, Python 3.12.10, `requirements-lock-py312-windows.txt`) | exit 0, ~6 min |
| Determinism | two consecutive full runs | identical values |
| Archived outputs | `analysis/audit/reproducere_comparatie.json`, tolerance 1e-6 relative | all differences explained (capped D3, AUD-01; NMF noise at the 4th decimal) |
| **Fresh clone** | `git clone` of the private repository + release asset `statonauts_instantaneu_complet_2026-11-24.zip` (SHA-256 `106516f1…d723464`, checked after download) + `run_all.sh` | exit 0, identical outputs; NLP corpus 113 instead of 116 documents when the 3 UNHCR documents are not downloaded; they are public on data.unhcr.org (identical SHA-256, checked 29.11.2026) and `analysis/input/descarca_documente_unhcr.py` fetches them |
| Browser tests | `scripts/run_audit.sh` (headless Edge) → `audit.html` | 25/25 pass, including 6 hypothetical-system scenarios, 2 checks on the Bulgaria and Poland pilot and 2 on limitations L1 and L2 |
| Reproduction page | `reproducere.html` | 11/11 values recomputed in the browser match `results.json` |
| Validation metrics | `analysis/validare/calculeaza_validare.py` on a throw-away test file | Cohen κ 0.7528 and weighted κ 0.7343 identical to scikit-learn; test file deleted |

## 2. What is needed to reproduce

1. The repository (code, outputs, documents produced by the team).
2. The raw-data snapshot (private release; 450 files with SHA-256 in `MANIFEST_instantaneu.csv`). It is not public because it contains third-party PDFs.
3. Python 3.12 and the locked package versions. On Windows, a short working path (260-character limit); `run_all.sh` sets UTF-8 mode itself.

## 3. Not tested (stated, not hidden)

- Linux / macOS and Python versions other than 3.12.
- Reproduction by a person outside the team (the colleague handover in `PENTRU_COLEG.md` is the first such test).
- The 3 UNHCR documents in the NLP corpus were first received from the UNHCR team; all three are also public on data.unhcr.org (documents 99537, 119560, 124993; identical SHA-256, checked 29.11.2026), so anyone can reproduce the full 116-document corpus.

## 4. Data refresh workflow (for a later edition or another country)

1. Download the same sources again (`cod/registru_surse.md` lists every URL), into a new dated snapshot; never overwrite the old one.
2. Run `_evidenta/build_inventar.py` to rebuild the evidence inventory and hashes.
3. Re-code the channel cells that changed (blank sheet in `recodare/`; two coders, as in the Validation Lab, task E).
4. `bash run_all.sh`; compare with the previous run (`reproducere_comparatie.json` logic) and record every changed value in `CHANGELOG.md`.
5. Unknown evidence stays “nepublicat / necunoscut”, never 0 by default before a retry.
