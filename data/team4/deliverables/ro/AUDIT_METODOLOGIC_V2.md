# Auditul metodologic final și metodologia v2.2 · Statonauts (Team 4)

**Versiunea v2.2, 1 decembrie 2026.**

Istoricul versiunilor (toate sunt păstrate; niciuna nu a fost ștearsă):

| Versiune | Data | România | Ce s-a schimbat | Unde e păstrată |
|---|---|---|---|---|
| v1 | 24 nov. | 49,8 | media celor 7 componente, D3 plafonat la D1 | `team4-engine.js`, fiecare raport v1 |
| v2 | 30 nov. | 45,7 | un defect = o componentă, 3 indicatori | CHANGELOG |
| v2.1 | 1 dec. | 43,7 | D6 pe 6 locuri fixe; necunoscut = 0,5 | `METHODOLOGY_AUDIT_V2_1_arhiva.md` |
| **v2.2** | 1 dec. | **47,2** | publicările ponderate cu acoperirea populației; praguri de întârziere pe periodicitate; regula S7 pentru persoanele strămutate intern | acest document |

**Cod și teste.**
- Scripturi: `analysis/v2/metodologie_v2.py` (Python) și `team4-engine-v2.js` (browser). Ambele citesc `analysis/v2/coduri_v2.json`, iar `reproducere.html` verifică că dau rezultate identice.
- Teste și benchmark-uri: `tests/test_v2_proprietati.py` (17 din 17 trec), `analysis/v2/benchmark_injectii.py` (setul de dezvoltare), `analysis/v2/benchmark_independent.py` (setul de test) și `analysis/v2/cautare_portaluri.py` (protocolul de căutare pe portaluri).

**Întrebarea de la care am pornit.** Nu am întrebat „ce altceva mai putem calcula?”. Am pus patru întrebări fiecărei formule:
- măsoară un singur lucru, o singură dată?
- are un numitor apărabil?
- se comportă așa cum cere semnificația ei?
- contrazic rezultatele ei vreo altă parte a lucrării?

Nimic nu a fost adăugat pentru complexitate. Fiecare schimbare de regulă din v2.1 și v2.2 a fost declanșată de un test scris sau de un scenariu adversarial și e înregistrată împreună cu acel test.

## 1. Spațiul de măsurare și starea fiecărei statistici

**Spațiul.**
- **Statistici:** 6 statistici de bază S1–S6 pe țară, plus S7 (persoanele strămutate intern, IDP) unde se aplică (§2.4).
- **Canale naționale:** institutul de statistică, instituția producătoare, portalul de date deschise.
- **Fereastra de referință:** noiembrie 2024–octombrie 2026.
- **Defalcări:** sex, vârstă pe clase standard, cetățenie, localizare subnațională, dizabilitate.
- **Dovezi:** un fișier arhivat, un URL și un hash SHA-256 pentru fiecare cod.

**Taxonomia stărilor** (păstrată pe statistică în `rezultate_v2.json → diagnostice_v2`):

| Stare | Tratament |
|---|---|
| nu se aplică | iese din numitor |
| publicat · publicat parțial · suprimat după o regulă documentată | se numără ca publicat; suprimarea justificată nu e penalizată niciodată |
| produs, nepublicat (datele ajung la Eurostat) | 0, raportat separat ca eșec de diseminare |
| neprodus | 0, semnalat ca problemă de producție (dimensiunea Data Production) |
| nepublicat, producție neverificată | 0, cu această notă |
| temporar inaccesibil | reîncercat după cel puțin 24 de ore; dacă persistă, e indisponibil pentru utilizatori |
| dovezi insuficiente | necunoscut: mijlocul intervalului, 0,5, cu limitele 0 și 1 |

**Statisticile nepublicate, pe țări:**
- **România:** S3 produsă, nepublicată (S4 a fost găsită într-un comunicat IGI la verificarea surselor din 3 decembrie 2026).
- **Bulgaria:** S3 produsă, nepublicată; la S4 și S5 producția nu e verificată.
- **Polonia:** S3 produsă, nepublicată.

## 2. Formulele (v2.2)

**Notații.**
- Statistica s are disponibilitatea p_s ∈ {0, 1} și acoperirea cov_s ∈ [0, 1]. Acoperirea e partea din populația statisticii pe care o acoperă publicarea ei structurată.
- s poate avea și o publicare separată pentru toată populația („completă”, de exemplu un comunicat PDF).
- Pentru proprietatea k, q_k(r) ∈ [0, 1] e calitatea publicării r.

