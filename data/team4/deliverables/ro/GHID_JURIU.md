# Ghid pentru juriu: unde e acoperit fiecare criteriu · Statonauts (Echipa 4)

UNHCR Datathon 2026 · Counted In · IncNav Data Dissemination · pilotul României · 1 decembrie 2026

Ghidul urmează fișa oficială de evaluare rând cu rând. Pentru fiecare întrebare arată dovada din pachetul predat și spune deschis limita.

Toate rezultatele sunt un **test exploratoriu al indicatorilor și al metodei**. Nu sunt o evaluare IncNav oficială, o clasificare sau un clasament al vreunei țări.

**Pe scurt.**
- **România:** 47,2 / 100, „scăzut” (interval 90% 31,3–67,6; P(≥ 50) = 0,38).
- **Trei indicatori:** I1 Disponibilitate și găsibilitate 77,5 · I2 Format deschis și documentat 39,6 · I3 Actualitate și detaliu 24,4.
- **Metodologia:** v2.2. Versiunile anterioare sunt păstrate și documentate: v1 49,8, v2 45,7, v2.1 43,7. v2.2 ponderează fiecare publicare cu partea din populație pe care o acoperă: foaia structurată de azil a României acoperă 38,5% din solicitanți, iar foaia de protecție temporară numără permise, nu stocul.
- **Rezultatul:** datele există și sunt transmise la Eurostat, dar acasă sunt publicate târziu, pe bucăți și cu puține defalcări.

## 1. Ce cere Task Outline-ul să predăm

| Livrabilul din Task Outline (secțiunea 3) | Fișierul din pachet | Note |
|---|---|---|
| 1. Fișa dimensiunii: o pagină cu indicatorii, ce măsoară, metodologia, sursele de date, modul de scorare, limitele cheie | fișa dimensiunii (1 pagină) | o pagină; toate cele șase câmpuri |
| 2. Justificarea metodologică (1 pagină): de ce e potrivită, ce cadre și standarde, ce alternative | justificarea metodologică (1 pagină) | o pagină; ODIN, SPI, GSBPM, EGRISS, PARIS21; 5 alternative respinse |
| 3. Pilotul României: rezultate, disponibilitatea datelor, fezabilitate, limite; testează indicatorul și metoda | analiza completă a pilotului (§0 rezultate, §0b disponibilitate, fezabilitate și limite) și anexa statistică | anexa statistică completă: teste, audit, robustețe |
| 4. Documentația de replicare: surse, definiții, reguli de codare, pași, cod sau fișe de codare | partea 4 | ghidul, codebook-ul, raportul de reproductibilitate, fișele de codare v2.2 (goale și completate), auditul metodologic |
| 5. Prezentarea: 15 minute despre indicatori, metodă, pilot, rezultate, limite, folosirea în altă parte | partea 5 (`deck/pitch-scurt-final/`) | 25 de slide-uri în engleză, cronometrate la 12:34 din cele 15 minute, cu note pentru vorbitor; ghidul de vorbire în română `CUM_SA_VORBESTI.md`; o variantă de 10 minute, cu 22 de slide-uri, în `deck/pitch-10min/` |
| Bonus (opțional): extinderea la alte dimensiuni | partea 6 | Data Use pilotat; celelalte 4 dimensiuni citite; formule pentru 3 factori din Background paper |

**Regulile de bază (Task Outline, secțiunea 4).**

| Regula | Cum e respectată |
|---|---|
| Doar date publice | fiecare sursă e publică și înregistrată într-un registru de dovezi cu 333 de înregistrări și amprente SHA-256 |
| Reproductibil | un singur script rulează totul din nou (exit 0 dintr-o clonă nouă); o pagină de reproducere în browser rulează 13 verificări |
| Scorarea și pragurile justificate | codebook §0–3 și auditul metodologic §2 |
| Concepte conforme EGRISS | populațiile urmează IRRS și IROSS; cetățenia nu e folosită niciodată ca statut de protecție |
| Do no harm | semnalul pentru celulele mici; suprimarea justificată nu e penalizată; numele redactate în analiza de text |
| Aplicabil în contexte diferite | aceleași reguli aplicate Bulgariei și Poloniei (coduri adjudecate); protocol pentru o țară nouă; limitele din afara UE declarate |

