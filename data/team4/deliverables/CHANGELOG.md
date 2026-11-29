# Changelog

## 2026-11-29 (prânz) · Sursele: toate publice
- Cele 3 documente UNHCR din corpusul NLP (planul GBV, fișa RLO/CBO, Building Bridges) sunt publice pe data.unhcr.org (99537, 124993, 119560); descărcate și comparate: SHA-256 identic cu copiile primite. Nicio cifră nu se schimbă. Linkuri: `analysis/input/documente_unhcr_publice.csv`; descărcare automată: `analysis/input/descarca_documente_unhcr.py`.
- Tabelul testelor din aplicație aliniat cu auditul (H2 exploratoriu, H4 limita ±24, H5 descriptiv); graficul H4 refăcut cu limita deterministă (`H4_limita_determinista.png`).

## 2026-11-29 · Pilotul în documente, limitele L1 și L2
- Fișa și justificarea (1 pagină fiecare, PDF-uri refăcute) pomenesc pilotul: Bulgaria 53,4, Polonia 76,5 (preliminar). Text scurtat ca să rămână pe o pagină; amprente actualizate în `data/provenance.json`.
- Slide-ul „Orice țară, orice an” (RO și EN): cardul cu pilotul. Pagina pentru juriu și subsolul paginilor: legături spre pilot și spre laboratorul de validare.
- L1: limite pentru elementele inaccesibile temporar (România 48,7–51,0; scorul rămâne 49,8). L2: codul „protected” în motor (nu schimbă România). `audit.html` 25/25.

## 2026-11-28 (seara) · Pilot internațional și figura H1
- Pilot pe Bulgaria și Polonia cu codebook-ul neschimbat (`analysis/pilot/pilot_tari.json`, `pilot.html`, `PILOT_INTERNATIONAL.md`): 53,4 și 76,5 (România 49,8). Codare **asistată de AI, preliminară**, de verificat de un om. 57 de fișiere oficiale descărcate, cu SHA-256 în `manifest_dovezi.csv`; referințele Eurostat și UNHCR în `analysis/pilot/input/`.
- Șablon pentru o țară nouă: `ONBOARDING_NEW_COUNTRY.md`.
- `audit.html`: 2 teste noi pentru pilot (23/23).
- Slide-ul „trust” (RO și EN): tabelul cu 3 luni înlocuit cu graficul celor 22 de luni IGI vs Eurostat (total și ucraineni), generat de `scripts/build_fig_h1.py`. Notele vorbitorului spun acum „iulie și august 2026”.
- Matricea de punctaj, registrul, întrebările juriului și README actualizate.

## 2026-11-28 (după-amiază) · Etapa finală: validare umană și apărare
- Human Validation Lab (`validare/`, `run_annotation.sh`, `HUMAN_TASKS_START_HERE.md`): sarcinile A–G, doi adnotatori orbi, răspunsuri blocate, adjudecare, salvare locală; eșantion blocat (sămânța 20261128, împărțire pe documente).
- `calculeaza_validare.py`: kappa Cohen (și ponderat), alpha Krippendorff, AC1 Gwet, bootstrap pe documente; verificat cu scikit-learn.
- `audit.html`: 6 sisteme ipotetice (21/21 teste).
- Documente noi: `CODEBOOK.md`, `FINAL_SCORING_MATRIX.md` (+ JSON), `JURY_DEFENCE.md` (52 de întrebări), `POINT_LOSS_REGISTER.md` (cu recenzii adversariale simulate și plan instituțional), `REPRODUCIBILITY_REPORT.md`.
- Rezultatele nu s-au schimbat: scorul rămâne 49,8.

## 2026-11-28 (noapte) · A doua inspecție a linkurilor UNHCR
- Aceeași serie „recorded” pentru BG, CZ, HU, PL, SK (audit A12): salturi > 20% într-o lună în 5 din 6 țări.
- Extrase cu sursă, pagină și SHA-256: „Transitioning from temporary protection” (România: 80.504 din 183.516 ar rămâne, 44%, scenariu) și „Lives on hold #7” (România: 46% / 29% / 9% / 17%). Folosite în propunerea 2, metodologie, documente, registru și asistent (întrebare nouă despre intenții).
- Seria portalului UNHCR „Refugees from Ukraine recorded in Romania” (JSON) arhivată și comparată cu Eurostat (audit A11): ruptură nesemnalată în iulie 2024 (AUD-34).
- Tabloul SEIS 2025 (România) citit pagină cu pagină: ocupare, dizabilitate (Washington Group), educația copiilor, canale de informare (Telegram 67%, site-uri oficiale 12%).
- Adăugate în registrul de surse, metodologie, propunerea 8, documentele RO/EN și asistent (întrebare nouă despre SEIS).

