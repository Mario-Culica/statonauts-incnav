# Statonauts – IncNav Data Dissemination

Echipa **Statonauts**, UNHCR Datathon 2026 „Counted in”, dimensiunea IncNav **Data Dissemination**, pilot pe România.

**Întrebarea:** poate cineva să afle, din surse publice, câți refugiați, solicitanți de azil, beneficiari de protecție temporară și apatrizi sunt într-o țară și cum trăiesc?

**Rezultatul pentru România (2026):** scorul dimensiunii Data Dissemination este **49,8/100** (scăzut, la limita cu „ridicat”; interval de sensibilitate 90%: 39,7–58,8), din 3 indicatori: I1 Disponibilitate și găsire (58,4), I2 Format deschis și documentat (45,2), I3 Actualitate și detaliu (48,4), cu 7 componente D1–D7 și D3 plafonat la D1 după regula ODIN. **De ce nu e mai mare:** pe aceleași 13 statistici, comparația canalelor (C1–C4) dă **48** pentru canalul național și **66** pentru cel internațional (Eurostat, UNHCR), un **decalaj de 18 puncte** (17–41 la sensibilitate). Datele există, dar ajung public mai ales prin canale internaționale.

Toate cifrele sunt reale, extrase și verificate la sursă pe 24 noiembrie 2026. Nicio valoare nu e simulată. Unde o sursă nu publică nimic scriem „nepublicat”, nu 0.

> **Preiei proiectul?** Citește întâi [`PENTRU_COLEG.md`](PENTRU_COLEG.md): codul e aici, iar datele brute (instantaneul din 24.11.2026, ~614 MB) sunt în Release-ul privat `date-2026-11-24`.
>
> **Validarea umană:** [`HUMAN_TASKS_START_HERE.md`](HUMAN_TASKS_START_HERE.md) (laboratorul de adnotare, `bash run_annotation.sh`). Pentru juriu: [`CODEBOOK.md`](data/team4/deliverables/CODEBOOK.md), [`FINAL_SCORING_MATRIX.md`](data/team4/deliverables/FINAL_SCORING_MATRIX.md), [`JURY_DEFENCE.md`](data/team4/deliverables/JURY_DEFENCE.md), [`POINT_LOSS_REGISTER.md`](data/team4/deliverables/POINT_LOSS_REGISTER.md), [`REPRODUCIBILITY_REPORT.md`](data/team4/deliverables/REPRODUCIBILITY_REPORT.md). Pilot internațional (Bulgaria, Polonia): [`pilot.html`](pilot.html), [`PILOT_INTERNATIONAL.md`](data/team4/deliverables/PILOT_INTERNATIONAL.md).

## Ce e în repo

| Cale | Ce conține |
|---|---|
| `index.html` | Aplicația interactivă „Poate cineva să afle?”: harta României pe județe, harta celor 31 de țări UE/SEE, scannerul FAIR, diagnosticul de canal C1–C4, poarta de protecție, codarea canalului național |
| `deck/ro/index.html`, `deck/en/index.html` | Pitch-ul, în română și engleză (16 slide-uri plus unul de rezervă pentru demo, cu note de vorbitor) |
| `deck/*/project/` | Sursele slide-urilor (HTML + CSS) |
| `docs/incnav_data_dissemination_ro.md` | Documentul complet: fișa dimensiunii, raționament, pilot, replicare, bonus, registrul surselor |
| `docs/incnav_data_dissemination_en.md` | Versiunea în engleză (fișa și raționamentul pentru jurizare) |
| `recodare.html` | Formularul pentru al doilea codor uman: 24 de perechi, kappa calculat în pagină, export CSV |
| `ua.html` | Rezumatul concluziilor în ucraineană și engleză (rezultate „împărtășite înapoi”, cum cere EGRISS) |
| `juriu.html` | Ghidul pentru juriu (EN): fiecare întrebare din grila oficială de punctare, cu răspunsul și linkul spre dovadă |
| `reproducere.html` | Reproducere în browser, fără instalare: cei 3 indicatori și componentele D1–D7, plafonul ODIN, Monte Carlo, intervențiile și amprentele SHA-256 (11 verificări) |
| `audit.html` | Auditul științific din 28.11.2026, rulat în browser: tabelul lunar H1, variantele D3, valorile Shapley exacte, frontiera Pareto (efort ipotetic), benchmark sintetic și 15 teste. Raportul complet: `data/team4/deliverables/AUDIT_REPORT.md`; execuția: `TEST_EXECUTION_REPORT.md`; recenzia critică: `FINAL_REVIEW.md` |
| `cod/` | Scripturi PowerShell, codarea echipei, fișa de recodare, snapshot-uri de date, registrul surselor |