| | Formula | Note |
|---|---|---|
| creditul lui s pe k | p_s · max(cov_s · q_k(structurată_s), q_k(completă_s)) | fiecare proprietate e creditată pe publicarea care o are, înmulțită cu partea din populație pe care o acoperă |
| D1 Disponibilitate | Σ_s p_s · max(cov_s, 1 dacă există o publicare completă) / N | orice publicare națională pentru populația statisticii |
| D2 Format și licență | Σ_s credit[(structurat + licență deschisă) / 2] / N | „Copyright” fără licență deschisă = 0 |
| D3 Actualitate | Σ_s credit[½ întârziere + ½ regularitate] / N | pragurile de întârziere depind de periodicitate (§2.3); nicio publicare în fereastră = 0 |
| D4 Dezagregare | Σ_s credit[defalcări aplicabile publicate / defalcări aplicabile] / N | orice format; „protejat” = da |
| D5 Metadate | 6 elemente, fiecare 1 prezent și corect, 0,5 parțial, 0 lipsă sau greșit | corectitudinea e testată unde există un test (H1, H2) |
| D6 Coerență | Σ puncte pe 6 locuri fixe (S1, S2, S5 × 2024, 2025) / 6 | ≤ 2% = 1, ≤ 5% = 0,5, altfel 0; vezi §2.2 |
| D7 Găsibilitate | 5 elemente: link, portal, calendar, site stabil, portal stabil | neutru instituțional |
| Indicatori | I1 = (D1 + D7)/2 · I2 = (D2 + D5 + D6)/3 · I3 = (D3 + D4)/2 | |
| Scor | (I1 + I2 + I3) / 3 | |

N = 6, sau 7 unde se aplică S7.

**Publicările României cu acoperire parțială** (din fișierele arhivate):
- **S1:**
  - foaia structurată CA acoperă 1.122 din 2.915 cereri (38,5%, nov. 2024–oct. 2026, referința Eurostat); în practică, doar solicitanții ucraineni;
  - toată populația apare doar într-un comunicat (20.01.2026: 1.200 de cereri în 2025), fără serie, fără defalcări și fără licență deschisă.
- **S5:**
  - foaia PT numără permisele emise în lună (un flux), nu stocul, deci acoperă 0% din S5;
  - stocul apare doar în PDF-ul Evaluării IGI 2024 (162.147, publicat pe 15.04.2025).

### 2.1 Punctul 1: „un defect, o componentă” față de penalizările imbricate

Cele două reguli se aplică unor lucruri diferite.

- **Disponibilitatea e obiectul, nu un defect printre altele.** D2–D4 sunt proprietăți *ale unei publicări*. Dacă nu există publicare, proprietățile nu există, deci valoarea lor e 0. E structura ierarhică D_k(s) = disponibilitate × acoperire × calitate_k, ca în ODIN (acoperire × deschidere).
  - Nu sunt patru penalizări pentru același defect. E o singură absență, citită pe fiecare proprietate care cere obiectul.
- **Alternativa încalcă o proprietate necesară.** Un numitor condiționat (doar statisticile publicate) nu are imbricare. Pe date reale nu e monoton: Bulgaria scade de la 58,2 la 57,8 când publică încă o statistică în PDF (`test_monotonie`). Un indice în care a publica mai multe date scade scorul nu poate fi apărat în fața unui decident.
- **Defectele unei publicări existente se numără fiecare o singură dată.**

| Defect | Se numără doar în | Explicit nu se numără în |
|---|---|---|
| doar PDF | D2 | D4 (defalcările se numără în orice format) |
| fără licență deschisă | D2 | — |
| întârziat sau neregulat | D3 | D1 |
| defalcare lipsă | D4 | D2 |
| etichetă greșită de populație sau concept | D5 | D6 (D6 compară doar cifre cu același concept) |
| cifra diferă de referință | D6 | D5 |
| imposibil de găsit | D7 | D1 |

- **Și acoperirea e disponibilitate, nu un al doilea defect.** Un fișier care acoperă 38,5% din solicitanți e 38,5% dintr-o publicare pentru acea statistică.

### 2.2 Punctul 2: D6 descompus

| | Locuri | Publicate național | Comparabile semantic | Verificate de noi | Coerența numerică pe cele verificate | D6 |
|---|---|---|---|---|---|---|
| România | 6 | 5 | 4 | 4 | 50% | 33,3 |
| Bulgaria | 6 | 6 | 6 | 5 (1 necunoscut) | 100% | 91,7 |
| Polonia | 6 | 6 | 6 | 5 (1 necunoscut) | 100% | 91,7 |

- **D6 al României are trei părți separate:**
  - S2 2025 nu e publicat național;
  - S5 2025 publică un cumul, nu un stoc, deci lipsește statistica cerută, cu acel concept;
  - dintre cele 4 locuri comparabile, unul e coerent sub 2% (S1 2025), două sub 5% (S1 2024 și S2 2024, ambele 2,8%), iar unul diferă cu 9,8% (S5 2024). Coerența numerică e de 2 din 4 puncte posibile, 50%.
- **Verificarea dublei penalizări:**
  - Locurile nepublicate și necomparabile sunt 0 după aceeași regulă ierarhică din §2.1. Cifra cerută, cu conceptul cerut, lipsește pentru acel an.
  - *Eticheta* de cumul prezentat ca stoc e un defect de D5 (H2) și se numără doar acolo.
  - Lipsa lui S2 2025 nu se numără în D1, pentru că D1 numără statistica, iar S2 e publicată pentru 2024.
  - Niciun defect nu intră în două componente.

### 2.3 Punctul 7: pragurile de actualitate pe periodicitate

