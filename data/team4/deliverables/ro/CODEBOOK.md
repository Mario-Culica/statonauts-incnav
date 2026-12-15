# Codebook-ul indicatorilor · IncNav Data Dissemination · Statonauts

Versiunea din 28.11.2026, adusă la zi pe 10.12.2026 (metoda v2.2). E scris astfel încât doi analiști să poată coda o țară independent.
- **Fișa de codare goală:** `analysis/v2/coding_sheet_v2_blank.csv`.
- **Interfața de codare oarbă:** `validare/` (Human Validation Lab, sarcinile E și V).
- **Valorile României** vin din `analysis/v2/rezultate_v2.json`, scris de `analysis/v2/metodologie_v2.py`; `assets/js/team4-engine-v2.js` dă rezultate identice.

## 0. Regulile de scorare

Versiunile anterioare (v1, v2, v2.1) sunt descrise în `CHANGELOG.md`; mai jos e doar metoda curentă, v2.2.
- **Regula:** **un defect, o componentă.**
- **Numitorul pentru D1–D4:** cele 6 statistici aplicabile.
- **O statistică nepublicată** ia 0 pe fiecare proprietate, ca în ODIN; asta păstrează scorul monoton.
- **Necunoscut ≠ 0:** ia valoarea 0,5, mijlocul intervalului, cu limitele (0 și 1) raportate. Mijlocul, nu media elementelor măsurate, păstrează scorul monoton (testele de proprietăți, `tests/test_v2_proprietati.py`).

**Regula de acoperire.**
- Fiecare statistică poate avea `cov`, partea din populația ei pe care o acoperă publicarea structurată, și o publicare separată pentru toată populația, `full` (de exemplu un comunicat PDF).
- Creditul pe proprietatea k e max(cov × q_k(structurat), q_k(completă)).
- D1 = Σ max(cov, 1 dacă există o publicare completă) / 6.
- România: S1 cov necunoscut (foaia CA nu spune pe cine acoperă; am măsurat 1.122 din 2.915 cereri, 38,5%); S5 cov = 0 (foaia PT numără permise, nu stocul).

**Regula de codare pentru acoperire, licență și data publicării (adjudecarea din 8–9 dec. 2026).** Un cod înregistrează ce stabilește publicarea însăși, pagina ei de metadate sau intrarea din catalog. O pondere pe care o estimăm noi, comparând un fișier cu Eurostat, e o constatare, nu un cod: fișierul român de azil conține 1.122 din 2.915 cereri (38,5%, nov. 2024–oct. 2026; 37 din 1.185, adică 3,1%, în 2025), doar ucraineni, dar nu spune pe cine acoperă, deci acoperirea lui e codată necunoscută (0,5, limite 0–1). La fel licența S1 (catalogul și pagina fișierului nu concordă) și data publicării și regularitatea S2 (data creării PDF-ului nu e o dată de publicare). Cu estimările noastre în loc (acoperirea S1 0,385 și licență deschisă; S2 acoperire completă, circa 105 zile, 1 din 8 trimestre), România are 48,4; fiecare schimbare singură dă 46,8–49,2. Categoria nu se schimbă.

**Pragurile de actualitate.**
- Pragurile de întârziere sunt 1, 2 și 3 întârzieri de bază D, unde D = 30 de zile pentru statisticile lunare, 45 pentru cele trimestriale și 90 pentru cele anuale.
- În afara UE, periodicitatea cerută vine din programul statistic național; dacă acesta nu fixează una, e anuală.

**IDP.** S7 (stocul IDP, anual) se adaugă unde țara are persoane strămutate intern; numitorul devine 7, iar scorul pe nucleul de 6 se raportează pentru comparabilitate.

