# Pentru coleg: cum preiei și continui proiectul

Stare la 28.11.2026, cu cifrele actualizate la metodologia v2.2 (01.12.2026). Scorul României (v2.2, principal): **47,2** (interval 90%: 31,3–67,6; P(≥ 50) = 0,38; 3 indicatori: I1 77,5 · I2 39,6 · I3 24,4). Bulgaria 55,0, Polonia 74,1 (asistat de AI, verificat orb de doi oameni și adjudecat). Calea intervențiilor v2.2: 47,2 → 84,6 (12) → 92,9 (14) → 100 (18); sursa: `data/team4/analysis/v2/rezultate_v2.json`. Istoric: v1 49,8 (I1 58,4 · I2 45,2 · I3 48,4; interval 39,7–58,8; cu toate cele 14 intervenții v1, simulatorul ajunge la 100), v2 45,7, v2.1 43,7. v1 rămâne baseline-ul pipeline-ului original. Auditul complet e în `data/team4/deliverables/AUDIT_REPORT.md`.

## 1. Codul

```bash
git config --global core.longpaths true      # pe Windows, înainte de clonare
git clone https://github.com/razvanalecse/statonauts-incnav.git
cd statonauts-incnav
```

## 2. Datele brute (nu sunt în git)

Instantaneul complet din 24.11.2026 e atașat la Release-ul privat **`date-2026-11-24`** din repository-ul de lucru al echipei (`Mario-Culica/statonauts-incnav`, acces la cerere; repository-ul public nu are datele brute):
`statonauts_instantaneu_complet_2026-11-24.zip` (≈ 614 MB; 1 GB dezarhivat; 450 de fișiere, amprentele în `MANIFEST_instantaneu.csv`). SHA-256 al arhivei: `106516f15dba53811a4173792d8de0c28e378ce14f688292ee6f8bf56d723464`.

```bash
gh release download date-2026-11-24 -R Mario-Culica/statonauts-incnav
# dezarhivează conținutul în data/team4/ (lângă run_all.sh), astfel încât să existe data/team4/eurostat_RO/, data/team4/IGI/ …
```

Nu sunt în arhivă materialele organizatorilor (`_brief_datathon`, `_fisiere_primite`) și cele 3 documente UNHCR din `UNHCR/rapoarte_primite_de_la_echipa`. Acestea sunt **publice** pe data.unhcr.org (verificat pe 29.11.2026: amprenta SHA-256 e identică cu copia primită); linkurile sunt în `data/team4/analysis/input/documente_unhcr_publice.csv`. Le descarci în căile corecte cu `python analysis/input/descarca_documente_unhcr.py` (din `data/team4/`), ca să ai corpusul NLP complet (116 documente). Arhiva e privată: conține documente ale altor instituții, care nu se publică.

**Dovezile pilotului Bulgaria–Polonia** sunt în același Release, separat: `statonauts_pilot_BG_PL_dovezi_2026-11-28.zip` (≈ 17 MB; 57 de fișiere oficiale descărcate pe 28.11.2026 + `manifest_dovezi.csv` cu SHA-256 și linkul sursei fiecăruia). SHA-256 al arhivei: `7f7f2bff8bf15bcdd6139d578f31780015dcda5e487a09db25b1f97639f8baad`.

```bash
gh release download date-2026-11-24 -R Mario-Culica/statonauts-incnav -p "statonauts_pilot_BG_PL*"
# dezarhivează oriunde; deschizi fișierul din motivul fiecărei celule din pilot.html (căile sunt cele din manifest)
```

Folosește-le când verifici codarea pilotului: agenția bulgară își suprascrie fișierele lunar, deci pe site nu mai găsești exact ce am codat noi. Pentru scoruri (`pages/pilot.html`) nu îți trebuie: acolo e destul `data/team4/analysis/pilot/pilot_tari.json`.

## 3. Rularea analizelor

