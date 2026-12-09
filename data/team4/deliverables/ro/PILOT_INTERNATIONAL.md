# Pilotul internațional: Bulgaria și Polonia

**Stare: verificat de doi oameni și adjudecat.** Codările pentru Bulgaria și Polonia au fost făcute întâi **cu asistență AI** (Claude), pe fișiere oficiale descărcate și citite pe 28.11.2026. Apoi doi membri ai echipei au codat orb cei 50 de itemi pilot (Human Validation Lab, sarcina P: acord 56,0%, κ 0,49), iar toate dezacordurile au fost adjudecate la sursă pe 8 decembrie 2026. Codurile pe statistică ale României au trecut prin aceeași verificare (sarcina V). Scorurile de mai jos folosesc codurile adjudecate.

**Metodologia v2.2 (principală din 1 dec. 2026):** Bulgaria **55,0**, Polonia **74,1**, România **47,2** (§3b; `AUDIT_METODOLOGIC_V2.md` §4). Tabelul din §3 a fost calculat cu v1 (Bulgaria 53,4, Polonia 76,5, România 49,8) și e păstrat ca baseline.

**Scopul:** testarea întrebării 3.2 din fișa de evaluare, „poate abordarea să fie aplicată rezonabil în alte țări?”, aplicând codebook-ul neschimbat la încă două țări.

## 1. De ce aceste două țări

- **Polonia** e a doua gazdă din UE pentru persoanele cu protecție temporară, după Germania (Eurostat `migr_asytpsm`, octombrie 2026: 848.285; Germania 1.307.560).
- **Bulgaria** e o vecină a României, cu un sistem de mărime asemănătoare (82.765 de persoane cu protecție temporară; 3.895 de cereri de azil în 2025).

Ambele sunt membre UE, deci Eurostat dă o referință comună pentru D6.

## 2. Ce s-a făcut

1. Harta canalelor naționale după modelul României: institutul de statistică (recensământul), site-ul autorității de azil, portalul național de date deschise.
2. Descărcarea fiecărui fișier care conține una dintre cele 6 statistici de bază. Sunt 57 de fișiere, listate cu SHA-256 în `analysis/pilot/manifest_dovezi.csv`.
3. Codarea fiecărei celule statistică × canal (0–3) și a fiecărui element D4, D5 și D7 cu regulile codebook-ului (`CODEBOOK.md` §2). Fiecare cod are un motiv scris.
4. Verificările de coerență (D6) construite doar între cifre naționale și cifre Eurostat sau UNHCR cu același concept. Regulile sunt ca la România: conflictele de concept iau 0, iar o definiție nedocumentată ia 0,25.
5. Scorurile calculate cu motorul neschimbat (`assets/js/team4-engine.js`) în `pages/pilot.html`.

Nicio regulă, niciun prag și nicio pondere nu au fost schimbate pentru pilot.

## 3. Rezultate, baseline v1 (ieșirea motorului v1, 28.11.2026)

| | România (codare umană) | Bulgaria (adjudecat) | Polonia (adjudecat) |
|---|---|---|---|
| D1 Disponibilitate | 75,0 | 75.0 | 100,0 |
| D2 Format deschis | 25 | 33,3 | 75 |
| D3 Actualitate (plafonat la D1) | 66,7 (brut 100) | 50 (brut 95,8) | 83,3 (brut 85,4) |
| D4 Dezagregare | 30 | 60 | 60 |
| D5 Metadate | 64,3 | 42,9 | 78,6 |
| D6 Coerență | 46,2 (13 verificări) | 87,5 (8 verificări) | 80,6 (9 verificări) |
| D7 Găsibilitate | 50 | 50 | 75 |
| **I1 / I2 / I3** | 58,4 / 45,2 / 48,4 | 50 / 54,6 / 55 | 79,2 / 78,1 / 71,7 |
| **Scor v1** | **49,8** | **53,4** | **76,5** |

