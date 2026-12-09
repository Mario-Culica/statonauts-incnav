# Justificarea metodologică, versiunea extinsă: IncNav · Data Dissemination (Statonauts, Team 4)

*Justificarea de o pagină cerută de Task Outline e `2_JUSTIFICARE_METODOLOGICA.md`. Această versiune păstrează toate detaliile. Metodologia: **v2.2** (1 decembrie 2026); auditul complet și demonstrațiile sunt în `AUDIT_METODOLOGIC_V2.md`. Valorile vin din `data/team4/analysis/v2/rezultate_v2.json`.*

## De ce acești indicatori

Task Outline pune trei întrebări pentru această dimensiune:
1. Pot utilizatorii găsi statisticile într-un format deschis?
2. Cât de des sunt actualizate?
3. Cât de mult pot fi dezagregate?

Le răspundem cu 3 indicatori, fiecare construit din componente măsurabile:
- **I1 Disponibilitate și găsire** (D1, D7): primul indicator ilustrativ din IncNav Background paper și întrebarea 1 (le pot găsi);
- **I2 Format deschis și documentat** (D2, D5, D6): al doilea indicator ilustrativ și întrebarea 1 (într-un format deschis);
- **I3 Actualitate și detaliu** (D3, D4): întrebările 2 și 3.

Scorul e media celor 3 indicatori: România I1 77,5, I2 39,6, I3 24,4, scor **47,2** („scăzut”). Cele 7 componente rămân vizibile dedesubt, ca utilizatorul să vadă ce proprietate e slabă.

Pilotul României a arătat că disponibilitatea și formatul nu sunt suficiente. Statisticile pot fi găsite, deschise și la zi și totuși să-l ducă pe utilizator la o cifră greșită. Fișierul național de date deschise despre cererile de azil e exemplul. E structurat, publicat lunar, sub licență deschisă și listat pe portalul național. Totuși, acoperă fără să o spună doar cetățenii ucraineni: 20 din 22 de luni se potrivesc cu această subpopulație (McNemar exact p_Holm = 0,0003), iar citit ca total subestimează anul 2025 cu 97%.

De aceea, diseminarea pentru populațiile strămutate înseamnă și dacă cifra publicată poate fi **citită corect**. Așa apar alte trei componente:
- **D5 Metadate și claritate** (în I2): sunt declarate populația, conceptul și metoda și sunt ele corecte?
- **D6 Coerență** (în I2): se potrivește cifra națională cu referința, pentru același concept?
- **D7 Găsibilitate și acces** (în I1): trimite producătorul la datele lui și sunt rutele stabile?

## Cele patru reguli v2.2 și de ce

1. **Un defect, o componentă.** Fiecare defect al unei publicări existente se notează o singură dată: formatul și licența în D2, întârzierea în D3, defalcările lipsă în D4, o etichetă greșită în D5, o cifră diferită în D6, găsibilitatea în D7. În v1, foaia doar cu ucraineni putea fi notată de până la trei ori (D2, D5 și D6); v2 a eliminat asta.
2. **Un numitor fix, cu nepublicat = 0 pe fiecare proprietate.** E structura ierarhică din ODIN: proprietățile unei publicări nu pot exista fără publicare. E o singură absență citită pe fiecare proprietate, nu mai multe penalizări. Alternativa, un numitor format doar din statisticile publicate, nu e monotonă: pe date reale, Bulgaria scade de la 58,2 la 57,8 când publică încă o statistică în PDF (`test_monotonie`).
3. **Acoperirea.** Fiecare publicare e creditată cu partea din populația statisticii pe care o acoperă: credit = p · max(cov × q(structurat), q(completă)). Un fișier care acoperă 38,5% din solicitanți e 38,5% dintr-o publicare. Fără această regulă, o țară de test adversarială cu fișiere perfecte pentru 2% din populație lua un scor mare.
4. **Pragurile de actualitate pe periodicitate (PRAG).** Un prag unic de 30 de zile e greșit pentru datele anuale. Întârzierea de bază D e 30 de zile pentru statisticile lunare (S1, S3, S5), 45 pentru cele trimestriale (S2) și 90 pentru cele anuale (S4, S6, S7). Pragurile sunt D, 2D și 3D. În afara UE, programul național fixează periodicitatea; dacă nu fixează una, e anuală.

**S7 (IDP).** S7 intră doar unde țara are persoane strămutate intern (UNHCR sau IDMC). Numitorul devine 7, iar scorul pe nucleul comun de 6 se raportează pentru comparabilitate. Nu se aplică României, Bulgariei sau Poloniei.

