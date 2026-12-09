# Apărarea în fața juriului · 74 de întrebări

Fiecare răspuns dă replica scurtă (ce se spune), detaliul tehnic (dacă se insistă), fișierul cu dovezi și ce **nu** trebuie afirmat. Fișa rapidă e la final (o pagină).

Metoda curentă: **v2.2** (România 47,2; valorile din `analysis/v2/rezultate_v2.json`). Secțiunile A–F dau scorurile v2.2; cifrele v1 (49,8) apar doar ca baseline etichetat. Secțiunea G consemnează recenzia din 29.11.2026, la care s-a răspuns pe v1.

## A. Conceptul și domeniul

| # | Întrebare | Răspuns scurt | Detaliu tehnic | Dovezi | Nu afirmăm |
|---|---|---|---|---|---|
| 1 | Ce măsurați exact? | Dacă statisticile oficiale despre persoanele strămutate forțat și apatride din România sunt publicate într-un mod utilizabil, documentat, coerent și sigur. | 7 componente grupate în 3 indicatori (I1 Disponibilitate și găsire = D1 + D7; I2 Format deschis și documentat = D2 + D5 + D6; I3 Actualitate și detaliu = D3 + D4) | `CODEBOOK.md` §0, §2b | că măsurăm includerea persoanelor înseși |
| 2 | De ce 3 indicatori și nu 7? | Mentorul a recomandat mai puțini indicatori principali; cele 7 componente rămân vizibile dedesubt. | v2.2: scorul = media celor 3 indicatori (77,5, 39,6, 24,4) = 47,2, deci ponderile nu depind de numărul de componente. Baseline v1: media celor 7 componente, 49,8 | `CODEBOOK.md` §2b | că regula de agregare nu contează |
| 3 | De ce partea de limbă și canal e un „diagnostic”, nu un indicator? | Explică *de ce* scorurile sunt mici (canalele naționale 49 față de cele internaționale 66; 0 din 8 în română și engleză), dar ar număra de două ori D2–D5. | arborele de decizie, §5 | `CODEBOOK.md` §5 | că e notată |
| 4 | Ce populații? | S1–S7: solicitanți de azil, decizii, cereri în curs, refugiați și beneficiari de protecție, protecție temporară, apatrizi; IDP nu se aplică României. | concepte IRRS/IROSS; cetățenia nu e folosită niciodată ca statut | `CODEBOOK.md` §1 | „listă EGRISS oficială” |
| 5 | Prin ce diferă de Data Production? | Production întreabă dacă o statistică există; Dissemination întreabă dacă una existentă e publicată utilizabil. | S3 e produsă (trimisă la Eurostat), dar nepublicată național, deci D1 penalizează diseminarea | `CODEBOOK.md` §5 | că în alte țări nu există nicio suprapunere |
| 6 | Și de Data Use? | Use întreabă dacă cifrele publicate informează deciziile; pilotăm asta separat, în bonus. | indicator la nivel de document; 3 din 4 documente de politici conțin afirmații statistice despre FDP | `5_EXTENSIE_BONUS.md` §1 | că folosirea a fost validată de oameni |
| 7 | Urmează definiția din Background paper? | Da: timely, accessible, documented, disaggregated, confidentiality-protected, fiecare legată de componente. | Background paper, p. 2 | `CODEBOOK.md` §4 | — |
| 8 | De ce România? | Țara pilot stabilită de sarcină; o gazdă importantă pentru persoanele cu protecție temporară din Ucraina. | seriile portalului UNHCR | `registru_surse.md` | — |
| 9 | Cât ar lua un sistem perfect? | 100; testat cu un sistem ipotetic. | 6 teste de scenariu, inclusiv „nimic național”, „doar PDF”, „definiție greșită” | `pages/audit.html` | — |
| 10 | E un scor mic rău pentru refugiați? | Nu direct; înseamnă că decidenții și publicul văd mai puțin. | — | justificarea | afirmații cauzale despre rezultate |