Sensibilitate pentru Bulgaria (v1): dacă PDF-ul lunar cu înregistrările de protecție temporară (un flux) ar fi acceptat ca S5, scorul v1 al Bulgariei ar fi 58,2. Stocul nu e publicat, deci codarea principală e 0.

## 3b. Rezultate în metodologia v2.2 (principală)

Sursa: `analysis/v2/rezultate_v2.json`, scris de `analysis/v2/metodologie_v2.py` din codurile din `analysis/v2/coduri_v2.json`. Codurile pe statistică ale tuturor celor trei țări sunt asistate de AI; **Toate au fost apoi codate orb de doi membri ai echipei și adjudecate la sursă pe 8 decembrie 2026.**

| | România | Bulgaria | Polonia |
|---|---|---|---|
| D1 Disponibilitate | 75,0 | 75,0 | 100,0 |
| D2 Format și licență | 18,8 | 20,8 | 79,2 |
| D3 Actualitate (praguri pe periodicitate) | 33,7 | 45,1 | 53,5 |
| D4 Dezagregare | 15,0 | 36,3 | 41,7 |
| D5 Metadate (prezente și corecte) | 66,7 | 58,3 | 83,3 |
| D6 Coerență (6 locuri fixe) | 33,3 | 91,7 | 91,7 |
| D7 Găsibilitate (neutră instituțional) | 80,0 | 60,0 | 80,0 |
| **I1 Disponibilitate și găsire** | 77,5 | 67,5 | 90,0 |
| **I2 Format deschis și documentat** | 39,6 | 56,9 | 84,7 |
| **I3 Actualitate și detaliu** | 24,4 | 40,7 | 47,6 |
| **Scor v2.2 (media celor 3 indicatori)** | **47,2** | **55,0** | **74,1** |
| interval 90% · P(≥ 50) | 31,3–67,6 · 0,38 | 44,0–65,2 · 0,78 | 56,6–87,6 · 0,99 |
| limitele pentru valorile necunoscute | 42,1–55,4 | 39,2–72,4 | 65,1–83,1 |
| elemente necunoscute | 6: licența S1 și S6, întârzierea S2 și S6, acoperirea S1 și S2 | 21 (întârzieri, licențe și defalcări la S3 și S5, verificarea de coerență S5 2024, două elemente de găsibilitate) | 17 (întârzierile S3–S5, defalcările S3 și S4, verificarea de coerență S5 2024) |
| baseline v1 | 49,8 | 53,4 | 76,5 |

- **De ce România e mai jos decât în v1:** fișierul ei structurat de azil acoperă 38,5% din solicitanți, fișierul de protecție temporară numără permise, nu stocul, iar deciziile apar o dată în 8 trimestre. v2.2 creditează fiecare publicare cu partea din populație pe care o acoperă. Publicările structurate ale Bulgariei și Poloniei acoperă toată populația.
- **Diferențele pereche** (20.000 de scenarii metodologice comune): Polonia − România 26,5 (interval 90% 15,2 până la 39,3), Polonia − Bulgaria 19,1 (8,8 până la 27,6), România − Bulgaria −7,5 (−17,6 până la 5,4, pozitivă în 16% din scenarii). Polonia e peste celelalte două țări; Bulgaria e înaintea României, dar nu sigur. Diferențele nu includ incertitudinea de codare.
- **S7 (IDP)** nu se aplică niciuneia dintre cele trei țări, deci N = 6 pentru toate.

## 4. Ce arată pilotul

1. **Metoda se transferă fără schimbări.** Aceleași 6 statistici, aceleași trei tipuri de canal național și aceleași reguli s-au aplicat în ambele țări. Diferă doar instituțiile:
   - Bulgaria: ДАБ (Agenția de Stat pentru Refugiați), NSI, data.egov.bg;
   - Polonia: UdSC (Oficiul pentru Străini), Ministerul Afacerilor Digitale, GUS, dane.gov.pl.