**Necunoscut ≠ 0.** Un element pe care nu l-am putut măsura ia 0,5, cu limitele 0 și 1 raportate. În v2, o necunoscută lua media elementelor măsurate; asta strica monotonia, deci v2.1 a înlocuit-o cu mijlocul intervalului. România are șase necunoscute (licența la S1 și S6, întârzierea la S2 și S6, acoperirea la S1 și S2); limitele lor sunt 42,1–55,4.

## Cum se sprijină setul pe cadrele existente

| Cadru | Ce preluăm | Ce adaugă IncNav |
|---|---|---|
| **ODIN** | elementele de deschidere (citibil de mașină, licență, metadate, opțiuni de descărcare) și de acoperire; scala 0–100; o statistică nepublicată ia 0 pe fiecare element | acoperirea definită pe grupurile de populație EGRISS, nu pe sectoare generale, și ponderată cu partea din populație pe care o acoperă fiecare publicare; un test dacă metadatele sunt corecte (D5) |
| **SPI al Băncii Mondiale, pilonul 2 (servicii de date)** | practicile de publicare: calendare, portaluri, actualitate | aplicat producătorului statisticilor despre strămutare, care e adesea un minister sau o agenție, nu institutul de statistică |
| **GSBPM v5.1, faza 7 (Diseminare)** | subprocesele 7.1–7.5: actualizarea sistemelor de ieșire, producerea și publicarea produselor, promovarea, sprijinul pentru utilizatori | folosit ca cadru conceptual, nu ca o corespondență unu la unu: 7 componente nu se suprapun pe 5 subprocese. D1, D2 și D3 țin mai ales de 7.2–7.3 (producere și publicare), D5 de 7.2, D7 de 7.4 (promovare); D4 și D6 nu au un corespondent GSBPM unic. GSBPM descrie procesul; noi îi măsurăm rezultatul pentru o populație |
| **EGRISS IRRS / IROSS / IRIS** | categoriile de populație (solicitanți de azil, refugiați, protecție temporară, apatrizi, IDP) și defalcările recomandate | lista statisticilor de bază (S1–S7) și dimensiunile din spatele lui D4. Dizabilitatea e adăugată pentru că Task Outline o numește explicit |
| **Regulamentele UE 862/2007 și 2020/851** | periodicitatea cerută pentru fiecare statistică | pragurile de întârziere și regularitatea din D3, măsurate față de această periodicitate |
| **Metadata Quality Assessment (MQA) de pe data.europa.eu** | un scor oficial, automat, al calității metadatelor pentru fiecare set de pe portalurile naționale europene | o aproximare fără cost, între țări, pentru D5, folosită în testul de scalabilitate pe 31 de țări |
| **Controlul dezvăluirii statistice (manualul ESS)** | regulile de dezvăluire diferă între instituții (praguri de 3, 5 sau 10, rotunjire, suprimare, zgomot) | un semnal contextual de risc pentru celulele mici, lângă D4, în afara scorului, pe patru factori: celule mici, granularitate, combinații sensibile, diferențiere. Suprimarea justificată nu e penalizată niciodată |

## Granițele cu celelalte dimensiuni IncNav

- **Data Production** întreabă dacă persoanele strămutate sunt *identificate* în surse. Noi pornim de la ce se produce și întrebăm dacă e *publicat, lizibil și accesibil*. O statistică produsă, dar nepublicată, e o lipsă aici. Una care nu e colectată deloc e o lipsă la Production. În România, S3 e produsă (Eurostat o primește), dar nepublicată național.
- **Governance** acoperă legile și mandatele. Faptul că INS nu are mandat legal pentru aceste statistici ține de Governance.
- **Data Use** începe după ce utilizatorul are cifra. D6 testează dacă cifra e coerentă. Dacă o folosește cineva ține de Data Use (vezi extensia bonus).

## Unde e frânată diseminarea: cele patru straturi ale interoperabilității

Cursul din cadrul datathonului (S. Fierăscu, *From Counting People to Making People Count*, 27.11.2026) descrie cum circulă informația între organizații pe patru straturi: tehnic (T), semantic (S), organizațional (O) și legal și etic (L). Ipoteza lui pentru Data Dissemination e **T · L**. Așezând fiecare dovadă din România pe stratul ei, ca o lentilă de lectură peste D1–D7 și nu ca un al doilea scor, se vede că **S · O** o frânează cel mai mult:

| Strat | Dovezi (pilotul României) | Verdict |
|---|---|---|
| T | formatul și licența sunt o componentă slabă (D2 = 18,8): 3 din 6 statistici au un fișier structurat, dar fișierul de azil acoperă 38,5% din solicitanți, iar cel de protecție temporară 0% din stoc; deciziile sunt doar în PDF; erori 502 intermitente pe site-ul IGI | frânează |
| S | foaia deschisă de azil acoperă doar ucrainenii, fără să o spună (20 din 22 de luni); aceeași cifră a protecției temporare e „cumulat” la IGI și „stoc” la Eurostat; apatrizi 61 vs 297 | **cel mai puternic** |
| O | Programul statistic național 2025 fixează ca obiectiv IGI „transmiterea către Eurostat”, cu doar un comunicat pentru public; niciun calendar | **puternic** |
| L | licență deschisă pe data.gov.ro, dar site-ul IGI declară doar „Copyright”; celule mici publicate neprotejate; 0 din 8 statistici naționale în ucraineană sau engleză | parțial |