## B. Metoda și scorarea

| # | Întrebare | Răspuns scurt | Detaliu tehnic | Dovezi | Nu afirmăm |
|---|---|---|---|---|---|
| 11 | Cum e codată fiecare celulă? | v2.2, pe statistică: publicat (da/nu), format structurat, licență deschisă, întârziere și regularitate, fiecare defalcare și partea din populație pe care o acoperă publicarea; motivul și dovada arhivată sunt obligatorii. | fișa goală `analysis/v2/coding_sheet_v2_blank.csv`; v1 folosea nivelurile 0–3 pe statistică × canal (`recodare/`) | `CODEBOOK.md` §0, §2b | — |
| 12 | De ce pragurile 25/50/75? | Convenții, etichetate ca atare; necalibrate. | clasa C în tabelul pragurilor | `CODEBOOK.md` §3 | că sunt validate |
| 13 | De ce ponderi egale? | Nu există dovezi pentru ponderi inegale; ODIN și SPI folosesc tot medii neponderate. | v2.2: ponderi egale pe cei 3 indicatori; Dirichlet(1), interval 90% 31,3–67,6. Ponderile conduc cea mai mare parte a varianței (efectul total Sobol 0,81) | `CODEBOOK.md` §3, `AUDIT_METODOLOGIC_V2.md` §5 | că ponderile sunt optime |
| 14 | De ce era D3 plafonat la D1? | În v1 era (regula ODIN: deschiderea nu poate depăși acoperirea). Din v2 plafonul a dispărut: D3 se măsoară pe statistică, cu numitor fix, deci o statistică nepublicată dă deja 0, iar D3 nu poate depăși D1. | v2.2 D3 = 33,7, cu praguri de întârziere pe periodicitate (30 / 45 / 90 de zile); v1: D3 brut 100 → 66,7 | `CODEBOOK.md` §2b | — |
| 15 | Cât de incert e scorul? | v2.2: Monte Carlo 31,3–67,6, P(≥ 50) = 0,38; limitele pentru cele șase necunoscute (licența la S1 și S6, întârzierea la S2 și S6, acoperirea la S1 și S2) 42,1–55,4. Baseline v1: 39,7–58,8. | Python și motorul din browser coincid | `AUDIT_METODOLOGIC_V2.md` | o poziție precisă |
| 16 | Ce înseamnă „nepublicat” față de 0? | Nepublicat e un rezultat și ia 0. Ce nu am putut măsura e necunoscut: ia 0,5, cu limite. România are șase necunoscute (licența la S1 și S6, întârzierea la S2 și S6, acoperirea la S1 și S2): 42,1–55,4. | limitele v1 pentru eșecurile de acces erau 48,7–51,0 | `CODEBOOK.md` L1, `rezultate_v2.json` | că necunoscut = 0 e ideal |
| 17 | Care e rezultatul principal? | Domeniul foii lunare IGI e nedocumentat; s-a despărțit de Eurostat în iul.–aug. 2026. | H1: 20 din 22 de luni consecvente; McNemar p_Holm 3,0e-4 | `3_PILOTUL_ROMANIEI_ANALIZA_COMPLETA.md`, `pages/audit.html` | că IGI greșește sau că s-a schimbat definitiv |
| 18 | E H2 semnificativ? | Da, în ansamblu (F 25,8, p 1,7e-8); verificarea beta-binomială e mai slabă (P 0,13). | ambele raportate | `RAPORT_AUDIT_INTERN.md` | formularea „ieșiri” (retrasă) |
| 19 | Și H3b? | Nesemnificativ după Holm (p 0,077). | — | `RAPORT_AUDIT_INTERN.md` | că e confirmat |
| 20 | Cât din diferențe ține de compoziție? | Circa 78% (descompunerea Kitagawa). | — | `audit_v2.py`, secțiunea A | — |
| 21 | Care sunt intervențiile? | 18 propuneri ordonate, fiecare cu cine acționează. În v2.2 duc România 47,2 → 84,6 (primele 12) → 92,9 (14) → 100 (18). | calea completă 49,0, 52,8, 55,3, 62,8, 71,9, 71,9, 75,2, 77,1, 79,6, 81,4, 81,4, 84,6, 92,0, 92,9, 96,5, 98,1, 98,1, 100,0; baseline-ul v1 avea 14 propuneri, 49,8 → 100 | `rezultate_v2.json → interventii_RO_v2`, `AUDIT_METODOLOGIC_V2.md` §4 | costuri sau termene; o prognoză |
| 22 | De ce contează ultimele? | 13 (deciziile trimestrial, structurat, pe cetățenie) și 14 (totalurile de azil reconciliate) duc de la 84,6 la 92,9. 15–18 adaugă defalcări pe care Eurostat le primește în mare parte deja și reconciliază deciziile cu Eurostat, până la 100. | sexul și vârsta pentru stocul de protecție ar fi o tabulare nouă | `rezultate_v2.json` | că toate cele 18 sunt gratuite |
| 23 | V-ați auditat singuri? | Da: 34 de probleme înregistrate, afirmațiile prea tari retrase. | AUD-01…AUD-34 | `RAPORT_AUDIT_INTERN.md` | că auditul a fost extern |
| 24 | Și IROSS (EGRISS)? | Folosit pentru conceptele de calitate a surselor (§338–339, p. 108). | — | `CODEBOOK.md` §4 | — |
| 25 | Sunt componentele D independente? | Nu; corelațiile sunt de așteptat; evităm dubla numărare prin arborele de decizie. | — | `CODEBOOK.md` §5 | independență statistică |