Un prag unic de 30 de zile e greșit pentru datele anuale. În v2.2, pragurile de întârziere sunt 1, 2 și 3 întârzieri de bază D (scor 1, ⅔, ⅓, apoi 0), cu D stabilit de periodicitatea cerută:

| Periodicitate | D | Praguri (zile) | Statistici (UE: Reg. 862/2007, modificat prin 2020/851) |
|---|---|---|---|
| lunar | 30 | 30 / 60 / 90 | S1, S3, S5 |
| trimestrial | 45 | 45 / 90 / 135 | S2 |
| anual | 90 | 90 / 180 / 270 | S4, S6, S7 |

- **Regularitatea** e ponderea perioadelor cerute din fereastră care au o publicare națională.
- **În afara UE,** periodicitatea cerută se ia din:
  - programul statistic sau legea țării, dacă o fixează;
  - altfel, din ciclul de raportare UNHCR, care e anual (cu cifre la jumătatea anului unde se raportează). Valoarea implicită e „anual”, D = 90, și e scrisă în fișa de codare a țării.
- **Sunt convenții, nu valori calibrate.** Analiza globală de sensibilitate (§5) arată că pragurile mutate cu ±5 zile explică 0% din varianță în toate cele trei țări. Alegerea nu conduce concluziile.

### 2.4 Punctul 8: persoanele strămutate intern (S7)

- **Unde se aplică:** S7 (stocul IDP) se adaugă unde țara are IDP după UNHCR sau IDMC. Numitorul devine atunci 7 în loc de 6.
- **Comparabilitate:** scorul pe nucleul comun de 6 statistici se raportează alături (`core6`), ca țările cu și fără IDP să rămână comparabile.
- **Pilotul nostru:** S7 nu se aplică României, Bulgariei sau Poloniei, deci scorurile lor nu se schimbă.
- **Teste:**
  - o țară cu IDP care nu publică S7 ia 91,3 în loc de 100, iar scorul ei pe nucleul de 6 rămâne 100;
  - unde S7 nu se aplică, nu se schimbă nimic.

### 2.5 Punctul 9: confidențialitatea ca risc contextual

Pragul de 5 e o convenție, nu un standard universal. Agențiile folosesc reguli diferite (praguri de 3, 5 sau 10, rotunjire, suprimare de celule, zgomot; vezi ESS Handbook on Statistical Disclosure Control). Riscul depinde de context, deci nu notăm un prag unic. Înregistrăm un **semnal în afara scorului**, cu patru factori:

1. **Celule mici:** ponderea celulelor nenule sub pragul propriu al agenției. Dacă agenția nu are unul, 1–4 se folosește ca valoare de triere și e declarată ca atare.
2. **Granularitate:** geografie subnațională sau perioade de o singură lună.
3. **Combinații sensibile:** cetățenie × sex × vârstă într-un singur tabel, pentru cetățeniile mici.
4. **Diferențiere:** tabele care se suprapun (de exemplu lunar și cumulat), din care o celulă suprimată poate fi recalculată.

- **România:** în foaia CA, 81% din celulele nenule au 1–4 persoane (Wilson 95%: 67–90%). Foaia e lunară și combină cetățenie × sex × vârstă. Factorii 1–3 sunt prezenți, deci semnalul e **ridicat**.
- **Tratamentul în scor:** suprimarea justificată nu e penalizată niciodată (D4 „protejat” = da, testul din §3).
- **Recomandare:** alegerea unei reguli potrivite contextului, nu „5 peste tot”.

## 3. Proprietăți: demonstrații analitice și teste automate

### 3.1 Demonstrații

Toate argumentele folosesc formulele din §2, cu o valoare fixă u ∈ [0, 1] pentru necunoscute.

- **P1 Mărginire.**
  - Fiecare credit e un produs și un maxim de numere din [0, 1], deci e în [0, 1].
  - Fiecare D_k e media a N astfel de termeni (D5–D7 sunt medii de elemente din [0, 1]), deci D_k ∈ [0, 100].
  - Indicatorii și scorul sunt combinații convexe, deci sunt în [0, 100].
  - Scorul = 0 dacă și numai dacă fiecare componentă e 0; scorul = 100 dacă și numai dacă fiecare componentă e 100.
- **P2 Monotonie.** Fiecare afirmație decurge din cea dinainte:
  1. Creditul e nedescrescător în fiecare dintre p, cov, q(structurată) și q(completă), pentru că produsele de numere nenegative și maximul păstrează ordinea.
  2. D_k e o sumă cu ponderi nenegative de credite, cu un numitor **fix**, deci e și el nedescrescător.
  3. Indicatorii și scorul sunt combinații nenegative ale lui D_k, deci sunt nedescrescători.
  4. Așadar, îmbunătățirea oricărui element nu scade niciodată scorul.
- **Unde P2 nu se mai aplică (contraexemple, motivul pentru care acele variante au fost respinse):**
  - **(a) Imputarea dependentă de date (v2: necunoscut = media elementelor măsurate).** Un element nou, slab, scade valoarea imputată celorlalte. Găsit în 39 din 600 de țări de test aleatoare.
  - **(b) Numitorul condiționat.** Adăugarea unei statistici slabe scade media. Caz real: Bulgaria, 58,2 → 57,8.