## 2. Fișa de evaluare, întrebare cu întrebare

### 1. Validitate conceptuală și coerență (25%)

| Întrebarea oficială | Unde e acoperită | Dovezi | Limita pe care o declarăm |
|---|---|---|---|
| Măsoară indicatorii ce își propun, adică includerea persoanelor strămutate forțat și apatride în dimensiunea aleasă? | fișa; auditul metodologic §7 (matricea de corespondență) | 6 statistici de bază pe populațiile IRRS/IROSS, notate pe canalele naționale. Fiecare întrebare din Task Outline corespunde unei componente: *găsire, format deschis* → D1, D2, D7; *cât de des* → D3; *cât de dezagregat* → D4. „Documented” și „confidentiality-protected” din Background paper corespund lui D5 și semnalului pentru celulele mici. | selecția celor 6 statistici e a noastră, nu o listă EGRISS oficială; niciun expert extern nu a revizuit-o |
| Sunt indicatorii clar separați de celelalte dimensiuni IncNav, fără suprapunere sau dublare? | justificarea („Granițe”); codebook §5 (arborele de decizie) | capacitatea de producție e exclusă din D1. O statistică trimisă la Eurostat, dar nepublicată național, se numără ca lipsă de diseminare, raportată „produs, nepublicat”, nu ca Data Production. Folosirea și participarea rămân în afara scorului. | testul „metadate corecte” (D5) e aproape de calitatea producției; granița e argumentată, nu testată |

### 2. Robustețe metodologică și limite (35%)