## C. Date și inovare

| # | Întrebare | Răspuns scurt | Detaliu tehnic | Dovezi | Nu afirmăm |
|---|---|---|---|---|---|
| 26 | Sunt date sintetice? | Doar materiale de benchmark sau test, etichetate (experimentul de confidențialitate, tabelele sarcinii G, scenariile IncNav-X); niciun rezultat nu folosește date sintetice. | — | `RAPORT_AUDIT_INTERN.md` AUD-09 | — |
| 27 | Ce surse alternative? | Dashboard-ul UNHCR TPD, SEIS 2025, serii de portal pentru 6 țări, DGASPC, raportul Guvernului, ANOFM, MEC. | — | `pages/metodologie.html` | — |
| 28 | Ce aduce NLP? | Verifică coerența cifrelor în 116 documente (113 fără cele 3 documente ale echipei UNHCR). | numele redactate automat | `nlp.py` | extragere validată |
| 29 | Cât de bună e extragerea NLP? | Nevalidată încă; 0 din 113 propoziții eșantionate au fost extrase, ceea ce raportăm ca rezultat. | sarcinile A–D | `validare/` | cifre de acuratețe |
| 30 | E instantaneul reproductibil? | Da, 450 de fișiere cu SHA-256; privat din cauza PDF-urilor unor terți. | atașament de release | `RAPORT_REPRODUCTIBILITATE.md` | disponibilitate publică |
| 31 | Care e ruptura de serie? | Seria UNHCR „recorded” sare în iulie 2024 (80.654 → 162.180); 5 din 6 țări au salturi de o lună peste 20%. | — | `audit/input` | cauza rupturii |
| 32 | Ce a arătat SEIS 2025? | Site-urile oficiale sunt un canal de informare pentru 12%; Telegram pentru 67%. | — | `registru_surse.md` | reprezentativitate dincolo de anchetă |
| 33 | Câți vor să rămână? | Raportul de tranziție: 80.504 din 183.516 (44%) în România. | — | `registru_surse.md` | o prognoză |
| 34 | Folosiți lăcașurile de cult ca surse? | Nu: do no harm. | — | `CODEBOOK.md` | — |
| 35 | Ați contactat instituțiile? | Cererile sunt redactate; niciun răspuns așteptat înainte de predare. | planul de acțiune | `REGISTRU_RISCURI_PUNCTAJ.md` §3 | susținere instituțională |