- **P3 Invarianță la duplicare.**
  - D6 e o funcție de *mulțimea* locurilor fixe; o verificare repetată ajunge pe același loc și e ignorată.
  - Unitatea lui D1–D4 e statistica, nu fișierul, deci împărțirea unei publicări în mai multe fișiere nu schimbă nimic.
- **P4 Limitele pentru necunoscute.** După P2, scorul e nedescrescător în u, deci scor(u = 0) ≤ scor(u = 0,5) ≤ scor(u = 1). Nu e liniar în u, din cauza maximului din credit. Mijlocul nu e neapărat centrul limitelor; raportăm ambele limite.
- **P5 Manipulare.**
  - Publicarea unui fișier gol (p = 1, toți termenii de calitate 0, cov = 1) crește doar D1, cu 100/N.
  - Scorul crește deci cu cel mult 100/(2·3·N) = 2,78 puncte (N = 6).
- **P6 Acoperirea și reziduul ei.**
  - Creditele D1–D4 sunt cel mult cov pentru o publicare cu acoperire parțială.
  - D5 și D7 se măsoară la nivel de canal și nu depind de cov. Pentru o țară ale cărei fișiere sunt perfecte, dar acoperă o parte c, cu D5 = D7 = 1 și D6 = 0 (totalul național nu e publicat), scorul e (1/3)[(c + 1)/2 + (c + 0 + 1)/3 + c] = (11c + 5)/18.
  - La c = 0,02 rezultă **29,0**, exact ce întoarce testul automat.
  - La c = 0, maximul e 27,8, sau 38,9 dacă o publicare completă face D6 = 1.
  - **Risc rezidual:** metadatele bune și găsibilitatea sunt recompensate chiar și când acoperirea e neglijabilă. E acceptat, pentru că sunt proprietăți reale ale canalului. Scorul rămâne totuși „scăzut”, sub 50, pentru orice c < 0,36.

### 3.2 Teste automate (17 din 17 trec)

Țările de test sunt construite și etichetate; nu sunt date.

| Proprietate | Rezultat |
|---|---|
| țară goală = 0 · țară perfectă = 100 | trece |
| suprimarea justificată nu e penalizată | trece (100) |
| fiecare defect singur: 0 < scor < 100 | trece: doar PDF 88,9, deschis dar greșit semantic 85,2, imposibil de găsit 83,3, întârziat și neregulat 83,3 |
| deschis, dar greșit ≤ corect, doar PDF | trece |
| invarianță la verificări D6 duplicate, la producător, la împărțirea în fișiere | trece |
| mărginire (600 de țări de test aleatoare) | trece, 0 încălcări |
| monotonie (600) | trece, 0 încălcări |
| scorul între limitele necunoscutelor | trece |
| un fișier gol aduce ≤ 2,8 puncte | trece (2,8) |
| **acoperire, adversarial:** fișiere perfecte pentru 2% din populație dau < 50 | trece: 2% → 29,0, 10% → 33,9, 38% → 51,0, 50% → 58,3, 90% → 82,8, 100% → 100 |
| acoperirea e monotonă | trece |
| o publicare completă în PDF garantează D1, nu și D2 | trece |
| IDP: S7 aplicabil, dar nepublicat < 100, nucleul de 6 = 100 · neaplicabil = neschimbat | trece (91,3 / 100) |

## 4. Rezultate (v2.2)

| | România | Bulgaria* | Polonia* |
|---|---|---|---|
| D1 · D2 · D3 · D4 | 75,0 · 18,8 · 33,7 · 15,0 | 75,0 · 20,8 · 45,1 · 36,3 | 100,0 · 79,2 · 53,5 · 41,7 |
| D5 · D6 · D7 | 66,7 · 33,3 · 80,0 | 58,3 · 91,7 · 60,0 | 83,3 · 91,7 · 80,0 |
| I1 · I2 · I3 | 77,5 · 39,6 · 24,4 | 67,5 · 56,9 · 40,7 | 90,0 · 84,7 · 47,6 |
| **Scorul v2.2** | **47,2** | **55,0** | **74,1** |
| interval 90% (20.000 de extrageri) · P(≥ 50) | 31,3–67,6 · 0,38 | 44,0–65,2 · 0,78 | 56,6–87,6 · 0,99 |
| limitele pentru necunoscute | 42,1–55,4 | 39,2–72,4 | 65,1–83,1 |
| v2.1 · v1 | 43,7 · 49,8 | 55,0 · 53,4 | 74,1 · 76,5 |

\* Coduri asistate de AI, verificate orb de doi oameni și adjudecate. Și codurile pe statistică ale României sunt extrase cu asistență AI din fișierele arhivate. **Toate au fost apoi codate orb de doi membri ai echipei și adjudecate la sursă pe 8 decembrie 2026.**

