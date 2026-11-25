# Statonauts – IncNav Data Dissemination

Echipa **Statonauts**, UNHCR Datathon 2026 „Counted in”, dimensiunea IncNav **Data Dissemination**, pilot pe România.

**Întrebarea:** poate cineva să afle, din surse publice, câți refugiați, solicitanți de azil, beneficiari de protecție temporară și apatrizi sunt într-o țară și cum trăiesc?

**Rezultatul pentru România (2026):** scorul dimensiunii Data Dissemination este **49,8/100** (scăzut, la limita cu „ridicat”; interval de sensibilitate 90%: 39,7–58,8), din șapte indicatori D1–D7, cu D3 plafonat la D1 după regula ODIN. **De ce nu e mai mare:** pe aceleași 13 statistici, comparația canalelor (C1–C4) dă **43** pentru canalul național și **66** pentru cel internațional (Eurostat, UNHCR), un **decalaj de 24 de puncte** (23–41 la sensibilitate). Datele există, dar ajung public mai ales prin canale internaționale.

Toate cifrele sunt reale, extrase și verificate la sursă pe 24 noiembrie 2026. Nicio valoare nu e simulată. Unde o sursă nu publică nimic scriem „nepublicat”, nu 0.

## Ce e în repo

| Cale | Ce conține |
|---|---|
| `index.html` | Aplicația interactivă „Poate cineva să afle?”: harta României pe județe, harta celor 31 de țări UE/SEE, scannerul FAIR, comparația canalelor C1–C4, poarta de protecție, codarea canalului național |
| `deck/ro/index.html`, `deck/en/index.html` | Pitch-ul, în română și engleză (14 slide-uri, cu note de vorbitor) |
| `deck/*/project/` | Sursele slide-urilor (HTML + CSS) |
| `docs/incnav_data_dissemination_ro.md` | Documentul complet: fișa dimensiunii, raționament, pilot, replicare, bonus, registrul surselor |
| `docs/incnav_data_dissemination_en.md` | Versiunea în engleză (fișa și raționamentul pentru jurizare) |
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

**Scorul dimensiunii (D1–D7, publicarea națională):** D1 disponibilitate publică, D2 format deschis, D3 actualitate și regularitate, D4 dezagregare, D5 metadate, D6 coerență între surse, D7 găsibilitate și acces. Scorul este media celor șapte, cu D3 plafonat la D1 (regula ODIN: actualitatea, măsurată doar pe seriile care există, nu poate depăși disponibilitatea); celulele mici sunt un semnal separat (do no harm). Definițiile sunt în `metodologie.html`.

**Comparația canalelor (C1–C4, diagnostic pe 13 statistici, național vs internațional):**

- **C1 Disponibilitate** = statistici publicate oficial / 13
- **C2 Format și metadate** = media, pe statisticile disponibile, a (½ prelucrabil + ½ metadate/4)
- **C3 Actualitate** = media a (frecvență × acoperire + întârziere) / 6
- **C4 Dezagregare** = celule publicate / 19
- **Poarta de protecție:** dacă există celule nerotunjite sub 5 persoane, indicele e plafonat la 74
- **Indicele de canal:** media celor patru, cu C2 și C3 plafonate la C1 (regula ODIN)

C1 alimentează D1, C2 alimentează D2 și D5, C3 alimentează D3, C4 alimentează D4.

## Surse și licențe ale datelor

Eurostat (CC BY 4.0), UNHCR Refugee Data Finder (CC BY 4.0), IGI pe data.gov.ro (CC BY 4.0 / OGL-ROU-1.0), INS Tempo și Recensământul 2021, ANOFM, Eurostat GISCO (granițe NUTS), Wikidata (coordonate). Lista completă e în registrul surselor.

---

## English summary

Team **Statonauts**, UNHCR Datathon 2026, IncNav Data Dissemination dimension, Romania pilot. Romania scores **49.8/100** on the dimension (D1–D7, low, on the threshold with high; 90% sensitivity range 39.7–58.8; D3 capped at D1 under the ODIN rule). A channel comparison on the same 13 statistics (C1–C4) explains why: **43** on the national channel vs **66** on the international channel (Eurostat, UNHCR), a **24-point gap**. Open `index.html` for the interactive tool (Romanian interface), `deck/en/index.html` for the English pitch and `docs/incnav_data_dissemination_en.md` for the dimension card and methodological rationale. All figures are real and were checked at source on 24 November 2026; see `cod/registru_surse.md`.

## Versiunea locală extinsă

Pagina principală este `index.html`. Site-ul are șase pagini:

- `index.html`: prezentarea proiectului și acces rapid la analize;
- `explorator.html`: comparația canalelor C1–C4 (diagnosticul din spatele lui D1–D4), hărți, comparație între 31 de țări, filtre și export CSV;
- `laborator.html`: scorul dimensiunii D1–D7, serii lunare și simulatorul celor 12 intervenții;
- `surse.html`: căutare și filtrare în inventarul celor 333 de dovezi;
- `metodologie.html`: legătura dintre scorul D1–D7 și indicii de canal C1–C4, formule și limite;
- `analiza.html`: indicatorii D1–D7 cu foaia de codare și sensibilitatea, coerența (13 verificări), apatrizii, actualitatea IGI, 32 module detaliate, 27 grafice, opt teste cu corecție Holm, recomandările ordonate, bonusul Data Use, concluziile retrase și limitele, tabelele complete și notebook-ul încorporat.

Pornire locală (necesară pentru încărcarea JSON):

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```

Deschide http://127.0.0.1:8765/. Nu sunt necesare dependențe suplimentare.

Datele importate din arhiva echipei (`IncNav_Team4_complet.zip`) sunt în `data/team4/`. `data/provenance.json` consemnează cele 86 de fișiere, hashurile SHA-256 și potrivirea cu arhiva furnizată. Figura `N5_topicuri_ro.png` nu este publicată, iar topicul T7 din `nlp_rezultate.json` este redactat: ambele conțineau nume de persoane. Fișierele au fost copiate din pachetul local `UNHCR_Datathon_2026_Eurostat_RO` și comparate cu `IncNav_Team4_complet.zip`.

`team4-engine.js` adaptează funcțiile de calcul și intervențiile din aplicația furnizată, păstrând regulile. Singura modificare față de aplicația furnizată: D3 e plafonat la D1 (regula ODIN), deci scorul de bază e 49,8 în loc de 54,6; după toate intervențiile rămâne 97,1. Sensibilitatea recalculată cu plafon e în `scripts/sensibilitate_plafon_odin.js`. Indicii de canal C1–C4 nu se combină numeric cu scorul D1–D7; ei explică decalajul.


### Reconstruirea paginii de analiză

```sh
python3 scripts/build_analysis.py
node --test tests/team4.test.cjs
```

Generatorul folosește doar ieșirile Statonauts deja importate. Nu recoltează date și nu pretinde să refacă analizele statistice. Pagina explică diferențele dintre rezultatele originale atunci când două rulări sau rezumate dau valori diferite. Rezultatele H6 retrase și limitele validării asistate de AI sunt marcate explicit.
