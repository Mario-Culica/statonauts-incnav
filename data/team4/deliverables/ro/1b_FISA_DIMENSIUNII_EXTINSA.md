# Fișa dimensiunii, versiunea extinsă: IncNav · Data Dissemination (Statonauts, Team 4)

*Fișa de o pagină cerută de Task Outline e `1_FISA_DIMENSIUNII.md`. Această versiune păstrează toate detaliile. Metodologia: **v2.2** (1 decembrie 2026). Valorile vin din `data/team4/analysis/v2/rezultate_v2.json` și `coduri_v2.json`, scrise de `analysis/v2/metodologie_v2.py`.*

**Indicatori (3), fiecare cu componentele lui (7 în total):**
- **I1 Disponibilitate și găsire:** D1 Disponibilitate publică; D7 Găsibilitate și acces
- **I2 Format deschis și documentat:** D2 Format și licență; D5 Metadate și claritate; D6 Coerență între surse
- **I3 Actualitate și detaliu:** D3 Actualitate și regularitate; D4 Dezagregare, cu un semnal contextual de risc pentru celulele mici

I1 și I2 urmează cei doi indicatori ilustrativi din IncNav Background paper (statistici disponibile public; formate accesibile, citibile de mașină, cu metadate). I3 răspunde întrebărilor din Task Outline despre cât de des sunt actualizate statisticile și cât de mult sunt dezagregate.

**Diagnostic (în afara scorului):** comparația canalelor C1–C4 (național vs internațional, 13 statistici) și limba C5 (statistici în ucraineană sau engleză).

**La ce întrebări răspunde:** pot utilizatorii să găsească statisticile oficiale despre persoanele strămutate forțat și apatride, să le deschidă într-un format deschis, să le aibă la timp și la nivelul de detaliu cerut de Task Outline (tipul populației, sex, vârstă, cetățenie, localizare, dizabilitate) și să le citească corect?

**Ce măsoară:** diseminarea, de către sistemul statistic național, a statisticilor de bază selectate de Statonauts din statisticile de stoc și flux recomandate în IRRS și IROSS (o selecție operațională, nu o listă oficială EGRISS):
- S1 cereri de azil;
- S2 decizii în primă instanță;
- S3 cereri în curs;
- S4 refugiați și beneficiari de protecție internațională;
- S5 protecție temporară;
- S6 apatrizi;
- S7 persoane strămutate intern (IDP), doar unde țara are IDP (nu România, Bulgaria sau Polonia).

Canalele naționale sunt institutul de statistică (baza de date și recensământul), instituția producătoare și portalul național de date deschise. Eurostat și UNHCR servesc doar ca surse de referință.

**Fundament și valoare adăugată:**
- **Fundamente:**
  - ODIN: elementele de deschidere, scala 0–100 și regula că o statistică nepublicată ia 0 pe fiecare element;
  - SPI al Băncii Mondiale, pilonul 2: serviciile de date;
  - GSBPM faza 7: Diseminare;
  - EGRISS IRRS/IROSS: populațiile și defalcările;
  - periodicitățile cerute: Reg. 862/2007, modificat de Reg. 2020/851;
  - MQA de pe data.europa.eu: calitatea metadatelor.
- **Ce adaugă IncNav:**
  - acoperirea măsurată pe grupurile de populație EGRISS, iar fiecare publicare e creditată cu partea din populație pe care o acoperă;
  - un test dacă metadatele sunt **corecte**, nu doar prezente (D5);
  - un **semnal contextual de risc pentru celulele mici**, în afara scorului.

**Surse de date (pilot):**
- site-ul IGI (PDF-uri, comunicate);
- data.gov.ro prin API-ul CKAN (144 de seturi IGI);
- INS TEMPO (1.939 de tabele) și recensământul 2021;
- Eurostat SDMX (7 seturi, plus 31 de țări pentru comparație);
- API-ul UNHCR Refugee Data Finder;
- portalul operațional UNHCR (pagina României, tablourile despre protecția temporară și SEIS 2025) și UNHCR Microdata Library (16 seturi de anchetă despre România, 2022–2024, cu acces licențiat), ca context în afara scorului;
- data.europa.eu (4.166 de înregistrări colectate, dintre care 1.278 de seturi relevante din 31 de țări);
- un corpus de 116 documente (3.654 de pagini).