Din 16 fluxuri de date documentate, 3 structurate merg de la IGI și INS la Eurostat și UNHCR, 6 ajung la public în România (3 dintre ele incomplete sau nedocumentate) și unul rămâne intern. Harta interactivă e în `pages/metodologie.html#fluxuri`; aliații posibili pentru fiecare propunere (Grupul național de lucru pentru date, o taxonomie comună de tip CIVITAS, un Living Lab cu organizații conduse de refugiați) sunt în `pages/politici.html#propuneri`.

## Dovezi de validitate

- **Validitatea de conținut.** Fiecare dintre cei 3 indicatori corespunde unei întrebări din Task Outline sau unui indicator ilustrativ din Background paper. GSBPM faza 7 e un cadru conceptual, nu o corespondență unu la unu. Cele 6 statistici de bază sunt o **selecție operațională** făcută de Statonauts, inspirată de statisticile de stoc și flux recomandate în IRRS și IROSS; EGRISS nu publică o listă oficială exhaustivă de statistici „de bază” pentru diseminare.
- **Verificarea pe criteriu (România).** Indicatorii au semnalat probleme pe care le-am confirmat apoi independent: foaia doar cu ucraineni (H1, plus raportul IGI), lipsurile de coerență (H4) și calitatea slabă a metadatelor (confirmată de scorul oficial MQA).
- **Proprietățile analitice.** v2.2 e mărginită, monotonă, invariantă la verificări duplicate și la împărțirea fișierelor, dă 0 unei țări goale și 100 uneia perfecte. Demonstrațiile și testele automate sunt în `AUDIT_METODOLOGIC_V2.md` §3.
- **Comparația cu SPI (30 de țări).** Scorul nostru între țări nu arată o corelație clară cu niciun pilon SPI (servicii de date ρ = −0,07, IC −0,42 până la 0,32; surse de date ρ = 0,15, IC −0,22 până la 0,46). Toate intervalele includ zero și se suprapun, deci verificarea nu arată nici validitate convergentă, nici discriminantă. Scorurile SPI variază puțin între aceste 30 de țări, ceea ce limitează orice corelație.
- **Ce nu e încă arătat.** Validitatea convergentă față de o măsură externă a diseminării pentru populațiile strămutate; nu există încă una. Fiabilitatea între codori e măsurată, dar nu încheiată: doi oameni au codat orb (κ 0,65 la D1–D7, 0,50 la verificările pe statistică, 0,49 la codurile pilot), iar toate cele 82 de dezacorduri au fost adjudecate la sursă pe 8 decembrie 2026.

## Alternative analizate și respinse

1. **Un numitor condiționat** (doar statisticile publicate). Respins, pentru că nu e monoton: publicarea încă unei statistici slabe poate scădea scorul (Bulgaria 58,2 → 57,8). E raportat ca variantă (România 38,5).
2. **Necunoscut = media elementelor măsurate** (v2). Respins în v2.1, pentru că un element nou și slab scade valoarea imputată a celorlalte, ceea ce strică monotonia. L-a înlocuit mijlocul intervalului, 0,5, cu limite.
3. **Creditarea unui fișier cu acoperire parțială ca publicare completă** (v2.1). Respinsă în v2.2, după testul adversarial de acoperire. A mutat România de la 43,7 la 35,5 (42,5 după verificarea surselor din 3 decembrie, 47,2 după verificarea umană din 6 decembrie); Bulgaria și Polonia nu s-au schimbat, pentru că publicările lor structurate acoperă toată populația.
4. **Numărul de seturi de pe portal.** Respins, pentru că volumul nu e acoperire. România are al doilea cel mai mare număr de seturi despre strămutare din 31 de țări europene (424 pe data.europa.eu), dar 38% sunt operaționale (centre de tranzit, plăți), institutul de statistică nu publică niciunul și doar 12% ating nivelul „bun” de calitate a metadatelor. Între țări, volumul și acoperirea sunt corelate (Spearman ρ = 0,83), dar volumul singur ascunde aceste lipsuri.
5. **Metodele de estimare a populației** (captură–recaptură, estimare pe arii mici). Cer microdate sau registre care se suprapun. Țin de Data Production și nu se pot face doar cu dovezi publice.
6. **Cetățenia ucraineană ca aproximare a statutului de protecție.** Respins, pentru că contrazice conceptele EGRISS. Rezultatul H1 arată prejudiciul pe care îl produce această aproximare când nu e documentată.
7. **Evaluarea portalurilor de către experți.** Respinsă, în favoarea codării pe reguli, cu dovada atașată fiecărui cod. Judecata rămâne doar la câteva coduri parțiale, iar Monte Carlo variază fiecare între 0,25 și 0,75.
8. **Rangul în căutarea pe portal (MRR, Recall@k) ca element notat.** Păstrat doar ca diagnostic: măsoară portalul, nu site-ul producătorului, iar API-ul portalului bulgar nu a putut fi măsurat.

