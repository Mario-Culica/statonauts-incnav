# Documentația de replicare: reproducerea pilotului României și aplicarea indicatorilor pe altă țară
**UNHCR Datathon 2026 · Statonauts (Echipa 4) · IncNav – Data Dissemination**

**Rezumat.** Ghidul e pentru un analist care vrea să facă unul dintre două lucruri: să reproducă fiecare cifră a pilotului României sau să aplice aceiași indicatori pe altă țară. Partea A explică cum se refac rezultatele României din datele publice și cum se verifică dacă reproducerea a reușit. Partea B parcurge pas cu pas o țară nouă, de la găsirea surselor naționale până la calculul scorului și al incertitudinii lui, cu codurile României ca exemplu la fiecare pas. Părțile C și D descriu cum se actualizează datele mai târziu și ce teste statistice a folosit analiza României, iar partea E enumeră limitele cunoscute. Toate datele folosite sunt publice, iar o țară nouă îi ia unui codor circa 2,5–4 ore.

## Cum se leagă indicatorii

Codăm **6 statistici de bază** despre persoanele strămutate forțat și apatrizi: S1 cererile de azil, S2 deciziile de azil în primă instanță, S3 cererile de azil în curs, S4 persoanele cu protecție internațională, S5 persoanele cu protecție temporară și S6 apatrizii. O a șaptea, S7 persoanele strămutate intern, se adaugă doar unde o țară le are.

Fiecare statistică e verificată pe **7 componente**, care întreabă dacă e disponibilă (D1), deschisă ca format și licență (D2), la timp (D3), dezagregată pe sex, vârstă și alte caracteristici (D4), descrisă corect (D5), coerentă cu Eurostat (D6) și ușor de găsit (D7). Componentele sunt grupate în **3 indicatori**: I1 Disponibilitate și găsire e media lui D1 și D7; I2 Format deschis și documentat e media lui D2, D5 și D6; I3 Actualitate și detaliu e media lui D3 și D4. **Scorul dimensiunii e media celor 3 indicatori**, de la 0 la 100.

Lângă scor raportăm un diagnostic (canalul C1–C4, limba C5), care explică unde sunt golurile, și un semnal „do no harm” lângă D4, care avertizează când tabelele publicate ar putea identifica persoane. Niciunul nu intră în scor.

Toată munca pentru o țară intră într-o singură **fișă de codare**, un tabel CSV cu un rând pentru fiecare lucru de verificat și o coloană pentru dovada din spatele fiecărui cod; un script transformă fișa în scor. Abrevierile, numele coloanelor și termenii statistici sunt explicați în glosarul de la final (§F).

## De ce aveți nevoie

- **Depozitul**, cu codul, rezultatele și documentele produse de echipă.
- **Datele brute**, dacă vreți să reproduceți analiza completă a României. Sunt prea mari pentru depozit (549 de fișiere, circa 970 MB) și sunt publicate separat; `data/team4/DATE_BRUTE.md` explică de unde vine fiecare grup de fișiere, iar `DATE_BRUTE_manifest.csv` listează fiecare fișier cu dimensiunea, SHA-256 și URL-ul public. Pentru a nota o țară nouă nu aveți nevoie de ele.
- **Python ≥ 3.9.** Am testat tot fluxul cu Python 3.12.10 pe Windows 11 (`analysis/requirements-lock-py312-windows.txt`). Scriptul de scor are nevoie doar de numpy, iar scriptul care notează fișa de codare doar de biblioteca standard Python.
- **O a doua persoană**, pentru verificarea oarbă a codurilor, dacă rezultatul urmează să fie raportat.

## A. Reproducerea pilotului României

### A.1 Rularea fluxului

Din `data/team4/`, patru comenzi refac totul:

```bash
unzip statonauts_date_brute_2026-11-24.zip   # open-data package, published separately
bash descarca_surse.sh                       # public PDFs and pages, checked against the manifest
python analysis/v2/metodologie_v2.py         # scores, Monte Carlo, Sobol, diagnostics, policy path
bash run_all.sh                              # tests, EDA, ML, NLP, 31 countries, validity, app data, notebook
```

Prima comandă dezarhivează fișierele de date deschise arhivate pe 24 noiembrie 2026. A doua descarcă PDF-urile și paginile web publice și o verifică pe fiecare după amprenta ei din manifest, ca să știți că aveți exact fișierele folosite de noi. A treia calculează scorurile, iar a patra rulează toate celelalte analize.