Inventarul de dovezi are 333 de înregistrări, fiecare cu URL, data accesării și statusul HTTP.

## Calculul (v2.2)

**Regula 1: un defect, o componentă.** Un defect al unei publicări existente se notează într-o singură componentă. Doar PDF → D2. Fără licență deschisă → D2. Întârziere sau neregularitate → D3. Defalcare lipsă → D4. Populație sau concept etichetat greșit → D5. Cifră diferită de referință → D6. Greu de găsit → D7.

**Regula 2: numitor fix.** N = 6 statistici de bază, sau 7 unde se aplică S7. O statistică nepublicată ia 0 pe fiecare proprietate, ca în ODIN. Așa scorul rămâne monoton: a publica mai mult nu îl scade niciodată.

**Regula 3: acoperirea.** O statistică s poate avea o publicare structurată care acoperă doar o parte cov_s din populația ei și o publicare separată pentru toată populația (de exemplu un comunicat PDF). Creditul lui s pe proprietatea k e p_s · max(cov_s · q_k(structurat), q_k(completă)), unde q_k e calitatea publicării pe k, de la 0 la 1.

**Regula 4: necunoscut ≠ 0.** Un element pe care nu l-am putut măsura ia 0,5, mijlocul intervalului. Limitele (necunoscut = 0 și necunoscut = 1) sunt raportate mereu.

| | Numărător | Numitor | Regulă |
|---|---|---|---|
| D1 | Σ_s p_s · max(cov_s, 1 dacă există o publicare completă) | N | orice publicare națională publică; datele trimise doar la Eurostat nu se numără |
| D2 | Σ_s credit[(format structurat + licență deschisă) / 2] | N | structurat = CSV, XLSX sau API; „Copyright” fără licență deschisă = 0 |
| D3 | Σ_s credit[0,5 × scorul întârzierii + 0,5 × regularitate] | N | scorul întârzierii 1 / ⅔ / ⅓ / 0 la D, 2D, 3D zile; regularitatea = ponderea perioadelor cerute cu o publicare națională, noiembrie 2024–octombrie 2026; nicio publicare în fereastră = 0 |
| D4 | Σ_s credit[defalcări aplicabile publicate / defalcări aplicabile] | N | sex, vârstă (clase standard), cetățenie, localizare, dizabilitate; orice format; „protected” = da |
| D5 | populație, concept, perioadă, producător, dată, metodă | 6 | 1 prezent și corect, 0,5 parțial, 0 lipsă sau greșit |
| D6 | puncte pe 6 locuri fixe: S1, S2, S5 × 2024, 2025, față de Eurostat | 6 | ≤ 2% = 1, ≤ 5% = 0,5, altfel 0; nepublicat sau necomparabil = 0; neverificat de noi = 0,5 |
| D7 | link de pe pagina producătorului, listare pe portal, calendar de publicare, site stabil, portal stabil | 5 | 1 / 0,5 / 0; neutru instituțional |

**Pragurile de întârziere pe periodicitate (PRAG).** Întârzierea de bază D depinde de periodicitatea cerută de legislația UE:

| Periodicitate | D | Praguri (zile) | Statistici |
|---|---|---|---|
| lunar | 30 | 30 / 60 / 90 | S1, S3, S5 |
| trimestrial | 45 | 45 / 90 / 135 | S2 |
| anual | 90 | 90 / 180 / 270 | S4, S6, S7 |

În afara UE, periodicitatea vine din programul statistic național sau din lege. Dacă nu e fixată, e anuală (ciclul de raportare UNHCR), cu D = 90.