## D. Protecție și etică

| # | Întrebare | Răspuns scurt | Detaliu tehnic | Dovezi | Nu afirmăm |
|---|---|---|---|---|---|
| 36 | Recompensați publicarea celulelor mici? | Scorul singur poate: în testul de manipulare, mai multe celule mici adaugă până la +5 (prin D4). De aceea protecția e un semnal separat, afișat lângă fiecare scor, iar suprimarea sau rotunjirea justificată nu e penalizată niciodată. | 81% din celulele nenule ale foii IGI de azil au 1–4 persoane (Wilson IC 67–90%) | `3_PILOTUL_ROMANIEI_ANALIZA_COMPLETA.md` | un risc de reidentificare demonstrat |
| 37 | Ce e experimentul confidențialitate–utilitate? | Un test sintetic al suprimării față de utilitate. | A4 | `RAPORT_AUDIT_INTERN.md` | rezultate pe date reale |
| 38 | Apar nume personale în rezultate? | Nu; redactare automată, o imagine reținută. | listă de termeni amprentată | `analysis/input/redactare_termeni_sha256.txt` | — |
| 39 | E penalizată suprimarea? | Nu: codul „protected” se numără complet când suprimarea urmează o regulă documentată. | L2 | `CODEBOOK.md` L2, `assets/js/team4-engine.js` | că România suprimă (nu suprimă) |
| 40 | Ați folosit AI? | Da, pentru asistență la codare și pentru a doua trecere; declarat. | — | `FINAL_REVIEW.md` | că a doua trecere a fost umană |

## E. Reproductibilitate și scalare

| # | Întrebare | Răspuns scurt | Detaliu tehnic | Dovezi | Nu afirmăm |
|---|---|---|---|---|---|
| 41 | Pot să-l rulez din nou? | Clonă, instantaneul adăugat, un script: exit 0 în circa 6 minute. | testat dintr-o clonă nouă | `RAPORT_REPRODUCTIBILITATE.md` | Linux testat |
| 42 | Teste? | 25/25 teste în browser; 13/13 verificări pe pagina de reproducere; 35/35 teste IncNav-X. | — | `pages/audit.html`, `pages/reproducere.html` | — |
| 43 | Altă țară? | Da: aceleași reguli dau Bulgariei 55,0 și Poloniei 74,1 în v2.2; România are 47,2 (baseline v1: 53,4, 76,5 și 49,8). | aceleași 6 statistici, 3 canale naționale, aceleași reguli; motoarele Python și din browser citesc aceleași coduri | `PILOT_INTERNATIONAL.md`, `pages/pilot.html` | că codările pilot sunt umane sau un clasament |
| 44 | De ce are nevoie o țară nouă? | Lista ei de surse, șablonul în 7 pași și doi codori; circa 2,5–4 ore pe țară pentru un codor. | șablonul | `GHID_TARA_NOUA.md` | un cost măsurat pentru un codor fără AI |
| 45 | Fiabilitatea între codori? | Doi membri ai echipei au codat orb. D1–D7: 71,4%, κ 0,65 (IÎ 95% 0,49–0,80); verificările pe statistică: 55,6%, κ 0,50; codurile Bulgariei și Poloniei: 56,0%, κ 0,49. Toate cele 82 de dezacorduri au fost adjudecate la sursă pe 8 dec. 2026. AC1 (0,68, 0,53, 0,51) e aproape de κ, deci dezacordul e real, nu un efect al categoriilor. Contează: doar cu codurile unui codor, România ar avea 55,8 (A) sau 49,2 (B), față de 47,2 adjudecat; rezultatul publicat se sprijină pe adjudecarea la sursă, iar pasul următor e un codor din afara echipei. | κ, κ ponderat, α, AC1, AC2, bootstrap pe document; scorul pe codor pe traseul publicat | `validare/rezultate/RAPORT_VALIDARE.md`, `calculeaza_validare.py`, `validare/scor_pe_codor.py`, auditul metodologic §9.1 | că acum codurile sunt sigure (șase coduri ale României rămân necunoscute) sau că categoria nu depinde de codor |
| 46 | E eșantionul blocat? | Da: seed 20261128, împărțiri pe document, amprente. | `cadru_esantionare.json` | `validare/date/` | — |