2. **Diferențele sunt de diseminare, nu de producție.** Toate trei țările raportează la Eurostat cererile, deciziile, cazurile în curs și protecția temporară. Diferă ce publică ele însele. Niciuna nu publică național stocul cazurilor în curs.
3. **Coerența e ridicată acolo unde există date naționale structurate:**
   - Bulgaria, cererile din 2025: identice (3.895 vs 3.895);
   - Polonia, stocul de protecție temporară la 01.01.2026: diferență de 2 persoane (969.248 vs 969.250);
   - D6 mai mic al României vine din domeniul și conceptele nedocumentate (foaia lunară IGI), nu din date lipsă.
4. **Metoda găsește probleme care altfel ar trece neobservate:**
   - harta interactivă a Poloniei dă 12.345 de cereri pentru 2025, în timp ce tabelul anual al aceluiași oficiu dă 13.232 de persoane; harta nu spune că numără cereri, nu persoane;
   - cifra Bulgariei pentru protecția temporară e un număr cumulat de înregistrări (236.654), mult mai mare decât stocul (82.765).
5. **Protecția celulelor mici diferă.** Fișierul polonez de protecție temporară maschează valorile sub 2 (2.039 de celule), dar tabelele de azil din toate trei țările publică celule de 1–4 persoane. Semnalul de protecție se aplică tuturor.

## 5. Limite (declarate, nu ascunse)

- **Codare asistată de AI:** apoi doi membri ai echipei au codat orb cei 50 de itemi pilot (sarcina P): acord 56,0%, κ 0,49 (Bulgaria 77,8%, Polonia 53,8%); cele 22 de dezacorduri au fost adjudecate la sursă pe 8 decembrie 2026, iar scorurile pilot folosesc codurile adjudecate.
- **O singură dată de extragere** (28.11.2026). Portalul Bulgariei a răspuns de două ori cu HTTP 403 din locația noastră și a fost codat „parțial” (acces stabil), după regula că un acces eșuat nu e niciodată codat 0 de unul singur.
- **Dovezile de actualitate sunt mai subțiri decât pentru România:**
  - Bulgaria își suprascrie fișierele, deci s-a putut măsura o singură întârziere (12 zile);
  - întârzierile Poloniei vin din antetele HTTP Last-Modified, care pot fi ulterioare primei publicări.
- **Limba:** sursele au fost citite în bulgară și poloneză cu asistență AI; un vorbitor nativ ar trebui să verifice etichetele.
- **Cifrele recensământului:** cifra apatrizilor din recensământul Bulgariei (539) apare doar într-un PDF; a Poloniei (66), într-o anexă structurată. Ambele diferă de cifrele UNHCR din 2021 (1.120 și 1.387) din cauza conceptului, ca în România.
- **Scorurile nu sunt un clasament.** Două țări nu sunt un eșantion; comparația arată doar că metoda rulează și separă practici diferite.

## 6. Timpul folosit

Circa 2–3 ore pentru ambele țări (necronometrat precis), inclusiv găsirea surselor, descărcarea, extragerea și codarea, cu asistență AI. Un codor uman fără AI ar trebui să planifice mai mult, mai ales pentru o limbă necunoscută.

## 7. Fișiere

- `analysis/pilot/pilot_tari.json`: codarea, cu motivul fiecărei celule, verificările de coerență și sursele lor.
- `analysis/pilot/input/`: răspunsurile API Eurostat și UNHCR (licență deschisă).
- `analysis/pilot/descarca_eurostat.py`: descarcă din nou referințele Eurostat.
- `analysis/pilot/manifest_dovezi.csv`: SHA-256 și URL-ul sursă al fiecărui fișier descărcat. Fișierele sunt în atașamentul privat de release `statonauts_pilot_BG_PL_dovezi_2026-11-28.zip` (release `date-2026-11-24`), nu în repository.
- `pages/pilot.html`: scorurile recalculate în browser, cu tabelul complet de codare.
- `GHID_TARA_NOUA.md`: șablonul pas cu pas folosit aici.