**Regula S7 (IDP).** S7 se adaugă doar unde țara are IDP, după UNHCR sau IDMC. Numitorul devine atunci 7. Scorul pe nucleul comun de 6 statistici (`core6`) se raportează alături, ca țările cu și fără IDP să rămână comparabile. În screeningul non-UE, S7 se aplică Ucrainei și Serbiei, nu Moldovei (`incnav_x/results/international.json`).

**Scorarea:** fiecare indicator e media componentelor lui: I1 = (D1 + D7)/2, I2 = (D2 + D5 + D6)/3, I3 = (D3 + D4)/2. Scorul dimensiunii e **media celor 3 indicatori**, deci ponderile nu depind de câte componente are un indicator. Fiecare componentă și scorul intră într-una dintre categoriile IncNav, care nu fac clasamente: foarte ridicat ≥ 75, ridicat 50–74,9, scăzut 25–49,9, foarte scăzut < 25.

**Incertitudinea:** o simulare Monte Carlo cu 20.000 de extrageri (sămânța 2026) variază ponderile indicatorilor (Dirichlet(1)), pragurile de întârziere (±5 zile), toleranța D6, fiecare cod „parțial” (0,25–0,75) și fiecare valoare necunoscută (0–1).

## Rezultatul României (pilot, v2.2)

| | Scor | Categorie |
|---|---|---|
| **I1 Disponibilitate și găsire** | **77,5** | **Ridicat** |
| D1 | 75,0 | Foarte ridicat |
| D7 | 80,0 | Foarte ridicat |
| **I2 Format deschis și documentat** | **39,6** | **Scăzut** |
| D2 | 18,8 | Foarte scăzut |
| D5 | 66,7 | Ridicat |
| D6 | 33,3 | Scăzut |
| **I3 Actualitate și detaliu** | **24,4** | **Foarte scăzut** |
| D3 | 33,7 | Scăzut |
| D4 | 15,0 | Foarte scăzut (+ semnal de risc pentru celulele mici, în afara scorului) |
| **Dimensiunea** | **47,2** | **Scăzut** |

- **Incertitudine:** interval 90%: 31,3–67,6. Scorul ajunge la 50 sau mai mult în 38% din extrageri (P(≥ 50) = 0,38).
- **Limitele pentru valorile necunoscute:** 42,1–55,4. Șase coduri sunt necunoscute: licența la S1 și S6, întârzierea la S2 și S6 și acoperirea la S1 și S2.
- **Ce conduce incertitudinea:** ponderile indicatorilor (efectul total Sobol 0,81), apoi selecția statisticilor (0,06). Pragurile de întârziere nu explică nimic (0,00).
- **Verificarea agregării:** media geometrică 42,1, Mazziotta–Pareto 36,6, indicatorul minim 24,4. Media aritmetică e regula cea mai favorabilă pentru România, pentru că profilul ei e neuniform (I1 77,5 față de I3 24,4).
- **Varianta condiționată** (numitorul = doar statisticile publicate): 49,2. E raportată, nu folosită, pentru că nu e monotonă.
- **Încredere:** medie. Codurile v2.2 pe statistică sunt extrase cu asistență AI din fișierele arhivate. Doi oameni le-au codat orb (sarcina V din laborator): acord 55,6%, κ 0,50; cele 48 de dezacorduri au fost adjudecate la sursă pe 8 dec. 2026. Cele 42 de coduri D1–D7 au fost recodate orb de un om pe 6 decembrie 2026: acord 71%, κ 0,63; după adjudecare, codurile asistate de AI erau corecte la 39 din 42 (93%), iar o eroare a fost corectată (42,5 → 45,8). Apoi un al doilea membru al echipei a codat orb aceleași 42 de coduri: cei doi oameni sunt de acord la 71,4% (κ 0,65).

