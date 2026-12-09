# Matricea finală de conformitate cu fișa de evaluare

**Metoda curentă:** v2.2 (1 dec. 2026), România **47,2** (interval 90% 31,3–67,6), Bulgaria 55,0, Polonia 74,1; valorile din `analysis/v2/rezultate_v2.json`. Afirmațiile despre scor de mai jos au fost actualizate la v2.2 pe 1 dec. 2026; cifrele v1 (România 49,8) sunt etichetate ca baseline. Starea pe subcriterii pentru v2.2 e și în `GHID_JURIU.md` §5.

Fișa oficială de evaluare: *UNHCR Datathon 2026 – Counted in* (2 pagini). Fișa dă ponderi doar pe criteriu (25 / 35 / 20 / 20, bonus până la +5); **nu** ponderează întrebările individuale, deci nu inventăm aici ponderi. Versiunea citibilă de mașină: `FINAL_SCORING_MATRIX.json`.

**Cum au fost verificate dovezile:** fiecare dovadă a fost deschisă și verificată în repository pe 28.11.2026 (fișierul există, valoarea se potrivește cu rezultatele regenerate, pagina sau testul rulează). O afirmație dintr-un document nu a fost acceptată singură ca dovadă.

Stare: ✅ îndeplinit, cu dovadă directă · ◐ îndeplinit, cu limite declarate · ☐ deschis · 👤 are nevoie de muncă umană.

## 1. Validitate conceptuală și coerență (25%)

| # | Întrebarea oficială | Ce caută juriul | Dovezi (verificate) | Slăbiciunea rămasă | Acțiune | Stare |
|---|---|---|---|---|---|---|
| 1.1 | Măsoară indicatorii ce își propun, adică includerea persoanelor strămutate forțat și apatride în dimensiunea aleasă? | indicatori legați de aceste populații, nu calitatea generică a datelor deschise | `CODEBOOK.md` §1 (S1–S7 cu concepte EGRISS; cetățenia nu e folosită niciodată ca statut); §4, corespondența cu definiția din Background paper (p. 2: timely, accessible, documented, disaggregated, confidentiality-protected); testele de scenariu din `pages/audit.html` (6/6) | doar validitate de conținut; niciun expert extern nu a revizuit selecția S1–S7 | revizuirea unui expert (mentor) | ◐ 👤 |
| 1.2 | Sunt indicatorii clar separați de celelalte dimensiuni IncNav, fără suprapunere sau dublare? | granița explicită cu Production, Use, Participation | `CODEBOOK.md` §5, arborele de decizie cu exemple din România și regula de dublă numărare; `5_EXTENSIE_BONUS.md` | D1 tot penalizează statisticile nepublicate (S3); pentru România S3 e produsă (trimisă la Eurostat), deci penalizarea e justificată, dar trebuie spus în prezentare | o frază în justificare | ◐ |

## 2. Robustețe metodologică și limite (35%)

| # | Întrebarea oficială | Dovezi (verificate) | Slăbiciunea rămasă | Acțiune | Stare |
|---|---|---|---|---|---|
| 2.1 | Sunt explicite definițiile, numărătorul/numitorul sau regulile de codare? | `CODEBOOK.md` §0 (regulile v2.2) și §2b (exemplul lucrat v2.2 pe România, componentă cu componentă); §2 (specificația baseline v1); fișele goale `analysis/v2/coding_sheet_v2_blank.csv` și `recodare/` | doi codori orbi, fiecare dezacord adjudecat la sursă (8–9 dec. 2026); acordul e doar moderat (κ 0,65 D1–D7, 0,50 pe statistică, 0,49 pilot), iar codorii sunt din echipă | un codor din afara echipei | ◐ 👤 |
| 2.2 | Sunt explorate și evaluate critic abordări inovatoare și surse alternative de date deschise? | `pages/metodologie.html#surse-alternative` (dashboard-ul UNHCR TPD, SEIS 2025, UNHCR Microdata Library: 16 seturi de anchetă despre România cu acces licențiat, niciunul național, serii de portal pentru 6 țări, DGASPC, raportul Guvernului, ANOFM, MEC); auditul de coerență NLP; detectarea domeniului; trierea automată pe 31 de țări | validarea NLP în așteptare | sarcinile A–D din laborator | ◐ 👤 |
| 2.3 | Sunt justificate clasificările și regulile de scorare? | `CODEBOOK.md` §3: fiecare prag clasificat (standard / convenție / operațional / judecată), niciunul prezentat drept calibrat; consecințele raportate (A5, variantele D3, Dirichlet α); profilurile-ancoră arată ce separă fiecare bandă (`AUDIT_METODOLOGIC_V2.md` §9.2) | categoriile 25/50/75 sunt convenții; v2.2: România „scăzut”, P(≥ 50) = 0,38 (în v1 era pe prag) | spus deschis (în prezentare și în fișă) | ✅ |
| 2.4 | Sunt aplicate corect recomandările EGRISS (de ex. IRRS/ISRS) și alte standarde statistice relevante? | concepte IRRS pentru S1–S5; IROSS §338–339 (p. 108); „selecție operațională, nu o listă oficială”; regula ierarhică ODIN (nepublicat = 0 pe fiecare proprietate); periodicitățile cerute (Reg. 862/2007, 2020/851) pentru pragurile de întârziere v2.2 | IRIS (IDP): regula S7 în v2.2, care nu se aplică României, Bulgariei sau Poloniei | niciuna | ✅ |
| 2.5 | Sunt recunoscute și tratate transparent lipsurile de date, dovezile lipsă și incertitudinea? | „nepublicat” ≠ 0 peste tot; Monte Carlo v2.2 31,3–67,6 și indicii Sobol; `RAPORT_AUDIT_INTERN.md` (34 de probleme); `VALIDARE_RAMASA.md` | v2.2: necunoscut = 0,5, limitele 42,1–55,4 (șase necunoscute (licența la S1 și S6, întârzierea la S2 și S6, acoperirea la S1 și S2)); limitele v1 erau 48,7–51,0 | — | ✅ |
| 2.6 | Sunt recunoscute problemele de protecție și confidențialitate? | semnalul de protecție (81% din celulele nenule ale foii IGI de azil au 1–4 persoane, Wilson IC 67–90%); experimentul sintetic confidențialitate–utilitate (A4); numele redactate automat în NLP; imaginea cu nume personale reținută; sarcina G | codul „protected” implementat (codebook L2); niciun cod al României afectat | — | ✅ |
| 2.7 | Evită echipa afirmațiile care depășesc dovezile? | `RAPORT_AUDIT_INTERN.md`: formulările prea tari retrase (H2 „ieșiri”, H2a, H3b, schimbarea permanentă H1, E5, „fără avertisment”, „listă EGRISS oficială”); ierarhia dovezilor din `FINAL_REVIEW.md` | validarea NLP și Data Use nu e umană | laboratorul | ◐ 👤 |