## F. Prezentare și impact

| # | Întrebare | Răspuns scurt | Detaliu tehnic | Dovezi | Nu afirmăm |
|---|---|---|---|---|---|
| 47 | O frază pentru un ministru? | Primele 12 propuneri duc România de la 47,2 la 84,6, mai ales prin publicarea și documentarea corectă a statisticilor deja produse. | calea v2.2; toate cele 18 ajung la 100 | `rezultate_v2.json → interventii_RO_v2` | că e gratuit |
| 48 | Care e primul pas? | Documentarea domeniului foii IGI și publicarea ei ca date deschise. | — | planul de acțiune | — |
| 49 | De ce ar adopta UNHCR asta? | E scurt, reproductibil și separă diseminarea de producție și de folosire. | — | fișa | că e adoptat |
| 50 | Care e cea mai mare slăbiciune? | Un singur codor uman până acum; am construit instrumentul care rezolvă asta. | R1 | `REGISTRU_RISCURI_PUNCTAJ.md` | — |
| 51 | Ce ar schimba cel mai mult scorul? | În v2.2, publicarea stocului de protecție temporară, declarat stoc (valoarea Shapley exactă +10,08), apoi cererile în curs (+8,80) și deciziile trimestriale structurate (+7,81). | simulat pe codurile reale ale României, nu un efect cauzal | `incnav_x/results/twin.json`, `pages/incnavx.html` | efecte cauzale; costuri reale |
| 52 | Cum se compară România? | În v2.2, Polonia (74,1) e peste România (47,2) în fiecare scenariu comun și peste Bulgaria (55,0) în 99,8% din ele. Bulgaria e înaintea României, dar nu sigur: România − Bulgaria = −7,5, interval 90% −17,6 până la 5,4. Față de Bulgaria, România e mai jos la coerență (D6 33,3 vs 91,7), dezagregare (D4 15,0 vs 36,3) și actualitate (D3 33,7 vs 45,1), la egalitate la disponibilitate (D1 75,0 vs 75,0) și mai sus la metadate și găsibilitate (D5 66,7 vs 58,3, D7 80 vs 60); față de Polonia, la fiecare componentă. | codările pilot asistate de AI, verificate orb de doi oameni (acord moderat) și adjudecate | `rezultate_v2.json → diferente_intre_tari`, `PILOT_INTERNATIONAL.md` §3b | un clasament; că două țări sunt un eșantion |

## G. Întrebări din recenzia din 29.11.2026

