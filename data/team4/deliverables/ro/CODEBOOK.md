# Codebook-ul indicatorilor · IncNav Data Dissemination · Statonauts

Versiunea din 28.11.2026, actualizată pe 1.12.2026. E scris astfel încât doi analiști să poată coda o țară independent.
- **Fișa de codare goală:** `recodare/fisa_recodare_D1-D7.csv` (v1) și `analysis/v2/coding_sheet_v2_blank.csv` (v2.2).
- **Interfața de codare oarbă:** `validare/` (Human Validation Lab, sarcinile E și V).
- **Valorile României** vin din `data/team4/analysis/out/results.json` și `assets/js/team4-engine.js` (v1), respectiv din `analysis/v2/coduri_v2.json` (v2.2). Sunt identice, verificat de `pages/audit.html` și `pages/reproducere.html`.

## 0. Metodologia v2.2 (principală din 1 dec. 2026; v2 din 30 nov. și v2.1 păstrate în changelog)

Secțiunile 1–6 specifică v1, baseline-ul. v2 schimbă doar ce auditul final (`AUDIT_METODOLOGIC_V2.md`) a găsit greșit conceptual sau redundant.
- **Regula:** **un defect, o componentă.**
- **Numitorul pentru D1–D4:** cele 6 statistici aplicabile.
- **O statistică nepublicată** ia 0 pe fiecare proprietate, ca în ODIN; asta păstrează scorul monoton.
- **Necunoscut ≠ 0:** ia valoarea 0,5, mijlocul intervalului, cu limitele (0 și 1) raportate. Mijlocul, nu media elementelor măsurate, păstrează scorul monoton (testele de proprietăți, `tests/test_v2_proprietati.py`).

**Regula de acoperire din v2.2.**
- Fiecare statistică poate avea `cov`, partea din populația ei pe care o acoperă publicarea structurată, și o publicare separată pentru toată populația, `full` (de exemplu un comunicat PDF).
- Creditul pe proprietatea k e max(cov × q_k(structurat), q_k(completă)).
- D1 = Σ max(cov, 1 dacă există o publicare completă) / 6.
- România: S1 cov necunoscut (foaia CA nu spune pe cine acoperă; am măsurat 1.122 din 2.915 cereri, 38,5%); S5 cov = 0 (foaia PT numără permise, nu stocul).

**Regula de codare pentru acoperire, licență și data publicării (adjudecarea din 8 dec. 2026).** Un cod înregistrează ce stabilește publicarea însăși, pagina ei de metadate sau intrarea din catalog. O pondere pe care o estimăm noi, comparând un fișier cu Eurostat, e o constatare, nu un cod: fișierul român de azil conține 1.122 din 2.915 cereri (38,5%, nov. 2024–oct. 2026; 37 din 1.185, adică 3,1%, în 2025), doar ucraineni, dar nu spune pe cine acoperă, deci acoperirea lui e codată necunoscută (0,5, limite 0–1). La fel licența S1 (catalogul și pagina fișierului nu concordă) și data publicării și regularitatea S2 (data creării PDF-ului nu e o dată de publicare). Cu estimările noastre în loc (acoperirea S1 0,385 și licență deschisă; S2 acoperire completă, circa 105 zile, 1 din 8 trimestre), România are 48,4; fiecare schimbare singură dă 46,8–49,2. Categoria nu se schimbă.

**Pragurile de actualitate din v2.2.**
- Pragurile de întârziere sunt 1, 2 și 3 întârzieri de bază D, unde D = 30 de zile pentru statisticile lunare, 45 pentru cele trimestriale și 90 pentru cele anuale.
- În afara UE, periodicitatea cerută vine din programul statistic național; dacă acesta nu fixează una, e anuală.

**IDP în v2.2.** S7 (stocul IDP, anual) se adaugă unde țara are persoane strămutate intern; numitorul devine 7, iar scorul pe nucleul de 6 se raportează pentru comparabilitate.