| Componentă | Definiția | Scala de codare |
|---|---|---|
| D1 | Σ acoperirea publicării naționale (o publicare pentru toată populația contează 1; necunoscut 0,5) / 6 | acoperire 0–1 pe statistică |
| D2 | Σ (format + licență) / 2 / 6 | format: 1 structurat (CSV, XLSX, API), 0 PDF sau text web; licență: 1 licență deschisă declarată, 0 niciuna („Copyright” = 0) |
| D3 | Σ (0,5 × întârziere + 0,5 × regularitate) / 6 | întârziere: ≤ D zile 1, ≤ 2D ⅔, ≤ 3D ⅓, altfel 0 (D = 30 lunar, 45 trimestrial, 90 anual); regularitatea: ponderea perioadelor cerute (UE: S1, S3, S5 lunar; S2 trimestrial; S4, S6 anual) cu o publicare națională, nov. 2024–oct. 2026; nicio publicare în fereastră = 0 |
| D4 | Σ (defalcări aplicabile publicate / defalcări aplicabile) / 6 | da 1, parțial 0,5 (clase de vârstă nestandard), nu 0, nu se aplică (cetățenia la apatrizi; la protecția temporară, cetățenia a fost adjudecată ca aplicabilă) |
| D5 | 6 elemente / 6 | 1 prezent și corect, 0,5 parțial, 0 lipsă sau greșit |
| D6 | Σ puncte / 6 locuri fixe (S1, S2, S5 × 2024, 2025) | ≤ 2% = 1, ≤ 5% = 0,5, altfel 0; cifra națională nepublicată sau concept necomparabil = 0; loc neverificat de noi = necunoscut (0,5, cu limite); duplicatele se numără o dată |
| D7 | 5 elemente / 5 | da 1, parțial 0,5, nu 0 |
| Scor | media lui I1 (D1, D7), I2 (D2, D5, D6), I3 (D3, D4) | — |

Coduri: `analysis/v2/coduri_v2.json`. Scripturi: `analysis/v2/metodologie_v2.py` și `assets/js/team4-engine-v2.js`, cu rezultate identice. Verificarea umană: sarcina V din laborator (108 itemi).

## 1. Unitatea, populația și domeniul

**Unitatea de evaluare:** sistemul statistic național al unei țări, la o dată de extragere (România: 24–26.11.2026).

**Canalele evaluate (naționale):** baza de date și rezultatele recensământului ale institutului național de statistică; site-ul agenției producătoare; portalul național de date deschise.

**Canalele de referință (fără scor):** Eurostat și UNHCR. Sunt folosite pentru verificările de coerență (D6) și pentru diagnosticul de canal (C1–C4).

**Statisticile de bază (numitorul lui D1–D3):** o selecție operațională, inspirată de statisticile de stoc și flux recomandate în IRRS (2018) și IROSS (2023). EGRISS nu publică o listă oficială exhaustivă de statistici „de bază” pentru diseminare; IRRS (rezumatul din 2024, p. 4) prezintă „an extensive list of stock and flow statistics … that countries are encouraged to produce”.

| ID | Statistica | Conceptul EGRISS (statistic) | Categoria administrativă sau legală folosită în România | România | De ce e inclusă | Ce e exclus |
|---|---|---|---|---|---|---|
| S1 | cereri de azil (flux) | solicitanți de azil, flux (IRRS) | cererile depuse la IGI | se aplică | statistica de bază a intrărilor | transferurile Dublin, numărate separat; cererile pe cetățenie folosite doar ca defalcare |
| S2 | decizii în primă instanță | fluxul deciziilor (IRRS) | deciziile IGI (statut de refugiat, protecție subsidiară, respingere) | se aplică | recunoașterea și rezultatele | căile de atac (a doua instanță) |
| S3 | cereri în curs (stoc) | solicitanți de azil, stoc (IRRS) | cazurile în curs la sfârșitul lunii | se aplică | stocul de cereri, planificarea serviciilor | — |
| S4 | refugiați și beneficiari de protecție internațională (stoc) | refugiați și persoane cu protecție complementară, stoc (IRRS) | permisele de ședere valabile pentru motive de protecție | se aplică | stocul de bază | foștii refugiați naturalizați |
| S5 | beneficiari de protecție temporară | alte persoane care au nevoie de protecție internațională (IRRS: protecție temporară) | permisele de ședere pentru protecție temporară | se aplică | cel mai mare grup din România (226.710) | cetățenii ucraineni **fără** protecție temporară: cetățenia nu e folosită niciodată ca aproximare a statutului |
| S6 | apatrizi | apatrizi (IROSS) | autodeclarați la recensământul 2021; persoanele raportate la Eurostat | se aplică | populație IROSS | persoanele cu risc de apatridie (nicio sursă) |
| S7 | persoane strămutate intern | IDP (IRIS) | — | **nu se aplică** (fără strămutare internă în perioada pilotului; UNHCR: 0 IDP) | completitudinea cadrului EGRISS | — |

