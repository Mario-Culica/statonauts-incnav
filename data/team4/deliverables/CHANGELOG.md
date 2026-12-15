# Changelog

## 2026-12-10 · PDF-ul pitch-ului readus
- `submission/Statonauts_Pitch.pdf` e din nou în folder (22 de slide-uri, cu slide-ul nou de limitări), lângă pitch-ul HTML dintr-un fișier.

## 2026-12-10 · Un singur pitch
- `submission/Statonauts_Pitch.pdf` scos: pitch-ul e cel de 10 minute (`deck/pitch-10min/`), trimis ca un singur fișier, `submission/Statonauts_Pitch_interactive.html`.

## 2026-12-10 · Limite concrete: accesul la surse, reproductibilitatea, cine ar trebui să adnoteze (niciun scor schimbat)
- Toate listele de limite au acum aceleași trei limite reale: (1) accesul la surse: IGI a răspuns HTTP 502, adresa oficială INS TEMPO nu a răspuns (valori citite manual pe portul 8077, de aici două coduri S6 necunoscute), opt surse de context au refuzat accesul automat; un acces eșuat nu e codat 0; (2) reproductibil, dar restrictiv: aceeași foaie dă mereu același scor, dar doar pentru un instantaneu codat manual; automatizarea pentru multe țări ar face codurile probabiliste, raportate cu rate de eroare; (3) adnotarea: ideal făcută sau verificată de specialiști UNHCR sau EGRISS.
- Actualizate: fișa (scurtată în alte locuri ca să rămână pe o pagină, la același corp), justificarea, raportul pilot de 3 pagini, analiza completă §12, ghidul de replicare §E, README, pagina Analiză, fișa, analiza și ghidul în română, slide-ul de limite din pitch (plăcuțe noi „502” și „1 sheet”), textul și ghidul de vorbire. PDF-urile și PDF-ul pitch-ului regenerate.

## 2026-12-10 · Limitele rescrise cu ce s-a întâmplat la colectare (niciun scor schimbat)
- Raportul pilot §5 și analiza completă §12: limită nouă, „Access to sources”. La colectare, site-ul IGI a dat HTTP 502 circa 15 minute (fișierele recuperate la reîncercare); adresa oficială INS TEMPO nu a răspuns (baza a mers doar pe portul 8077, valorile citite manual), de aceea licența și întârzierea S6 sunt necunoscute; opt surse de context au refuzat accesul automat (403, 502, 503 sau fără răspuns) și nu intră în scor.
- Celelalte limite sunt legate acum de cifrele României: ce necunoscute vin din ce sursă, de ce contează ponderile (77,5, 39,6, 24,4), cine a adjudecat și ce nu s-a reverificat, și că sursele se schimbă fără anunț (foaia IGI de azil a urmat totalul doar în iulie–august 2026). Raportul pilot rămâne la 3 pagini.

## 2026-12-10 · Consultarea profesorilor la alegerea statisticilor, menționată (niciun scor schimbat)
- Cele șase statistici și indicatorii au fost aleși în strânsă consultare cu cei doi profesori de la Universitatea din București care au adjudecat și codurile (Marian Necula, fost la INS, și Viorel Mihăilă). Menționat în fișă, justificare, raportul pilot de 3 pagini și analiza completă; recomandarea ca selecția să fie revizuită de un statistician EGRISS sau UNHCR rămâne. PDF-uri regenerate.

## 2026-12-10 · Prag de defalcare pentru „very high”; granițele D6 și dizabilității explicate (niciun scor schimbat)
- Media celor trei indicatori e compensatorie: totaluri deschise, la timp și documentate, fără defalcări, dădeau 83,3, „very high”. Pentru EGRISS defalcările sunt esențiale, deci „very high” cere acum și D4 ≥ 25; altfel banda e „high”. Pragul schimbă doar banda, niciodată scorul, și nu schimbă banda României (47,2, low), Bulgariei (55,0, high) sau Poloniei (74,1, high).
- Implementat în `score_coding_sheet_v2.py` și `assets/js/team4-sheet-scorer.js`, cu test nou; `profiluri_ancora.py` rerulat (profilul de 83,3 e acum „high”).
- Justificarea metodologică: D6 e o verificare de diseminare (cifra publicată acasă față de cea trimisă de același producător la Eurostat), nu de producție; dizabilitatea rămâne în D4 pentru că IRRS și IROSS o recomandă, iar limita e declarată.
- Fișa, ghidul de replicare, auditul metodologic §9.2, pagina de documentație și ghidul de vorbire actualizate; PDF-urile fișei și justificării regenerate (câte o pagină).

## 2026-12-10 · Corecturi după evaluarea de juriu (niciun scor schimbat)
- Raportul pilot (3 pagini): banda Bulgariei corectată la „high” (55,0 ≥ 50), cu precizarea că România și Bulgaria sunt în benzi diferite, dar nu se pot separa statistic (16% din scenarii); explicat de ce acoperirea S1 e „unknown” deși am măsurat 38,5% (48,4 cu estimările noastre); adjudecarea de către doi profesori UB numită; cele 2,5–4 ore sunt o primă codare, urmată de codarea oarbă a celei de-a doua persoane.
- Fișa: media e compensatorie, deci totaluri deschise și la timp, fără defalcări, ajung la „very high” (83,3); banda se raportează mereu cu D4.
- Replicare: `run_all.sh` se oprește cu mesaj clar pe Python 3.13+ și acceptă `PYBOOT=python3.12`; ghidul cere Python 3.9–3.12 pentru pipeline-ul complet și notează rularea asistată de AI pe Linux din 10.12.2026 (rezultate identice).
- Pitch: cifra Data Use spune „din cele 24 de afirmații găsite de regulă” și „limită inferioară”.
- `METHODOLOGY_AUDIT_V2.md` §4: fraza veche „None has yet been checked by two people” înlocuită.
- `submission/`: pitch-ul exportat ca `Statonauts_Pitch.pdf`; PDF-urile fișei, pilotului și replicării regenerate.

## 2026-12-09 · Pitch-ul de 10 minute e pitch-ul final
- `deck/pitch-10min/` e singurul pitch. Eliminate: deck-ul de 15 minute (`deck/pitch-scurt-final/`), deck-urile anterioare (`deck/en/`, `deck/ro/`, `deck/wow/`), notele lor de repetiție și de anexă IncNav-X și scripturile care le construiau (`build_deck.sh`, `deck_pdf.py`, `build_fig_h1.py`). README, pagina pentru juriu, ghidurile echipei, matricea de conformitate, documentele IncNav-X, generatorul de date, verificarea paginilor și testele de pe GitHub trimit acum la pitch-ul de 10 minute. Rămân în istoricul git.

## 2026-12-09 · După o evaluare externă: regula de codare scrisă, afirmații strânse, pagină de intrare pentru juriu (niciun scor schimbat)
- **Acoperirea, licența și data publicării** se codează din ce stabilește publicarea, pagina ei de metadate sau intrarea din catalog; estimarea noastră (fișierul de azil: 38,5% pe 22 de luni, 3,1% în 2025, doar ucraineni) e o constatare, nu un cod. Regula e scrisă acum în `CODEBOOK.md` §0, cu sensibilitatea ei: cu estimările noastre în loc, România are 48,4 (schimbări singure 46,8–49,2). Fișa, justificarea, pilotul, codebook-ul, ghidul de replicare, pagina laboratorului, asistentul și pagina de cifre aliniate la codurile adjudecate (acoperirea și licența S1, data publicării și regularitatea S2: necunoscute).
- **Definiția D1** corectată unde scria „statistici cu o publicare națională / 6”: D1 adună acoperirea publicării naționale (o publicare pentru toată populația contează 1, necunoscut 0,5), ceea ce dă 75,0.
- **Afirmațiile din pitch-ul de 10 minute și din ghiduri:** cei 44% dintre solicitanții din 2025 în grupuri de 1–4 sunt o estimare (interval 90% 39–48%); suprimarea celulelor sub 5 păstrează circa 99% din detaliu doar cu suprimare primară, iar suprimarea secundară e și ea necesară; 2,5–4 ore e prima codare a unei persoane, înainte de a doua codare oarbă și de adjudecare.
- **Ponderi:** fișa, justificarea și slide-ul 8 raportează, lângă rezultatul principal (orice ponderi: 31,3–67,6, 62% sub 50), rezultatul cu întrebările ponderate aproximativ egal (40,6–54,7, 72% sub 50). Fișa în română spunea „ridicat sau mai bine în 7%” (o valoare veche); e 38%.
- **Benzi:** profilurile-ancoră (`analysis/v2/profiluri_ancora.py`, auditul metodologic §9.2) arată ce separă fiecare bandă: rapoarte PDF târzii 37,5 (scăzut), rapoarte PDF la timp 72,2 (ridicat), totaluri deschise la timp 83,3 (foarte ridicat).
- **În afara UE:** `4_REPLICATION.md` §E arată, pe componente, ce se schimbă fără Eurostat (periodicitatea D3, referința UNHCR pentru D6) și spune că nu s-a făcut niciun pilot non-UE. PARIS21 (ODD 17.18.2–17.18.3) pus în justificare. Fișa: suprimarea secundară menționată; valabil 24 nov.–9 dec. 2026; „trei rulări din cinci”.
- **`JURY_START.md`**: o pagină cu cele cinci livrabile, cum se verifică scorul în două minute și unde e răspunsul la fiecare întrebare grea; legată din README. Întrebarea din README nu mai promite „cum trăiesc”.
- Pași noi pe GitHub: profilurile-ancoră reproduse; testul pentru cifre vechi prinde și vechiul P(≥ 50) = 0,07. Figura 1: spațiul lipsă după „Reproduce:” corectat.