## Cum deschizi

Fără instalare: deschizi `index.html` sau `deck/ro/index.html` în browser. Fonturile se încarcă de pe Google Fonts, deci e nevoie de internet pentru aspectul complet.

```powershell
git clone https://github.com/Mario-Culica/statonauts-incnav.git
cd statonauts-incnav
start index.html
```

## Cum refaci rezultatele

Pașii sunt în [`cod/README.md`](cod/README.md) și în secțiunea 4 din documentul RO. Pe scurt:

1. `cod/colecteaza_ue.ps1` descarcă cele 10 tabele Eurostat și datele UNHCR pentru 31 de țări (canalul internațional).
2. `cod/scanner.ps1` scanează INS Tempo, data.gov.ro și Eurostat (verificările FAIR).
3. Canalul național se codează manual, după regulile din document, în `cod/codare_echipa_RO_2026.csv`.
4. Un al doilea membru completează `cod/fisa_recodare.csv`; `cod/kappa.ps1` calculează acordul (kappa Cohen).

Fiecare cifră are sursa exactă în [`cod/registru_surse.md`](cod/registru_surse.md).

## Indicatorii

**Scorul dimensiunii (3 indicatori, publicarea națională):** I1 Disponibilitate și găsire (D1 disponibilitate publică, D7 găsibilitate și acces), I2 Format deschis și documentat (D2 format deschis, D5 metadate, D6 coerență între surse), I3 Actualitate și detaliu (D3 actualitate și regularitate, D4 dezagregare). Fiecare indicator e media componentelor lui. Scorul este media celor 7 componente, cu D3 plafonat la D1 (regula ODIN: actualitatea, măsurată doar pe seriile care există, nu poate depăși disponibilitatea); celulele mici sunt un semnal separat (do no harm). Definițiile sunt în `metodologie.html`.

**Diagnosticul, partea de canal (C1–C4, pe 13 statistici, național vs internațional):**

- **C1 Disponibilitate** = statistici publicate oficial / 13
- **C2 Format și metadate** = media, pe statisticile disponibile, a (½ prelucrabil + ½ metadate/4)
- **C3 Actualitate** = media a (frecvență × acoperire + întârziere) / 6
- **C4 Dezagregare** = celule publicate / 19
- **Poarta de protecție:** dacă există celule nerotunjite sub 5 persoane, indicele e plafonat la 74
- **Indicele de canal:** media celor patru, cu C2 și C3 plafonate la C1 (regula ODIN)

C1 alimentează D1, C2 alimentează D2 și D5, C3 alimentează D3, C4 alimentează D4.

## Reguli de numărare și recodare

- **R1 · Calificare:** o statistică intră la numărător dacă e publicată de o instituție publică națională (nu presa), are perioadă de referință, acoperă România și e accesibilă fără cerere.
- **R2 · Fără dubluri:** fiecare statistică se numără o singură dată, cu cel mai bun nivel găsit; cifrele diferite pentru același lucru merg la D6 (coerență).
- **R3 · Baza de identificare:** direct, condiționat, prin cetățenie sau țara nașterii, lipsă documente sau necunoscut. Cetățenia nu e tratată drept statut.

Tabelul complet și bonusul Data Production (P1 rata de identificabilitate, P2 rata de identificare directă) sunt în `metodologie.html`.

**Recodarea independentă:** al doilea codor completează `recodare/fisa_recodare_D1-D7.csv` fără să vadă codarea echipei, apoi rulează `node recodare/kappa_recodare.js recodare/fisa_recodare_D1-D7.csv`. Instrucțiunile sunt în `recodare/README.md`. Același lucru se poate face în aplicație, în `recodare.html`.

**Ce s-a adăugat pe 26.11.2026:**
- trei secțiuni noi în `metodologie.html`:
  - `#de-ce-decalaj`: dovezile oficiale pentru decalaj, adică PSNA 2025, calendarul INS 2026 și beneficiarii PT incluși de INS în populația rezidentă, fără ca numărul lor să fie publicat;
  - `#limba`: diagnosticul de limbă (C5), 0 din 7;
  - `#participare`: legătura cu Meaningful Participation.
- Limba (C5) e a doua parte a diagnosticului și nu schimbă scorul.