| Componentă | Definiția v2 | Scala de codare | Schimbarea față de v1 |
|---|---|---|---|
| D1 | Σ acoperirea publicării naționale (o publicare pentru toată populația contează 1; necunoscut 0,5) / 6 | acoperire 0–1 pe statistică | regula scrisă explicit: capacitatea de producție (datele trimise la Eurostat) nu se numără |
| D2 | Σ (format + licență) / 2 / 6 | format: 1 structurat (CSV, XLSX, API), 0 PDF sau text web; licență: 1 licență deschisă declarată, 0 niciuna („Copyright” = 0) | completitudinea eliminată; licența adăugată (din D5) |
| D3 | Σ (0,5 × întârziere + 0,5 × regularitate) / 6 | întârziere: ≤ D zile 1, ≤ 2D ⅔, ≤ 3D ⅓, altfel 0 (D = 30 lunar, 45 trimestrial, 90 anual); regularitatea: ponderea perioadelor cerute (UE: S1, S3, S5 lunar; S2 trimestrial; S4, S6 anual) cu o publicare națională, nov. 2024–oct. 2026; nicio publicare în fereastră = 0 | pe statistică, nu pe o singură serie; plafonul D3 ≤ D1 eliminat (nu mai e necesar) |
| D4 | Σ (defalcări aplicabile publicate / defalcări aplicabile) / 6 | da 1, parțial 0,5 (clase de vârstă nestandard), nu 0, nu se aplică (cetățenia la apatrizi și la protecția temporară doar pentru Ucraina) | pe statistică, nu un cod pe țară; orice format |
| D5 | 6 elemente / 6 | 1 prezent și corect, 0,5 parțial, 0 lipsă sau greșit | licența mutată la D2; corectitudinea adăugată (un titlu care ascunde o subpopulație = 0) |
| D6 | Σ puncte / 6 locuri fixe (S1, S2, S5 × 2024, 2025) | ≤ 2% = 1, ≤ 5% = 0,5, altfel 0; cifra națională nepublicată sau concept necomparabil = 0; loc neverificat de noi = necunoscut (0,5, cu limite); duplicatele se numără o dată | numitor fix, ca o țară cu puține verificări să nu fie avantajată; auditul cu 13 verificări rămâne un audit extins, fără scor |
| D7 | 5 elemente / 5 | da 1, parțial 0,5, nu 0 | „publică institutul de statistică” eliminat (neutru instituțional) |
| Scor | media lui I1 (D1, D7), I2 (D2, D5, D6), I3 (D3, D4) | — | era media celor 7 componente |

Coduri: `analysis/v2/coduri_v2.json`. Scripturi: `analysis/v2/metodologie_v2.py` și `assets/js/team4-engine-v2.js`, cu rezultate identice. Verificarea umană: sarcina V din laborator (108 itemi, inclusiv acoperirea).

## 1. Unitatea, populația și domeniul (v1, valabil și în v2.2)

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

## 2. Specificația de măsurare pe componentă (baseline v1)

**Această secțiune e specificația v1, păstrată ca baseline (România 49,8).** Metoda curentă e v2.2 (§0); exemplul lucrat pe România e în §2b.

Toate componentele sunt proporții pe 0–100. Codurile parțiale sunt 0,5. „Necunoscut” și „temporar inaccesibil” se înregistrează separat în fișa de codare; în scorarea v1 erau tratate ca 0 după o reîncercare (vezi §6, limita L1). În v2, necunoscutul ia 0,5, cu limite.