**Ce trage scorul în jos:**
- Foaia structurată de azil (CA) acoperă 1.122 din 2.915 cereri (38,5%). Toată populația apare doar într-un comunicat de presă.
- Foaia de protecție temporară (PT) numără permisele emise în fiecare lună, adică un flux. Acoperă 0% din stoc. Stocul apare doar în PDF-ul Evaluării IGI 2024.
- Deciziile în primă instanță apar o dată în 8 trimestre cerute, ca PDF, la circa 105 zile după anul de referință.
- Apatrizii apar o dată pe an în INS TEMPO (matricea POP105B), fără o dată de publicare sau o licență confirmate.
- S3 (cereri în curs) e produsă și trimisă la Eurostat, dar nepublicată național. S4 (stocul de protecție) apare doar ca o cifră într-un comunicat IGI (17.07.2026), fără tabel și fără defalcări.

**Testul de transferabilitate (coduri asistate de AI, verificate orb de doi oameni și adjudecate):** Bulgaria 55,0, Polonia 74,1. Pe 20.000 de scenarii comune, Polonia e peste celelalte două țări în fiecare scenariu. România − Bulgaria = −7,5 (interval 90%: −17,6 până la 5,4): Bulgaria e înainte, dar nu sigur (România e mai sus în 16% din scenarii).

## Constatări-cheie (toate testate)

1. Foaia națională de date deschise despre azil acoperă **doar cetățenii ucraineni**, iar fișierul nu o spune niciodată (McNemar p_Holm = 0,0003). Citită ca total, subestimează anul 2025 cu 97%. Un algoritm de detectare a rupturilor găsește, nesupervizat, schimbarea nedocumentată de acoperire din iulie 2026.
2. **Aceeași cifră a protecției temporare are două definiții.** IGI o numește total cumulat, Eurostat stoc la sfârșitul lunii. Valorile din 2024 diferă cu 9,8%.
3. **Apatrizii au trei cifre oficiale:** 61 la recensământul 2021 (autodeclarare, celule mici suprimate), 297 în statisticile de populație pe care INS le publică în TEMPO (matricea POP105B) și le trimite la Eurostat (1 ianuarie 2022) și 316 la UNHCR. Nicio metadată nu explică diferențele, iar două dintre cifre vin chiar de la INS.
4. **Tabelele publicate nu se adună:** părțile pe cetățenii diferă de totalul Eurostat în 95% din luni, din cauza rotunjirii. Paginile de metadate verificate nu avertizează utilizatorii.
5. **Găsibilitate:** data.gov.ro e citat de 0 ori în 116 documente. Căutarea „refugiați” pe portal nu întoarce nicio statistică IGI în primele 50 de rezultate (MRR = 0,38 pe 12 interogări de utilizator).
6. **Scalabilitate:** componentele automate au rulat pe 31 de țări. România e a doua după volum (424 de seturi) și a 6-a după acoperirea statisticilor de bază, dar a 4-a cea mai slabă din 21 la calitatea metadatelor: 12% din seturi ating nivelul „bun” MQA, față de o mediană de 92%. Institutul de statistică nu publică niciunul; în 10 din 31 de țări, institutul de statistică publică.
7. **Verificarea validității:** în 30 de țări nu am găsit o corelație clară între scorul nostru între țări și pilonul serviciilor de date din SPI (ρ = −0,07, IC −0,42 până la 0,32). Cu n = 30 și un SPI care variază puțin în Europa, testul nu poate spune dacă capacitatea statistică generală prezice diseminarea pentru persoanele strămutate și apatride. Validitatea convergentă nu e demonstrată, deci scorul între țări e folosit doar pentru screening.

## Primele corecturi pentru România (v2.2)

Cele 18 propuneri, aplicate în ordine pe codurile v2.2 ale României, dau calea **47,2 → 84,6 (primele 12) → 92,9 (14) → 100 (18)** (`rezultate_v2.json → interventii_RO_v2`). E un contrafactual după regulile de scor v2.2, nu o prognoză.