| Întrebarea oficială | Unde e acoperită | Dovezi | Limita pe care o declarăm |
|---|---|---|---|
| Sunt explicite definițiile, numărătorul/numitorul sau regulile de codare? | fișa (tabelul de calcul); codebook §0; auditul metodologic §1–2; fișele de codare | fiecare componentă are o formulă, un numitor (6 statistici sau 7 unde există IDP; 6 locuri fixe de coerență), o pondere de acoperire a populației și o regulă de aplicabilitate. O taxonomie cu 9 stări separă „nu se aplică”, „produs, dar nepublicat”, „suprimat după regulă”, „necunoscut” și altele. | v2.2 e a patra versiune; fiecare schimbare e înregistrată cu testul sau scenariul adversarial care a declanșat-o, iar toate versiunile sunt păstrate |
| Sunt explorate și evaluate critic abordări inovatoare și surse alternative de date deschise? | pilotul §4–6 (EDA, învățare automată, analiză de text); auditul metodologic §6 (benchmark); pagina de metodologie din aplicație | benchmark-ul injectează defecte în serii Eurostat reale. Regulile noastre: F1 0,98 cu o referință externă, 0,79 fără, față de 0,12–0,32 pentru verificările doar de disponibilitate, volum sau actualitate. Sursele alternative includ dashboard-ul UNHCR, SEIS, UNHCR Microdata Library (16 seturi de anchetă despre România cu acces licențiat, niciunul național), API-urile portalurilor, ANOFM, Ministerul Educației și DGASPC. | un set de test independent (Bulgaria, Polonia, 3 seed-uri, 3 niveluri de zgomot, scenarii noi; reguli înghețate): F1 0,98–0,99, alarme false 0–0,05 cu regula lunară v2.2 aleasă pe setul de dezvoltare; ambele seturi sunt construite de noi din serii reale |
| Sunt justificate clasificările și regulile de scorare? | auditul metodologic §2–3 și §5 | demonstrații analitice pentru mărginire, monotonie, invarianța la duplicate, limitele necunoscutelor și rezistența la manipulare, cu contraexemple unde variantele eșuează; 17 din 17 teste automate de proprietăți trec, inclusiv un scenariu adversarial de acoperire. Numitorul condițional respins strică monotonia pe date reale (Bulgaria 58,2 → 57,8). Polonia rămâne prima la orice regulă; România și Bulgaria își schimbă locul (România peste la media aritmetică, sub la celelalte trei), ceea ce confirmă că nu se pot ordona. | categoriile 25/50/75 și pragurile de întârziere pe periodicitate sunt convenții (Sobol: pragurile explică 0% din varianță) |
| Sunt aplicate corect recomandările EGRISS (de ex. IRRS/ISRS) și alte standarde statistice relevante? | codebook §4; justificarea | populațiile IRRS și IROSS; stoc, flux și cumulat separate; periodicitățile cerute (Reg. 862/2007, 2020/851) cu praguri de întârziere pe periodicitate; IDP (S7) adăugați unde se aplică; elementele de deschidere ODIN; coerența ESS | „cetățenia nu se aplică protecției temporare” e judecata noastră |
| Sunt recunoscute și tratate transparent lipsurile de date, dovezile lipsă și incertitudinea? | fișa („Limite”); auditul metodologic §3–5, §10–11 | necunoscut ≠ 0 (mijlocul 0,5, cu limitele 42,1–55,4); interval Monte Carlo; diferențe pereche între țări pe scenarii comune; Sobol: ponderile explică 75–81% din varianță pentru România și Polonia (la Bulgaria, codurile necunoscute explică 74%), alegerea statisticilor 2–6%; elementele deschise listate | **fiabilitatea între codori e doar moderată** (κ 0,49–0,65; toate dezacordurile adjudecate) |
| Sunt recunoscute problemele de protecție și confidențialitate? | codebook (semnalul de protecție); pilotul (H5) | un semnal de risc contextual (celule mici × granularitate × combinații sensibile × diferențiere). Pentru România, 81% din celulele nenule ale foii de azil au 1–4 persoane, într-un tabel lunar cetățenie × sex × vârstă, deci semnalul e ridicat. Suprimarea justificată nu e penalizată (test de proprietate). | pragul 5 e o convenție, nu un standard universal; semnalul e în afara scorului |
| Evită echipa afirmațiile care depășesc dovezile? | raportul de audit (afirmațiile retrase); pilotul §8; auditul metodologic §10–11 | afirmațiile retrase sunt listate. Testele post-hoc sunt etichetate ca atare. Codarea asistată de AI e etichetată mereu. Toate codurile au fost verificate orb de doi oameni și adjudecate. | acordul dintre cei doi oameni e doar moderat (κ 0,49–0,65) |

### 3. Reproductibilitate și scalabilitate (20%)

| Întrebarea oficială | Unde e acoperită | Dovezi | Limita pe care o declarăm |
|---|---|---|---|
| Sunt disponibile dovezi potrivite? | registrul de dovezi; pilotul §0b | fiecare cifră duce la o sursă publică, cu URL, dată, stare HTTP și SHA-256; 93 de fișiere ale proiectului au amprente verificate în browser | licența tabelului de recensământ INS e neverificată |
| Poate abordarea să fie aplicată rezonabil în alte țări? | partea 7 (Bulgaria și Polonia; ghidul pentru o țară nouă); auditul metodologic §6 | aceleași reguli dau Bulgariei 55,0 și Poloniei 74,1. Diferențe pereche: Polonia e peste ambele (P = 1,00); Bulgaria e înaintea României, dar nu sigur (România − Bulgaria −7,5, interval 90% de la −17,6 la 5,4; P = 0,16 ca România să fie mai sus); circa 2,5–4 ore pe țară pentru un codor; ce se poate automatiza e listat | piloții sunt asistați de AI, verificați de doi oameni, cu acord moderat (κ 0,49); în afara UE, verificarea de coerență are nevoie de altă referință externă (UNHCR Refugee Data Finder) |
| Sunt documentația, codul și pașii suficienți pentru ca alt analist să reproducă rezultatul? | partea 4; pagina de reproducere în browser | motoarele Python și browser dau rezultate identice (verificat automat); fișele de codare v2.2; rularea dintr-o clonă nouă testată; IncNav-X reprodus pe o copie curată (35/35 teste) | testat doar pe Windows; repository-ul devine public la predare |