## 2026-11-28 (seara) · Simulatorul ajunge la 100
- Două intervenții noi în motor (doar publicare): 13. deciziile în primă instanță ca date deschise (închide D2: 83,3 → 100); 14. reconcilierea totalurilor anuale de azil cu Eurostat (închide D6: 96,2 → 100). Toate cele 14 dau 100; primele 12 rămân 97,1.
- Fazele planului (varianta A, pașii de publicare în faza 1): 49,8 → 88,8 → 97,1 → 100. Propunerea 2 (+16,7, cu deciziile) și propunerea 3 (+11,8, cu reconcilierea).
- Simulatorul din Laborator arată ce componentă mai lipsește până la 100 și ce intervenții o ating.
- Actualizate: politici, asistent, juriu, README, prezentarea RO/EN, documentele RO/EN, fișa (1, 1b), analizele, 4_REPLICATION, reproducere.html, audit.js, tests/team4.test.cjs.

## 2026-11-28 · Scientific audit (see AUDIT_REPORT.md)

**Preserved first:** all outputs, notebooks, the evidence inventory and the deliverables as they were on 27.11.2026 are in `data/team4/_legacy/2026-11-27_inainte_de_audit/`.

### Execution
- Installed Python 3.12.10 and the pinned requirements; ran all 13 steps of `run_all.sh` on the archived snapshot (exit 0), twice, with identical results.
- Added `analysis/requirements-lock-py312-windows.txt` (exact environment).
- `run_all.sh`: UTF-8 mode, `bin/` or `Scripts/` venv layout, kernel registration, `python -m nbconvert`, new audit step.

### Regenerated from scripts (values changed)
- `analysis/out/results.json`: `sensitivity` now holds the capped run (49.8, [39.7; 58.9], P(high) 0.501); the older manual block `sensitivity_capped_odin` is kept with a note.
- `analysis/statistica/rezultate.json` and figures: H7 with the capped D3 (P 0.506; D2 ρ −0.585; D3 ρ 0.382).
- `analiza.html`, `analysis/app/index.html`, `notebooks/IncNav_Dissemination_Romania.{ipynb,html}`: rebuilt; only corrected values and floating-point noise differ.
- `data/provenance.json`: 53 regenerated files re-fingerprinted; previous hashes kept in `sha256_inainte_de_audit`.

### Code changes (original logic kept)
- `analysis/nlp.py`: automatic redaction of any topic made of personal names (hashed list `analysis/input/redactare_termeni_sha256.txt`).
- `analysis/build_notebook.py`: rounding bound ±24; “stock-to-cumulative-grants ratio”; H2 wording.
- `analysis/app/template.html`: p_Holm values, temporary H1 exception, ±24.
- `scripts/build_analysis.py`: H7 narrative.
- `reproducere.html`: the “without cap” check reads `sensitivity.d3_cap_odin`; 11/11 checks pass.

### New
- `analysis/audit_v2.py` (A1–A10): change-point models for H1; joint test, HAC and diagnostics for H2; batch bootstrap for H3; synthetic privacy–utility experiment; uncertainty decomposition; Kitagawa decomposition; Little’s-law check; ML sensitivity; NMF stability; Python–JS consistency.
- `audit.html` + `analysis/audit/audit.js` + `scripts/run_audit.sh`: browser audit with 15 property tests, H1 monthly table, D3 variants, exact Shapley values, Pareto frontier (hypothetical effort), synthetic error-injection benchmark.
- `analysis/audit/verifica_surse.py`, `compara_reproducere.py`, `actualizeaza_provenance.py`.
- Reports: AUDIT_REPORT, TEST_EXECUTION_REPORT, OUTSTANDING_VALIDATION, FINAL_REVIEW, AUDIT_TASKS.

### Text corrections
- H1: one-sided p labelled; p_Holm 3.0·10⁻⁴; temporary exception (Jul–Aug 2026) instead of a permanent switch; post-hoc status.
- H2: joint test, HAC; “≈419 exits a month” replaced by the net difference; beta-binomial for “never falls”; “retention” renamed.
- H3: p_Holm 0.077 (was 0.051); batch-level test; non-significance not read as equality.
- H4: deterministic bound ±24 (was ±30); z-test kept as historical.
- H5: descriptive; binomial against 0 labelled uninformative.
- H7: capped results; D3 no longer dominant.
- E5: composition explains about 78% of the rise in the crude recognition rate, not all of it.
- Eurostat metadata does state rounding to 5; “6 core statistics” are an operational selection, not an official EGRISS list; GSBPM is a frame, not a one-to-one map; 13 (not 11) coherence checks; NLP validation limits.

## 2026-11-27 · Indicators regrouped
- D1–D7 grouped into 3 indicators (I1 D1+D7, I2 D2+D5+D6, I3 D3+D4); score unchanged at 49.8; C1–C5 presented as one diagnostic (channel + language).
- ANOFM updated to the 31.10.2026 report; map layer “Contracte de muncă (Guvern)” for all 42 counties.

## 2026-11-26 · ODIN cap
- D3 capped at D1 (ODIN rule): score 54.6 → 49.8.
