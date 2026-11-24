# Statonauts – IncNav Data Dissemination

Echipa **Statonauts**, UNHCR Datathon 2026 „Counted in”, dimensiunea IncNav **Data Dissemination**, pilot pe România.

**Întrebarea:** poate cineva să afle, din surse publice, câți refugiați, solicitanți de azil, beneficiari de protecție temporară și apatrizi sunt într-o țară și cum trăiesc?

**Rezultatul pentru România (2026):** canal național **43/100** (scăzut), canal internațional (Eurostat, UNHCR) **66/100** (ridicat), **decalaj de canal 24 de puncte**. La sensibilitate: național 25–44, internațional 65–67, decalaj 23–41.

Toate cifrele sunt reale, extrase și verificate la sursă pe 24 noiembrie 2026. Nicio valoare nu e simulată. Unde o sursă nu publică nimic scriem „nepublicat”, nu 0.

## Ce e în repo

| Cale | Ce conține |
|---|---|
| `index.html` | Aplicația interactivă „Poate cineva să afle?”: harta României pe județe, harta celor 31 de țări UE/SEE, scannerul FAIR, indicatorii D1–D4, poarta de protecție, codarea canalului național |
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

- **D1 Disponibilitate** = statistici publicate oficial / 13
- **D2 Format și metadate** = media, pe statisticile disponibile, a (½ prelucrabil + ½ metadate/4)
- **D3 Actualitate** = media a (frecvență × acoperire + întârziere) / 6
- **D4 Dezagregare** = celule publicate / 19
- **Poarta de protecție:** dacă există celule nerotunjite sub 5 persoane, scorul e plafonat la 74
- **Scor compus:** media celor patru, cu D2 și D3 plafonate la D1 (regula ODIN)

## Surse și licențe ale datelor

Eurostat (CC BY 4.0), UNHCR Refugee Data Finder (CC BY 4.0), IGI pe data.gov.ro (CC BY 4.0 / OGL-ROU-1.0), INS Tempo și Recensământul 2021, ANOFM, Eurostat GISCO (granițe NUTS), Wikidata (coordonate). Lista completă e în registrul surselor.

---

## English summary

Team **Statonauts**, UNHCR Datathon 2026, IncNav Data Dissemination dimension, Romania pilot. Romania scores **43/100** on the national channel and **66/100** on the international channel (Eurostat, UNHCR): a **24-point channel gap**. Open `index.html` for the interactive tool (Romanian interface), `deck/en/index.html` for the English pitch and `docs/incnav_data_dissemination_en.md` for the dimension card and methodological rationale. All figures are real and were checked at source on 24 November 2026; see `cod/registru_surse.md`.