Python 3.12 (testat pe 3.12.10, Windows 11). Din `data/team4`:

```bash
python -m venv analysis/.venv
analysis/.venv/Scripts/python -m pip install -r analysis/requirements.txt    # Linux/macOS: analysis/.venv/bin/python
bash run_all.sh
python analysis/v2/metodologie_v2.py    # metodologia v2.2 (principală) → analysis/v2/rezultate_v2.json
```

`run_all.sh` reface pipeline-ul original (baseline v1, România 49,8); `metodologie_v2.py` dă rezultatul principal v2.2 (România 47,2, Bulgaria 55,0, Polonia 74,1).

Durează ~6 minute. Testat pe 28.11.2026 exact așa (clonă nouă + arhiva din Release): exit 0, rezultate identice cu cele din repo; singura diferență e corpusul NLP (113 documente în loc de 116) dacă nu descarci cele 3 documente UNHCR publice (vezi mai sus). `run_all.sh` setează singur UTF-8 și folosește `python -m nbconvert`. Pe Windows, dacă apare o eroare de cale prea lungă (limita de 260 de caractere), copiază `data/team4` într-un dosar scurt (de exemplu `C:\st`) și rulează de acolo. Versiunile exacte: `analysis/requirements-lock-py312-windows.txt`.

## 4. Aplicația

Paginile citesc fișiere JSON, deci au nevoie de un server local. Din rădăcina repository-ului:

```bash
python -m http.server 8769
# apoi http://localhost:8769/index.html
```

Verificări rapide: `pages/reproducere.html` (11 verificări) și `pages/audit.html` (15 teste). Datele prezentării se regenerează cu `python scripts/build_wow_data.py`, pagina „Analiza completă” cu `python scripts/build_analysis.py`.

## 5. Unde e ce

| Ce | Unde |
|---|---|
| Motorul de scor (aplicație) | `assets/js/team4-engine-v2.js` (v2.2, principal, 18 intervenții); `assets/js/team4-engine.js` (baseline v1, 3 indicatori, 14 intervenții) |
| Metodologia v2.2 | `data/team4/analysis/v2/metodologie_v2.py` → `rezultate_v2.json` |
| Analizele Python | `data/team4/analysis/*.py`; audit: `audit_v2.py` |
| Rezultate | `data/team4/analysis/out/`, `statistica/`, `audit/` … |
| Livrabile | `data/team4/deliverables/` (fișa 1 pagină, raționament, analize, replicare) |
| Ce s-a schimbat | `data/team4/deliverables/CHANGELOG.md` |
| Ce a mai rămas | `data/team4/deliverables/AUDIT_TASKS.md`, `OUTSTANDING_VALIDATION.md` |
| Sursele, cifră cu cifră | `cod/registru_surse.md` |
| Versiunea de dinainte de audit | `data/team4/_legacy/2026-11-27_inainte_de_audit/` |
| Prezentarea | `deck/pitch-10min/index.html` (10 minute); textul: `deck/pitch-10min/SPEECH_EN.md`; ghidul de vorbire: `deck/pitch-10min/CUM_SA_VORBESTI.md` |

## 6. Ce ar fi de făcut în continuare

1. **Recodarea umană** (cea mai importantă): completează formularul din `pages/recodare.html`, fără să te uiți la codarea echipei, apoi `node recodare/kappa_recodare.js`.
2. **Adnotarea NLP nouă**, după protocolul din `OUTSTANDING_VALIDATION.md` (doi oameni, nu AI).
3. Repetiția pitch-ului cu cifrele v2.2: 47,2 → 84,6 (12) → 92,9 (14) → 100 (18). (Calea v1, istorică: 49,8 → 88,8 → 97,1 → 100.)

Reguli păstrate în tot proiectul: doar date reale, verificate la sursă; „nepublicat” nu înseamnă 0; fără nume de persoane (topicul NMF cu nume se redactează automat, imaginea `N5_topicuri_ro.png` nu se urcă).