**Modul extins opțional (fără scor):** educația, ocuparea, sănătatea, locuirea și rezultatele ODD pentru aceste populații. Sunt documentate ca context (MEC 2024–2025; ANOFM; raportul de integrare al Guvernului; UNHCR SEIS 2025), dar ținute în afara setului obligatoriu, ca o țară să poată fi codată într-o zi.

## 2. Exemplul lucrat pe România

Codurile vin din `analysis/v2/coduri_v2.json`, rezultatele din `analysis/v2/rezultate_v2.json` (ambele scrise de `metodologie_v2.py`). Codurile pe statistică sunt **extrase cu asistență AI** din fișierele arhivate, apoi codate orb de doi oameni (sarcina V din laborator) și adjudecate la sursă pe 8–9 decembrie 2026.

**Publicările codate ale României (datele de intrare).**

| Statistica | Publicată | Publicarea structurată | Acoperire (cov) | Publicarea pentru toată populația |
|---|---|---|---|---|
| S1 cereri | da | foaia CA, data.gov.ro, XLSX, CC-BY-4.0 în catalog (licență codată necunoscută); întârziere mediană 14 zile; 24 din 24 de luni | necunoscut (măsurat 0,385) | comunicatul IGI din 20.01.2026 (doar totalul, fără licență, întârziere 20 de zile, fără serie) |
| S2 decizii | da | niciuna: doar PDF-ul Evaluării IGI 2024 (creat la ≈105 zile după an; data publicării și regularitatea neconfirmate, codate necunoscute), „Copyright” | necunoscut | — |
| S3 cereri în curs | nu (produsă, trimisă la Eurostat) | — | — | — |
| S4 stocul de protecție | da | niciuna: o singură cifră (4.634 de beneficiari) într-un comunicat IGI din 17.07.2026, întârziere 10 zile, 1 din 2 ani, fără licență, fără dezagregări | 1 (comunicat) | — |
| S5 protecție temporară | da | foaia PT, XLSX, CC-BY-4.0, întârziere 14 zile; numără permisele emise (un flux), nu stocul | 0 | stocul doar în PDF-ul Evaluării IGI 2024 (întârziere ≈105 zile, 1 din 24 de luni) |
| S6 apatrizi | da | INS TEMPO, matricea POP105B, categoria „Apatrid” (anual 2014–2025, actualizată pe 19.10.2026), pe sexe și vârste; județele din recensământul 2021, tabelul 1.18; licența și întârzierea **necunoscute**; regularitate 0,5 | 1 | — |

**Componentă cu componentă.** N = 6 (S7 nu se aplică). Creditul pe proprietatea k = p · max(cov × q_k(structurat), q_k(completă)).

