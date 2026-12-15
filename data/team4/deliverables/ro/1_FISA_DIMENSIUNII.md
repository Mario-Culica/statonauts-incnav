# Fișa dimensiunii · IncNav Data Dissemination · Statonauts (Team 4)

**Numele indicatorului:** Diseminarea statisticilor despre persoanele strămutate forțat și apatride. **Un singur scor, din 3 indicatori:** I1 Disponibilitate și găsire, I2 Format deschis și documentat, I3 Actualitate și detaliu, cu 7 componente (D1–D7). **Un diagnostic** în afara scorului arată de unde vin lipsurile: canalul (C1–C4, național vs internațional) și limba (C5).

**La ce întrebare răspunde:** Poate un utilizator din țară să găsească statisticile oficiale despre aceste populații, să le deschidă și să le reutilizeze, să le aibă la timp, la detaliul necesar, și să le citească corect?

**Ce măsoară:** cum publică sistemul statistic național 6 statistici de bază (o selecție operațională inspirată de IRRS și IROSS, nu o listă oficială EGRISS): cereri de azil, decizii în primă instanță, cereri în curs, stocul de protecție internațională, protecția temporară, apatrizii. Canalele naționale: institutul de statistică, instituția producătoare, portalul de date deschise; Eurostat și UNHCR sunt referința. Persoanele strămutate intern (S7) intră unde există; nu în România.

**Fundament și valoare adăugată:** ODIN (elementele de deschidere, scala 0–100, nepublicat = 0 peste tot), SPI pilonul 2, GSBPM faza 7, EGRISS IRRS/IROSS, periodicitățile cerute (Reg. 862/2007, 2020/851). Adaugă acoperirea pe grupurile EGRISS, verificarea că metadatele sunt *corecte*, nu doar prezente (D5), și un semnal de protecție pentru celulele mici. I1 și I2 urmează indicatorii ilustrativi din Background paper; I3 răspunde întrebărilor din Task Outline „cât de des” și „cât de detaliat”.

**Surse de date:** INS Tempo, recensământul 2021, IGI și data.gov.ro, ANOFM, Ministerul Educației, Eurostat, API-ul UNHCR; ca context, portalul operațional UNHCR, tabloul SEIS și UNHCR Microdata Library; numai surse publice, registru de dovezi cu 333 de înregistrări.

**Scorare (metodologia v2.2, 1 dec. 2026; păstrate: v1 49,8, v2 45,7, v2.1 43,7):** un defect se notează într-o singură componentă. Numitorul e de 6 statistici, deci a publica mai mult nu scade niciodată scorul. Fiecare publicare primește credit pentru partea din populație pe care o acoperă. Necunoscut ≠ 0: ia valoarea 0,5, cu limitele raportate. Scorul dimensiunii = media celor 3 indicatori. Categorii: foarte ridicat ≥ 75, ridicat 50–74,9, scăzut 25–49,9, foarte scăzut < 25.

| Indicator · componentă | Numărător / numitor | România |
|---|---|---|
| **I1 Disponibilitate și găsire** | media D1, D7 | **77,5** |
| D1 Disponibilitate | Σ acoperirea publicării naționale (o publicare pentru toată populația contează 1; necunoscut 0,5) / 6 | 75,0 |
| D7 Găsibilitate | 5 elemente: linkuri, portal, calendar, site stabil, portal stabil (neutru instituțional) | 80,0 |
| **I2 Format deschis și documentat** | media D2, D5, D6 | **39,6** |
| D2 Format și licență | Σ acoperire × (structurat + licență deschisă) / 2 / 6 | 18,8 |
| D5 Metadate | 6 elemente, fiecare prezent *și* corect: populație, concept, perioadă, producător, dată, metodă | 66,7 |
| D6 Coerență | 6 locuri fixe, S1, S2, S5 × 2024–25, față de Eurostat (≤ 2% = 1, ≤ 5% = 0,5; nepublicat sau necomparabil = 0) | 33,3 |
| **I3 Actualitate și detaliu** | media D3, D4 | **24,4** |
| D3 Actualitate | Σ acoperire × (0,5 întârziere + 0,5 regularitate), praguri pe periodicitate (30/45/90 de zile) / 6 | 33,7 |
| D4 Dezagregare | Σ acoperire × ponderea defalcărilor aplicabile (sex, vârstă, cetățenie, localizare, dizabilitate) / 6, plus semnalul de risc pentru celulele mici | 15,0 + semnal |

**Limite:** codurile v2 pe statistică au fost extrase cu asistență AI din fișierele arhivate; doi oameni le-au codat orb (κ 0,50 între ei; 0,65 la codurile D1–D7), iar dezacordurile au fost adjudecate la sursă pe 8–9 dec. 2026 de doi profesori de la Universitatea din București; ideal, adnotarea ar fi făcută de specialiști UNHCR sau EGRISS. Unele site-uri ale producătorilor au căzut în timpul colectării (IGI HTTP 502, adresa INS TEMPO nu a răspuns), de aceea două coduri S6 rămân necunoscute; un acces eșuat nu e codat niciodată 0. Scorul e reproductibil din foaia de codare, dar doar pentru un instantaneu codat manual; automatizarea codării pentru multe țări ar face codurile probabiliste, raportate cu rate de eroare. Șase coduri rămân necunoscute: licența la S1 și S6, întârzierea la S2 și S6, acoperirea la S1 și S2 (limite 42,1–55,4). Valabil la 24 nov.–9 dec. 2026. Detalii: `METHODOLOGY_AUDIT_V2.md`.

**Rezultatul României (test exploratoriu al metodei, nu o evaluare IncNav oficială sau un clasament): 47,2 din 100, „scăzut”** (interval 90%: 31,3–67,6; „ridicat” sau mai bine în 38% din 20.000 de simulări; cu cele trei întrebări ponderate aproximativ egal, 28%, interval 40,6–54,7). **Încredere: medie.**

- **Ce îl trage în jos:** deciziile apar doar într-un PDF anual (data publicării și regularitatea nu sunt confirmate, codate necunoscute). Apatrizii apar o dată pe an în INS TEMPO (POP105B), fără o dată de publicare sau o licență confirmate. Fișierul structurat de azil nu spune pe cine acoperă (în 2025: 37 din 1.185 de cereri, 3,1%, doar ucraineni; codat necunoscut); cel de protecție temporară numără permise, nu stocul.
- **Dovezi-cheie:** fișierul deschis de azil acoperă doar ucrainenii, fără să o spună; protecția temporară e „cumulat” la IGI și „stoc” la Eurostat; apatrizi: 61 (recensământ) față de 297 (INS către Eurostat).
- **Diagnostic:** canalul național 49, cel internațional 66; UNHCR Microdata Library are 16 seturi de anchetă despre România (2022–2024, acces licențiat), niciunul de la o instituție publică română; 0 din 8 statistici publicate național (din 13 în diagnostic) în ucraineană sau engleză.
- **Test de transferabilitate (asistat de AI, verificat orb de doi oameni și adjudecat):** Bulgaria 55,0, Polonia 74,1; Polonia e peste ambele, iar Bulgaria e înaintea României, dar nu sigur (diferența −7,5, interval 90%: −17,6 până la 5,4).
- **Calea de politici:** 18 propuneri, fiecare cu cine acționează: 47,2 → 84,6 (12) → 92,9 (14) → 100 (18).