## 3. Reproductibilitate și scalabilitate (20%)

| # | Întrebarea oficială | Dovezi (verificate) | Slăbiciunea rămasă | Acțiune | Stare |
|---|---|---|---|---|---|
| 3.1 | Sunt disponibile dovezi potrivite? | inventarul de dovezi cu 333 de înregistrări; `cod/registru_surse.md` (cifră cu cifră, cu URL-uri); instantaneul arhivat (release privat, 450 de fișiere, manifest SHA-256); `data/provenance.json` | redistribuirea publică limitată (PDF-uri ale unor terți) | documentat | ✅ |
| 3.2 | Poate abordarea să fie aplicată rezonabil în alte țări? | codebook-ul aplicat neschimbat **Bulgariei și Poloniei** (`PILOT_INTERNATIONAL.md` §3b, `pages/pilot.html`: v2.2 55,0 și 74,1 față de România 47,2; baseline v1 53,4 și 76,5 față de 49,8); șablonul `GHID_TARA_NOUA.md`; canalul automat pe 31 de țări; seriile UNHCR pentru 6 țări; ce se schimbă în afara UE, pe componente (`4_REPLICATION.md` §E) | codarea pilot e asistată de AI, verificată orb de doi oameni (κ 0,49) și adjudecată | un codor extern | ◐ 👤 |
| 3.3 | Sunt documentația, codul și pașii suficienți pentru ca alt analist să reproducă rezultatul? | clonă nouă + atașamentul de release + `run_all.sh` → exit 0, rezultate identice (28.11.2026); `RAPORT_REPRODUCTIBILITATE.md`; `pages/reproducere.html` 13/13; `pages/audit.html` 25/25 | Linux și Python 3.9 netestate | — | ✅ |

## 4. Claritate și prezentare (20%)

| # | Întrebarea oficială | Dovezi (verificate) | Slăbiciunea rămasă | Acțiune | Stare |
|---|---|---|---|---|---|
| 4.1 | E comunicată munca clar și convingător în timpul disponibil? | prezentare de 10 minute în engleză (`deck/pitch-10min/`, 22 de slide-uri cronometrate la 8:10 cu demo live, note pentru vorbitor, textul în engleză `SPEECH_EN.md` și ghidul de vorbire în română `CUM_SA_VORBESTI.md`); 3 indicatori + 1 diagnostic; fișa pe o pagină (PDF, 1 pagină) | necronometrată la repetiție | repetiție | ☐ 👤 |
| 4.2 | E clară narațiunea prezentării, iar vizualizările sunt eficiente? | cazul central (domeniu nedocumentat, temporar iul.–aug. 2026); harta; barele pe canale; calea de politici v2.2 47,2 → 84,6 (12) → 92,9 (14) → 100 (18) | făcut: graficul IGI vs Eurostat pe 22 de luni pe slide-ul 12 al pitch-ului de 10 minute, desenat din `deck/pitch-10min/data.js` (generat din fișierele de rezultate) | — | ✅ |

## 5. Bonus (max. +5): extinderea metodologică la alte dimensiuni