**De ce a scăzut România de la 43,7 la 35,5** (înainte de verificarea surselor din 3 decembrie 2026, care a dus-o la 42,5, apoi la 45,8 după verificarea umană din 6 decembrie și la 47,2 după adjudecarea umană completă din 8–9 decembrie)**.**
- v2.1 credita foile CA și PT ca și cum ar acoperi tot S1 și tot S5. Nu le acoperă: 38,5%, respectiv 0% (§2).
- Publicările structurate ale Bulgariei și Poloniei acoperă toată populația, deci scorurile lor nu se schimbă.
- E corectarea unei erori de validitate, făcută după ce un scenariu adversarial a scos-o la iveală („fișiere perfecte pentru 2% din populație” ieșeau mari în v2.1). Nu e o ajustare.

**Diferențele dintre țări, pe perechi** (punctul 11): 20.000 de scenarii metodologice comune, aplicate tuturor țărilor deodată; necunoscutele sunt extrase separat pe țară.

| | Media | Interval 90% | P(diferență > 0) |
|---|---|---|---|
| România − Bulgaria | −7,5 | −17,6 până la 5,4 | 0,16 |
| Polonia − România | 26,5 | 15,2 până la 39,3 | 1,00 |
| Polonia − Bulgaria | 19,1 | 8,8 până la 27,6 | 1,00 |

- Polonia e clar peste celelalte două țări.
- România și Bulgaria sunt practic la egalitate (România e sub în 42% din scenarii); intervalul include 0, deci **nu le ordonăm**.
- Incertitudinea de codare dincolo de codurile necunoscute nu e inclusă; toate trei țările folosesc codurile adjudecate.

**Calea de politici (România, 18 propuneri):** 12 propuneri → 84,6; 14 → 92,9; toate 18 → 100. Calea completă: 49,0, 52,8, 55,3, 62,8, 71,9, 71,9, 75,2, 77,1, 79,6, 81,4, 81,4, 84,6, 92,0, 92,9, 96,5, 98,1, 98,1, 100,0.
- Trei pași adaugă 0 puncte: propunerea 6 (link direct de pe pagina de statistici IGI spre fișiere), 11 (pagini de statistici stabile) și 17 (apatrizi pe vârste). După adjudecarea umană din 8–9 decembrie, acestea există deja în codurile României, deci rămân în listă pentru completitudine, dar nu sunt cereri.
- Propunerea 2 (publicarea cererilor pentru toate cetățeniile) și propunerea 5 (publicarea stocului de protecție temporară, declarat ca stoc) ridică acoperirea la 1.
- Eurostat primește deja deciziile, cererile în curs și protecția temporară pe cetățenie, sex și vârstă. Stocul de protecție (`migr_resvalid`) are doar cetățenia, deci sexul și vârsta ar fi acolo tabulări noi. Vârsta apatrizilor nu a fost verificată.

**Diagnostice (în afara scorului).**

| | România | Bulgaria | Polonia |
|---|---|---|---|
| D1 condiționat de producție | 83,3 | 100,0 | 100,0 |
| acoperirea întregii populații de către publicările structurate | 33,3 | 33,3 | 83,3 |

## 5. Agregare și sensibilitate globală

| | Media celor 3 (principal) | Geometrică | Mazziotta–Pareto | Minimul |
|---|---|---|---|---|
| România | 47,2 | 38,9 | 34,9 | 24,4 |
| Bulgaria | 55,0 | 53,9 | 52,8 | 40,7 |
| Polonia | 74,1 | 71,3 | 69,3 | 47,6 |

- **Ordinea:** Polonia, Bulgaria, România la orice regulă.
- **Profilul neuniform al României:** I1 77,5 față de I3 24,4. De aceea, regulile care limitează compensarea scad cel mai mult România (Mazziotta–Pareto −10,6, față de −2,2 pentru Bulgaria). Media aritmetică rămâne rezultatul principal, pentru transparență, și e regula *cea mai favorabilă* României.

**Indicii Sobol de efect total** (N = 4.096 pe matrice):

| Sursa | România | Bulgaria | Polonia |
|---|---|---|---|
| ponderile indicatorilor | 0,81 | 0,26 | 0,75 |
| selecția statisticilor | 0,06 | 0,06 | 0,02 |
| valoarea unui cod „parțial” | 0,00 | 0,00 | 0,03 |
| valorile necunoscute | 0,12 | 0,74 | 0,28 |
| selecția locurilor D6 | 0,01 | 0,00 | 0,00 |
| pragurile de întârziere · toleranța D6 | 0,00 | 0,00 | 0,00 |

- Pentru România și Polonia, cea mai mare parte a incertitudinii e normativă (ponderile), mai ales pentru România, unde indicatorii sunt foarte depărtați între ei. Pentru Bulgaria domină codurile necunoscute (0,74): multe dintre defalcările și întârzierile ei au rămas necunoscute după adjudecare.
- Incertitudinea de codare e o sursă separată; doar validarea de doi oameni o poate măsura.

## 6. Benchmark-uri: setul de dezvoltare și setul de test independent

