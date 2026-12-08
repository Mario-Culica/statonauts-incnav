# Raportul de reproductibilitate · 28 noiembrie 2026, actualizat pe 1 decembrie 2026

Tot ce e mai jos a fost executat, nu doar planificat. Jurnalul pas cu pas al rulării complete: `analysis/audit/run_all_2026-11-28.log`. Timpii pe script: `RAPORT_EXECUTIE_TESTE.md`.

## 1. Ce a fost reprodus

| Test | Cum | Rezultat |
|---|---|---|
| pipeline-ul complet, copia de lucru | `bash run_all.sh` (Windows 11, Python 3.12.10, `requirements-lock-py312-windows.txt`) | exit 0, ~6 min |
| determinism | două rulări complete consecutive | valori identice |
| rezultatele arhivate | `analysis/audit/reproducere_comparatie.json`, toleranță relativă 1e-6 | toate diferențele explicate (D3 plafonat, AUD-01; zgomot NMF la a 4-a zecimală) |
| **clonă nouă** | `git clone` al repository-ului privat + fișierul de release `statonauts_instantaneu_complet_2026-11-24.zip` (SHA-256 `106516f1…d723464`, verificat după descărcare) + `run_all.sh` | exit 0, rezultate identice. Corpusul NLP are 113 documente în loc de 116 când nu sunt descărcate cele 3 documente UNHCR. Acestea sunt publice pe data.unhcr.org (SHA-256 identic, verificat pe 29.11.2026), iar `analysis/input/descarca_documente_unhcr.py` le descarcă. |
| teste în browser | `scripts/run_audit.sh` (Edge headless) → `pages/audit.html` | 25/25 trec, inclusiv 6 scenarii de sistem ipotetic, 2 verificări pe pilotul Bulgaria–Polonia și 2 pe limitele L1 și L2 |
| pagina de reproducere | `pages/reproducere.html` | 13/13 verificări trec (inclusiv metodologia v2.2 și monotonia ei) |
| metricile de validare | `analysis/validare/calculeaza_validare.py` pe un fișier de test temporar | κ Cohen 0,7528 și κ ponderat 0,7343, identice cu scikit-learn; fișierul de test șters |
| **IncNav-X, copie curată** (1 dec. 2026) | `~/stw/e2e.py`: copie într-o cale scurtă, fără rezultatele IncNav-X, apoi `integrate.py` complet și testele | exit 0, rezultate identice pe RO, BG, PL, integrarea identică, 35/35 teste, 451 s (`incnav_x/results/e2e.json`) |

## 2. Ce trebuie pentru reproducere

1. Repository-ul (codul, rezultatele, documentele produse de echipă).
2. Instantaneul datelor brute (release privat; 450 de fișiere, cu SHA-256 în `MANIFEST_instantaneu.csv`). Nu e public, pentru că conține PDF-uri ale unor terți. IncNav-X îl găsește prin variabila `INCNAV_RAW`.
3. Python 3.12 și versiunile fixate ale pachetelor (pentru IncNav-X: `incnav_x/requirements.txt`). Pe Windows, o cale de lucru scurtă (limita de 260 de caractere), deși scripturile IncNav-X tratează singure căile lungi; `run_all.sh` setează singur modul UTF-8.

## 3. Netestat (declarat, nu ascuns)

- Linux / macOS și alte versiuni de Python decât 3.12.
- Reproducerea de către o persoană din afara echipei (predarea către coleg din `docs/echipa/PENTRU_COLEG.md` e primul astfel de test).
- Cele 3 documente UNHCR din corpusul NLP au fost primite inițial de la echipa UNHCR. Toate trei sunt publice și pe data.unhcr.org (documentele 99537, 119560, 124993; SHA-256 identic, verificat pe 29.11.2026), deci oricine poate reproduce corpusul complet de 116 documente.

## 4. Fluxul de actualizare a datelor (pentru o ediție ulterioară sau altă țară)

1. Se descarcă din nou aceleași surse (`cod/registru_surse.md` listează fiecare URL), într-un instantaneu nou, datat; cel vechi nu se suprascrie niciodată.
2. Se rulează `_evidenta/build_inventar.py`, ca să se refacă inventarul de dovezi și hash-urile.
3. Se recodează celulele de canal care s-au schimbat (fișa goală din `recodare/`; doi codori, ca în Validation Lab, sarcina E).
4. Se rulează `bash run_all.sh` și se compară cu rularea anterioară (logica din `reproducere_comparatie.json`); fiecare valoare schimbată se înregistrează în `CHANGELOG.md`.
5. Pentru monitorizarea continuă, observatorul IncNav-X (`observatory.py collect`, `observatory_ext.py --colectare`) versionează automat observațiile și păstrează instantanee pentru reproducerea la o dată istorică.
6. Dovezile necunoscute rămân „nepublicat / necunoscut”, niciodată 0 implicit înainte de o reîncercare.