| | Definiția | Numărător | Numitor | Aplicabilitate | Perioada de referință | Regula de codare | Formula | România (exemplu lucrat) |
|---|---|---|---|---|---|---|---|---|
| **D1** Disponibilitate | ponderea statisticilor de bază aplicabile publicate de un canal național în orice format | statistici cu cel mai bun nivel național ≥ 1 | statisticile de bază aplicabile (6) | S7 nu se aplică | ultima publicare din fereastra de referință (serii lunare: ultimele 24 de luni; anuale: ultimii 2 ani; recensământ: ultimul recensământ) | nivelul pe statistică × canal: 0 nepublicat; 1 PDF sau text web; 2 structurat, dar parțial; 3 structurat și complet; se păstrează cel mai bun nivel național (regula R2: numărat o dată) | 100 × #(cel mai bun ≥ 1) / n | 4 / 6 → **66,7** |
| **D2** Format deschis | citibil de mașină și complet | Σ ponderi (cel mai bun nivel 3 → 1; 2 → 0,5; 0–1 → 0) | 6 | ca D1 | ca D1 | un fișier structurat care acoperă doar o subpopulație e 2 (parțial) | 100 × Σ / n | (1 + 0,5 + 0,5) = 1,5 / 6 → **25** |
| **D3** Actualitate și regularitate | cât de repede și cât de regulat apar seriile naționale structurate | 0,5 × scorul întârzierii + 0,5 × regularitate | — | calculat doar dacă există cel puțin o serie structurată | ultimele 12 luni (întârziere), ultimele 24 de luni (regularitate) | scorul întârzierii: ≤ 30 de zile 1; ≤ 60 ⅔; ≤ 90 ⅓; > 90 0 (întârzierea mediană); regularitatea = perioade publicate / așteptate | 100 × (…) apoi **plafonat la D1** | mediana 14 zile → 1; 24/24 → 1; 100 → plafonat **66,7** |
| **D4** Dezagregare | defalcările disponibile în datele naționale structurate | sex, vârstă (clase standard), cetățenie, localizare subnațională, dizabilitate: da 1, parțial 0,5, nu 0 | 5 | defalcarea se aplică populației | ca D1 | plus un semnal de protecție separat dacă celulele nenule sub 5 sunt publicate neprotejate | 100 × Σ / 5 | 1 + 0,5 + 0 + 0 + 0 → **30** (+ semnal) |
| **D5** Metadate | poate un utilizator să citească cifra corect | populația acoperită; conceptul (flux/stoc) și unitatea; perioada de referință; producătorul; data publicării; licența; metoda/contactul | 7 | — | ca D1 | parțial dacă e declarat, dar incomplet sau ambiguu; o definiție declarată, dar greșită, e „nu” | 100 × Σ / 7 | 0 + 0,5 + 1 + 1 + 1 + 1 + 0 = 4,5 → **64,3** |
| **D6** Coerență | pot cifrele naționale să fie reconciliate cu referința folosind informații publicate | puncte pe verificare: sub 2% 1; 2–5% 0,5; definiție nedocumentată 0,25; conflict de concept sau > 5% neexplicat 0 | verificări încrucișate (13) | conceptele aliniate întâi; perechile necomparabile nu sunt notate ca erori | anul fiecărei cifre | rotunjirea la 5 a valorilor întregi poate explica cel mult ±24 pe an (limită deterministă) | 100 × Σ / 13 | 6 / 13 → **46,2** |
| **D7** Găsibilitate și acces | poate un utilizator să găsească și să deschidă datele pe rutele oficiale | pagina producătorului trimite la seturi; listare pe portal; publică institutul de statistică; calendar de publicare; acces stabil la site; acces stabil la portal | 6 | — | verificări repetate în timpul colectării | erori 502 intermitente → parțial; o singură încercare eșuată nu e niciodată codată 0 | 100 × Σ / 6 | 0 + 1 + 0,5 + 0 + 0,5 + 1 = 3 → **50** |

**Indicatorii (stratul de lectură, v1):** I1 = media(D1, D7) = 58,4 · I2 = media(D2, D5, D6) = 45,2 · I3 = media(D3, D4) = 48,4.

**Scorul v1:** media cu ponderi egale a celor 7 componente = **49,8** (regula fixată înainte de grupare; media celor 3 indicatori ar fi fost 50,7).

**Categoriile (IncNav):** foarte scăzut < 25 · scăzut 25–49,9 · ridicat 50–74,9 · foarte ridicat ≥ 75.