| # | Întrebare | Răspuns scurt | Dovezi | Unde | Nu afirmăm |
|---|---|---|---|---|---|
| 53 | Nu e H1 post-hoc? | Da. L-am formulat după ce ne-am uitat la date, deci îl raportăm ca test post-hoc în familia Holm; raportul IGI 2025 confirmă independent domeniul doar pentru ucraineni. | McNemar p_Holm 0,0003 | `3_PILOTUL_ROMANIEI_ANALIZA_COMPLETA.md` §8 | o confirmare preînregistrată |
| 54 | Nu e D3 umflat pentru că măsoară doar două serii (v1)? | Actualitatea a fost măsurată doar pentru S1 și S5. Pe statistică, D3* e 33,3–66,7, după cum se numără cele două serii necronometrate; plafonul folosit (66,7) e limita de sus, deci 49,8 e capătul optimist al intervalului 45,1–49,8. v2 măsoară D3 pe fiecare statistică. | tabelul D3* | `analysis/robustete/VARIANTE_RECENZENT.md` | că 49,8 e o limită de jos sau o estimare centrală |
| 55 | Ascunde D2 două lucruri? | Da: citibil de mașină (România 50) și complet (0). D2 e media lor; ca componente separate, scorul ar fi 46,7. | împărțirea D2 | idem | — |
| 56 | Sunt valorile D6 comparabile între țări? | Nu complet: acoperirea diferă (3 din 6 statistici verificate în România, 4 în Bulgaria și Polonia). Pe un benchmark comun cu 3 verificări, România și Bulgaria sunt la egalitate (50,4), dar doar din cauza verificării pentru apatrizi, care compară concepte diferite. Pe cele două verificări de azil ordinea se păstrează (54,0, 55,2, 79,3). | benchmark-ul D6 | idem | o ordonare precisă România–Bulgaria |
| 57 | E D7 înclinat spre un model cu institut de statistică? | Elementul „publică institutul de statistică” era. Fără el, D7 nu se schimbă pentru România și Bulgaria și crește pentru Polonia (75 → 80). În v2 elementul e eliminat. | D7 neutru | idem | — |
| 58 | De ce aceste ponderi? | v1: ponderi egale pe 7 componente, adică 2/7, 3/7 și 2/7 pentru indicatori; o alegere normativă. Cu media celor 3 indicatori, mediile geometrice și minimul, Polonia rămâne prima la orice regulă; România și Bulgaria își schimbă locul (România peste la media aritmetică, sub la celelalte trei), ceea ce confirmă că nu se pot ordona. | tabelul de agregare | idem | că ponderile sunt optime |
| 59 | E D4 corect la nivel de țară? | Matricea statistică × defalcare dă 18,3 (toate 6) sau 36,7 (doar structurate), față de 30 folosit. Arată și că tabelul 1.18 al recensământului dă apatrizii pe județe, deși codul nostru de țară spune localizare = nu; asta merge la verificarea umană. v2 calculează D4 pe statistică. | matricea D4 | idem | că D4 e final înainte de verificarea umană |
| 60 | Validează comparația cu SPI indicatorul? | Nu. Niciun pilon nu corelează clar, toate intervalele includ zero, deci nu arată nici validitate convergentă, nici discriminantă. | tabelul ρ | `3_PILOTUL_ROMANIEI_ANALIZA_COMPLETA.md` §9.4 | validare externă |
| 61 | Sunt măsurabili indicatorii bonus? | Trei factori din Background paper au acum formule, numitori și reguli de codare. Data Use: România 75% (strict 25%), ilustrativ. Data Production: sistemele administrative 33–67%, anchetele incomplete. Participation: necalculat, înregistrările necolectate. | formulele | `5_EXTENSIE_BONUS.md` §6 | valori măsurate pentru Participation |
| 62 | Au fost Bulgaria și Polonia verificate de o persoană? | Nu încă. Codurile sunt asistate de AI; sarcina P (50 de itemi cu dovezi arhivate) e pregătită pentru doi codori umani independenți. | sarcina P | `validare/`, `docs/echipa/HUMAN_TASKS_START_HERE.md` | că codurile pilot sunt validate |
| 63 | Măsoară validarea NLP recall-ul? | Sarcina A pornește de la propozițiile găsite de extractor, deci măsoară în principal precizia. Sarcina R (30 de pagini întregi eșantionate pe straturi de vocabular, independent de extractor, seed 20261130) le cere la doi codori să listeze fiecare afirmație statistică; recall-ul se calculează apoi față de extractor, ponderat cu probabilitatea de includere. | sarcina R | `validare/`, `pregateste_recall.py` | o cifră de recall înainte de codare |
| 64 | Format deschis, dar poate fi refolosit? | Verificăm licența separat (D2c): în România cele două seturi lunare IGI sunt CC-BY-4.0 pe data.gov.ro; licența tabelului de recensământ INS nu e verificată. În v2 licența face parte din D2. | câmpul de licență din catalog | `VARIANTE_RECENZENT.md` | că fiecare fișier național are licență deschisă |