| | Calculul | Valoarea |
|---|---|---|
| **D1** | S1 max(necunoscut 0,5, 1) = 1 · S2 acoperire necunoscută → 0,5 · S3 0 · S4 1 (comunicatul IGI, 17.07.2026) · S5 max(0, 1) = 1 · S6 1 → 4,5 / 6 | **75,0** |
| **D2** | q = (format + licență) / 2. S1 max(0,5 acoperire necunoscută × (1 + 0,5 licență necunoscută) / 2, 0) = 0,375 · S2 0 · S5 max(0 × 1, 0) = 0 · S6 (1 + 0,5 necunoscut) / 2 = 0,75 → 1,125 / 6 | **18,8** |
| **D3** | q = 0,5 × scorul întârzierii + 0,5 × regularitate. S1: structurat 1 × 0,5 (acoperire necunoscută) = 0,5; comunicatul 0,5 × 1 + 0,5 × 0 = 0,5 → 0,5 · S2: acoperire, întârziere și regularitate necunoscute → 0,5 × 0,5 = 0,25 · S5: structurat × 0 = 0; PDF: lunar, D = 30, 105 zile > 90 → 0; 0,5 × 0 + 0,5 × 1/24 = 0,021 · S4: anual, D = 90, 10 zile → 1; 0,5 × 1 + 0,5 × 0,5 = 0,75 · S6: întârziere necunoscută, regularitate 0,5 → necunoscut, numărat la mijloc 0,5 → 2,021 / 6 | **33,7** |
| **D4** | q = defalcări aplicabile publicate / aplicabile. S1: sex 1, vârstă 0,5, cetățenie 0, localizare 0, dizabilitate 0 → 0,3; × 0,5 (acoperire necunoscută) = 0,15 · S2 0 · S5: cetățenia se aplică (adjudecat: „nu”, nu „nu se aplică”) → 0,3; × 0 = 0 · S4: fără defalcări → 0 · S6: sex 1, vârstă 1, localizare 1, dizabilitate 0 (cetățenia nu se aplică) → 0,75 → 0,9 / 6 | **15,0** |
| **D5** | populație 0,5 (H1: foaia CA are doar ucraineni, titlul nu o spune; adjudecat ca parțial) · concept 0,5 (H2: „cumulat” prezentat ca beneficiari) · perioadă 1 · producător 1 · dată 1 · metodă 0 → 4 / 6 | **66,7** |
| **D6** | S1 2024: 2.467 vs 2.400 (+2,8%) → 0,5 · S1 2025: 1.200 vs 1.185 (+1,3%) → 1 · S2 2024: 724 vs 745 (−2,8%) → 0,5 · S5 2024: 162.147 vs 179.735 (−9,8%) → 0 · S2 2025: nepublicat → 0 · S5 2025: cumulat, nu stoc (necomparabil) → 0 → 2 / 6 | **33,3** |
| **D7** | link 1 („Date deschise”, corectat după verificarea umană din 6 dec. 2026) · portal 1 · calendar 0 · site stabil 1 (adjudecat) · portal stabil 1 → 4 / 5 | **80,0** |

**Indicatorii:** I1 = (75,0 + 80,0) / 2 = **77,5** · I2 = (18,8 + 66,7 + 33,3) / 3 = **39,6** · I3 = (33,7 + 15,0) / 2 = **24,4**.
**Scorul v2.2:** (77,5 + 39,6 + 24,4) / 3 = **47,2**, „scăzut”. Rotunjirea e la o zecimală, jumătatea în sus, ca în `assets/js/team4-engine-v2.js`. Fiecare componentă se rotunjește întâi, iar indicatorii se calculează din componentele rotunjite, așa că orice tabel poate fi refăcut de mână din valorile afișate. Din componentele nerotunjite, I3 ar fi 24,3 și scorul 47,1 (I1 și I2 rămân 77,5 și 39,6).
**Incertitudinea:** interval Monte Carlo 90% 31,3–67,6; P(≥ 50) = 0,38. Limitele pentru cele șase necunoscute (licența la S1 și S6, întârzierea la S2 și S6, acoperirea la S1 și S2): 42,1 (necunoscut = 0) până la 55,4 (necunoscut = 1).

## 3. De ce a fost făcută fiecare alegere

**Clasificarea alegerilor:**
- **S:** standard internațional stabilit;
- **C:** convenție din literatură sau practică;
- **O:** ipoteză operațională;
- **J:** judecată de expert;
- **E:** calibrat empiric.

Niciun prag de mai jos nu e calibrat empiric.