**Pitch-ul:** după orice modificare a slide-urilor din `deck/*/project/slides/`, rulează `bash scripts/build_deck.sh`.

## Surse și licențe ale datelor

Eurostat (CC BY 4.0), UNHCR Refugee Data Finder (CC BY 4.0), IGI pe data.gov.ro (CC BY 4.0 / OGL-ROU-1.0), INS Tempo și Recensământul 2021, ANOFM, Eurostat GISCO (granițe NUTS), Wikidata (coordonate). Lista completă e în registrul surselor.

---

## English summary

Team **Statonauts**, UNHCR Datathon 2026, IncNav Data Dissemination dimension, Romania pilot. Romania scores **49.8/100** on the dimension (3 indicators with 7 components D1–D7: I1 Availability and findability 58.4, I2 Open, documented format 45.2, I3 Timeliness and detail 48.4; low, on the threshold with high; 90% sensitivity range 39.7–58.8; D3 capped at D1 under the ODIN rule). A channel comparison on the same 13 statistics (C1–C4) explains why: **48** on the national channel vs **66** on the international channel (Eurostat, UNHCR), a **18-point gap**. Open `index.html` for the interactive tool (Romanian interface), `deck/en/index.html` for the English pitch and `docs/incnav_data_dissemination_en.md` for the dimension card and methodological rationale. All figures are real and were checked at source on 24 November 2026; see `cod/registru_surse.md`.

## Versiunea locală extinsă

Pagina principală este `index.html`. Site-ul are șase pagini:

- `index.html`: prezentarea proiectului și acces rapid la analize;
- `explorator.html`: diagnosticul de canal C1–C4 (din spatele componentelor D1–D4), hărți, comparație între 31 de țări, filtre și export CSV;
- `laborator.html`: scorul dimensiunii, cu cei 3 indicatori și componentele lor, serii lunare și simulatorul celor 12 intervenții;
- `surse.html`: căutare și filtrare în inventarul celor 333 de dovezi;
- `metodologie.html`: cei 3 indicatori și componentele lor, legătura cu diagnosticul (canal C1–C4, limbă C5), formule și limite;
- `analiza.html`: cei 3 indicatori și componentele D1–D7, cu foaia de codare și sensibilitatea, coerența (13 verificări), apatrizii, actualitatea IGI, 32 module detaliate, 27 grafice, opt teste cu corecție Holm, recomandările ordonate, bonusul Data Use, concluziile retrase și limitele, tabelele complete și notebook-ul încorporat.

Pornire locală (necesară pentru încărcarea JSON):

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```

Deschide http://127.0.0.1:8765/. Nu sunt necesare dependențe suplimentare.

Datele importate din arhiva echipei (`IncNav_Team4_complet.zip`) sunt în `data/team4/`. `data/provenance.json` consemnează cele 93 de fișiere, hashurile SHA-256 și potrivirea cu arhiva furnizată; cele 13 fișiere modificate au fiecare o notă cu modificarea. Datele brute (circa 970 MB) nu sunt în repo: vezi `data/team4/DATE_BRUTE.md`. Figura `N5_topicuri_ro.png` nu este publicată, iar topicul T7 din `nlp_rezultate.json` este redactat: ambele conțineau nume de persoane. Fișierele au fost copiate din pachetul local `UNHCR_Datathon_2026_Eurostat_RO` și comparate cu `IncNav_Team4_complet.zip`.

`team4-engine.js` adaptează funcțiile de calcul și intervențiile din aplicația furnizată, păstrând regulile. Modificări față de aplicația furnizată: D3 e plafonat la D1 (regula ODIN), iar cele 7 componente sunt grupate în 3 indicatori (I1–I3), fără să se schimbe vreo valoare, deci scorul de bază e 49,8 în loc de 54,6; după toate cele 14 intervenții ajunge la 100 (cu primele 12, la 97,1). Sensibilitatea recalculată cu plafon e în `scripts/sensibilitate_plafon_odin.js`. Diagnosticul (canal C1–C4, limbă C5) nu se combină numeric cu scorul; el explică decalajul.


### Reconstruirea paginii de analiză

```sh
python3 scripts/build_analysis.py
node --test tests/team4.test.cjs
```

Generatorul folosește doar ieșirile Statonauts deja importate. Nu recoltează date și nu pretinde să refacă analizele statistice. Pagina explică diferențele dintre rezultatele originale atunci când două rulări sau rezumate dau valori diferite. Rezultatele H6 retrase și limitele validării asistate de AI sunt marcate explicit.