Prima rulare a lui `run_all.sh` creează `analysis/.venv` cu pachetele fixate în `analysis/requirements.txt` (numpy 2.0.2, scipy 1.13.1, statsmodels 0.14.6, matplotlib 3.9.4, PyMuPDF 1.26.5). Semințele aleatoare sunt fixate (2026), deci două rulări dau valori identice.

### A.2 Ce ar trebui să obțineți

În `analysis/v2/rezultate_v2.json` ar trebui să găsiți România **47,2** (interval 90% 31,3–67,6, P(≥ 50) = 0,38; necunoscutele limitate la 42,1–55,4), Bulgaria 55,0 și Polonia 74,1. Calea de politici ajunge la 84,6 după 12 propuneri, la 92,9 după 14 și la 100 după 18.

Scripturile rulează în ordinea de mai jos, iar fiecare își scrie rezultatele în propriul dosar:

| Pasul | Scriptul | Rezultatul |
|---|---|---|
| 1 | `_evidenta/build_inventar.py` | `_evidenta/inventar_dovezi.csv`: un rând pe sursă (URL, data accesării, starea HTTP, formatul, cum a fost salvată, starea dovezii) |
| 2 | `analysis/v2/metodologie_v2.py` | `analysis/v2/rezultate_v2.json` (scoruri, limite, Monte Carlo, Sobol, variante de agregare, diagnostice, intervenții), `coduri_v2.json` |
| 3 | `analysis/pipeline.py` | `analysis/out/` (verificări de coerență, calendarele publicărilor IGI) |
| 4 | `analysis/statistica.py` | `analysis/statistica/` (testele H1–H7, `teste_primare_holm.csv`) |
| 5 | `analysis/eda.py`, `analysis/ml.py`, `analysis/nlp.py` | `analysis/eda/`, `analysis/ml/`, `analysis/nlp/` |
| 6 | `analysis/comparatie_tari.py`, `analysis/validitate.py`, `analysis/accesibilitate.py` | `analysis/tari/`, `analysis/validitate/`, `analysis/accesibilitate/` |
| 7 | `analysis/incnav_x/integrate.py` | `analysis/incnav_x/results/` (inclusiv `twin.json`, valorile Shapley ale propunerilor) |

### A.3 Verificarea reproducerii

Două verificări vă spun dacă aveți aceleași rezultate ca noi. Din rădăcina depozitului, `python tests/test_score_coding_sheet_v2.py` confirmă că scriptul care notează fișa de codare reproduce exact România, Bulgaria și Polonia și dă 100 unei țări perfecte și 0 uneia goale. În browser, `pages/reproducere.html` recalculează scorurile din `analysis/v2/coduri_v2.json` și le compară cu rezultatul Python.

### A.4 De unde vin datele

Datele brute sunt extrageri SDMX-CSV de la Eurostat, PDF-uri și fișiere XLSX ale IGI, catalogul data.gov.ro (JSON), metadatele INS TEMPO, extrageri din API-ul UNHCR și documentele EGRISS, ODIN și SPI. Fiecare element e listat cu URL-ul sursei în `SURSE.md` și `cod/registru_surse.md`. Ca să le actualizați, rulați din nou apelurile de mai jos; dacă sursele au fost revizuite între timp, rezultatele se vor schimba.