### 4. Claritate și prezentare (20%)

| Întrebarea oficială | Unde e acoperită | Dovezi | Limita pe care o declarăm |
|---|---|---|---|
| E comunicată munca clar și convingător în timpul disponibil? | partea 5, cu note pentru vorbitor | 25 de slide-uri cronometrate la 12:34: un număr, un motiv, trei rezultate, metoda, validarea, transferul, ce pot face instituțiile | circa 2,5 minute de rezervă; de repetat cu cronometrul |
| E clară narațiunea prezentării, iar vizualizările sunt eficiente? | slide-urile; aplicația interactivă | un mesaj pe slide; harta, graficul IGI vs Eurostat pe 22 de luni, un simulator de la 47,2 la 100 cu 18 propuneri, fiecare cu cine acționează | metoda s-a schimbat târziu (v2.2 pe 1 decembrie), iar un slide explică de ce |

### Bonus (max. +5): extinderea la alte dimensiuni

| Ce cere fișa | Unde |
|---|---|
| Ce dimensiuni pot fi explorate și de ce | partea 6, §1–5: Data Use (pilotat), Meaningful Participation, Data Production, Governance and Standards, Data Financing |
| Ce surse de date pot fi folosite, inclusiv alternative sau deschise | fiecare secțiune își listează sursele (strategiile naționale, Programul Național AMIF, programul statistic, SEIS, evaluarea participativă UNHCR și altele) |
| Cum poate fi aplicată sau adaptată metodologia | același registru de dovezi, aceeași scală de codare și aceleași instrumente statistice; §6 dă formule, numitori și reguli de codare pentru trei factori din Background paper |
| De ce e potrivită abordarea: considerente, ipoteze, limite | „Ipoteze cheie” și limitele pe secțiune; Data Use e ilustrativ până la codarea umană; Participation nu e calculat (nicio înregistrare colectată) |

## 3. Puncte tari și slabe, cum le vedem noi

**Puncte tari.**
- Fiecare indicator e legat de o întrebare din Task Outline și de un standard publicat.
- Un defect e notat într-o singură componentă, iar proprietățile scorului sunt testate.
- Metoda găsește probleme pe care verificările de disponibilitate sau actualitate le ratează: o subpopulație nedeclarată, un număr cumulat prezentat ca stoc, schimbări de definiție.
- Totul e public, amprentat și reproductibil în browser.

**Puncte slabe.**
- Codarea de către două persoane are un acord doar moderat (κ 0,49–0,65); șase coduri ale României au rămas necunoscute după adjudecare.
- Codurile v2 pe statistică și piloții Bulgaria și Polonia sunt asistați de AI, verificați orb de doi oameni și adjudecați; acordul e moderat.
- Ponderile și pragurile sunt normative.
- Metoda a fost revizuită de trei ori în ultimele zile, din motive documentate; toate versiunile sunt păstrate și etichetate.

## 4. Dovezile care încă lipsesc (și cine le poate da)

| Ce lipsește | De ce contează | Cine |
|---|---|---|
| Două codări umane independente (sarcinile V, E, P, A) | fiabilitatea (criteriul 2) | echipa |
| Licența tabelelor de recensământ INS și GUS | D2 pentru S6 (România, Polonia) | oricine, de pe site-urile INS și GUS |
| Actualitatea pentru S4 și S5 în Polonia | D3 pentru Polonia | oricine, din datele de publicare |
| Confirmarea IGI a domeniului foii de azil din datele deschise | confirmă instituțional H1 | IGI |
| Revizuirea selecției celor 6 statistici de către un expert | validitatea conceptuală (criteriul 1) | un statistician EGRISS sau UNHCR |

## 5. Autoevaluarea adversarială pe subcriteriile oficiale

Pentru fiecare subcriteriu, tabelul dă:
- cel mai probabil motiv pentru care un jurat ar scădea puncte;
- dovezile noastre;
- ce ar înlătura îndoiala.

