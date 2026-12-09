# Registrul punctelor care se pot pierde, recenziile adversariale și planul de acțiune instituțional

Metoda curentă (1 dec. 2026): România **47,2** (interval 90% 31,3–67,6; I1 77,5, I2 39,6, I3 24,4), Bulgaria 55,0, Polonia 74,1; valorile din `analysis/v2/rezultate_v2.json`. Cifrele metodei anterioare (România 49,8) sunt etichetate ca baseline.

## 1. Registrul punctelor care se pot pierde

Unde un evaluator exigent ar putea încă să scadă puncte, ce am făcut și ce rămâne. Ordonat după impactul probabil.

| # | Criteriu | Risc | Atenuare deja făcută | Ce rămâne deschis | Responsabil |
|---|---|---|---|---|---|
| R1 | Robustețe (35) | o singură codare umană; a doua trecere asistată de AI; audit al surselor asistat de AI (nu e orb), 3 dec. 2026; recodarea umană e planificată | declarat peste tot; Validation Lab pregătit (sarcina E, doi codori orbi, adjudecare, κ/α/AC1) | **două codări umane** | echipa (A + B) 👤 |
| R2 | Scalabilitate (20) | țările pilot codate cu asistență AI, apoi orb de doi membri ai echipei și adjudecate | Bulgaria și Polonia codate cu codebook-ul neschimbat (`PILOT_INTERNATIONAL.md`, `pages/pilot.html`); șablonul pentru o țară nouă | un codor din afara echipei pentru celulele pilot | echipa 👤 |
| R3 | Robustețe (35) | extragerea NLP nevalidată de oameni (0 din 113 propoziții eșantionate extrase) | raportat ca rezultat, nu ascuns; sarcinile A–D pregătite | sarcinile A–D | echipa 👤 |
| R4 | Robustețe (35) | pragurile 25/50/75 sunt convenții | clasificate în `CODEBOOK.md` §3; metoda curentă raportează direct P(≥ 50) (România 0,38, „scăzut”); în metoda anterioară stătea pe un prag, spus deschis | — | — |
| R5 | Conceptual (25) | D1 se suprapune cu Production | arbore de decizie și regulă în `CODEBOOK.md` §5; pentru România S3 e produsă (trimisă la Eurostat), dar nepublicată | făcut: spus pe slide-ul „ce se notează” | — |
| R6 | Robustețe (35) | dovezile necunoscute (metoda anterioară le nota 0 după reîncercare) | acum: necunoscut = 0,5, cu limitele 42,1–55,4; interval Monte Carlo 31,3–67,6 (metoda anterioară: 39,7–58,8, limitele 48,7–51,0) | — | — |
| R7 | Robustețe (35) | niciun cod pentru suprimarea justificată | semnalul de protecție; codebook L2; sarcina G | — | — |
| R8 | Claritate (20) | prezentarea necronometrată | pitch-ul final de 25 de slide-uri (12:34 din 15 minute) și o variantă de 10 minute cu 22 de slide-uri, ambele cu timpi pe slide, note pentru vorbitor și ghid de vorbire | **repetiție cronometrată** | echipa 👤 |
| R9 | Claritate (20) | H1 avea nevoie de o figură clară | făcut: graficul pe 22 de luni pe slide-ul „încredere” | — | — |
| R10 | Robustețe (35) | H3b nesemnificativ după Holm (p 0,077) | raportat ca nesemnificativ | — | — |
| R11 | Reproductibilitate (20) | instantaneul privat (PDF-uri ale unor terți) | manifest SHA-256, URL-urile în `registru_surse.md` | — | — |
| R12 | Bonus | Data Use doar la nivel de document, nevalidat uman | pilot în `5_EXTENSIE_BONUS.md` §1 | sarcina B | echipa 👤 |

## 2. Recenzii adversariale (simulate)

Sunt recenzii **simulate**, scrise de echipă (cu asistență AI) ca test de rezistență. Nu sunt recenzii externe reale.

| Recenzent | Obiecția principală | Răspunsul nostru | Rest |
|---|---|---|---|
| A · statistician | „Ponderile egale sunt arbitrare.” | Ponderile egale pe cei 3 indicatori sunt o convenție declarată. Raportăm sensibilitatea Dirichlet la ponderi (interval 90% 31,3–67,6; ponderile explică cea mai mare parte a varianței, efectul total Sobol 0,81) și alte agregări: media geometrică 42,1, Mazziotta–Pareto 36,6, minimul 24,4. Ordinea țărilor e aceeași în toate. | ponderile nu au fost cerute utilizatorilor |
| B · expert EGRISS | „Lista voastră de populații e o listă EGRISS?” | Nu: e o selecție operațională din conceptele IRRS/IROSS (IROSS §338–339); IDP nu se aplică României (S7 se adaugă unde se aplică). | aprobarea unui expert în așteptare |
| C · responsabil cu protecția datelor | „Recompensați publicarea celulelor mici?” | Scorul singur poate (până la +5 prin D4 în testul de manipulare), de aceea protecția e un semnal separat, lângă fiecare scor, care marchează celulele 1–4; experimentul confidențialitate–utilitate e sintetic și etichetat ca atare. | făcut: codul „protected” (L2) |
| D · statistician național (INS/IGI) | „Foaia IGI nu e greșită, ați citit greșit domeniul.” | Spunem că domeniul e **nedocumentat**, nu greșit; abaterea e temporară (iul.–aug. 2026); întrebările pentru IGI sunt în `OUTSTANDING_VALIDATION.md` §2. | răspunsul instituțional neprimit |
| E · recenzent de reproductibilitate | „Pot să-l rulez?” | Clonă nouă + release + un script → exit 0; 25/25 teste în browser; IncNav-X: copie curată, rezultate identice, 35/35 teste. | Linux netestat |
| F · utilizator din politici | „Ce ar trebui să facă un minister luni dimineață?” | 18 propuneri în ordine: 47,2 → 84,6 (primele 12) → 92,9 (14) → 100 (18). Primele 12 publică și documentează mai ales statistici deja produse. În IncNav-X, planurile optime cu constrângeri de capacitate și timp. | costurile reale neestimate |

## 3. Planul de acțiune instituțional (niciun răspuns așteptat înainte de predare)

| Instituție | Cerere | De ce | Efectul asupra scorului, dacă se face |
|---|---|---|---|
| IGI | documentarea domeniului foii lunare („cumulat” vs stoc), publicarea ca date deschise cu metadate | rezultatul central (D2, D6) | cresc componentele de coerență și documentare (faza 1 din simulator) |
| INS | publicarea tabelelor de apatrizi și azil deja trimise la Eurostat | acoperirea D1 pentru S3; S4 ca tabel structurat | cresc D1–D4 |
| data.gov.ro | CSV cu URL-uri stabile pentru seturile IGI existente | D3, D5 | cresc componentele de accesibilitate |
| Guvernul (deținătorii strategiilor) | citarea surselor pentru afirmațiile statistice din documentele de politici | Data Use (bonus) | indicatorul de utilizare la nivel de document |
| Toate | metadate în română și engleză și un câmp de limbă | diagnostic (limba 0/8) | diagnosticul se îmbunătățește |