| Sursa | Apelul |
|---|---|
| Eurostat (SDMX 2.1) | `https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/MIGR_ASYAPPCTZM/M......RO?format=SDMX-CSV&startPeriod=2022-01` (și MIGR_ASYTPSM, MIGR_ASYPENCTZM cu 5 puncte, MIGR_ASYDCFSTQ cu `Q......RO`). Extragerile mari intră într-o coadă: repetați apelul după ~1 minut |
| Eurostat, serii suplimentare pentru România | `.../data/MIGR_RESVALID/A...PER.TOTAL.RO` (motivele RFG, SPROT), `.../data/MIGR_POP1CTZ/A.STLS+TOTAL+UA.TOTAL.NR.T.RO`, `.../data/MIGR_ASYUNAA/A.TOTAL.T.PER.TOTAL.RO` (toate cu `?format=SDMX-CSV`) |
| Demografia UNHCR | `https://api.unhcr.org/population/v1/demographics/?coa=ROM&yearFrom=2022&yearTo=2026` |
| Eurostat, toate țările (H2) | `.../data/MIGR_ASYTPSM/M.PER.TOTAL.T.TOTAL.?format=SDMX-CSV&startPeriod=2022-03` și la fel pentru MIGR_ASYTPFM |
| Portalul național de date deschise (CKAN) | `https://data.gov.ro/api/3/action/package_search?fq=organization:inspectoratul-general-pentru-imigrari&rows=200` |
| Portalul operațional UNHCR (context) | `https://data.unhcr.org/en/situations/ukraine/location/10782` (pagina României; trimite la tabloul protecției temporare, cu permise pe județe, și la tabloul SEIS 2025). Nu se notează |
| UNHCR Microdata Library (context) | `https://microdata.unhcr.org/index.php/catalog/EURO/?page=1&country%5B%5D=179&ps=15&repo=EURO` (filtrul de țară România: 16 seturi de anchetă, 2022–2024, acces licențiat; notați lista, tipul de acces și producătorul fiecăruia). Nu se notează; intră în diagnosticul pe canale |
| UNHCR Refugee Data Finder | `https://api.unhcr.org/population/v1/population/?yearFrom=2016&yearTo=2026&coa=ROM` (codul UNHCR e **ROM**, nu codul ISO ROU); și `asylum-applications/`, `asylum-decisions/` cu `coo_all=true` |
| Recensământul INS 2021 | `https://www.recensamantromania.ro/wp-content/uploads/2023/05/Tabel-1.18.xls` (populația rezidentă după cetățenie; coloana „Apatrid” = apatrizi) |
| Portalul european de date (între țări) | `https://data.europa.eu/api/hub/search/search?q=asylum OR refugee OR refugees OR "temporary protection" OR stateless OR "international protection" OR "displaced"&filter=dataset&limit=100&page=N` (întoarce scorul MQA oficial pentru fiecare set de date) |
| World Bank SPI (verificarea validității) | `https://api.worldbank.org/v2/country/AUT;BEL;…/indicator/IQ.SPI.PIL2?format=json&date=2019:2025` (și IQ.SPI.OVRL, PIL1–PIL5), salvat în `comparatie_tari/worldbank_SPI_31_tari_accesat_2026-11-24.csv` |
| INS TEMPO | `http://statistici.insse.ro:8077/tempo-ins/matrix/matrices?lang=ro` (lista tabelelor) și `.../matrix/<CODE>` (metadatele). Interfața web merge doar la `http://statistici.insse.ro:8077/tempo-online/` |

## B. Aplicarea indicatorilor pe altă țară

Pentru o țară nouă completați o fișă de codare și rulați un script. Copiați `analysis/v2/coding_sheet_v2_blank.csv`; instrucțiunile pentru fiecare coloană sunt în `coding_sheet_v2_instructions.txt`, iar un exemplu completat pentru România, Bulgaria și Polonia e `coding_sheet_v2_RO_BG_PL_ai_assisted.csv`. Înlocuiți `<country>` cu codul ISO și urmați pașii de mai jos. E procedura folosită pentru piloturile Bulgariei și Poloniei (`ONBOARDING_NEW_COUNTRY.md`), iar duratele sunt cele de care a avut nevoie un codor; adăugați timp pentru o limbă pe care nu o citiți.

### Pasul 1: lista statisticilor de bază (câte un rând `statistic` pentru fiecare)

Începeți prin a adăuga câte un rând pentru fiecare statistică. Lista e fixă, ca țările să poată fi comparate.

| ID | Statistica | Populația EGRISS | Periodicitatea cerută (UE) |
|---|---|---|---|
| S1 | Cereri de azil (flux) | Solicitanți de azil (IRRS) | lunară |
| S2 | Decizii în primă instanță | Solicitanți de azil / refugiați (IRRS) | trimestrială |
| S3 | Cereri în curs (stoc) | Solicitanți de azil (IRRS) | lunară |
| S4 | Refugiați și beneficiari de protecție internațională (stoc) | Refugiați (IRRS) | anuală |
| S5 | Protecție temporară sau similară (stoc) | Situații asimilate refugiaților (IRRS) | lunară |
| S6 | Apatrizi (stoc) | Apatrizi (IROSS) | anuală |
| S7 | Persoane strămutate intern (stoc) | Persoane strămutate intern (IRIS) | anuală; adăugați rândul doar unde țara are astfel de persoane (UNHCR sau IDMC) |