## H. Întrebări despre metodologia v2 (30 nov. 2026) și v2.2 (1 dec. 2026)

| # | Întrebare | Răspuns scurt | Dovezi | Unde | Nu afirmăm |
|---|---|---|---|---|---|
| 65 | De ce ați schimbat metoda atât de târziu? | Un audit final a găsit un defect notat de până la trei ori (foaia doar pentru ucraineni în D2, D5 și D6), licența numărată ca metadată, actualitatea măsurată pe o singură serie, un cod D4 greșit la nivel de țară și ponderi care depindeau de numărul de componente. Fiecare corectură e conceptuală; alegerile au fost făcute înainte de a ne uita la rezultatele pe țări. v1 e păstrat ca baseline. | auditul §1–2 | `AUDIT_METODOLOGIC_V2.md` | că v2 e final înainte de verificarea umană |
| 66 | Nu e o statistică nepublicată penalizată de mai multe ori? | Da, intenționat, ca în ODIN. A nu publica înseamnă a eșua la fiecare proprietate. Numitorul alternativ (doar statisticile publicate) lasă o publicare nouă minimă să scadă scorul (pe date reale: Bulgaria 58,2 → 57,8). E o structură ierarhică (disponibilitate × acoperire × calitate), nu o a doua penalizare: defectele unei publicări existente sunt numărate fiecare într-o singură componentă (tabelul din audit §2.1). | testul de monotonie, demonstrația analitică P2 | idem, §2.1 și §3 | — |
| 67 | A scăzut scorul ca să pară riguros? | Alegerile au fost făcute înaintea rezultatelor; scorul a scăzut pentru că actualitatea a fost măsurată pe statistică (deciziile: 1 PDF în 8 trimestre cerute). Au scăzut și Bulgaria, și Polonia. | tabelul v1 vs v2 | idem, §4 | — |
| 68 | De ce nu MRR sau Recall@k pentru găsibilitate? | Am construit un protocol reproductibil (interogări și reguli de relevanță fixe, JSON brut arhivat, repetat): România MRR 0,50, Polonia 0,08, identic la repetare; API-ul portalului Bulgariei a răspuns 403. Rămâne un diagnostic, pentru că măsoară doar portalul (D7 trebuie să fie neutru instituțional), relevanța pe cuvinte cheie are nevoie de verificare umană, iar o țară nu poate fi măsurată. | `cautare_portaluri.json` | idem, §7 | că căutarea pe portal înseamnă găsibilitate |
| 69 | De ce a scăzut România din nou, de la 43,7 la 35,5 (iar apoi a urcat la 42,5, apoi la 45,8 după verificarea umană din 6 decembrie și la 47,2 după adjudecarea umană completă din 8–9 decembrie)? | Un test adversarial a arătat că fișiere perfecte care acoperă o mică parte din populație erau creditate ca disponibilitate completă. Foaia deschisă de azil a României acoperă 38,5% din solicitanți, iar foaia de protecție temporară numără permise, nu stocul. v2.2 creditează fiecare publicare pentru partea pe care o acoperă. Bulgaria și Polonia nu se schimbă, pentru că publicările lor structurate acoperă toată populația. | testul de acoperire (2% → 29,0) | idem, §2 și §4 | că 47,2 e final înainte de verificarea umană |
| 70 | E România sub Bulgaria? | Da, dar nu sigur: pe 20.000 de scenarii comune diferența e −7,5, cu interval 90% de la −17,6 la 5,4 (România e mai sus în 16% din scenarii). Polonia e peste ambele în fiecare scenariu. | diferențele pereche | idem, §4 | un clasament |
| 71 | Benchmark-ul vostru detectează ce ați proiectat. | Parțial adevărat. Setul de test independent folosește alte țări, seed-uri, niveluri de zgomot și tipuri de scenarii, cu regulile înghețate: F1 0,98–0,99. Cele 27% alarme false din setul de dezvoltare veneau din testarea multiplă pe 58 de luni; regula lunară corectată a fost aleasă doar pe setul de dezvoltare. | `benchmark_independent.json` | idem, §6 | performanța pe defecte reale nevăzute |
| 72 | E pragul 5 pentru celulele mici un standard? | Nu. E o convenție; agențiile folosesc 3, 5, 10, rotunjire sau zgomot. Semnalăm riscul contextual pe patru factori (celule mici, granularitate, combinații sensibile, diferențiere), în afara scorului. | H5 | idem, §2.5 | un prag universal |
| 73 | Și persoanele strămutate intern? | S7 se adaugă unde există IDP (numitor 7), iar scorul pe nucleul de 6 se raportează pentru comparabilitate. Nu se aplică României, Bulgariei sau Poloniei. | test de proprietate | idem, §2.4 | — |
| 74 | Ați folosit microdatele UNHCR, portalul operațional și tabloul SEIS? | Da, ca context, în afara scorului. Tabloul protecției temporare din portal dă permisele pe județe (date IGI), iar SEIS 2025 dă ocuparea, dizabilitatea și canalele de informare. Microdata Library listează 16 seturi de anchetă despre România (2022–2024), toate cu acces licențiat și niciunul de la o instituție publică română: și datele de anchetă stau în afara țării, ceea ce susține diagnosticul pe canale. | scorul numără doar publicările naționale, deci aceste surse nu îl pot crește sau scădea | `cod/registru_surse.md` (8 dec. 2026), `docs/incnav_data_dissemination_ro.md` | că am analizat microdatele: le-am listat, nu le-am cerut |

