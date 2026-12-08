# Pilotul internațional: Bulgaria și Polonia

**Stare: preliminar.** Codările pentru Bulgaria și Polonia au fost făcute **cu asistență AI** (Claude), pe fișiere oficiale descărcate și citite pe 28.11.2026. **Nu sunt codări umane.** O persoană trebuie să le verifice (Human Validation Lab, sarcina E, sau tabelul de celule din `pages/pilot.html`) înainte să fie raportate ca rezultate. Codarea v1 a României e umană; codurile ei v2.2 pe statistică au fost extrase cu asistență AI din acele fișiere și așteaptă și ele verificarea de către doi oameni (sarcina V).

**Metodologia v2.2 (principală din 1 dec. 2026):** Bulgaria **43,0**, Polonia **68,3**, România **45,8** (§3b; `AUDIT_METODOLOGIC_V2.md` §4). Tabelul din §3 a fost calculat cu v1 (Bulgaria 53,4, Polonia 76,5, România 49,8) și e păstrat ca baseline.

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

| | România (codare umană) | Bulgaria (preliminar) | Polonia (preliminar) |
|---|---|---|---|
| D1 Disponibilitate | 83,3 | 50 | 83,3 |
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

Sursa: `analysis/v2/rezultate_v2.json`, scris de `analysis/v2/metodologie_v2.py` din codurile din `analysis/v2/coduri_v2.json`. Codurile pe statistică ale tuturor celor trei țări sunt asistate de AI; cele pentru Bulgaria și Polonia sunt preliminare. **Niciunul nu a fost încă verificat de doi oameni.**

| | România | Bulgaria (preliminar) | Polonia (preliminar) |
|---|---|---|---|
| D1 Disponibilitate | 83,3 | 50,0 | 83,3 |
| D2 Format și licență | 18,9 | 16,7 | 62,5 |
| D3 Actualitate (praguri pe periodicitate) | 33,3 | 32,6 | 46,5 |
| D4 Dezagregare | 14,4 | 20,0 | 41,7 |
| D5 Metadate (prezente și corecte) | 58,3 | 50,0 | 83,3 |
| D6 Coerență (6 locuri fixe) | 33,3 | 91,7 | 91,7 |
| D7 Găsibilitate (neutră instituțional) | 70,0 | 50,0 | 80,0 |
| **I1 Disponibilitate și găsire** | 76,7 | 50,0 | 81,7 |
| **I2 Format deschis și documentat** | 36,8 | 52,8 | 79,2 |
| **I3 Actualitate și detaliu** | 23,9 | 26,3 | 44,1 |
| **Scor v2.2 (media celor 3 indicatori)** | **45,8** | **43,0** | **68,3** |
| interval 90% · P(≥ 50) | 29,8–66,3 · 0,34 | 32,1–51,3 · 0,11 | 52,0–80,4 · 0,97 |
| limitele pentru valorile necunoscute | 44,0–47,7 | 42,1–44,0 | 64,2–72,5 |
| elemente necunoscute | licența S6 | niciunul | actualitatea S4 și S5, licența S6 |
| baseline v1 | 49,8 | 53,4 | 76,5 |

- **De ce România e mai jos decât în v1:** fișierul ei structurat de azil acoperă 38,5% din solicitanți, fișierul de protecție temporară numără permise, nu stocul, iar deciziile apar o dată în 8 trimestre. v2.2 creditează fiecare publicare cu partea din populație pe care o acoperă. Publicările structurate ale Bulgariei și Poloniei acoperă toată populația.
- **Diferențele pereche** (20.000 de scenarii metodologice comune): Polonia − România 22,6 (interval 90% 10,2 până la 35,9), Polonia − Bulgaria 25,3 (19,3 până la 30,0), România − Bulgaria +2,8 (−10,3 până la 18,6, pozitivă în 58% din scenarii). Polonia e peste celelalte două țări; România și Bulgaria nu se ordonează. Diferențele nu includ incertitudinea de codare.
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

- **Codare asistată de AI:** apoi doi membri ai echipei au codat orb cei 50 de itemi pilot (sarcina P): acord 56,0%, κ 0,49 (Bulgaria 77,8%, Polonia 53,8%); cele 22 de dezacorduri așteaptă adjudecarea, deci scorurile pilot rămân preliminare.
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