**Nu pretindem maximul pe niciun rând.** Fiecare rând are încă o lipsă numită.

| Subcriteriu | Motivul probabil al scăderii | Dovezile pe care le avem | Ce l-ar înlătura | Stare |
|---|---|---|---|---|
| 1a · indicatorii măsoară includerea | „6 statistici alese de echipă” | matricea de corespondență; populațiile IRRS/IROSS; regula S7 | revizuirea de către un statistician EGRISS sau UNHCR | deschis (extern) |
| 1a · indicatorii măsoară includerea | „un fișier doar pentru ucraineni a fost notat ca disponibilitate completă” | ponderea de acoperire; testul adversarial (acoperire 2% → 29,0) | — | corectat în v2.2 |
| 1b · distinct de alte dimensiuni | „corectitudinea D5 e calitatea producției” | arborele de decizie; starea „produs, nepublicat” | revizuire externă | argumentat, netestat |
| 2a · reguli explicite | „regulile se tot schimbă” | v1–v2.2 păstrate și etichetate; fiecare schimbare legată de testul ei | — | documentat |
| 2a · reguli explicite | „penalizările imbricate numără de două ori” | auditul §2.1: structura ierarhică, tabelul defect → componentă; alternativa condițională eșuează la monotonie | — | răspuns dat |
| 2b · abordări inovatoare | „benchmark-ul e făcut de voi” | set de test independent, cu reguli înghețate; limite declarate | un benchmark pe defecte reale găsite independent | răspuns parțial |
| 2c · scorare justificată | „pragurile sunt arbitrare” | praguri pe periodicitate; Sobol 0% pentru praguri | — | convenții, declarate |
| 2c · scorare justificată | „ponderile sunt arbitrare” | ponderile explică 75–81% din varianță (România, Polonia); Polonia prima sub 4 reguli | — | declarat |
| 2d · standardele EGRISS | „cetățenia nu se aplică protecției temporare e o judecată” | declarat ca judecata noastră | revizuirea unui expert | deschis |
| 2e · incertitudinea | **„nicio fiabilitate între codori”** | două persoane au codat orb sarcinile E, V și P: κ 0,65, 0,50 și 0,49 (`validare/rezultate/RAPORT_VALIDARE.md`) | un codor extern | **închis: acordul e măsurat (moderat), toate cele 82 de dezacorduri adjudecate pe 8 dec. 2026** |
| 2f · confidențialitatea | „pragul 5 nu e un standard” | semnal contextual cu 4 factori; suprimarea justificată nu e penalizată | — | răspuns dat |
| 2g · afirmații vs dovezi | „codare asistată de AI” | etichetată peste tot; niciodată prezentată ca umană | sarcinile umane V, E, P | deschis |
| 3a · dovezi | „licențele de recensământ INS și GUS neverificate” | tratate ca necunoscute, cu limite | verificarea site-urilor INS și GUS (10 minute) | deschis |
| 3b · alte țări | „Bulgaria și Polonia sunt asistate de AI” | aceleași reguli; diferențe pereche | sarcina P | deschis |
| 3b · alte țări | „în afara UE nu există referința Eurostat” | periodicitate implicită în afara UE; referința UNHCR | un pilot în afara UE | deschis |
| 3c · reproductibil | „doar Windows; repository privat” | reproducere în browser; rezultate identice Python și JS | repository-ul făcut public; o rulare pe Linux | deschis (utilizatorul, la predare) |
| 4a · clar în timpul dat | „prea multe numere” | un număr principal, un interval, un traseu | repetiție cu cifrele v2.2 | deschis (echipa) |
| 4b · narațiune și vizualizări | „cifra principală a coborât de la 43,7 la 35,5, apoi a urcat la 42,5, apoi la 45,8 după verificarea umană din 6 decembrie și la 47,2 după adjudecarea completă din 8–9 decembrie” | un slide explică corectura | repetiție | deschis (echipa) |
| Bonus | „Participation necalculat” | declarat: nicio înregistrare colectată | — | declarat |