Periodicitățile urmează Reg. 862/2007, modificat prin 2020/851. În afara UE, folosiți programul statistic național, iar dacă nu stabilește nimic, presupuneți anual. Numitorul e mereu 6 (7 cu S7), deci a publica mai mult nu poate scădea niciodată scorul. Cetățenia nu e folosită niciodată în locul statutului de protecție: un tabel cu cetățeni ucraineni nu e un tabel cu persoane aflate sub protecție temporară.

### Pasul 2: harta canalelor naționale (30–45 de minute)

O țară are până la trei canale naționale: institutul național de statistică (baza de date și recensământul), ministerul sau agenția care produce datele și portalul național de date deschise. Eurostat și UNHCR sunt folosite ca referințe, nu ca canale naționale, pentru că întrebarea e ce publică țara însăși.

| Canalul | România | Bulgaria | Polonia |
|---|---|---|---|
| Institutul de statistică | INS (TEMPO, recensământ) | NSI (recensământ) | GUS (recensământ) |
| Autoritatea pentru azil sau migrație | site-ul IGI | site-ul ДАБ | UdSC pe gov.pl și migracje.gov.pl |
| Portalul de date deschise | data.gov.ro | data.egov.bg | dane.gov.pl |

Ca să găsiți publicările, căutați pagina „statistici”, „informații curente” sau „rapoarte” a autorității, căutați în API-ul portalului autoritatea ca editor (`/institutions` sau `organization`) și verificați tabelele anexă ale recensământului pentru apatrizi.

### Pasul 3: descărcarea dovezilor și amprentele lor (20 de minute)

Salvați fiecare fișier care conține una dintre statistici și notați-i amprenta SHA-256 în `manifest_dovezi.csv`. Amprenta permite oricui să verifice mai târziu că un fișier nu s-a schimbat. Nu suprascrieți niciodată un instantaneu mai vechi: dacă o sursă se schimbă, salvați noua versiune lângă cea veche. Așa fiecare cod poate fi urmărit până la un fișier.

### Pasul 4: disponibilitatea și acoperirea (D1)

Pentru fiecare statistică, completați `status` (published, produced_not_published, not_produced, …) și puneți `published` = 1 dacă există orice publicare publică națională în ultimele 24 de luni. O statistică trimisă la Eurostat, dar nepublicată național, e `produced_not_published`, cu `published` = 0; în România acesta e cazul S3.

Apoi completați `coverage_share`, ponderea din populația statisticii pe care o acoperă publicarea structurată: 1 dacă acoperă pe toată lumea, o pondere precum 0,4 dacă publicarea spune că acoperă doar o parte, `unknown` dacă nu spune pe cine acoperă (ca la S1 în România: codați ce stabilește publicarea, nu estimarea voastră; fișierul deschis are 1.122 din 2.915 cereri) și 0 dacă numără alt concept (S5 în România numără permisele emise, nu stocul). Dacă o publicare separată acoperă întreaga populație, de exemplu un raport PDF sau un comunicat de presă, adăugați pentru ea un rând `full_release`; în România, totalul cererilor de azil apare într-un comunicat IGI. În `evidence` puneți fișierul și o justificare de un rând.

**D1** = 100 × Σ max(coverage_share, 1 dacă există o publicare completă) / 6. România: 5 din 6 statistici au o publicare, dar acoperirea S2 a rămas necunoscută (0,5), deci D1 = 4,5 / 6 = 75,0.

### Pasul 5: formatul și licența (D2)

Codați `structured` = 1 pentru CSV, XLSX, JSON sau un API și 0 pentru PDF sau text pe o pagină web, pentru că doar primele pot fi citite de un program. Codați `open_licence` = 1 pentru o licență deschisă declarată (CC BY, CC0, OGL) și 0 dacă nu există ("Copyright" înseamnă 0). Lăsați câmpul gol dacă licența nu poate fi stabilită; un câmp gol se notează cu 0,5, cu limite. În România licența INS TEMPO nu a putut fi stabilită, deci câmpul e gol.

**D2** = 100 × Σ credit((structured + open_licence) / 2) / 6, unde **credit(q) = max(coverage_share × q(rândul statisticii), q(rândul full_release))**. Regula de credit ia valoarea mai bună dintre publicarea principală, ponderată cu ponderea populației pe care o acoperă, și o publicare completă separată. D3 și D4 folosesc aceeași regulă. România: D2 = 18,8.

Pașii 4 și 5 durează împreună 30–60 de minute.