## 2b. Exemplul lucrat pe România în v2.2 (metoda curentă)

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
**Scorul v2.2:** (77,5 + 39,6 + 24,4) / 3 = **47,2**, „scăzut”. Rotunjirea e la o zecimală, jumătatea în sus, ca în `assets/js/team4-engine-v2.js`.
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
| categoriile | 25 / 50 / 75 | O | IncNav propune patru niveluri; pragurile egal distanțate sunt o convenție, nu un standard validat | v1: România stă pe 50: P(scor ≥ 47,5) = 0,67, P(≥ 52,5) = 0,38 (`audit_v2_rezultate.json` A5); v2.2: P(≥ 50) = 0,38 |
| ponderi egale | 1/7 (v1); 1/3 pe indicator (v2) | C | nu există dovezi publicate pentru ponderi inegale; agregatele ODIN și SPI sunt medii neponderate | sensibilitate Dirichlet: v1 39,7–58,8; v2.2 31,3–67,6 |
| cod parțial | 0,5 | O | mijlocul dintre absent și prezent; folosit doar cu dovezi de acoperire parțială | codarea ±0,25 explică circa 3% din varianța scorului (A5); în v2.2, 0,01 (Sobol) |
| plafonul de acoperire (v1) | D3 ≤ D1 | S (adaptat) | ODIN, metadatele ODD 17.18.1, p. 2 și p. 4: elementele 2–5 „cannot score higher … than coverage element 1 … to prevent inflated coverage scores based on the publication of just a few indicators”; l-am aplicat actualității | fără plafon 54,6 (ridicat); în v2 plafonul nu mai e necesar, pentru că D3 e pe statistică |
| pragurile de întârziere | v1: 30 / 60 / 90 de zile; v2.2: D, 2D, 3D | O | o, două, trei perioade de raportare; nu e un standard publicat | ±5 zile: 0% din varianță (Sobol v2.2) |
| fereastra | 24 de luni (regularitate), 12 luni (întârziere) | O | două cicluri anuale complete; comportamentul recent | scorul întârzierii pe publicare 97,2 în loc de 100 (variantele D3 din audit) |
| toleranța de coerență | 2% / 5% | J | mai largă decât eroarea de rotunjire pentru totalurile anuale (≤ ±24 la ≥ 1.000) | azilul 2024 (+2,8%) trece între 0,5 și 0 |
| trierea celulelor mici | celule nenule < 5 | C | o regulă de triere obișnuită în controlul dezvăluirii; nu e un prag universal | e un semnal, nu face parte din scor; în v2.2 e un risc contextual cu 4 factori |
| concentrarea Dirichlet | α = 1 | C | uniformă pe vectorii de ponderi; se raportează și α = 0,5, 2, 5, 20 | abaterea standard a scorului de la 7,6 (α = 0,5) la 1,4 (α = 20); media neschimbată |
| încrederea în categorie | niciuna | — | proiectul nu folosește **niciun** prag de încredere: raportează direct P(scor ≥ 50) și numește categoria „la limită” când e cazul | un prag fix, de exemplu 0,8, ar schimba doar eticheta; nu e folosit |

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
| D3 | „How often are the statistics updated?” | publicarea „timely” (p. 2) | IROSS §338 „at regular intervals” | elementele de acoperire 2–3 (timp); regula plafonului | pilonul 2 | 7.3 | — | v1: plafonat la disponibilitate, ca o serie rapidă să nu umfle scorul |
| D4 | „To what degree the data can be disaggregated (population type, age, sex, disability, geography)” | „appropriately disaggregated” | IRRS: dezagregare pe sex și vârstă (p. 16) | elementele de acoperire 4–5 (geografie) | pilonul 3 | 7.2 | semnalul de protecție („confidentiality-protected release”, Background p. 2) | dizabilitatea și tipul de populație obligatorii |
| D5 | (implicit: interpretarea corectă) | indicatorul 2: „appropriate metadata” | IROSS §338 „detailed accompanying metadata” | deschidere: metadate | pilonul 2 | 7.2, 7.5 | rotunjirea și suprimarea trebuie documentate | definiția populației e verificată față de cifră (subpopulație nedocumentată) |
| D6 | — (original) | — | conceptele IRRS/IROSS (stoc vs flux) | — | — | (calitate, nu un subproces GSBPM 7) | limita de rotunjire | detectează conflictele „stoc” vs „cumulat” și domeniul nedocumentat; **contribuție originală** |
| D7 | „Can users find …” | „official portals and publications; release calendars; APIs” | IROSS §339: partajarea cu UNHCR unde nu există o platformă | — | pilonul 2 | 7.4 | — | testează rutele pe care le-ar folosi un ONG care lucrează cu refugiații |