| Alegere | Valoare | Clasă | Sursă sau motiv | Ce se întâmplă dacă se schimbă |
|---|---|---|---|---|
| scala | 0–100 | C | ODIN și SPI raportează pe 0–100 | nimic (rescalare liniară) |
| categoriile | 25 / 50 / 75 | O | IncNav propune patru niveluri; pragurile egal distanțate sunt o convenție, nu un standard validat | România: P(≥ 50) = 0,38 |
| ponderi egale | 1/3 pe indicator | C | nu există dovezi publicate pentru ponderi inegale; agregatele ODIN și SPI sunt medii neponderate | sensibilitate Dirichlet: 31,3–67,6 |
| cod parțial | 0,5 | O | mijlocul dintre absent și prezent; folosit doar cu dovezi de acoperire parțială | efect total Sobol 0,01 |
| pragurile de întârziere | D, 2D, 3D (D = 30 lunar, 45 trimestrial, 90 anual) | O | o, două, trei perioade de raportare; nu e un standard publicat | ±5 zile: 0% din varianță (Sobol) |
| fereastra | 24 de luni (regularitate), 12 luni (întârziere) | O | două cicluri anuale complete; comportamentul recent | scorul întârzierii pe publicare 97,2 în loc de 100 (variantele D3 din audit) |
| toleranța de coerență | 2% / 5% | J | mai largă decât eroarea de rotunjire pentru totalurile anuale (≤ ±24 la ≥ 1.000) | azilul 2024 (+2,8%) trece între 0,5 și 0 |
| trierea celulelor mici | celule nenule < 5 | C | o regulă de triere obișnuită în controlul dezvăluirii; nu e un prag universal | e un semnal, nu face parte din scor |
| concentrarea Dirichlet | α = 1 | C | uniformă pe vectorii de ponderi; se raportează și α = 0,5, 2, 5, 20 | abaterea standard a scorului de la 7,6 (α = 0,5) la 1,4 (α = 20); media neschimbată |
| încrederea în categorie | niciuna | — | proiectul nu folosește **niciun** prag de încredere: raportează direct P(scor ≥ 50) (România: 0,38, „scăzut”) | un prag fix, de exemplu 0,8, ar schimba doar eticheta; nu e folosit |

## 4. Corespondența conceptuală (surse primare, arhivate)

Background paper (p. 2) definește dimensiunea ca „timely, accessible, documented, appropriately disaggregated and confidentiality-protected release”. Corespondența:
- *timely* → D3;
- *accessible* → D1, D2, D7;
- *documented* → D5;
- *disaggregated* → D4;
- *confidentiality-protected* → semnalul de protecție;
- D6 (coerența) e adăugarea noastră.

| | Task Outline (p. 2) | Background paper (p. 2) | EGRISS | ODIN (ODD 17.18.1) | SPI | GSBPM 7 | Confidențialitate | Valoarea adăugată pentru persoanele strămutate și apatride |
|---|---|---|---|---|---|---|---|---|
| D1 | „Can users find statistics … ?” | indicatorul 1: „publicly available online through national statistical portals or official publications” | IROSS §338 (p. 108): publicarea online a statisticilor la intervale regulate | elementul de acoperire 1 | pilonul 2 (servicii de date) | 7.2–7.3 | — | acoperirea numărată pe populațiile EGRISS, nu pe numărul de seturi |
| D2 | „accessible and open format” | indicatorul 2: „machine-readable formats with appropriate metadata” | IROSS §338 | elementele de deschidere | pilonul 2 | 7.2 | — | un fișier care acoperă o subpopulație nu e creditat ca complet |
| D3 | „How often are the statistics updated?” | publicarea „timely” (p. 2) | IROSS §338 „at regular intervals” | elementele de acoperire 2–3 (timp) | pilonul 2 | 7.3 | — | cu numitorul fixat la 6, D3 nu poate depăși D1, deci o serie rapidă nu poate umfla scorul |
| D4 | „To what degree the data can be disaggregated (population type, age, sex, disability, geography)” | „appropriately disaggregated” | IRRS: dezagregare pe sex și vârstă (p. 16) | elementele de acoperire 4–5 (geografie) | pilonul 3 | 7.2 | semnalul de protecție („confidentiality-protected release”, Background p. 2) | dizabilitatea și tipul de populație obligatorii |
| D5 | (implicit: interpretarea corectă) | indicatorul 2: „appropriate metadata” | IROSS §338 „detailed accompanying metadata” | deschidere: metadate | pilonul 2 | 7.2, 7.5 | rotunjirea și suprimarea trebuie documentate | definiția populației e verificată față de cifră (subpopulație nedocumentată) |
| D6 | — (original) | — | conceptele IRRS/IROSS (stoc vs flux) | — | — | (calitate, nu un subproces GSBPM 7) | limita de rotunjire | detectează conflictele „stoc” vs „cumulat” și domeniul nedocumentat; **contribuție originală** |
| D7 | „Can users find …” | „official portals and publications; release calendars; APIs” | IROSS §339: partajarea cu UNHCR unde nu există o platformă | — | pilonul 2 | 7.4 | — | testează rutele pe care le-ar folosi un ONG care lucrează cu refugiații |