### Pasul 6: actualitatea și regularitatea (D3, 15 minute)

`lag_days` e numărul de zile de la sfârșitul perioadei de referință până la cea mai recentă publicare. Luați data din `metadata_created` al portalului, din data publicării de pe site sau din antetul HTTP Last-Modified și spuneți pe care ați folosit-o. `regularity_share` e numărul perioadelor cu o publicare națională împărțit la numărul perioadelor cerute în ultimele 24 de luni.

Actualitatea = 0,5 × scorul de întârziere + 0,5 × regularitatea. Scorul de întârziere e 1 până la D zile, ⅔ până la 2D, ⅓ până la 3D și 0 dincolo de asta, cu **D = 30 (lunar), 45 (trimestrial), 90 (anual)**. Întârzierea de bază crește cu periodicitatea, pentru că nu e rezonabil să aștepți o statistică anuală într-o lună. O statistică fără publicare în fereastră (lag gol, regularitate 0) primește 0. **D3** = 100 × Σ credit(actualitate) / 6.

Exemplul României: deciziile (S2, trimestriale) au apărut la circa 105 zile după an, adică în limita a 3 × 45 de zile, deci scorul de întârziere e ⅓; au apărut în 1 din 8 trimestre, deci regularitatea e 0,125, iar actualitatea ar fi 0,5 × ⅓ + 0,5 × 0,125 = 0,229 (după adjudecarea umană, întârzierea, regularitatea și acoperirea S2 au rămas necunoscute, deci S2 numără 0,5 × 0,5 = 0,25). D3 pentru România e 33,7.

### Pasul 7: dezagregarea (D4) și semnalul „do no harm”

Pentru fiecare statistică publicată, codați cele cinci dezagregări: `yes` sau `protected` = 1, `partial` = 0,5, `no` = 0, iar `n/a` e lăsat deoparte (de exemplu cetățenia pentru apatrizi).

| Dezagregarea | yes | partial | no |
|---|---|---|---|
| Sex | M/F (+ necunoscut) | – | absentă |
| Vârstă | clase compatibile cu IRRS/Eurostat (<14, 14–17, 18–34, 35–64, 65+) | alte clase | absentă |
| Cetățenie / țara de origine | lista completă | doar primele N | absentă |
| Localizare subnațională | NUTS 2/3 sau echivalent | unele regiuni sau instituții | absentă |
| Dizabilitate | setul scurt Washington Group sau echivalent | orice altă variabilă de dizabilitate | absentă |

**D4** = 100 × Σ credit(media dezagregărilor aplicabile) / 6. Exemplul României: fișierul de azil are sexul (1), vârsta în clase nestandard (0,5) și nimic altceva, deci media e 0,3, iar pentru că acoperirea e codată necunoscută (0,5) primește 0,3 × 0,5 = 0,15. D4 pentru România e 15,0.

**Semnalul „do no harm”** rămâne în afara scorului: ridicați-l dacă vreo celulă nenulă publicată are 1–4 persoane fără rotunjire, suprimare sau agregare și notați acest lucru. O dezagregare reținută din motive de confidențialitate e codată `protected` și nu e penalizată niciodată, ca nicio țară să nu fie împinsă să publice tabele riscante. În România 81% dintre celulele nenule din fișierul de azil au 1–4 persoane, deci semnalul e ridicat.

### Pasul 8: metadatele și găsirea (D5, D7)

Completați șase rânduri `metadata`: populația acoperită, conceptul (flux sau stoc), perioada de referință, producătorul, data publicării și metoda. Fiecare e `yes` doar dacă e prezent **și corect**, `partial`, sau `no` dacă lipsește sau e greșit. Verificarea corectitudinii cere o referință: în România, după adjudecarea umană, atât populația, cât și conceptul sunt „partial”: fișierul deschis acoperă tăcut doar ucrainenii, iar o numărătoare cumulativă e prezentată ca număr de beneficiari. **D5** = 100 × media celor 6 coduri. România: 66,7.

Apoi completați cinci rânduri `findability`: pagina de statistici a producătorului trimite la seturile de date; seturile sunt listate pe portalul național; e anunțat un calendar de publicare; site-ul producătorului răspunde la verificări repetate; portalul răspunde la verificări repetate. Notați starea HTTP și ora exactă pentru fiecare acces eșuat. **D7** = 100 × media celor 5 coduri. România: 80,0, pentru că pagina IGI trimite la seturile sale, acestea sunt listate pe portal și ambele site-uri au răspuns la verificări repetate (site-ul IGI după o reîncercare), dar nu există calendar de publicare.