**Setul de dezvoltare** (`benchmark_injectii.py`, seriile Eurostat reale ale României, sămânța 20261201, zgomot de circa 1,5%; neschimbat din v2.1):
- Regulile noastre: precizie 0,95, recall 1,00, F1 0,98, alarme false pe controalele negative 0,15.
- Fără referință externă: F1 0,79 și alarme false 1,00.

**Analiza celor 27% alarme false (punctul 5).**
- Alarmele false la rotunjiri și revizii legitime *nu* vin din lunile mici; seria României nu are niciuna sub 50.
- Cauza e **testarea multiplă**. Regula lunară aplică câte un test pe fiecare dintre cele 58 de luni. O depășire rară pe lună (≈ 0,6%) face ca circa 30% din fișierele curate să aibă cel puțin o lună semnalată (101 luni semnalate în 300 de fișiere curate).
- Regula lunară v2.2 tolerează maximul dintre dublul limitei de rotunjire (5) și 10%. A fost aleasă **doar pe setul de dezvoltare**.

**Setul de test independent** (`benchmark_independent.py`). Totul diferă de setul de dezvoltare:
- **Țările:** Bulgaria și Polonia, din JSON-ul Eurostat arhivat.
- **Semințele și zgomotul:** 101, 202 și 303; zgomot 0,5%, 1,5% și 3%.
- **Tipuri noi de scenarii:** amestec first-time/total, fișier pe perioadă parțială, serie reală de cumul (asytpfm), șoc real în ambele serii.

Detectorii sunt înghețați; nimic nu a fost ajustat pe acest set.

| Detector | F1 (zgomot 0,5 / 1,5 / 3%) | Alarme false (0,5 / 1,5 / 3%) |
|---|---|---|
| regulile noastre, regula lunară v2.1 (înghețată) | 0,99 / 0,98 / 0,83 | 0 / 0,07 / 0,84 |
| regulile noastre, regula lunară v2.2 | 0,99 / 0,99 / 0,98 | 0 / 0 / 0,05 |
| doar disponibilitate · doar volum | 0,18 | 0 |
| doar actualitate | 0,33 | 0 |

**Limite.**
- Regula v2.1 cedează la zgomot de 3%; regula v2.2, nu.
- Amestecurile first-time/total sunt cazul cel mai greu (recall 0,77–0,90).
- Ambele seturi au fost construite de noi din serii reale. Arată că regulile detectează ce specifică, pe țări și niveluri de zgomot nevăzute. Nu sunt o dovadă de performanță pe defecte *reale* nevăzute.

## 7. D7: protocol reproductibil de căutare pe portaluri (punctul 4)

**Protocolul** (`cautare_portaluri.py`):
- Interogările sunt fixe pe statistică, în limba națională, iar regulile de relevanță (cuvinte-cheie; producătorul pentru România) sunt fixate înainte de rulare.
- k = 10. JSON-ul brut e arhivat pentru fiecare interogare (`analysis/v2/cautare/2026-11-30T1009/`), iar căutarea se repetă.

| | Succes@1 | Succes@10 | MRR | Identic la repetare |
|---|---|---|---|---|
| România (data.gov.ro) | 0,50 | 0,50 | 0,50 | da |
| Polonia (dane.gov.pl) | 0,00 | 0,33 | 0,08 | da |
| Bulgaria (data.egov.bg) | nu se poate măsura: API-ul a răspuns 403 | | | |

**Decizie: diagnostic, nu intră în scor.** Motivele:
1. Măsoară doar portalul de date deschise, nu și site-ul producătorului, deci nu e neutru instituțional, cum trebuie să fie D7.
2. Relevanța după cuvinte-cheie e grosieră, deci un om trebuie să judece rezultatele arhivate (sarcina umană 6).
3. Una din cele trei țări nu poate fi măsurată, deci nu poate fi folosită pentru comparații între țări.

Rezultatele sunt raportate ca dovadă de sprijin pentru elementul „portal” din D7.

## 8. Matricea de corespondență

| Cerința organizatorilor | Standard | Componentă | Dovezi |
|---|---|---|---|
| „publicly available” | ODIN coverage, SPI P2, GSBPM 7.1 | D1 (cu acoperire) | fișa de codare, registrul de dovezi |
| „machine-readable formats with appropriate metadata” | ODIN openness | D2 | catalogul, testele pe fișiere |
| „timely” | actualitatea și punctualitatea ESS; periodicitatea cerută | D3 | datele publicării |
| „appropriately disaggregated” | IRRS/IROSS, ODD 17.18.1 | D4 | foile CA, PT; recensământul 1.18 |
| „documented” | ESMS/SIMS | D5 | H1, H2 |
| (implicit) se poate avea încredere în cifră | coerența ESS | D6 | seriile Eurostat |
| „can users find” | FAIR findable, GSBPM 7.4 | D7 (+ protocolul de căutare, diagnostic) | verificările site-urilor, JSON-ul arhivat al căutărilor |
| „confidentiality-protected” | manualul ESS SDC, do no harm | semnal contextual (§2.5) | H5 |
| IDP (IRIS/EGRISS) | IRIS | S7 unde se aplică | §2.4 |