| Elementul oficial | Dovezi (verificate) | Slăbiciunea rămasă | Stare |
|---|---|---|---|
| ce dimensiuni și de ce | `5_EXTENSIE_BONUS.md`: Data Use (pilotat), Meaningful Participation, Data Production, plus lecturi scurte pentru Governance și Financing | — | ✅ |
| surse de date, inclusiv alternative/deschise | surse cartografiate pe dimensiune; UNHCR SEIS, fișa RLO, PSNA, documentele AMIF | — | ✅ |
| cum se aplică sau se adaptează metodologia | același coș și aceeași logică de codare pe dimensiune | validarea umană Data Use în așteptare | ◐ 👤 |
| de ce e potrivită; ipoteze, limite | limitele declarate pe dimensiune (cetățenie ≠ statut; consultare ≠ influență) | — | ✅ |

## Schimbările după recenzia din 29.11.2026

| Elementul recenziei | Ce s-a făcut | Unde | Stare |
|---|---|---|---|
| 1–3 eșantioane noi, validarea codării D1–D7, verificarea BG/PL | laboratorul: sarcina E acoperă toate cele 42 de coduri D1–D7; sarcina nouă P (50 de itemi, BG și PL, dovezi arhivate); A nu se mai suprapune cu verificarea NLP anterioară; setul „esențial” ca implicit | `validare/`, `docs/echipa/HUMAN_TASKS_START_HERE.md` | ✅ sarcinile E, V, P codate orb de doi oameni și adjudecate la sursă, 8–9 dec. 2026 |
| 4 D3* pe statistică | calculat, raportat ca robustețe | `analysis/robustete/` | ✅ |
| 5 D4 statistică × defalcare | matricea României din fișierele arhivate; o discrepanță (defalcarea pe județe pentru apatrizi) trimisă la verificare umană | idem | ◐ |
| 6 împărțirea D2 | citibil de mașină vs complet | idem | ✅ |
| 7 acoperirea D6 și benchmark-ul | acoperirea pe țară; un benchmark comun cu 3 verificări | idem | ✅ |
| 8 D7 neutru instituțional | calculat pentru 3 țări | idem | ✅ |
| 9 ponderi și agregare | ponderile efective declarate normative; 5 reguli comparate; Polonia prima la toate, România și Bulgaria își schimbă locul | idem | ✅ |
| 10–11 inconsecvențe și afirmații exagerate | p_Holm 0,0003; H1 post-hoc; praguri egal distanțate; schimbarea D3 separată de grupare; Python 3.12.10; formulările despre sezonalitate, avertismentul de rotunjire și sex/vârstă limitate; SPI nu arată validitate în niciun sens; universul de limbă explicat; producție nouă vs date existente; o singură valoare superioară MC 58,8 | fișa, justificarea, analiza, replicarea, aplicația, notebook-ul | ✅ |
| 12 formulele bonus | formule Data Use, Data Production, Participation, cu eligibilitate și exemple de codare | `5_EXTENSIE_BONUS.md` §6 | ◐ (Participation necalculat) |
| 13 accesul juriului | repository-ul va fi făcut public de echipă la final | — | 👤 |
| 15 întrebări grele | 12 întrebări noi (53–64) | `APARAREA_IN_FATA_JURIULUI.md` §G | ✅ |
| Runda 2: verificarea D6 pentru apatrizi | diferența de concept declarată; benchmark doar pe azil adăugat, aceeași ordine | `VARIANTE_RECENZENT.md` | ✅ |
| Runda 2: D3 optimist | cifra principală v1 declarată drept capătul optimist (45,1–49,8); înlocuit în v2 de D3 pe statistică (v2.2 D3 = 33,7) | analiza §6b-bis, întrebarea 54 | ✅ |
| Runda 2: formularea SPI | toate afirmațiile categorice „nu prezice” eliminate (fișa, justificarea, analiza, documentele complete, pagina de metodologie) | — | ✅ |
| Runda 2: recall NLP | sarcina R, 30 de pagini întregi eșantionate independent de extractor; recall-ul în `calculeaza_validare.py` | `validare/` | 👤 codare în așteptare |
| Runda 2: licența D2 | verificarea de licență D2c pe statistică structurată (România), la nivel de țară pentru BG și PL | `VARIANTE_RECENZENT.md` | ◐ licența INS neverificată |

## Verificarea finală pe grilă după metodologia v2 (30 nov. 2026)

Vezi `GHID_JURIU.md` §5 (actualizat pentru v2.2, 1 dec. 2026): fiecare subcriteriu oficial cu motivul concret pentru care am putea încă pierde puncte, dovezile și remediul. Cel mai mare risc: acordul dintre cei doi codori umani orbi e doar moderat; toate cele 82 de dezacorduri au fost adjudecate pe 8 dec. 2026. Acordul e măsurat: κ 0,65 la D1–D7, 0,50 la verificările pe statistică (sarcina V), 0,49 la codurile pilot (sarcina P).