## Alegerile de scorare

- **Agregarea.** Fiecare indicator e media componentelor lui; scorul e media celor 3 indicatori, deci ponderile nu depind de câte componente are un indicator. Cu regulile alternative, Polonia rămâne prima la orice regulă; România și Bulgaria își schimbă locul (România peste la media aritmetică, sub la celelalte trei), ceea ce confirmă că nu se pot ordona. Pentru România, media geometrică e 42,1, Mazziotta–Pareto 36,6, iar indicatorul minim 24,4. Media aritmetică e regula cea mai favorabilă pentru România și rămâne cifra principală, pentru transparență.
- **Scala și categoriile.** Fiecare componentă e o proporție pe 0–100, ca în ODIN. Cele patru categorii IncNav folosesc praguri fixe, egal distanțate, la 25, 50 și 75 (nu quartile ale vreunei distribuții observate). Sunt convenții, de aceea raportăm direct P(scor ≥ 50): 0,38 pentru România.
- **Incertitudinea.** O simulare Monte Carlo cu 20.000 de extrageri variază ponderile (Dirichlet(1)), pragurile de întârziere (±5 zile), toleranța D6, fiecare cod parțial (0,25–0,75) și fiecare necunoscută (0–1). România: interval 90% 31,3–67,6. Indicii Sobol de efect total arată că ponderile conduc cea mai mare parte a varianței (0,81 pentru România), apoi codurile necunoscute (0,12) și selecția statisticilor (0,06); pragurile de întârziere nu explică nimic (0,00).
- **Creditul parțial.** Un cod parțial (0,5) se folosește doar unde dovezile arată că condiția e îndeplinită pentru o parte din populație sau cu o clasificare nestandard, niciodată ca valoare implicită.
- **Toleranța și locurile D6.** 2% pentru coerent și 5% pentru o diferență minoră, pe 6 locuri fixe (S1, S2 și S5 × 2024 și 2025). Un loc a cărui cifră națională nu e publicată, sau e publicată cu alt concept, ia 0. România: 5 din 6 locuri publicate, 4 comparabile, coerență numerică 50% pe cele 4 verificate, D6 = 33,3. Auditul v1 cu 13 verificări rămâne un audit extins, fără scor.
- **Starea codării.** Codurile v2.2 pe statistică sunt asistate de AI, apoi codate orb de doi oameni (sarcinile V și P din laborator) și adjudecate la sursă pe 8–9 decembrie 2026.

## Istoricul versiunilor

Fiecare versiune e păstrată. **v1** (24 nov. 2026) dădea României 49,8: media cu ponderi egale a 7 componente, cu D3 plafonat la D1 (regula ODIN), ceea ce mutase scorul de la 54,6 la 49,8. **v2** (30 nov.) dădea 45,7: un defect, o componentă; licența mutată din D5 în D2; D3 și D4 pe statistică; D7 neutru instituțional; scorul = media celor 3 indicatori. **v2.1** (1 dec.) dădea 43,7: D6 pe 6 locuri fixe și necunoscut = 0,5. **v2.2** (1 dec.) dă 47,2: ponderarea cu acoperirea, pragurile pe periodicitate și regula S7. Fiecare schimbare a pornit de la un test scris sau un scenariu adversarial (`AUDIT_METODOLOGIC_V2.md`, `CHANGELOG.md`).

## Ce nu afirmăm

- Nu e o evaluare oficială a României.
- Nu afirmăm că seria protecției temporare e greșită. Arătăm că definițiile oficiale ale aceleiași cifre se contrazic și că diferența de 9,8% din 2024 e neexplicată.
- Nu afirmăm că codurile sunt sigure: sunt asistate de AI, verificate orb de doi membri ai echipei (κ 0,49–0,65) și adjudecate, iar șase coduri ale României rămân necunoscute.
- Codarea dublă face parte din metodă și contează. A doua codare a eșantionului Data Use a arătat că regula automată de atribuire număra „Responsabil: MAI prin IGI” drept sursă (κ = 0), deci rezultatul anterior Data Use (56% → 8%) a fost retras.