Pașii 7 și 8 durează împreună circa 20 de minute.

### Pasul 9: coerența (D6, 30 de minute)

Completați șase rânduri fixe `d6_slot`: S1, S2 și S5 pentru fiecare dintre ultimii doi ani compleți. Pentru fiecare, introduceți totalul anual național și totalul de referință pentru **același concept** (Eurostat în UE și AELS, UNHCR Refugee Data Finder în rest), cu `status` = checked. Referințele Eurostat se pot descărca cu `analysis/pilot/descarca_eurostat.py <ISO2>`, iar pentru apatrizi se folosește API-ul UNHCR. Dacă o comparație nu e posibilă, folosiți `not_published` (0), `not_comparable` (0, de exemplu o numărătoare cumulativă față de un stoc) sau `not_checked` (necunoscut, 0,5). Aliniați întâi conceptele: deciziile Eurostat în primă instanță exclud procedurile întrerupte, iar Eurostat numără persoane, nu cereri.

O diferență de cel mult 2% aduce 1 punct, de cel mult 5% aduce 0,5, iar una mai mare aduce 0. **D6** = 100 × puncte / 6. Ca să deosebiți o diferență reală de rotunjire, țineți minte că, la valori lunare rotunjite la cel mai apropiat multiplu de 5, fiecare lună e deplasată cu cel mult 2, deci o sumă anuală cu cel mult ±24; o diferență mai mare nu poate fi rotunjire. Exemplul României: cererile de azil diferă cu +2,8% în 2024 (0,5) și cu +1,3% în 2025 (1), deciziile cu −2,8% în 2024 (0,5), protecția temporară cu −9,8% în 2024 (0); deciziile pe 2025 nu au fost publicate, iar protecția temporară pe 2025 nu e comparabilă. D6 = 2 / 6 = 33,3.

### Pasul 10: scorul și limitele (10 minute)

```bash
python analysis/v2/score_coding_sheet_v2.py <your_sheet>.csv
```

Scriptul afișează D1–D7, I1–I3, scorul, categoria și limitele obținute punând toate necunoscutele pe 0 sau pe 1. Scrie și `<your_sheet>_scores.json`. Categoriile sunt cele IncNav, folosite ca convenții: foarte ridicat ≥ 75, ridicat 50–74,9, scăzut 25–49,9, foarte scăzut < 25. Componentele sunt rotunjite la o zecimală (jumătatea în sus) înainte de calculul indicatorilor. Din componentele nerotunjite, I3 al României ar fi 24,3, iar scorul 47,1 (I1 și I2 rămân 77,5 și 39,6).

**Fișa de codare e autoritatea pentru coduri.** `metodologie_v2.py` citește `coding_sheet_v2_RO_BG_PL_ai_assisted.csv`, iar unde un cod de acolo diferă de valoarea din script (de exemplu după verificarea umană), folosește fișa și afișează schimbarea. Ca să corectați un cod, modificați fișa și rulați din nou scriptul. Ca să afișați țara în `pages/pilot.html`, adăugați blocul ei în `analysis/pilot/pilot_tari.json` și în lista paginii.

### Pasul 11: incertitudinea și al doilea codor

Un singur scor ascunde cât depinde de alegerile noastre. Pentru analiza incertitudinii, adăugați blocul țării în `analysis/v2/metodologie_v2.py` (`TARI`) și rândurile ei în fișă, apoi rulați scriptul. El generează 20.000 de scenarii Monte Carlo (ponderi Dirichlet, praguri de întârziere, toleranța D6, coduri parțiale 0,25–0,75, necunoscute 0–1) și calculează indicii Sobol, care spun ce alegere determină incertitudinea. Ori de câte ori P(scor ≥ 50) e între 0,2 și 0,8, raportați-l în locul unei singure categorii, pentru că atunci categoria nu e sigură.