## 2026-12-09 · Verificarea de coerență după adjudecare (niciun scor schimbat)
- Mai târziu în aceeași zi: slide-ul 8 din pitch-ul de 10 minute simplificat (patru bare: ponderile întrebărilor 80,9%, codurile nelămurite 12%, alegerea celor șase statistici 6,3%, cele patru reguli tehnice 0,9%; eticheta „chance of 50” care se suprapunea a fost mutată); matricele de scor (EN, RO, JSON) și ghidurile juriului nu mai spun că testul cu doi codori sau codarea pilot sunt în așteptare și trimit la pitch-ul de 10 minute.
- Pitch (10 min): punctele pe statistică de pe slide-ul cu coșul vin acum din codurile adjudecate (S1 8,1, S2 3,0; se adună la 47,2, înainte se adunau la 48,3); graficul Sobol folosește efectele totale actuale (ponderi 81%, coduri necunoscute 12%, alegerea statisticilor 6%, comparațiile Eurostat 0,6%, creditul parțial 0,3%; înainte: valorile din 30 noiembrie); cardurile S1 și S2 nu mai dau drept fapte acoperirea, licența și întârzierea pe care adjudecarea le-a lăsat necunoscute; cele trei capturi din aplicație (Laborator, Evaluează o țară, Raport) au fost refăcute și arată 47,2; data de pe slide-ul 3 e „verificat la sursă 24 nov.–9 dec. 2026”; `CUM_SA_VORBESTI.pdf` refăcut din Markdown.
- `Statonauts_IncNav_Data_Dissemination_complete_project_EN.pdf` refăcut (avea încă 45,8, 43,0, 68,3 din codarea asistată de AI); `JURY_HANDOUT_EN.pdf` și `3_FULL_ANALYSIS_EN.pdf` refăcute.
- Rânduri de stare învechite corectate (README, pagina de metodologie, laboratorul, subsolul raportului, JURY_DEFENCE, JURY_HANDOUT, CODEBOOK, 2b, INDICATOR_METADATA, FINAL_SCORING_MATRIX, JURY_GUIDE_SCORING_MAP, POINT_LOSS_REGISTER și versiunile românești): cele 82 de dezacorduri sunt adjudecate, codurile pilot și cele pe statistică sunt verificate de oameni.
- Calea de politici: propunerile 6 (link direct), 11 (pagini stabile) și 17 (apatrizi pe vârste) adaugă 0 puncte, pentru că există deja în codurile adjudecate; marcate ca atare în analiză și în auditul metodologic.
- Polonia e peste România în fiecare scenariu comun și peste Bulgaria în 99,8% (înainte: „în fiecare scenariu” pentru ambele).
- Aplicația de analiză (`analysis/app`): fraza v2.2 dădea România 42,5 (29,2–58,6); acum 47,2 (31,3–67,6). Deck-urile de 15 minute: canalul național „8 din 13”, nu 7. `tests/team4.test.cjs` citește foaia adjudecată (pica pe cea asistată de AI). Registrul de proveniență actualizat.
- Mai târziu în aceeași zi, trei verificări de robustețe: (1) scorul cu codurile fiecărui codor în parte, pe traseul publicat (`validare/scor_pe_codor.py`): România 55,8 (A) și 49,2 (B) față de 47,2 adjudecat, Bulgaria 47,7 și 49,1 față de 55,0, Polonia 67,5 și 57,9 față de 74,1; codorul poate schimba categoria pentru România și Bulgaria (auditul metodologic §9.1); (2) AC1 Gwet raportat lângă κ: 0,68, 0,53, 0,51 pentru sarcinile E, V, P; (3) Monte Carlo cu ponderi mai apropiate de egalitate (Dirichlet α = 2, 5, 10, `ponderi_in_jurul_egalitatii` în `rezultate_v2.json`): România sub 50 în 63%, 68%, 72% din scenarii (61% cu α = 1). Rezultatele principale nu se schimbă. Verificări noi pe GitHub: nicio cifră depășită prezentată drept actuală (`tests/test_cifre_vechi.py`), fișierul de date al pitch-ului e regenerat din rezultate (creditele pe statistică și valorile Sobol nu mai sunt scrise de mână în deck-uri), iar scorurile pe codor sunt reproduse.

## 2026-12-09 · Scorurile pe codurile adjudecate de oameni: România 47,2, Bulgaria 55,0, Polonia 74,1
- Al treilea membru al echipei a adjudecat la sursă toate cele 82 de dezacorduri dintre cei doi codori orbi (12 la sarcina E, 48 la V, 22 la P), pe 8 decembrie 2026. Foaia adjudecată e `analysis/v2/coding_sheet_v2_RO_BG_PL_human_adjudicated.csv`; foaia anterioară, asistată de AI, rămâne alături pentru comparație. Deciziile adjudecatorului sunt păstrate ca atare.
- 9 decembrie: regula ferestrei de referință, folosită peste tot în metodă (ultima publicare din fereastră), a fost aplicată la trei itemi ai României la care adjudecarea nu o folosise. Fiecare schimbare e notată în foaie. Itemii Bulgariei și Poloniei au fost verificați cu aceeași regulă și nu au avut nevoie de schimbări (recensământul din 2021 e ultima publicare de recensământ).
- Rezultate (`analysis/v2/rezultate_v2.json`): România 47,2 „scăzut” (I1 77,5, I2 39,6, I3 24,4; D1 75,0, D2 18,8, D3 33,7, D4 15,0, D5 66,7, D6 33,3, D7 80,0), interval 90% 31,3–67,6, P(≥ 50) = 0,38, limitele pentru cele șase coduri necunoscute 42,1–55,4; Bulgaria 55,0 „ridicat” (44,0–65,2, P = 0,78); Polonia 74,1 „ridicat” (56,6–87,6, P = 0,99). Ordinea Polonia, Bulgaria, România la orice agregare; România − Bulgaria −7,5 (interval 90% −17,6 până la 5,4, deci nu sigur). Sobol: pentru România, ponderile 0,81, codurile necunoscute 0,12, alegerea statisticilor 0,06; pentru Bulgaria domină codurile necunoscute (0,74).
- Cele șase coduri necunoscute ale României: licența S1 și S6, întârzierea S2 și S6, acoperirea S1 și S2. Adjudecarea a lăsat necunoscute acoperirea și licența S1, deși proiectul măsurase o acoperire de 38,5% (doar solicitanții ucraineni) și licența CC-BY-4.0 pe data.gov.ro; codurile umane au fost păstrate așa cum au fost adjudecate.
- Schimbări în motor (Python, JavaScript, scorer-ul foii; rezultate identice): „unknown” e acceptat la acoperire, licență și celelalte câmpuri numerice și ia 0,5, cu limitele 0 și 1. Calea de politici reverificată: 47,2 → 84,6 după 12 propuneri → 92,9 după 14 → 100 după 18; trei intervenții rezolvă acum și licența S1, acoperirea S2 și cetățenia S5.
- IncNav-X rulat din nou pe codurile adjudecate: U 6,4 / 11,2 / 30,9, SII 62,4 / 54,0 / 47,5, blocajul dominant e actualitatea. Benchmark-urile și verificarea retrospectivă a observatorului nu au fost rulate din nou (instantaneul brut și scikit-learn nu sunt disponibile aici).
- Actualizate: paginile aplicației, asistentul, traducerile (RO, UA), toate livrabilele (EN, RO), ghidurile juriului, deck-urile de pitch și notele de vorbire, README, demo-ul offline IncNav-X, aplicația de analiză și registrul de proveniență.

## 2026-12-08 · Adnotatorul B a terminat; acordul dintre doi oameni e măsurat
- Adnotatorul B a blocat sarcinile E (42), V (108), P (50) și M (6). Răspunsurile ambilor adnotatori sunt acum în git (`validare/adnotari/A.json`, `B.json`).
- Acordul om–om (`validare/rezultate/RAPORT_VALIDARE.md`): E 71,4%, κ 0,647 (IÎ 95% 0,49–0,80, substanțial); V 55,6%, κ 0,495; P 56,0%, κ 0,487 (moderat). Dezacorduri: 12 (E), 48 (V), 22 (P), toate de adjudecat de al treilea membru. Sarcina M are un singur adnotator.
- Actualizate textele care spuneau că acordul „urmează să fie calculat” sau că fiabilitatea între codori „nu e stabilită”: pagina principală, metodologia, evaluarea, ghidul juriului din aplicație, asistentul, README, fișele, analizele complete, apărarea în fața juriului, ghidul și matricea de scor, justificarea extinsă, pilotul internațional, codebook-ul, validarea rămasă și ghidurile de pitch.
- Niciun scor nu s-a schimbat: scorurile se recalculează doar din codurile adjudecate. Scorurile din raportul automat de validare folosesc motorul vechi și nu se raportează.

## 2026-12-08 · Portalul UNHCR, tabloul SEIS și Microdata Library ca surse de context
- Trei linkuri UNHCR trimise de organizatori apar acum oriunde sunt listate sursele: pagina României din portalul operațional, tabloul SEIS 2025 și UNHCR Microdata Library. Primele două erau deja folosite; Microdata Library e nou.
- Microdata Library are 16 seturi de anchetă despre refugiații din România (5 doar pentru România, 11 regionale; 2022–2024), toate cu acces licențiat, niciunul de la o instituție publică română (`cod/registru_surse.md`). O frază nouă în diagnosticul pe canale: și datele de anchetă despre România stau în afara țării.
- Actualizate: fișa dimensiunii (EN, RO), fișele extinse, analiza completă (EN, RO), ghidurile de replicare (EN, RO), apărarea în fața juriului (întrebarea 54; în RO 74), metadatele indicatorilor, matricea de conformitate (EN, RO), ghidul juriului (EN, RO), extensia bonus (Data Production; EN, RO), `docs/incnav_data_dissemination_*.md`, `SURSE.md`, `metodologie.html`, `explorator.html`, `juriu.html`, un răspuns nou al asistentului despre microdate (`assistant.js`), întrebările probabile din ghidurile pitch-ului, o verificare umană de 10 minute în `HUMAN_TASKS_START_HERE*.md`; cartea proiectului reconstruită; amprentele actualizate în `data/provenance.json`.
- Niciun scor nu s-a schimbat: scorul numără doar publicările naționale.