## 9. Validarea umană: ce e gata, ce nu

**Gata.**
- Laboratorul are sarcinile E, V, P, A, R, B, C, D, G și F, codate independent de doi adnotatori.
- Fiecare item arată:
  - criteriul;
  - pasajul exact și pagina;
  - fișierul arhivat și linkul oficial;
  - explicația fiecărei variante;
  - „necunoscut” și „temporar inaccesibil”;
  - note.
- Referințele apar doar după ce codorul blochează sarcina.
- Navigarea adăugată în v2.2, ca să se piardă mai puțin timp fără să se reducă eșantionul:
  - „următorul necompletat” (buton și tasta N);
  - itemii rămași și minutele estimate în bara de progres;
  - reluarea de la primul item fără răspuns;
  - Alt+← și Alt+→, Enter, S, U și 1–9.
- Adjudecarea (`adjudecare.html`) merge doar după ce ambii codori au blocat. Răspunsurile originale rămân neschimbate.
- Scriptul de analiză `calculeaza_validare.py` calculează κ, α, AC1, matricile de confuzie și precizia Wilson și recalculează scorul pe fiecare codor.

**Nefăcut:** nicio codare de doi oameni încă. Fiabilitatea între codori **nu e stabilită**. *Actualizare, 8 dec. 2026:* între timp, doi membri ai echipei au codat orb sarcinile E, V și P; acordul dintre ei e κ 0,65, 0,50 și 0,49, iar toate dezacordurile au fost adjudecate la sursă pe 8 decembrie 2026; scorurile folosesc codurile adjudecate (`VALIDARE_RAMASA.md`).

### 9.1 Cât contează codorul, măsura de acord și ponderile (adăugat pe 9 dec. 2026)

**Scorul cu codurile fiecărui codor în parte** (`validare/scor_pe_codor.py`, rezultat în `validare/rezultate/scor_pe_codor.json`). Același traseu ca rezultatul publicat (codurile finale ale sarcinilor E, V, P → `fisa_din_coduri_umane.py` → fișa de codare → scorer), rulat de trei ori. Scriptul verifică întâi că din codurile adjudecate iese exact fișa publicată.

| Țara | Doar codorul A | Doar codorul B | Adjudecat (publicat) | Diferența | Categorii |
|---|---|---|---|---|---|
| România | 55,8 | 49,2 | 47,2 | 8,6 | ridicat, scăzut, scăzut |
| Bulgaria | 47,7 | 49,1 | 55,0 | 7,3 | scăzut, scăzut, ridicat |
| Polonia | 67,5 | 57,9 | 74,1 | 16,2 | ridicat în toate trei |

- **Alegerea codorului mută scorul cu 7 până la 16 puncte, iar pentru România și Bulgaria poate schimba categoria.** Incertitudinea de codare e deci de același ordin cu cea din ponderi; rezultatul publicat se sprijină pe adjudecarea la sursă.
- România: codorul A a creditat publicări naționale structurate pe care adjudecarea nu le-a păstrat (foaia de date deschise IGI pentru S3 și, după regula ferestrei de referință din 9 decembrie, S4) și a codat fișierul S1 ca acoperind toată populația; codorul B e aproape de rezultatul adjudecat. Din cei 23 de itemi ai României cu dezacord sau corecție, codul final e al lui B la 15, al lui A la 3 și al niciunuia la 5 (3 corecții de fereastră, 2 adjudecări).
- Aceste diferențe nu sunt în intervalul Monte Carlo, care variază codurile necunoscute, dar ia codurile adjudecate ca date. Le raportăm aici, alături de el.
- O recalculare anterioară pe adnotator din `raport_validare.json` (doar sarcina V, pe codurile dinainte de adjudecare) dădea România 41,6 și 42,2; cifrele de mai sus folosesc toate cele trei sarcini și traseul publicat și o înlocuiesc.

**Măsurile de acord una lângă alta** (`validare/rezultate/raport_validare.json`, toate opțiunile, nominal):

| Sarcina | Itemi | Acord brut | κ Cohen | AC1 Gwet | α Krippendorff |
|---|---|---|---|---|---|
| E · D1–D7, România | 42 | 71,4% | 0,65 | 0,68 | 0,65 |
| V · verificările pe statistică | 108 | 55,6% | 0,50 | 0,53 | 0,49 |
| P · Bulgaria și Polonia | 50 | 56,0% | 0,49 | 0,51 | 0,49 |

AC1 e doar puțin peste κ, deci acordul moderat nu e un efect al categoriilor dezechilibrate (cazul pe care îl corectează AC1): cei doi codori chiar au citit diferit o parte din dovezi.

**Ponderi mai apropiate de egalitate** (`rezultate_v2.json` → `ponderi_in_jurul_egalitatii`). Monte Carlo principal trage cele trei ponderi din Dirichlet(1), unde orice împărțire e la fel de probabilă ca treimile egale. Aceleași 20.000 de scenarii cu Dirichlet(α, α, α):