PARIS21 e relevant pentru lectura despre finanțare (ODD 17.18.3) din documentul bonus, nu pentru D1–D7.

## 5. Granițele cu celelalte dimensiuni IncNav (arbore de decizie)

```
Statistica identifică o populație EGRISS după statut (nu după cetățenie sau țara nașterii)?
├─ nu ──────────────────────────────────────────► în afara domeniului; dacă statisticile generale pot identifica statutul ține de Data Production
└─ da
Există dovezi că statistica e colectată sau compilată?
├─ nu / necunoscut ─────────────────────────────► Data Production (D1 nu se penalizează de două ori; se notează „neprodus” sau „necunoscut”)
└─ da
   E publicată de un canal național?
   ├─ nu ────────────────────────────────────► D1 = 0 pentru această statistică (Dissemination)      ex. S3, cererile în curs: trimise la Eurostat, nepublicate național
   └─ da
      E citibilă de mașină și completă?          nu → D2 parțial/0 (× acoperire)                   ex. deciziile doar în PDF-ul Evaluării IGI 2024
      Poate fi găsită pe rutele oficiale?        nu → D7                                           ex. niciun calendar pentru fișierele IGI de pe data.gov.ro   
      Sunt declarate populația și conceptul?     nu → D5                                           ex. foaia de azil nu spune „doar cetățeni ucraineni”
      Se reconciliază cu referința?              nu → D6 (după verificarea comparabilității)       ex. totalul de azil 2024 +67 față de Eurostat
      E folosită în documentele de politici?     → Data Use (nu Dissemination)                     ex. 4 din 24 de afirmații statistice citează o sursă
      Au fost implicate persoanele strămutate?   → Meaningful Participation                        ex. parteneriate cu RLO (consultare, nu influență)
```

**Dubla numărare.** Regula e „un defect, o componentă”:
- partea de populație lipsă intră ca acoperire, adică disponibilitate (D1–D4, cu structura ierarhică);
- eticheta lipsă intră doar în D5;
- tabelul de corespondență defect → componentă e în `AUDIT_METODOLOGIC_V2.md` §2.1.

## 6. Limitele codebook-ului

- **L1 Dovezi lipsă:** „necunoscut” și „temporar inaccesibil” se înregistrează și se notează după reîncercări. Necunoscutele iau 0,5, cu limitele 0 și 1 raportate: România 42,1–55,4.
- **L2 Suprimarea justificată:**
  - există acum un cod separat, **„protected”**: o defalcare publicată cu celule suprimate după o regulă documentată se numără „da”, deci protecția nu e penalizată niciodată;
  - în codarea României, nicio defalcare nu e parțială din cauza suprimării (vârsta e parțială pentru că clasele nu sunt standard), deci scorul nu se schimbă;
  - un test din `pages/audit.html` și unul din `tests/test_v2_proprietati.py` verifică regula.
- **L3 Judecata:** codurile parțiale și toleranțele D6 implică judecată; fiabilitatea între doi codori umani orbi: sarcina E 71,4% (κ 0,65), sarcina V 55,6% (κ 0,50), sarcina P 56,0% (κ 0,49); toate dezacordurile au fost adjudecate la sursă pe 8–9 dec. 2026 de doi profesori ai Universității din București.
- **L4 Trei țări din UE:** codebook-ul a fost aplicat complet României, Bulgariei și Poloniei, toate din UE; în afara UE s-au făcut doar căutări pe portaluri, iar analiza pe 31 de țări e o triere automată pe portal.