## 2026-12-06 · Verificarea umană a codurilor D1–D7 (sarcina E): România 42,5 → 45,8
- Un membru al echipei a recodat orb cei 42 de itemi D1–D7 pentru România în laboratorul de validare umană; codurile asistate de AI au rămas ascunse până la blocarea tuturor răspunsurilor. Acord 30/42 = 71,4%, κ Cohen 0,633 (IÎ 95% 0,46–0,79).
- Cele 12 diferențe au fost verificate la sursă: codul asistat de AI corect 9, omul 1, niciunul 1, la limită 1. Acuratețe față de codurile adjudecate: AI 39/42 (92,9%), omul 31/42 (73,8%).
- **Corectură:** pagina IGI „Statistici” trimite la seturile sale („Date deschise” → data.gov.ro). D7 50 → 70, I1 66,7 → 76,7, **România 42,5 → 45,8** (tot „scăzut”). Intervenția 6 (linkuri directe) există deja și aduce 0.
- **Verificare automată nouă a legăturilor** (`validare/verificare_automata_D7.py`): România și Bulgaria confirmă fișa; Polonia: niciun link direct, doar submeniuri — semnalat pentru o decizie umană, neaplicat.
- Scorul v1 (49,8) rămâne înghețat ca metodă istorică.

## 2026-12-05 · Pagina Methodology: cum am ales indicatorii
- Secțiune nouă pe `metodologie.html` („How we chose the indicators”): definiția diseminării din Background paper, cuvânt cu cuvânt, legată de componente și de cei trei indicatori; de ce există D5 și D6; de unde vin cele șase statistici (EGRISS IRRS, IROSS); ce aduce fiecare cadru; cele cinci alternative respinse, cu motivul fiecăreia. Fiecare afirmație vine din `2_METHODOLOGICAL_RATIONALE.md`. Ghidul aplicației din carte o menționează.

## 2026-12-04 · Tasta / deschide doar asistentul
- Pe paginile cu asistent, / deschidea și asistentul, și căutarea rapidă. Acum / deschide acolo asistentul, iar căutarea doar pe paginile fără asistent; Ctrl K (⌘K) deschide căutarea peste tot (`palette.js`). Lista de scurtături (`product.js`, EN/RO/UA) și ghidul aplicației din carte spun asta.

## 2026-12-04 · Cartea proiectului: turul ghidat al aplicației
- `APP_GUIDE_EN.md` nou, cu 30 de capturi de ecran (`deliverables/app_guide/`, făcute pe 4.12.2026, în engleză): funcțiile comune tuturor paginilor (limbi, căutare rapidă, scurtături, ajutoare de citire, asistentul) și fiecare pagină a aplicației, în ordinea meniului, cu ce face. Este partea 5 a cărții proiectului (180 de pagini).
- `data/provenance.json`: amprentele SHA-256 ale `1_DIMENSION_CARD.md`, `3_FULL_ANALYSIS_EN.md` și `4_REPLICATION.md` actualizate după schimbarea canalului (49, decalaj 17); pagina de reproducere trece din nou 4 din 4 verificări.

## 2026-12-04 · Cartea proiectului: doar documentele finale
- `Statonauts_IncNav_Data_Dissemination_complete_project_EN.pdf` e refăcută fără pitch, notele de prezentare IncNav-X, jurnalul de modificări, registrul de riscuri de punctaj și cele două ghiduri pentru sarcinile umane: 159 de pagini în 8 părți (erau 234). Lista părților e în `scripts/book/build_book.py`. Documentele în engleză au fost verificate cu instrumentele de igienă a textului: niciun caracter Unicode ascuns, densitate de stil AI scăzută în toate 23, deci niciun text nu a fost rescris; PDF-ul nu are metadate AI sau C2PA.

## 2026-12-04 · Fișa Data Use în același format ca fișa dimensiunii
- `DATA_USE_CARD.pdf` este acum generat din `DATA_USE_CARD.md` cu pagina de tipărire folosită pentru `1_DIMENSION_CARD.pdf` (o pagină A4, aceeași tipografie și același stil de tabel). Textul și cifrele nu se schimbă; verificate cu `analysis/statistica/U1_U4_data_use.json`. Varianta grafică anterioară se poate obține în continuare din `data_use_card.html`.

## 2026-12-04 · Diagnosticul de canal: S4 numărat ca publicare națională (48 → 49, decalaj 18 → 17)
- Exploratorul codifica încă stocul persoanelor cu protecție (S4) ca nepublicat. După verificarea surselor, e acum o publicare text: comunicatul IGI din 17.07.2026 (nota 1, neprelucrabil, metadate 3 din 4 verificări: populația, data de referință, data publicării, fără licență; ocazional; întârziere 10 zile), în `explorer.js` și `cod/codare_echipa_RO_2026.csv`. Comunicatul e doar în română, iar cifra nu apare pe site-ul IGI în engleză (verificat 04.12.2026).
- Recalculat cu motorul exploratorului: canalul național **49** (C1 62, C2 50, C3 54, C4 32; era 48), cel internațional 66 (neschimbat), decalaj **17** puncte (era 18). Sensibilitate: național 25–52 (era 25–50; „accent pe acces” dă acum 52, „ridicat”), decalaj 15–41 (era 17–41). Statistici publicate național: 8 din 13 (erau 7), deci diagnosticul de limbă e 0 din 8 (era 0 din 7). Scorul dimensiunii nu se schimbă (42,5): îl număra deja pe S4.
- Actualizat în `analysis/v2/diagnostic_channel_RO.json` și peste tot unde apar cifrele: site-ul (acasă, Laborator, metodologie, pagina pentru juriu, pagina UA, asistent, descărcări, generatorul de raport, traduceri), pitch-ul (slide-ul și graficul de canal, 8 din 13, 50 față de 100) și cele două capturi din explorator, prezentările mai vechi, livrabilele în EN și RO (PDF-uri refăcute) și documentele. Notele istorice (întâlnirile cu mentorul, videoclipul turului, intrările vechi din jurnal, „de la 43 la 48”) au rămas neschimbate.

## 2026-12-04 · Capturile din pitch și tabelul din Laborator aduse la zi
- 8 dintre capturile aplicației din pitch (`deck/wow/img/`: explorator, studioul de scenarii, evaluează o țară ×2, Laborator ×2, generatorul de raport ×2) erau din 3 decembrie, dinainte de verificarea surselor, și arătau România la 35,5. Au fost refăcute din aplicația actuală (42,5, I1 66,7 · I2 36,8 · I3 23,9); studioul de scenarii arată acum traseul propunerilor 42,5 → 87,0 (2027) → 100,0.
- Tabelul „Statistic by statistic” din Laborator (`laborator.html`) dădea încă S4 ca „none (sent to Eurostat)”. Acum dă comunicatul IGI din 17.07.2026 (4.634 de beneficiari la 7 iulie 2026, ca text; no · no; full; 10 zile · 1 din 2 ani; fără defalcări), ca în `coduri_v2.json`.

## 2026-12-04 · Verificarea proiectului: cheia U02 și cartea proiectului
- Cheia testului cu utilizatori, sarcina U02 (stocul de protecție internațională la sfârșitul lui 2025): răspunsul „informația nu este disponibilă” rămâne, dar dovada spunea încă că S4 nu e publicat național. Acum spune că verificarea surselor din 03.12.2026 n-a găsit nicio cifră națională pentru sfârșitul lui 2025 și că singura cifră națională din fereastră e comunicatul IGI din 17.07.2026 (4.634 la 7 iulie 2026). Modificat în `incnav_x/retrieval.py`, `results/retrieval.json`, itemul Q-U02 din laborator, `incnavx.html` și `incnavx_offline.html`. Pentru Q nu existau răspunsuri.
- `Statonauts_IncNav_Data_Dissemination_complete_project_EN.pdf` a fost construit înainte de verificarea surselor și dă încă România 35,5 și S4 nepublicat. Acum începe cu o pagină „depășit” cu cifrele actuale și trimiterea la cele patru livrabile; restul paginilor e neschimbat.

## 2026-12-04 · Data Use pe documente noi (sarcina U, pregătită, necodată)
- Regula Data Use a fost reglată pe strategiile naționale și documentele AMIF. Pentru un test în afara eșantionului am arhivat 6 documente publice noi (note de fundamentare pentru planul privind persoanele strămutate din Ucraina și rapoarte ale Avocatului Poporului; `data/team4/_evidenta/data_use_nou/`, cu SHA-256 în `manifest.csv`; DU03 exclus ca altă versiune a DU02). `analysis/validare/pregateste_data_use_nou.py` extrage toate frazele cu un termen de populație-țintă și o cifră (84, toate se codează) și ascunde decizia regulii până la blocarea sarcinii (`validare/date/cadru_esantionare_U.json` îngheață setul). În laborator: sarcina U; `calculeaza_validare.py` raportează acordul între codori și precizia/recall-ul regulii. Regula marchează 7 fraze ca statistice, 0 atribuite; până la codarea umană nu se raportează niciun rezultat.