| α | o pondere stă în (90%) | România: interval 90% | România: sub 50 | Bulgaria: sub 50 | Polonia: sub 50 |
|---|---|---|---|---|---|
| 1 (analiza principală) | 0,03–0,78 | 31,2–67,7 | 61% | 21% | 1% |
| 2 | 0,08–0,66 | 34,7–62,4 | 63% | 16% | 0% |
| 5 | 0,15–0,54 | 38,3–57,2 | 68% | 10% | 0% |
| 10 | 0,20–0,48 | 40,6–54,7 | 72% | 7% | 0% |

Pentru cine acceptă că cele trei întrebări contează cam la fel, România e „scăzut” în circa 7 scenarii din 10, nu în 6; intervalul trece totuși peste 50, pentru că rămân cele șase coduri necunoscute. Rezultatul principal rămâne α = 1.

### 9.2 Ce înseamnă benzile: profiluri-ancoră (adăugat pe 9 dec. 2026)

Benzile (foarte scăzut < 25 ≤ scăzut < 50 ≤ ridicat < 75 ≤ foarte ridicat) sunt convenții IncNav, nu praguri calibrate. Ca să arătăm ce separă, `analysis/v2/profiluri_ancora.py` scrie fișe de codare sintetice pentru practici tipice de publicare și le punctează cu scorer-ul publicat (rezultat în `rezultate_profiluri_ancora.json`). Profilurile vin doar din reguli, nu din România.

| Profil (cele 6 statistici-nucleu) | Scor | Bandă |
|---|---|---|
| nimic publicat național (date trimise doar la Eurostat) | 0,0 | foarte scăzut |
| două din șase statistici, în rapoarte PDF, târziu și neregulat, metadate puține | 21,1 | foarte scăzut |
| toate șase, dar doar ca rapoarte PDF, târziu și neregulat, fără defalcări | 37,5 | scăzut |
| toate șase ca fișiere deschise structurate, târziu (în 2× termenul), doar totaluri | 64,6 | ridicat |
| toate șase ca rapoarte PDF, la timp și regulat, doar totaluri, documentate | 72,2 | ridicat |
| toate șase ca fișiere deschise structurate, la timp, doar totaluri, documentate | 83,3 | foarte ridicat |
| toate șase ca fișiere deschise structurate, la timp, cu toate defalcările, documentate | 100,0 | foarte ridicat |

Citite așa: **foarte scăzut** înseamnă că aproape nimic nu ajunge la public acasă; **scăzut**, că statisticile există național, dar mai ales ca rapoarte târzii și neregulate; **ridicat**, că toate sunt publicate fie la timp, fie ca date deschise; **foarte ridicat**, deschise, structurate, la timp și documentate. România (47,2) stă între profilurile „rapoarte PDF târzii” și „rapoarte PDF la timp”, ceea ce se potrivește cu amestecul ei: un fișier deschis la timp, restul în rapoarte sau necunoscut. Profilurile arată și o limită spusă la §5: media aritmetică e compensatorie, deci o țară cu totaluri deschise la timp și fără nicio defalcare ajunge totuși „foarte ridicat” (83,3); de aceea măsura de utilizator U și componenta de defalcări D4 sunt raportate lângă scor.

## 10. Riscuri reziduale

| Risc | Efect | Atenuare | Responsabil |
|---|---|---|---|
| lipsa fiabilității între codori | criteriul de validare | sarcinile V și E, circa 1,5 ore de persoană | echipa |
| metodologia s-a schimbat de patru ori (v1 → v2.2) | obiecția „țintă mobilă” | fiecare schimbare legată de un test sau scenariu adversarial; toate versiunile păstrate și arătate | echipa |
| v2.2 scade România cu 8 puncte | „schimbare târzie” | §4: o corecție de validitate, cu scenariul care a scos-o la iveală | echipa |
| D5 și D7 la nivel de canal dau un reziduu de 29 la acoperire de 2% | credit prea mare pentru o acoperire neglijabilă | demonstrat și declarat (P6); scorul rămâne < 50 | — |
| extragerea codurilor asistată de AI | „AI-ul a făcut codarea” | declarat peste tot; sarcina V | echipa |
| acord moderat între cei doi codori (κ 0,49–0,65, AC1 0,51–0,68) | fiabilitate; doar cu codurile unui codor, România ar avea 49,2 sau 55,8 (§9.1) | sarcinile E, V, P, adjudecate la sursă; scorurile pe codor publicate | un codor extern |
| benchmark-uri construite de noi | „autoconfirmare” | set de test independent, reguli înghețate, limite declarate | — |
| ponderile explică 75–81% din varianță (România, Polonia) | arbitrar | Polonia e prima după 4 reguli de agregare | — |

## 11. Evaluarea adversarială finală pe subcriterii oficiale (punctul 14)

Tabelul complet pe criterii, cu motivul fiecărei pierderi posibile de puncte, dovada și remediul, e în `GHID_JURIU.md §5`. **Nu pretindem punctajul maxim la nicio categorie.** Fiecare categorie are încă o lipsă numită, iar cea mai mare, comună tuturor, e absența validării de doi oameni.