Cele mai mari valori Shapley exacte pe scor (`incnav_x/results/twin.json`; statut: simulat pe codurile reale ale României, nu un efect cauzal demonstrat):
- publicarea stocului de protecție temporară ca date deschise, declarat stoc (+10,08);
- publicarea cererilor în curs (+8,80);
- publicarea deciziilor trimestrial, structurat, pe cetățenie (+7,81);
- publicarea cererilor de azil pentru toate cetățeniile, cu vârstă (+4,00);
- un calendar de publicare (+3,33).

Cele mai multe propuneri publică sau documentează date pe care instituțiile le au deja. Eurostat primește deja deciziile, cererile în curs și protecția temporară pe cetățenie, sex și vârstă. Stocul de protecție (`migr_resvalid`) are doar cetățenia, deci sexul și vârsta ar fi acolo tabulări noi.

**De ce există decalajul:** în Programul statistic național 2025 (Monitorul Oficial nr. 982 bis/24.10.2025, p. 281), lucrarea IGI despre migrație și protecție internațională are ca obiectiv „transmiterea către Eurostat” și prevede doar un comunicat de presă pentru diseminarea națională. INS include și beneficiarii protecției temporare în populația rezidentă, fără să publice câți sunt. **Limba:** niciuna dintre cele 8 statistici publicate național nu e disponibilă în ucraineană sau engleză (diagnosticul de limbă C5, în afara scorului).

## Istoricul versiunilor

Metoda s-a schimbat de patru ori; fiecare versiune e păstrată. **v1** (24 nov. 2026, 49,8) era media cu ponderi egale a celor 7 componente, cu D3 plafonat la D1. **v2** (30 nov., 45,7) a introdus regula „un defect, o componentă”, D3 și D4 pe statistică și media celor 3 indicatori. **v2.1** (1 dec., 43,7) a trecut D6 pe 6 locuri fixe și a fixat necunoscut = 0,5. **v2.2** (1 dec., 47,2) creditează fiecare publicare cu populația pe care o acoperă, fixează pragurile de întârziere pe periodicitate și adaugă regula S7. Tabelele v1 rămân ca baseline în `CODEBOOK.md` §2 și `PILOT_INTERNATIONAL.md` §3. Detalii: `AUDIT_METODOLOGIC_V2.md`.

## Limite

- Codurile v2.2 pe statistică pentru România au fost extrase cu asistență AI din fișiere pe care echipa le codase la nivel de țară. Codurile pentru Bulgaria și Polonia sunt asistate de AI, verificate orb de doi oameni și adjudecate. **Niciunul nu a fost încă verificat de doi oameni** (sarcinile V și P din laborator).
- Codarea elementelor parțiale cere judecată, de aceea fișa de codare e publică, iar codurile parțiale variază în Monte Carlo.
- Pragurile de întârziere și categoriile 25/50/75 sunt convenții, nu valori calibrate.
- Extragerea NLP e validată pe 40 de cazuri (85% precizie pe valoare). O a doua codare, asistată de AI (Claude, nu un al doilea om), dă κ Cohen = 1,0 pe an, 0,66 pe decizia de audit și 0,25 pe „valoare corectă”, un criteriu pe care cei doi codori l-au citit diferit.
- Măsurile între țări bazate pe portal depind de ce colectează fiecare țară în data.europa.eu.
- Recensământul decenal măsoară apatridia prin autodeclarare, ceea ce diferă de conceptul IROSS.
- Cetățenia ucraineană nu e folosită niciodată ca aproximare a statutului de protecție.

## Replicare

```bash
bash run_all.sh
```
Rularea reface fiecare cifră, figură și tabel. `analysis/v2/metodologie_v2.py` și `assets/js/team4-engine-v2.js` citesc aceleași coduri (`analysis/v2/coduri_v2.json`), iar `pages/reproducere.html` verifică dacă dau rezultate identice. Un șablon gol de codare (`analysis/v2/coding_sheet_v2_blank.csv`), codebook-ul și un instrument de autoevaluare (în aplicație) permit aplicarea metodei în orice țară.
