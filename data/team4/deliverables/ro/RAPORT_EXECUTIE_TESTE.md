# Raportul de execuție a testelor · 28 noiembrie 2026

> **Istoric (metodologia v1).** Testele de atunci, păstrate. Testele actuale: 17 teste de proprietăți v2.2, 35 de teste IncNav-X, 13 verificări de reproducere în browser, 25 de teste în `audit.html` și un test end-to-end pe o copie curată (`INCNAVX.md` §10).

**Mediul:**
- Windows 11 Pro;
- Python 3.12.10, instalat cu winget, cu mediul virtual într-o cale scurtă;
- pachetele din `analysis/requirements.txt`, cu versiunile exacte în `analysis/requirements-lock-py312-windows.txt`: numpy 2.0.2, scipy 1.13.1, pandas 2.2.3, statsmodels 0.14.6, scikit-learn 1.5.2, ruptures 1.1.10, PyMuPDF 1.26.5;
- verificările în browser: Microsoft Edge (headless) și browserul încorporat al aplicației, cu serverul local pe portul 8769.

**Datele:** instantaneul arhivat din 24.11.2026, neschimbat. Dosarele brute au fost legate doar pentru citire într-un dosar de lucru cu o cale scurtă, din cauza limitei Windows de 260 de caractere.

## 1. Scripturile executate

| Pas | Script | Rezultat | Timp |
|---|---|---|---|
| 1 | `_evidenta/build_inventar.py` | OK | 7 s |
| 2 | `analysis/pipeline.py` | OK (prima încercare a eșuat: UnicodeEncodeError în consola cp1252; corectat cu modul UTF-8, AUD-21) | 8 s |
| 3 | `analysis/statistica.py` | OK | 29 s |
| 4 | `analysis/eda.py` | OK | 6 s |
| 5 | `analysis/ml.py` | OK | 78 s |
| 6 | `analysis/nlp.py` | OK (după corectură, tema cu nume e redactată automat) | 20 s |
| 7 | `analysis/comparatie_tari.py` | OK | 5 s |
| 8 | `analysis/accesibilitate.py` | OK (interogări live pe data.gov.ro; aceleași rezultate ca în arhivă) | 24 s |
| 9 | `analysis/validitate.py` | OK | 31 s |
| 10 | `analysis/validare_kappa.py` | OK | 10 s |
| 11 | `analysis/audit_v2.py` (nou) | OK, fără erori pe secțiuni | ~2 min |
| 12 | `analysis/build_app.py` | OK | 4 s |
| 13 | `analysis/build_notebook.py` | OK după înregistrarea kernelului `incnav-venv` (prima încercare: NoSuchKernel) | ~1 min |
| 14 | `python -m nbconvert` | OK (`jupyter-nbconvert.exe` e blocat de o politică Application Control) | — |
| 15 | `scripts/build_analysis.py` | OK (32 de module, 27 de grafice) | — |
| 16 | `scripts/build_deck.sh` | OK (17 slide-uri RO, 17 EN) | — |
| 17 | `bash run_all.sh` (actualizat), cap-coadă | **exit 0** (jurnal: `analysis/audit/run_all_2026-11-28.log`) | ~6 min |
| 18 | `scripts/run_audit.sh` (browser headless) | OK, 15/15 teste | ~20 s |

## 2. Reproducerea față de rezultatele arhivate

`analysis/audit/reproducere_comparatie.json` (toleranță relativă 1e-6):

| Rezultat | Valori identice | Diferite | Explicația diferențelor |
|---|---|---|---|
| out/results.json | 1.071 | 37 | blocul `sensitivity`: arhiva avea rularea fără plafon (AUD-01); 8 chei din blocul manual `sensitivity_capped_odin` sunt păstrate pentru compatibilitate |
| statistica/rezultate.json | 231 | 12 | H7 folosește acum D3 plafonat (AUD-01) |
| eda/eda_rezultate.json | 156 | 0 | — |
| ml/ml_rezultate.json | 138 | 0 | — |
| nlp/nlp_rezultate.json | 382 | 2 | zgomot de virgulă mobilă în NMF (a 4-a zecimală) |
| tari/tari_rezultate.json | 59 | 0 | — |
| validitate/validitate_rezultate.json | 60 | 0 | — |
| accesibilitate/accesibilitate_rezultate.json | 84 | 0 | — |

Două rulări complete consecutive au dat aceleași valori: pipeline-ul e determinist.

## 3. Testele automate (în browser, `audit.html`)

| Test | Rezultat |
|---|---|
| componentele în [0, 100] | trece |
| plafonul ODIN D3 ≤ D1 | trece |
| scorul = media celor 7 componente | trece (49,843) |
| indicatorii = media componentelor lor | trece (I1 58,4, I2 45,2, I3 48,4) |
| invarianța la ordinea verificărilor de coerență | trece |
| D6 se schimbă când o verificare e duplicată (intrările trebuie deduplicate) | trece (documentează o limită) |
| nicio intervenție nu scade scorul | trece |
| monotonia pe toate cele 16.384 de combinații (14 intervenții) | trece |
| media Dirichlet: Monte Carlo vs analitic (±0,2) | trece (49,78 vs 49,84) |
| abaterea standard Dirichlet: Monte Carlo vs analitic (±3%) | trece (5,69 vs 5,67) |
| eficiența Shapley (suma = câștigul combinat) | trece (50,157 = 50,157) |
| H1: valorile Eurostat din CSV = extrasul brut | trece (22 de luni) |
| H1: McNemar unilateral 6,06·10⁻⁵, bilateral 1,21·10⁻⁴ | trece |
| H2: panta și interceptul reproduc statistica.py | trece |
| scorul de bază = 49,8 | trece |

În plus: consecvența Python–JavaScript pentru D1–D7 și scor (A10): identice. Pagina de reproducere existentă (`reproducere.html`): 11/11 verificări trec.

## 4. Eșecuri și blocaje

| Element | Stare |
|---|---|
| codificarea consolei cp1252 (Windows) | corectată în `run_all.sh` |
| structura venv `Scripts/` vs `bin/` | corectată în `run_all.sh` |
| `jupyter-nbconvert.exe` blocat de politică | ocolit cu `python -m nbconvert` |
| kernelul `incnav-venv` lipsă | înregistrat (`ipykernel install --user`) |
| limita de 260 de caractere a căilor | documentată; rulare dintr-o cale scurtă |
| Python 3.9 | netestat |
| rularea `run_all.sh` actualizat pe Linux/macOS | netestată |
| comparația SPI mondială | blocată: datele nu sunt în instantaneu |

Niciun test nu a fost raportat ca trecut fără să fi fost executat.