## 2026-12-04 · Chestionarul de ponderi (pregătit, fără răspunsuri încă)
- Ponderile indicatorilor determină circa 87% din incertitudine și sunt o convenție a echipei. `validare/ponderi.html` cere unui respondent să împartă 100 de puncte între I1, I2 și I3 (ordine aleatoare, fără valorile vreunei țări, fără date personale; membrii echipei separați). `analysis/v2/ponderi_elicitate.py` raportează ponderile medii și mediane cu intervale bootstrap, acordul (Kendall's W), scorurile României, Bulgariei și Poloniei cu ponderile primite și P(scor ≥ 50) când variază doar ponderile. Sub 5 respondenți din afara echipei, rezultatul e marcat „pilot”. Testat doar pe date sintetice; nu s-au strâns răspunsuri, deci nu se raportează niciun rezultat.

## 2026-12-04 · Pitch-ul corectat; pilotul și ghidul de replicare în română rescrise
- **Pitch-ul** (`deck/wow`, `deck/wow-short`) spunea încă 4 din 6 statistici publicate și că stocul de protecție (S4) nu ajunge niciodată la public. Acum 5 din 6; S4 apare ca o cifră în comunicatul IGI din 17.07.2026; S6 e descris din INS TEMPO (POP105B). Creditele pe statistici din slide-ul „șase statistici” se potrivesc acum cu codebook-ul, deci punctele se adună la 42,5 (8,0 + 4,3 + 0,0 + 4,9 + 2,8 + 7,6 + 14,8). Notele vorbitorului actualizate în ambele prezentări.
- **Pilotul și ghidul de replicare în română** (`ro/3_PILOTUL_ROMANIEI_ANALIZA_COMPLETA.md`, `ro/4_GHID_REPLICARE.md`) sunt acum traducerile rapoartelor rescrise în engleză; tabelele v1 pe care le mai aveau au dispărut (v1 rămâne documentat în `AUDIT_METODOLOGIC_V2.md`). Trimiterile la secțiuni din apărarea în fața juriului au fost actualizate. Pagina de tipărire afișează și documentele din `ro/`.

## 2026-12-04 · Documentele de sprijin: S4 e publicat
- Codebook-ul (tabelul de intrări și exemplul din arborele de decizie), apărarea în fața juriului, registrul de riscuri, matricea de conformitate și descrierea IncNav-X spuneau încă că S4 e „produs, trimis la Eurostat, nepublicat național”. S4 e publicat, ca o singură cifră (4.634 de beneficiari) în comunicatul IGI din 17.07.2026; doar S3 e produsă, dar nepublicată. Corectat în engleză și în română. Scorurile nu se schimbă (D1 = 83,3 număra deja 5 din 6).

## 2026-12-04 · Livrabilele 1–4 rescrise pentru cititori
- **Pilotul României** (19 pagini) e acum un raport continuu: introducere, cum se citește, metoda pas cu pas (statisticile evaluate, dovezile, codarea, scorul, incertitudinea), ce publică România, rezultatele cu calculul complet D1–D7, disponibilitatea datelor, fezabilitatea, constatările, recomandările, limitele și un glosar. **Ghidul de replicare** (8 pagini): reproducerea României cu verificări, unsprezece pași pentru o țară nouă cu durate și exemple din România, actualizarea datelor, testele statistice, limitele și un glosar. Fișa dimensiunii și justificarea explică fiecare abreviere pe loc.
- Cifrele, căile de fișiere și declarațiile despre folosirea AI nu se schimbă; singura referință scoasă e rândul S4 învechit (`migr_resvalid`), deja corectat mai sus. Stil de tipărire: tabele în stil booktabs (trei linii subțiri), rapoartele lungi la 11 pt, cu margini mai largi și numere de pagină.

## 2026-12-04 · Livrabilele 1–4 ca PDF
- Toate cele patru livrabile sunt acum PDF-uri: fișa și justificarea, câte o pagină fiecare, pilotul României (8 pagini) și ghidul de replicare (4 pagini). Stilul de tipărire (`print.html`) e simplu: text negru, fără linia colorată de sub titlu și fără linii sau fundal în tabele. Textul nu se schimbă.

## 2026-12-04 · Pilotul României: cifre rămase dinaintea verificării surselor
- S4 (stocul de protecție internațională) e publicat, ca o singură cifră într-un comunicat IGI (17.07.2026), deci sunt 5 din 6 statistici publicate național, nu 4. Corectat în analiza completă EN, în pilotul RO (§0b) și în aplicație. „Produse, dar nepublicate” rămâne doar S3.
- În analiza completă EN: alegerea statisticilor explică 9% din varianță (indicele Sobol total 0,089), nu 7%; licența neverificată e cea a S6 în INS TEMPO, nu a tabelului de recensământ; întârzierea S6 e necunoscută. Scorurile nu se schimbă.

## 2026-12-03 · Verificare completă: cifre vechi rămase în documentele în română
- **Analiza completă (RO).** Nota de început și secțiunea „Scorurile actualizate” dădeau încă 49,8 (I2 45,2, I3 48,4) și intervalul 39,7–58,8. Acum: 42,5 (I1 66,7 · I2 36,8 · I3 23,9), interval 29,2–58,6, P(≥ 50) = 0,21, limite 40,6–44,3. „46 de afirmații AMIF, 3 cu sursă” nu se putea reproduce; a fost înlocuit cu valoarea regulii corectate (Programul AMIF: 8 afirmații, 1 cu sursă). Linkul spre figura N5 RO, retrasă pentru că are nume de persoane, a fost înlocuit cu o notă.
- **Analiza statistică (RO), H7.** Rândul din tabel și secțiunea H7 descriau încă simularea Dirichlet veche (P = 0,51); acum sunt traducerea versiunii în engleză (Sobol, ponderile ~87%, alegerea statisticilor ~9%). A fost adăugată și nota de metodologie din versiunea în engleză.
- **Alte.** Documentul complet vechi din `docs/` (RO) are acum aceeași notă de document istoric ca varianta EN; pagina pentru juriu nu îl mai prezintă ca document curent; `recodare/README.md` trimite la fișele curente; ghidul de replicare RO dă și limitele necunoscutelor.

## 2026-12-03 · Indicatorii verificați după criteriile UNHCR *Building indicators* (scorurile nu se schimbă)
- **Afirmații învechite corectate.** După verificarea surselor, România are două coduri necunoscute, licența și întârzierea S6 în INS TEMPO, cu limitele 40,6–44,3. În circa douăzeci de locuri scria încă „o singură necunoscută, licența recensământului”, iar în șase apăreau limitele vechi 35,1–36,0, inclusiv pe un slide din pitch-ul complet. Rândul S6 din analiza completă, din codebook și din pagina laboratorului numește acum INS TEMPO (POP105B), nu recensământul. Datele de valabilitate: 24 nov.–3 dec. 2026.
- **Lista necunoscutelor completată.** `metodologie_v2.py` listează acum și sloturile D6 pe care nu le-am verificat: Bulgaria și Polonia au câte unul (S5 2024). Limitele îl includeau deja; se schimbă doar lista, nu scorurile, intervalele sau limitele.
- **Formularul de recodare.** O statistică publicată, dar fără dată confirmată, apare acum cu „lag unknown”, nu cu „no release in the window”.
- **Fișa de metadate.** `INDICATOR_METADATA.md` spune că media compensează (un singur defect grav lasă 83,3–85,2 pe țările sintetice) și trimite la agregările cu compensare limitată; datele și sursele S6 actualizate.
- **Data Production (§6.2).** Recensământul 2021 e codat 1 pentru apatrizi, pentru că „Apatrid” e o categorie a întrebării despre cetățenie, cum recomandă IROSS; rămâne 0,5 pentru refugiați.

## 2026-12-03 · Data Use: U+, U2 și U3 corectați
- **De ce.** O verificare de mână a celor 24 de afirmații statistice, făcută după criteriile din sesiunea UNHCR *Building indicators* (asistată de AI), a găsit două erori. Regula rata „Conform EUROSTAT, în 2020 în RO au fost înregistrate 6155 cereri azil” din Programul AMIF. Vechiul „INS 2, Eurostat 0” număra cuvinte oriunde în document: INS apare în Strategia 2026–2030 doar în liste de instituții, iar numărarea sensibilă la majuscule rata „EUROSTAT”.
- **Valori corectate.** U+ 25% → **50%** (2 din 4); U2 12,5% → **16,7%** (4 din 24: IGI 3, Eurostat 1); U3 8,3% → **4,2%** (1 din 24: Eurostat 1, INS 0). U, U1 și U4 nu se schimbă. „Niciuna nu citează Eurostat” era greșit și a fost scos peste tot.
- **Regula.** `analysis/data_use_rules.py` acceptă și „conform/potrivit” urmat de un producător numit; pe eșantionul de 50 de propoziții rezultatul e același (50 din 50), iar comparația H6 dintre strategii nu se schimbă. `pipeline.py` numără acum citările din afirmații (`eurostat_in_statements`, `ins_in_statements`) și mențiunile fără a ține cont de majuscule; `out/results.json` a fost corectat de mână, pentru că pipeline-ul are nevoie de PDF-urile sursă. Ieșirile tipărite din notebook sunt dinainte de corecție; o notă sub ele dă cifra corectă.
- **Actualizate:** fișa Data Use (markdown, HTML, PDF, LaTeX), `5_BONUS_EXTENSION.md`, `ro/5_EXTENSIE_BONUS.md`, pagina de analiză, laboratorul, aplicația, textul notebook-ului, codebook-urile, analizele complete și raționamentul extins.

## 2026-12-03 · Data Use: U1 și U4 calculați
- **U1 fundamentarea statistică = 3,8** afirmații statistice la 10.000 de cuvinte (24 de afirmații în 63.395 de cuvinte; 0,5, 7,6, 4,6 și 0 pe documente). Afirmațiile sunt aceleași 24 găsite de `analysis/data_use_rules.py`.
- **U4 legătura cu monitorizarea = 26,7%** (4 din 15): din cei 15 indicatori de rezultat ai Programului AMIF, toți cu țintă pentru 2029, 4 numesc o sursă de date (SIMS 3, Eurostat 1). E acoperit doar Programul AMIF: planul de acțiune 2021–2024 nu are câmp pentru țintă sau sursa datelor, iar planul 2026–2030 (Anexa 2) nu e încă colectat. Codarea e asistată de AI; verificarea umană e în așteptare.
- Dovezi: `analysis/statistica/U1_U4_data_use.json`, `analysis/statistica/U4_AMIF_indicatori_rezultat.csv`. Actualizate: `5_BONUS_EXTENSION.md`, `ro/5_EXTENSIE_BONUS.md`, fișa Data Use (markdown, HTML, PDF, LaTeX). Scorul Data Dissemination nu se schimbă.

## 2026-12-03 · Verificarea surselor: două coduri corectate, România 35,5 → 42,5
- **Ce s-a verificat.** Un audit al foii de codare față de surse, asistat de AI (nu e orb; 24 de rânduri, acord 75%, kappa 0,543; recodarea umană e planificată), a lăsat 6 dezacorduri. Pe fiecare l-am verificat noi pe sursa oficială. Două au fost confirmate și aplicate; patru au fost respinse (proxy-uri sau fără efect asupra scorului).
- **S4 (stocul de protecție internațională), România: acum publicat.** Comunicatul IGI din 17.07.2026 dă 4.634 de beneficiari de protecție internațională cu drept de ședere valabil la 7 iulie 2026. Codat ca text, fără tabel, fără defalcări, fără licență deschisă, anual, întârziere 10 zile, regularitate 0,5.
- **S6 (apatrizi), România: structurat, în INS TEMPO.** Matricea POP105B (populația rezidentă pe cetățenii) are categoria „Apatrid”: 296 (2024), 293 (2025), serie anuală 2014–2025 actualizată pe 19.10.2026, citită prin API-ul TEMPO. Codat structurat, sex, vârstă și localizare da; licența și întârzierea rămân necunoscute (pagina TEMPO nu are dată de publicare și nici licență), regularitate 0,5.
- **Rezultat.** România 42,5 (era 35,5): I1 66,7, I2 36,8, I3 23,9; D1 83,3, D3 33,3, D4 14,4. Interval 90%: 29,2–58,6; P(≥ 50) = 0,21; limite 40,6–44,3. România − Bulgaria −0,5 (−11,1 până la 11,0): practic la egalitate, nu le ordonăm. Polonia − România 25,9 (17,0 până la 36,9). Ordinea PL > BG > RO rămâne la orice regulă de agregare. Calea intervențiilor 42,5 → 87,0 (12 propuneri) → 93,4 (14) → 100 (18). Bulgaria (43,0) și Polonia (68,3) nu se schimbă.
- **Constatări corectate.** „INS nu publică cifra apatrizilor în TEMPO” era greșit: căutarea pe numele tabelelor nu vede o categorie din interiorul unui tabel. Neconcordanța rămâne (61 la recensământul 2021, 296 în TEMPO, 316 la UNHCR, fără o notă care să explice diferența). „S3 și S4 produse, dar nepublicate” devine doar S3.
- **Totul regenerat** din foaia corectată: `analysis/v2/rezultate_v2.json`, `coduri_v2.json`, rezultatele IncNav-X, aplicația, pagina de analiză, prezentările, ieșirile notebook-ului, fișierele de referință pentru validare; documentele și paginile actualizate acolo unde dau rezultatul curent. Intrările mai vechi de mai jos păstrează cifrele de la data lor.

## 2026-12-02, 20:30 · Pierderea de informație și confidențialitatea (pagină și analiză noi)
- **Pagină nouă `informatie.html`** (meniu: Method → Information loss and privacy), citită din `analysis/informatie/rezultate_informatie.json`, calculat de `analysis/informatie/informatie.py` din două fișiere Eurostat descărcate pe 2 dec. 2026 (`migr_asyappctzm`, România, solicitanți pentru prima dată, cetățenie × sex × vârstă × lună, 2022-01 – 2026-10; SHA-256 în fișierul de rezultate).
- **A · invizibilitatea statistică, în biți.** Informația se socotește produsă doar unde o dovadă independentă arată că tabelul complet există (România îl trimite la Eurostat conform Reg. 862/2007). Din 7,91 biți per solicitant din 2025, 2,0% ajung în publicarea națională, 1,0% sunt ușor de găsit și 1,0% sunt lizibili automat.
- **B · pierderea de informație pe forme de publicare** (1 − divergența KL, raportat la a nu ști nimic), pe 200 de tabele plauzibile nerotunjite simulate: tabele pe o singură dimensiune 88,9%, rotunjire la 5 70,9%, la 10 26,0%, primele 10 cetățenii 87,5%. Întârzierea, prin informație mutuală: o cifră cu 3 luni întârziere păstrează 54,6% față de una cu o lună. Suprimarea celulelor mici e socotită protecție, nu lipsă.
- **C · frontiera confidențialitate–utilitate** pe 72 de politici: suprimarea celulelor sub 5 păstrează 99,0% din informație fără nicio celulă publicată de 1–4 persoane; rotunjirea la 5 (practica Eurostat) păstrează 70,9% pentru aceeași protecție. Doar suprimare primară.
- **D și E** trimit la ce face deja aplicația: observatorul și verificările adversariale; studioul de scenarii, comparatorul și propunerile.
- Teste: `tests/test_informatie.py` (19 verificări), adăugat în CI.

## 2026-12-01 (ultima actualizare) · Documentele de metodă aduse la v2.2; versiunile în engleză
- **Documentele care descriu metoda curentă sunt acum pe v2.2**, în engleză și în română. Toate valorile vin din `analysis/v2/rezultate_v2.json`, `analysis/v2/coduri_v2.json` și `analysis/incnav_x/results/` (`twin.json`, `international.json`). Nicio cifră nouă nu a fost calculată.
  - `1b_DIMENSION_CARD_EXTENDED.md` / `ro/1b_FISA_DIMENSIUNII_EXTINSA.md` și `2b_METHODOLOGICAL_RATIONALE_EXTENDED.md` / `ro/2b_JUSTIFICARE_METODOLOGICA_EXTINSA.md`: rescrise pe v2.2 (regula de acoperire, pragurile 30/45/90, regula S7, media celor 3 indicatori); v1, v2 și v2.1 rămân într-un paragraf de istoric; eticheta „rezultat istoric (v1)” scoasă.
  - `CODEBOOK.md` / `ro/CODEBOOK.md`: §2 etichetat baseline v1; §2b nou, exemplul lucrat v2.2 pe România, componentă cu componentă (35,5).
  - `PILOT_INTERNATIONAL.md` (EN și RO): §3b nou, tabelul v2.2 D1–D7 și I1–I3 pentru RO, BG, PL; tabelul v1 rămâne baseline.
  - `JURY_DEFENCE.md` / `ro/APARAREA_IN_FATA_JURIULUI.md`, secțiunile A–F: răspunsurile cu scoruri trecute pe v2.2; intervențiile (#21, #22, #47) pe calea v2.2 35,5 → 86,3 (12) → 92,7 (14) → 100 (18); #51 cu valorile Shapley v2.2 din `twin.json`; #52 cu diferențele pereche.
  - `FINAL_SCORING_MATRIX.md` / `ro/MATRICEA_CONFORMITATE_SCOR.md` și `POINT_LOSS_REGISTER.md` / `ro/REGISTRU_RISCURI_PUNCTAJ.md`: afirmațiile despre scorul curent trecute pe v2.2.
  - `3_FULL_ANALYSIS_EN.md` / `ro/3_PILOTUL_ROMANIEI_ANALIZA_COMPLETA.md`: §1, §6b-bis și §6c etichetate v1; calea v2.2 și valorile Shapley v2.2 adăugate în §6c.
- **Versiuni noi în engleză** (originalele în română rămân neschimbate): `INCNAVX_EN.md`, `INCNAVX_RESEARCH_EN.md`, `3b_STATISTICAL_ANALYSIS_EN.md`, `analysis/robustete/ROBUSTNESS_VARIANTS_EN.md`, `HUMAN_TASKS_START_HERE_EN.md`, `START_HERE_HUMAN_VALIDATION_EN.md`, `CHANGELOG_EN.md`, `analysis/incnav_x/API_EN.md`.
- **Neschimbate (înregistrări istorice):** `TEST_EXECUTION_REPORT.md`, `AUDIT_REPORT.md` și versiunile lor în română, `VARIANTE_RECENZENT.md`. Nicio adnotare din `validare/adnotari/` nu a fost atinsă.

## 2026-12-01 (după-amiaza) · IncNav-X, a doua versiune: golurile din promptul inițial, de la 1 la 21
- **Teoria:**
  - spațiul sarcinilor are acum perioada (seria în timp), geografia, nivelul de competențe tehnice, profilul „student” și cerința de confidențialitate;
  - am adăugat reprezentarea multistare (unde se blochează sarcinile) și harta formală module ↔ etape ↔ D1–D7.
- **Knowledge Graph:**
  - câmpurile noi: data publicării, metodologia, versiunea;
  - relațiile noi: equivalentTo, derivedFrom, revisedBy, hasPopulation;
  - regulile noi: R7 (neconcordanță temporală), R10 (revizii sau conflicte), R11 (echivalență);
  - cifrele UNHCR intră din registrul observatorului: cererile în curs diferă cu −34% până la +18% față de Eurostat, iar IGI nu le publică;
  - validarea e separată pe componente (extragere, concepte, comparabilitate, neconcordanțe).
- **Invisibility:** perioada; harta pe populații; comparația cu v2.1 (Spearman −0,80); sensibilitate și stabilitate; utilitatea agregatelor alternative, măsurată pe datele Eurostat.
- **Adversarial:**
  - controlul negativ N6;
  - benchmarkul cu trei seturi (dezvoltare RO, validare BG, test PL) cu IC Wilson, rata ratărilor, întârziere și localizare;
  - **abaterea de procedură e declarată**, iar prima rulare e păstrată;
  - demonstrații pentru U și SII; teste de compensabilitate, cazuri extreme și stabilitate.
- **Retrieval:** timpul până la interpretarea corectă, descărcarea, reproducerea, distribuțiile, efectul de învățare, barierele; câmpuri noi în User Testing Lab.
- **Digital Twin:**
  - sistemul instituțional (fluxuri, blocaje), construit din KG;
  - pârghiile P21–P26, inclusiv P26, fișiere citibile automat, din vulnerabilitatea A08;
  - Shapley prin permutări, cu aproximarea verificată pe cazul exact (diferență 0);
  - constrângeri de capacitate și timp, cost de oportunitate, scenarii noi, distribuții;
  - tabele pentru Bulgaria și Polonia.
- **Observatory:**
  - conectori SDMX, site IGI, PDF, XLSX (foi și antete), INS și verificarea linkurilor;
  - configurare și execuție incrementală, jurnal;
  - perioade lipsă și revizii;
  - EWMA, BOCPD, Isolation Forest în walk-forward;
  - instantanee și reproducerea la o dată istorică;
  - bucla după intervenție (`verify_plan`), demonstrată sintetic.
- **Internațional:** screening non-UE (Ucraina, Serbia, Moldova) cu UNHCR și căutare în limba națională, arhivată.
- **Laborator:** sarcinile X (21), Z (18), M (6); pagina, tabelul și linkul pentru K; exerciții noi; Gwet AC2.
- **Aplicație:** evaluare pe țară, benchmark și internațional, simulator pe trei țări cu scenariile A și B, blocaje și dependențe, mod de prezentare; verificarea de accesibilitate, cu două etichete reparate; demonstrația offline `incnavx_offline.html`.
- **Cod:** `API.md` generat automat, `requirements.txt` cu versiuni fixate, `INCNAV_RAW` pentru datele brute, testul end-to-end pe o copie curată, sensibilitatea pentru modulele noi.
- **Documente:** `INCNAVX.md` rescris (faze cu criterii de acceptare, grila pe subcriterii, registrul limitărilor, 12 evaluatori); `INCNAVX_RESEARCH.md` cu surse verificate; `deck/INCNAVX_PITCH.md` (versiunea scurtă, demonstrațiile, întrebări dificile).
- **Teste:** 35 din 35 (IncNav-X), 17 din 17 (proprietăți v2.2).

## 2026-12-01 (dimineața) · IncNav-X: prototipul celor șase module (extensie; scorul principal rămâne v2.2, 35,5)
- **Cod nou** în `data/team4/analysis/incnav_x/`, cu un nucleu comun (`core.py`): scorul vine din funcțiile din `metodologie_v2.py`, încărcate, nu copiate. Modulele, cu rezultatele principale:
  - **Knowledge Graph:** 276 de afirmații reale, 1.430 de relații, 26 de alerte; JSON-LD (PROV-O, SKOS, DCAT) și SHACL. Tipul problemei e corect în 24 din 24 de cazuri (comparația numerică: 1 din 24), pe setul de dezvoltare; 0 alarme false pe Bulgaria și Polonia.
  - **Invisibility Index:** 10 tipuri, măști pentru aplicabilitate, confidențialitate și necunoscut. SII: RO 76,3%, BG 74,0%, PL 55,3%. Persoane neacoperite unde există un numitor: 61,5% din cererile de azil; 100% din stocul de protecție temporară.
  - **Adversarial Audit:** 15 atacuri și 5 controale negative, pe starea reală și pe o stare intermediară. v2.2 rezistă; v2.1 și baseline-urile cad. Vulnerabilități documentate: parsabilitatea (D2), schimbarea temporară de definiție, publicarea excesivă.
  - **User Retrieval:** 14 sarcini cu cheie de răspuns din dovezi; evaluarea automată a căutării (RO MRR 0,50, nDCG@10 0,83); User Testing Lab (`validare/utilizatori.html`). Fără participanți încă.
  - **Digital Twin** (simulator de scenarii): enumerarea exactă a 2^18 planuri, Shapley exact, interacțiuni Banzhaf, dependențe, Pareto, șocuri, costuri ipotetice. La același buget, planul optim după acces dă U 47,4 față de 13,9 pentru planul optim după scor.
  - **Observatory:** conectori CKAN, Eurostat și UNHCR, cu registru temporal. Walk-forward: regula de apartenență vede schimbarea foii CA în luna publicării, fără alarme false; z robust și CUSUM eșuează.
- **Corecturi găsite pe parcurs** (și documentate):
  - schimbarea de acoperire a foii CA e temporară (iul.–aug. 2026), nu permanentă;
  - prima formă a SII se satura;
  - criteriul adversarial era degenerat pe U ≈ 0;
  - U nu recalcula actualitatea;
  - atacurile sintetice nu se numără ca detecții în ablație.
- **Integrare** (`integrate.py`): 12 din 12 probleme reale detectate, față de 7 din 12 pentru v2.2 singur; ablațiile „elimină unul” și „adaugă unul”.
- **Validare umană:**
  - sarcini noi în laborator: K (35), I (30), O (3), Q (14), cu exerciții separate;
  - `calculeaza_validare.py` calculează acordul pentru ele;
  - pașii sunt în `START_HERE_HUMAN_VALIDATION.md`.
- **Teste:** `tests/test_incnavx.py`, 23 din 23.
- **Aplicație:** `incnavx.html`, cu 10 secțiuni și legătura în navigare; slide de anexă în deck (EN, RO), care nu schimbă timpul pitch-ului.
- **Documente:** `INCNAVX.md` (teoria, formulele, rezultatele, validarea pe niveluri, grila, limitele, evaluatorii simulați) și `INCNAVX_RESEARCH.md` (literatura, originalitatea, ipotezele, articolul).

## 2026-12-01 (noaptea) · Metodologia v2.2: acoperirea populației, praguri pe periodicitate, IDP, validare independentă
- **Acoperirea publicării.** O publicare structurată primește credit doar pentru partea din populația statisticii pe care o acoperă. O publicare completă separată (de exemplu un comunicat PDF) se creditează pe proprietățile ei: credit = max(acoperire × calitate, calitatea publicării complete).
  - România: foaia CA acoperă 38,5% din cereri (1.122 din 2.915), iar foaia PT numără permise emise, nu stocul (acoperire 0).
  - Scenariul adversarial care a găsit problema: fișiere perfecte pentru 2% din populație ieșeau „ridicat” în v2.1. În v2.2 dau 29,0.
- **Praguri de întârziere pe periodicitate:** 30/45/90 de zile pentru date lunare, trimestriale și anuale. Pentru țările din afara UE se folosește periodicitatea din programul statistic național, altfel anual.
- **S7 (persoane strămutate intern):** se adaugă doar unde există IDP; numitorul devine 7, iar scorul pe nucleul de 6 se raportează separat.
- **Rezultate v2.2:** România 35,5 (19,2–51,4; P(≥ 50) = 0,07), Bulgaria 43,0, Polonia 68,3 (neschimbate). Calea: 86,3 după 12 propuneri, 92,7 după 14, 100 după 18. v1, v2 și v2.1 rămân documentate (`METHODOLOGY_AUDIT_V2_1_arhiva.md`).
- **Diferențe între țări pe scenarii comune:** Polonia peste ambele (P = 1,00); România − Bulgaria −7,5 (−14,8 până la 3,0), deci nu le ordonăm.
- **D6 descompus:** publicat, comparabil semantic, verificat, coerență numerică. Regula ierarhică e explicată în audit §2.1; niciun defect nu intră în două componente.
- **Benchmark independent** (`benchmark_independent.py`): Bulgaria și Polonia, 3 semințe, 3 niveluri de zgomot, scenarii noi, reguli înghețate.
  - Alarmele false de 27% veneau din testarea multiplă pe 58 de luni, nu din lunile mici.
  - Regula lunară v2.2 a fost aleasă pe setul de dezvoltare. Pe setul de test: F1 0,98–0,99, alarme false 0–0,05.
- **Protocol de căutare pe portaluri** (`cautare_portaluri.py`, diagnostic, nu intră în scor):
  - RO MRR 0,50, PL 0,08, rezultate identice la repetare, JSON brut arhivat;
  - BG nu poate fi măsurată (403).
- **Demonstrații analitice** ale proprietăților, cu contraexemple. Testele de proprietăți: 17 din 17 trec.
- **Confidențialitate:** semnal de risc contextual cu 4 factori; pragul 5 e o convenție, nu un standard universal.
- **Laborator:**
  - butonul și tasta N „Următorul necompletat”;
  - itemii rămași și minutele estimate în bara de progres.
- **Ghidul pentru juriu §5:** evaluare adversarială pe fiecare subcriteriu oficial (motiv, dovadă, remediu), fără a declara vreo categorie la maximum.

## 2026-12-01 (seara) · Simulatorul pe v2.1, cu 18 propuneri
- **Simulatorul și asistentul** calculează acum cu motorul v2.1. Intervențiile se aplică mereu în aceeași ordine. Python și aplicația rotunjesc la fel (jumătatea în sus).
- **Patru propuneri noi** acoperă golurile rămase după cele 14:
  - toate tabelele pe sex și pe clasele de vârstă Eurostat;
  - cererile în curs și stocurile de protecție pe cetățenie;
  - apatrizii pe vârstă;
  - deciziile reconciliate cu Eurostat pe 2024 și 2025.

  Pentru S2, S3 și S5, datele există deja la Eurostat, pe cetățenie, sex și vârstă. Stocul de protecție (S4, `migr_resvalid`) nu are sex și vârstă, deci ar fi o tabulare nouă. Vârsta apatrizilor nu e în extrasul nostru.
- **Calea:** 85,8 după 12 propuneri, 92,7 după 14, 100 după 18.

## 2026-12-01 · Metodologia v2.1, testele de proprietăți, sensibilitatea globală, benchmark-ul
- **D6 pe 6 locuri fixe** (S1, S2, S5 × 2024, 2025).
  - Nepublicat sau necomparabil = 0; neverificat de noi = necunoscut.
  - Duplicatele se numără o dată.
  - Înainte, o țară cu puține verificări putea fi avantajată. România: D6 50,0 → 33,3.
- **Necunoscut = 0,5** (mijlocul intervalului), nu media elementelor măsurate. Testul de proprietăți a găsit 39 de încălcări ale monotoniei în 600 de țări de test cu regula veche.
- **Rezultate v2.1:** România 43,7 (32,4–54,1; P(≥ 50) = 0,18), Bulgaria 43,0, Polonia 68,3. Calea de politici: 85,8 după 12 propuneri și 92,7 după 14. v1 și v2 rămân documentate.
- **Fișiere noi:**
  - `tests/test_v2_proprietati.py`: 12 din 12 teste trec;
  - `analysis/v2/benchmark_injectii.py`: probleme injectate în seriile Eurostat reale, cu cazuri grele, zgomot, controale negative și varianta fără referință externă;
  - sensibilitatea globală Sobol și agregările cu compensare limitată, în `metodologie_v2.py`;
  - taxonomia stărilor (produs dar nepublicat, neprodus etc.) și diagnosticele D1/D2, cu testul pe fișierele reale.
- **Laboratorul:**
  - pe fiecare item: criteriul evaluat, pasajul cu pagina, explicația fiecărei variante;
  - exerciții Eurostat cu răspunsul arătat imediat (sarcina V).
- **`calculeaza_validare.py`:**
  - matrici de confuzie, P/R/F1 pe clase, precizia Wilson a fiecărui eșantion;
  - scorul v2 recalculat pe fiecare adnotator: „necunoscut” rămâne necunoscut, nu ia codul AI.
- **Documente:** `METHODOLOGY_AUDIT_V2.md` rescris: matricea de corespondență, contribuțiile originale, munca rămasă pe tipuri A–D, registrul riscurilor, autoevaluarea pe categorii și simulările adversariale (marcate ca simulări).
- **Nicio adnotare** nu a fost completată de AI; profilurile de test au fost șterse, iar `A.json` a rămas neatins.

## 2026-11-30 (seara) · Auditul metodologic final: metodologia v2 devine principală
- **Regula nouă: un defect, o componentă.**
  - D2 = format + licență; completitudinea iese din D2.
  - D3 și D4 se măsoară pe fiecare statistică. D3 folosește periodicitatea legală Eurostat, iar plafonul D3 ≤ D1 dispare.
  - D5 notează existența și corectitudinea; licența trece la D2.
  - D6 = nucleu comparabil (S1, S2, S5, 2024–2025, același concept); auditul cu 13 verificări rămâne diagnostic.
  - D7 e neutru instituțional.
  - Scorul = media celor 3 indicatori.
- **Numitorul rămâne 6** (ca la ODIN), pentru monotonie. Varianta pe statisticile publicate poate scădea scorul când se publică ceva nou (52,9 → 51,2).
- **Rezultate v2:** România 45,7 (33,2–55,3; P(≥ 50) = 0,30), Bulgaria 44,0, Polonia 69,8. v1 (49,8; 53,4; 76,5) rămâne baseline peste tot.
  - Calea de politici v2: 86,7 după 12 propuneri, 93,1 după 14.
- **Verificări din dovezile arhivate:**
  - Evaluarea IGI 2024: PDF din 15.04.2025, decizii doar pe tip;
  - site-ul IGI: „Copyright © DGCTI”, fără licență deschisă;
  - analiza IGI 2025: fără cereri de azil pe cetățenii;
  - tabelul 1.18 din recensământ: apatrizii pe județe.
- **Nu am adoptat:**
  - MRR și Recall@k, pentru că nu există o măsurare reproductibilă;
  - accesibilitatea efectivă în scor; rămâne diagnostic.
- **Fișiere noi:**
  - `analysis/v2/metodologie_v2.py`, `coduri_v2.json`, `rezultate_v2.json`;
  - `team4-engine-v2.js`;
  - `METHODOLOGY_AUDIT_V2.md`, cu verificarea pe grila oficială;
  - sarcina V în laborator (96 de itemi, `pregateste_v2.py`).
- **Ce cere un om:** sarcina V (codurile v2), licențele INS și GUS, actualitatea S4 și S5 în Polonia. Nicio validare nu e completată.

## 2026-11-30 · Recenzia, runda a doua
- D6: verificarea apatrizilor (recensământ vs UNHCR) compară concepte diferite; raportăm și reperul doar pe cele două verificări de azil (RO 75, BG 100, PL 100; scoruri 54,0 · 55,2 · 79,3; aceeași ordine). Egalitatea RO–BG de pe reperul cu 3 verificări vine doar din verificarea apatrizilor.
- D3: scorul principal e scris explicit drept capătul optimist al intervalului 45,1–49,8.
- SPI: au fost scoase toate afirmațiile categorice „capacitatea generală nu prezice diseminarea” (fișa extinsă, justificare, analiză, documentele complete RO și EN, pagina Metodologie).
- NLP: sarcina nouă R în laborator (30 de pagini întregi, alese pe straturi de vocabular, independent de extractor, sămânța 20261130); recall-ul se calculează în `calculeaza_validare.py`. Nicio pagină nu e încă adnotată.
- D2: verificarea licenței (D2c). România: S1 și S5 au CC-BY-4.0 pe data.gov.ro (din catalogul CKAN), S6 (tabelul INS) neverificat; Bulgaria și Polonia doar la nivel de țară.
- Șters un raport de validare rămas de la un test cu adnotatori de probă (`validare/rezultate/`, nu era urcat).

## 2026-11-29 (noapte) · Răspunsul la recenzia STATON_2
- **Validarea umană (itemii 1–3):** sarcina nouă P în laborator (verificarea Bulgariei și Poloniei, 50 de itemi, dovezi arhivate servite local, codul AI arătat doar după blocare); referințele E completate pentru D4, D5, D7; un pasaj din A care se suprapunea cu validarea NLP anterioară a fost scos, iar regula de excludere a intrat în `pregateste_validare.py`; volumul „esențial” (E + P + A) e implicit; `calculeaza_validare.py` raportează om vs codarea AI pe țări. Ghidul `HUMAN_TASKS_START_HERE.md` împarte lucrul rămas în automat, adnotarea mea, al doilea om și dovezi externe. Nicio adnotare nu a fost completată de AI.
- **Robustețe (itemii 4–9):** `analysis/robustete/variante_recenzent.py` → D3* pe statistică (33,3–66,7; scor 45,1–49,8), D2 împărțit (50 / 0), D6 cu acoperire și reper comun, D7 neutru instituțional, cinci reguli de agregare (aceeași ordine PL > BG > RO), matricea D4 statistică × defalcare. Scorul principal rămâne 49,8. Constatare trimisă la verificarea umană: tabelul 1.18 din recensământ dă apatrizii pe județe.
- **Neconcordanțe (itemii 10–11):** p_Holm 0,0003 peste tot; H1 marcat post-hoc (aplicație, analiză, notebook); praguri fixe egale, nu cuartile; schimbarea D3 separată de gruparea în 3 indicatori; Python 3.12.10; formulări limitate la sezonalitate, la avertismentul despre rotunjire și la sex/vârstă; comparația SPI nu mai e prezentată ca validitate discriminantă; universul diagnosticului de limbă explicat (7 din 13); recomandările separă producția nouă (doar dizabilitatea) de diseminarea datelor existente; o singură limită superioară Monte Carlo în titluri, 58,8. Versiunile anterioare rămân în istoricul auditului.
- **Bonus (itemul 12):** formulele pentru trei factori din Background paper (Data Use, Data Production, Participation), cu numitor, eligibilitate, exemple de codare și aplicare doar unde avem dovezi.
- **Juriu (itemii 14–15):** matricea de conformitate are secțiunea „Changes after the review”; apărarea are 10 întrebări noi (53–62).

## 2026-11-29 (seara) · Straturile de interoperabilitate și fluxurile de date
- Metodologie, secțiunea „Datele sunt produse pentru Eurostat”: diagnosticul pe straturi T · S · O · L (ipoteza din cursul S. Fierăscu, 27.11.2026, era T · L; dovezile din România arată S · O) și harta interactivă a celor 16 fluxuri de date documentate (3 structurate spre Eurostat și UNHCR; 6 spre publicul din România, din care 3 incomplete; 1 intern nepublicat).
- Propuneri: coloana „Strat · aliat posibil” (Grupul național de lucru pe date, taxonomie comună de tip CIVITAS, Living Lab cu organizațiile conduse de refugiați), formulată ca propunere, nu ca angajament.

## 2026-11-29 (prânz) · Sursele: toate publice
- Cele 3 documente UNHCR din corpusul NLP (planul GBV, fișa RLO/CBO, Building Bridges) sunt publice pe data.unhcr.org (99537, 124993, 119560); descărcate și comparate: SHA-256 identic cu copiile primite. Nicio cifră nu se schimbă. Linkuri: `analysis/input/documente_unhcr_publice.csv`; descărcare automată: `analysis/input/descarca_documente_unhcr.py`.
- Tabelul testelor din aplicație aliniat cu auditul (H2 exploratoriu, H4 limita ±24, H5 descriptiv); graficul H4 refăcut cu limita deterministă (`H4_limita_determinista.png`).

## 2026-11-29 · Pilotul în documente, limitele L1 și L2
- Fișa și justificarea (1 pagină fiecare, PDF-uri refăcute) pomenesc pilotul: Bulgaria 53,4, Polonia 76,5 (preliminar). Text scurtat ca să rămână pe o pagină; amprente actualizate în `data/provenance.json`.
- Slide-ul „Orice țară, orice an” (RO și EN): cardul cu pilotul. Pagina pentru juriu și subsolul paginilor: legături spre pilot și spre laboratorul de validare.
- L1: limite pentru elementele inaccesibile temporar (România 48,7–51,0; scorul rămâne 49,8). L2: codul „protected” în motor (nu schimbă România). `audit.html` 25/25.

## 2026-11-28 (seara) · Pilot internațional și figura H1
- Pilot pe Bulgaria și Polonia cu codebook-ul neschimbat (`analysis/pilot/pilot_tari.json`, `pilot.html`, `PILOT_INTERNATIONAL.md`): 53,4 și 76,5 (România 49,8). Codare **asistată de AI, preliminară**, de verificat de un om. 57 de fișiere oficiale descărcate, cu SHA-256 în `manifest_dovezi.csv`; referințele Eurostat și UNHCR în `analysis/pilot/input/`.
- Șablon pentru o țară nouă: `ONBOARDING_NEW_COUNTRY.md`.
- `audit.html`: 2 teste noi pentru pilot (23/23).
- Slide-ul „trust” (RO și EN): tabelul cu 3 luni înlocuit cu graficul celor 22 de luni IGI vs Eurostat (total și ucraineni), generat de `scripts/build_fig_h1.py`. Notele vorbitorului spun acum „iulie și august 2026”.
- Matricea de punctaj, registrul, întrebările juriului și README actualizate.

## 2026-11-28 (după-amiază) · Etapa finală: validare umană și apărare
- Human Validation Lab (`validare/`, `run_annotation.sh`, `HUMAN_TASKS_START_HERE.md`): sarcinile A–G, doi adnotatori orbi, răspunsuri blocate, adjudecare, salvare locală; eșantion blocat (sămânța 20261128, împărțire pe documente).
- `calculeaza_validare.py`: kappa Cohen (și ponderat), alpha Krippendorff, AC1 Gwet, bootstrap pe documente; verificat cu scikit-learn.
- `audit.html`: 6 sisteme ipotetice (21/21 teste).
- Documente noi: `CODEBOOK.md`, `FINAL_SCORING_MATRIX.md` (+ JSON), `JURY_DEFENCE.md` (52 de întrebări), `POINT_LOSS_REGISTER.md` (cu recenzii adversariale simulate și plan instituțional), `REPRODUCIBILITY_REPORT.md`.
- Rezultatele nu s-au schimbat: scorul rămâne 49,8.

## 2026-11-28 (noapte) · A doua inspecție a linkurilor UNHCR
- Aceeași serie „recorded” pentru BG, CZ, HU, PL, SK (audit A12): salturi > 20% într-o lună în 5 din 6 țări.
- Extrase cu sursă, pagină și SHA-256: „Transitioning from temporary protection” (România: 80.504 din 183.516 ar rămâne, 44%, scenariu) și „Lives on hold #7” (România: 46% / 29% / 9% / 17%). Folosite în propunerea 2, metodologie, documente, registru și asistent (întrebare nouă despre intenții).
- Seria portalului UNHCR „Refugees from Ukraine recorded in Romania” (JSON) arhivată și comparată cu Eurostat (audit A11): ruptură nesemnalată în iulie 2024 (AUD-34).
- Tabloul SEIS 2025 (România) citit pagină cu pagină: ocupare, dizabilitate (Washington Group), educația copiilor, canale de informare (Telegram 67%, site-uri oficiale 12%).
- Adăugate în registrul de surse, metodologie, propunerea 8, documentele RO/EN și asistent (întrebare nouă despre SEIS).

## 2026-11-28 (seara) · Simulatorul ajunge la 100
- Două intervenții noi în motor (doar publicare): 13. deciziile în primă instanță ca date deschise (închide D2: 83,3 → 100); 14. reconcilierea totalurilor anuale de azil cu Eurostat (închide D6: 96,2 → 100). Toate cele 14 dau 100; primele 12 rămân 97,1.
- Fazele planului (varianta A, pașii de publicare în faza 1): 49,8 → 88,8 → 97,1 → 100. Propunerea 2 (+16,7, cu deciziile) și propunerea 3 (+11,8, cu reconcilierea).
- Simulatorul din Laborator arată ce componentă mai lipsește până la 100 și ce intervenții o ating.
- Actualizate: politici, asistent, juriu, README, prezentarea RO/EN, documentele RO/EN, fișa (1, 1b), analizele, 4_REPLICATION, reproducere.html, audit.js, tests/team4.test.cjs.

## 2026-11-28 · Scientific audit (see AUDIT_REPORT.md)

**Preserved first:** all outputs, notebooks, the evidence inventory and the deliverables as they were on 27.11.2026 are in `data/team4/_legacy/2026-11-27_inainte_de_audit/`.

### Execution
- Installed Python 3.12.10 and the pinned requirements; ran all 13 steps of `run_all.sh` on the archived snapshot (exit 0), twice, with identical results.
- Added `analysis/requirements-lock-py312-windows.txt` (exact environment).
- `run_all.sh`: UTF-8 mode, `bin/` or `Scripts/` venv layout, kernel registration, `python -m nbconvert`, new audit step.

### Regenerated from scripts (values changed)
- `analysis/out/results.json`: `sensitivity` now holds the capped run (49.8, [39.7; 58.9], P(high) 0.501); the older manual block `sensitivity_capped_odin` is kept with a note.
- `analysis/statistica/rezultate.json` and figures: H7 with the capped D3 (P 0.506; D2 ρ −0.585; D3 ρ 0.382).
- `analiza.html`, `analysis/app/index.html`, `notebooks/IncNav_Dissemination_Romania.{ipynb,html}`: rebuilt; only corrected values and floating-point noise differ.
- `data/provenance.json`: 53 regenerated files re-fingerprinted; previous hashes kept in `sha256_inainte_de_audit`.

### Code changes (original logic kept)
- `analysis/nlp.py`: automatic redaction of any topic made of personal names (hashed list `analysis/input/redactare_termeni_sha256.txt`).
- `analysis/build_notebook.py`: rounding bound ±24; “stock-to-cumulative-grants ratio”; H2 wording.
- `analysis/app/template.html`: p_Holm values, temporary H1 exception, ±24.
- `scripts/build_analysis.py`: H7 narrative.
- `reproducere.html`: the “without cap” check reads `sensitivity.d3_cap_odin`; 11/11 checks pass.

### New
- `analysis/audit_v2.py` (A1–A10): change-point models for H1; joint test, HAC and diagnostics for H2; batch bootstrap for H3; synthetic privacy–utility experiment; uncertainty decomposition; Kitagawa decomposition; Little’s-law check; ML sensitivity; NMF stability; Python–JS consistency.
- `audit.html` + `analysis/audit/audit.js` + `scripts/run_audit.sh`: browser audit with 15 property tests, H1 monthly table, D3 variants, exact Shapley values, Pareto frontier (hypothetical effort), synthetic error-injection benchmark.
- `analysis/audit/verifica_surse.py`, `compara_reproducere.py`, `actualizeaza_provenance.py`.
- Reports: AUDIT_REPORT, TEST_EXECUTION_REPORT, OUTSTANDING_VALIDATION, FINAL_REVIEW, AUDIT_TASKS.

### Text corrections
- H1: one-sided p labelled; p_Holm 3.0·10⁻⁴; temporary exception (Jul–Aug 2026) instead of a permanent switch; post-hoc status.
- H2: joint test, HAC; “≈419 exits a month” replaced by the net difference; beta-binomial for “never falls”; “retention” renamed.
- H3: p_Holm 0.077 (was 0.051); batch-level test; non-significance not read as equality.
- H4: deterministic bound ±24 (was ±30); z-test kept as historical.
- H5: descriptive; binomial against 0 labelled uninformative.
- H7: capped results; D3 no longer dominant.
- E5: composition explains about 78% of the rise in the crude recognition rate, not all of it.
- Eurostat metadata does state rounding to 5; “6 core statistics” are an operational selection, not an official EGRISS list; GSBPM is a frame, not a one-to-one map; 13 (not 11) coherence checks; NLP validation limits.

## 2026-11-27 · Indicators regrouped
- D1–D7 grouped into 3 indicators (I1 D1+D7, I2 D2+D5+D6, I3 D3+D4); score unchanged at 49.8; C1–C5 presented as one diagnostic (channel + language).
- ANOFM updated to the 31.10.2026 report; map layer “Contracte de muncă (Guvern)” for all 42 counties.

## 2026-11-26 · ODIN cap
- D3 capped at D1 (ODIN rule): score 54.6 → 49.8.