Înainte ca rezultatul să fie raportat, o a doua persoană ar trebui să codeze aceleași celule fără să vadă codurile primei (`recodare/`, sarcina E din laboratorul de validare umană), iar voi ar trebui să raportați Cohen's κ, acordul dintre cei doi codori peste întâmplare. Codurile la care cei doi diferă sunt discutate, iar decizia e notată. Pentru România s-a făcut pe 6 decembrie 2026 pentru codurile D1–D7, cu un om față de codurile asistate de AI: 42 de itemi, acord 71%, κ 0,63, 12 diferențe adjudecate la sursă (`validare/rezultate/E_A_vs_model.json`). Rulați și `python validare/verificare_automata_D7.py`: citește pagina de statistici a producătorului și propune codul D7 pentru legătură; orice dezacord cu fișa merge la un om.

### Diagnosticul (în afara scorului)

Diagnosticul are două părți. Partea de **canal** (C1–C4) pune aceleași întrebări despre 13 statistici de două ori, o dată pentru canalul național și o dată pentru cel internațional, ca să arate dacă un utilizator află mai mult din surse naționale sau internaționale; se calculează în `pages/explorator.html` (România: 49 față de 66; `analysis/v2/diagnostic_channel_RO.json`). Notați și dacă microdatele de anchetă despre țară stau doar la o organizație internațională (pentru România: 16 seturi în UNHCR Microdata Library, niciunul de la o instituție publică română). Partea de **limbă** (C5) numără câte statistici publicate național sunt disponibile în limbile principalelor grupuri strămutate (România: 0 din 8 în ucraineană sau engleză).

## C. Actualizarea datelor pentru o ediție ulterioară

Indicatorii sunt gândiți să fie repetați. Pentru o ediție nouă pentru aceeași țară:

1. Descărcați din nou aceleași surse (`cod/registru_surse.md` listează fiecare URL) într-un instantaneu nou, datat, fără să-l suprascrieți pe cel vechi.
2. Rulați `_evidenta/build_inventar.py` ca să refaceți inventarul dovezilor și amprentele.
3. Recodați celulele care s-au schimbat în fișa goală din `recodare/`, cu doi codori.
4. Rulați `bash run_all.sh` și `python data/team4/analysis/v2/metodologie_v2.py`, comparați cu rularea anterioară și notați fiecare valoare schimbată în `CHANGELOG.md`.
5. Păstrați dovezile necunoscute ca „nepublicat / necunoscut”, niciodată 0 din oficiu înainte de o reîncercare.

## D. Testele statistice (analiza României)

Analiza României a folosit testele de mai jos. Fiecare a fost ales după tipul de date pe care trebuia să le trateze, cum explică ultima coloană.

| Ipoteza | Testul | De ce acest test |
|---|---|---|
| H1 subpopulația | McNemar exact, Wilcoxon cu ranguri cu semn, CCC al lui Lin (IÎ bootstrap), Bland–Altman | Date lunare pereche, n = 22, distribuție nenormală |
| H2 stoc sau cumulativ | Binomial și beta-binomial pe scăderile lunare, OLS ΔStoc ~ acordări cu erori HAC, percentila între țări | Testează semnătura unei numărători cumulative (intercept = 0, pantă = 1) |
| H3 actualitatea | Mann–Whitney U, Hodges–Lehmann cu IÎ prin bootstrap pe loturi, Cliff's δ, Fisher exact, Kendall τ, Theil–Sen | Întârzieri asimetrice, grupuri inegale |
| H4 coerența | Limita deterministă de rotunjire (±24 pe an); testul z anterior, sub un model de rotunjire uniformă, e păstrat ca istoric | Separă rotunjirea de diferențele reale fără un model probabilistic |
| H5 celulele mici | IÎ Wilson, Fisher exact | Proporții cu n mic |
| H6 folosirea datelor | Regula corectată (`analysis/data_use_rules.py`); Cohen's κ pe un eșantion codat manual | regula inițială retrasă (κ = 0); regula corectată trebuie validată pe un eșantion nou |
| H7 sensibilitatea | Monte Carlo (20.000 de extrageri), indici Sobol (Saltelli 2010, Jansen 1999) | Atribuie incertitudinea ponderilor, pragurilor, codurilor și alegerii statisticilor |

Pentru că s-au rulat opt teste, corecția Holm se aplică întregii familii (H1 e post-hoc, pentru că a fost formulată după ce au fost văzute datele): `analysis/statistica/teste_primare_holm.csv`.

## E. Limite cunoscute pentru replicare

Eurostat își revizuiește datele, deci valorile pot diferi de ale noastre după 24.11.2026. Unele site-uri naționale blochează accesul automat (403/502); notați fiecare eșec cu ora exactă și reîncercați din browser. Codurile parțiale și corectitudinea metadatelor cer judecată, deci folosiți doi codori și raportați κ.