PARIS21 e relevant pentru lectura despre finanțare (ODD 17.18.3) din documentul bonus, nu pentru D1–D7.

## 5. Granițele cu celelalte dimensiuni IncNav (arbore de decizie)

```
Există dovezi că statistica e colectată sau compilată?
├─ nu / necunoscut ─────────────────────────────► Data Production (D1 nu se penalizează de două ori; se notează „neprodus” sau „necunoscut”)
└─ da
   E publicată de un canal național?
   ├─ nu ────────────────────────────────────► D1 = 0 pentru această statistică (Dissemination)      ex. S3, cererile în curs: trimise la Eurostat, nepublicate național
   └─ da
      E citibilă de mașină și completă?          nu → D2 parțial/0 (v2.2: × acoperire)             ex. deciziile doar în PDF-ul Evaluării IGI 2024
      Poate fi găsită pe rutele oficiale?        nu → D7                                           ex. niciun calendar pentru fișierele IGI de pe data.gov.ro   
      Sunt declarate populația și conceptul?     nu → D5                                           ex. foaia de azil nu spune „doar cetățeni ucraineni”
      Se reconciliază cu referința?              nu → D6 (după verificarea comparabilității)       ex. totalul de azil 2024 +67 față de Eurostat
      E folosită în documentele de politici?     → Data Use (nu Dissemination)                     ex. 4 din 24 de afirmații statistice citează o sursă
      Au fost implicate persoanele strămutate?   → Meaningful Participation                        ex. parteneriate cu RLO (consultare, nu influență)
```

**Dubla numărare (raționamentul v1, înlocuit în v2).** În v1, un singur eșec putea afecta două componente când strica două sarcini diferite ale utilizatorului. Exemplu: subpopulația nedocumentată din foaia de azil scădea D2 (fișierul e parțial, deci nu poate fi folosit ca total) și D5 (definiția lipsește, deci utilizatorul nu știe că e parțial).

**În v2 și v2.2 regula e „un defect, o componentă”:**
- partea de populație lipsă intră ca acoperire, adică disponibilitate (D1–D4, cu structura ierarhică);
- eticheta lipsă intră doar în D5;
- tabelul de corespondență defect → componentă e în `AUDIT_METODOLOGIC_V2.md` §2.1.

## 6. Limitele codebook-ului

- **L1 Dovezi lipsă:**
  - în v1, „necunoscut” și „temporar inaccesibil” se înregistrau și se notau după reîncercări;
  - **limitele sunt acum calculate** (`pages/audit.html`, blocul `Limite_L1`): fiecare element codat parțial doar pentru că accesul a eșuat ia „nu” (limita de jos) și „da” (limita de sus);
  - limitele v1: România (site-ul IGI, erori 502 intermitente) **48,7 – 49,8 – 51,0**; pilotul Bulgariei (portal 403) 52,2 – 53,4 – 54,6;
  - în v2.2, necunoscutele iau 0,5, cu limitele 0 și 1: România 42,1–55,4.
- **L2 Suprimarea justificată:**
  - există acum un cod separat, **„protected”**: o defalcare publicată cu celule suprimate după o regulă documentată se numără „da”, deci protecția nu e penalizată niciodată;
  - în codarea României, nicio defalcare nu e parțială din cauza suprimării (vârsta e parțială pentru că clasele nu sunt standard), deci scorul nu se schimbă;
  - un test din `pages/audit.html` și unul din `tests/test_v2_proprietati.py` verifică regula.
- **L3 Judecata:** codurile parțiale și toleranțele D6 implică judecată; fiabilitatea între doi codori umani orbi: sarcina E 71,4% (κ 0,65), sarcina V 55,6% (κ 0,50), sarcina P 56,0% (κ 0,49); dezacordurile sunt în adjudecare.
- **L4 O singură țară:** codebook-ul a fost aplicat complet doar României; analiza pe 31 de țări e o triere automată pe portal, iar Bulgaria și Polonia sunt piloți, cu coduri verificate orb de doi oameni și adjudecate.