## Fișa rapidă (o pagină)

- **Scorul 47,2** (metodologia v2.2, media celor 3 indicatori, publicările ponderate cu acoperirea populației); interval 31,3–67,6; I1 77,5 · I2 39,6 · I3 24,4. Păstrate: v1 49,8, v2 45,7, v2.1 43,7.
- **Rezultatul principal:** domeniul foii lunare IGI e nedocumentat; s-a despărțit de Eurostat în iul.–aug. 2026 (temporar). Nu spunem niciodată „IGI greșește”.
- **Traseul (v2.2):** 47,2 → 84,6 (12 propuneri) → 92,9 (14) → 100 (18: mai multe defalcări, majoritatea deja la Eurostat; decizii reconciliate). Traseul v1: 49,8 → 100.
- **Diagnosticul:** canalele naționale 49 față de cele internaționale 66; limba 0 din 8.
- **Standarde:** concepte IRRS/IROSS, IROSS §338–339, plafonul ODIN (ODD 17.18.1).
- **Pilotul (v2.2):** Bulgaria 55,0, Polonia 74,1 (asistat de AI, verificat orb de doi oameni și adjudecat). Bulgaria e înaintea României, dar nu sigur (P = 0,16 ca România să fie mai sus).
- **Limite oneste:** doi codori umani orbi (κ 0,65 la D1–D7, 0,50 la verificările pe statistică, 0,49 la codurile pilot), cu toate cele 82 de dezacorduri adjudecate la sursă pe 8–9 dec. 2026; NLP nevalidat; pragurile sunt convenții.
- **Nu afirmăm niciodată:** listă EGRISS oficială; NLP validat; valori κ; susținere instituțională; rezultate sintetice prezentate drept rezultate.