**Reproductibil, dar restrictiv.** Aceeași foaie de codare dă mereu același scor, pentru că regulile sunt deterministe și dovezile arhivate, dar doar pentru un instantaneu codat manual. Dacă automatizați codarea pentru multe țări sau actualizări dese (scraping, un model AI), codurile devin probabiliste: măsurați rata de eroare pe un eșantion codat de oameni și raportați-o cu scorul. Ideal, unul dintre coderi e specialist UNHCR sau de statistică oficială.

Fluxul complet cu date brute a fost testat pe Windows 11 cu Python 3.12. Tot ce nu are nevoie de date brute rulează în CI pe Linux (Python 3.9 și 3.12, Node, Chromium) și a fost rulat și pe macOS (Python 3.9); vezi `RAPORT_REPRODUCTIBILITATE.md`. Fluxul nu a fost încă reprodus de o persoană din afara echipei.

## F. Glosar

| Termenul | Înțelesul |
|---|---|
| S1–S6 (S7) | Statisticile de bază (Pasul 1); S7 persoanele strămutate intern, doar unde o țară le are |
| D1–D7, I1–I3 | Cele 7 componente și cei 3 indicatori construiți din ele; scorul e media lui I1–I3 |
| C1–C5 | Diagnosticul din afara scorului: canalul național față de cel internațional (C1–C4), limbile (C5) |
| H1–H7 | Ipotezele testate în analiza României (§D) |
| IGI, INS, TEMPO | Inspectoratul General pentru Imigrări; Institutul Național de Statistică; baza de date online a INS |
| NSI, ДАБ, GUS, UdSC | Institutul de statistică și Agenția de Stat pentru Refugiați din Bulgaria; oficiul de statistică și Oficiul pentru Străini din Polonia |
| data.gov.ro, CKAN, data.europa.eu | Portalul de date deschise al României; programul pe care rulează; portalul european de date |
| Eurostat, UNHCR, UNHCR RDF | Oficiul de statistică al UE; Agenția ONU pentru Refugiați; baza ei de date Refugee Data Finder |
| EGRISS: IRRS, IROSS, IRIS | Grupul de experți ONU pentru statistici despre refugiați, persoane strămutate intern și apatrizi, și recomandările sale pentru refugiați, apatrizi și persoane strămutate intern |
| ODIN, SPI | Open Data Inventory; indicatorii de performanță statistică ai Băncii Mondiale |
| Reg. 862/2007 | Regulamentul UE privind statisticile despre migrație și protecție internațională, care stabilește periodicitatea lor |
| SDMX, SDMX-CSV | Un format standard de schimb al statisticilor și varianta lui tabelară |
| Fișa de codare | Fișierul CSV în care un codor înregistrează fiecare cod, cu dovada lui |
| `coverage_share` | Ponderea din populația unei statistici pe care o acoperă o publicare (1 = toată lumea) |
| credit(q) | Punctele pe care le primește o statistică: valoarea mai bună dintre publicarea principală ponderată cu acoperirea și o publicare completă separată |
| Întârziere, regularitate | Zilele de la sfârșitul perioadei până la publicare; ponderea publicărilor cerute care au apărut |
| NUTS 2/3 | Regiunile și județele UE |
| Setul scurt Washington Group | Șase întrebări standard folosite pentru identificarea persoanelor cu dizabilități |
| Semnalul „do no harm” | Un avertisment că celulele publicate de 1–4 persoane ar putea identifica oameni; în afara scorului |
| Necunoscut, limite | Un cod care nu a putut fi stabilit, notat 0,5; scorurile cu toate necunoscutele puse pe 0 și pe 1 |
| Monte Carlo, Sobol | Recalcularea scorului de multe ori, cu alegeri variate; împărțirea variației lui între aceste alegeri |
| P(scor ≥ 50) | Ponderea rulărilor simulate în care scorul ajunge în categoria „ridicat” |
| Cohen's κ | Acordul dintre doi codori peste întâmplare (1 = perfect, 0 = întâmplare) |
| Corecția Holm, post-hoc | O citire mai strictă a valorilor p când se rulează mai multe teste; o ipoteză formulată după ce au fost văzute datele |
| SHA-256 | O amprentă digitală care arată că un fișier nu s-a schimbat |
| CI | Integrarea continuă: testele rulează automat la fiecare modificare |
