# Bonus: extinderea metodologică la celelalte dimensiuni IncNav · Statonauts (Echipa 4)

Metoda noastră are trei părți:
1. un **inventar de dovezi** (un rând pe sursă, cu URL, dată, stare HTTP și format);
2. **codare pe reguli**, cu dovezile atașate;
3. **testarea statistică** a afirmațiilor pe care codurile le susțin.

Niciuna nu e specifică diseminării. Mai jos: cum se transferă fiecare, ce am testat deja și ce surse de date am cartografiat. Dimensiunea noastră pilot e **Data Dissemination**; acest document acoperă celelalte cinci dimensiuni, ca bonus opțional:

| Dimensiune | Stare | Secțiune |
|---|---|---|
| Data Use | pilotată pe România (H6) | 1 |
| Meaningful Participation | lectură cu dovezi | 2 |
| Data Production | lectură cu un pilot ilustrativ (P1, P2) | 3 |
| Governance and Standards | lectură cu dovezi | 4 |
| Data Financing | lectură (fezabilitate) | 5 |

## 1. Data Use (pilotat)

**Întrebarea:** sunt statisticile despre persoanele strămutate și apatride folosite în politici, iar folosirea e trasabilă?

**Indicatorii propuși:**
- **U1 Fundamentarea statistică:** afirmațiile statistice despre aceste populații pe document de politici, normalizate la 10.000 de cuvinte.
- **U2 Trasabilitatea sursei:** ponderea acelor afirmații care numesc o sursă publică.
- **U3 Sprijinirea pe statistica oficială:** ponderea care citează sistemul statistic național sau Eurostat, nu numărători administrative interne.
- **U4 Legătura cu monitorizarea:** ponderea țintelor din planurile de acțiune care au un indicator cuantificat cu o sursă de date numită.

**Testul României (H6, regula corectată v2):**

| Document | Afirmații statistice despre FDP | Care numesc o sursă | Citări Eurostat / INS |
|---|---|---|---|
| Strategia Națională privind Imigrația 2021–2024 (Anexa 1) | 1 | 0 | 0 / 0 |
| Strategia Națională privind Imigrația 2026–2030 (Anexa 1) | 15 | 3 | 0 / 0 |
| Programul Național AMIF 2021–2027 (v2.0) | 8 | 1 | 1 / 0 |
| Raportul de performanță AMIF 2024 | 0 | 0 | 0 / 0 |

- În cele patru documente, doar 4 din 24 de afirmații statistice spun de unde vine cifra (16,7%): trei citează IGI, una Eurostat, niciuna INS. INS apare în Strategia 2026–2030 doar în liste de instituții, niciodată lângă o cifră. Deci **U2 = 16,7%** și **U3 = 4,2%** (1 din 24).
- Cu o singură afirmație în anexa 2021–2024, cele două strategii nu pot fi comparate.

**U1 = 3,8** afirmații statistice la 10.000 de cuvinte (24 în 63.395 de cuvinte; pe documente 0,5, 7,6, 4,6 și 0). **U4 = 4 din 15 (26,7%)**: toți cei 15 indicatori de rezultat ai Programului AMIF au o țintă pentru 2029, dar doar 4 numesc o sursă de date (SIMS 3, Eurostat 1); 3 spun „baze de date naționale”, 2 citează cotele de transfer, 1 e o notă, iar 5 spun că nu s-au identificat date. U4 acoperă doar Programul AMIF: planul de acțiune 2021–2024 nu are câmp pentru țintă sau sursa datelor, iar planul 2026–2030 (Anexa 2) nu e încă colectat. Codarea U4 e asistată de AI și trebuie verificată de un om. Fișiere: `analysis/statistica/U1_U4_data_use.json`, `analysis/statistica/U4_AMIF_indicatori_rezultat.csv`.

**Corectat pe 3 dec. 2026:** verificarea de mână a celor 24 de afirmații a arătat că regula rata „Conform EUROSTAT, în 2020 în RO au fost înregistrate 6155 cereri azil” (Programul AMIF), iar vechiul „INS 2” număra numele institutului oriunde în document. Regula acceptă acum și „conform/potrivit” urmat de un producător numit; pe eșantionul de 50 de propoziții dă același rezultat. Verificarea a fost asistată de AI.

**Retras după a doua codare:** o regulă mai veche (v1) raporta 56% atribuire în 2021–2024 față de 8% în 2026–2030 (Fisher p < 10⁻⁹). Codarea manuală a 50 de propoziții aleatoare a arătat că rezultatul era un artefact:
- toate cele 14 propoziții numărate de v1 ca „atribuite” erau câmpuri din planul de acțiune de forma *„Responsabil: MAI prin IGI”*, deci v1 față de codarea manuală dădea κ = 0;
- doar 4 din cele 50 de propoziții erau afirmații statistice.

Regula corectată (`analysis/data_use_rules.py`) se potrivește cu codarea manuală pe acel eșantion.

**Validarea:** a doua codare a fost o trecere asistată de AI (Claude), nu un al doilea om (`analysis/statistica/H6_esantion_dubla_codare.csv`, `analysis/statistica/kappa_validare.json`). Regula v2 a fost ajustată pe aceleași 50 de propoziții, deci e nevoie de un eșantion nou, codat de oameni, înainte ca U2 să fie raportat ca măsurătoare. De aceea Data Use rămâne o extensie.

**Sursele de date cartografiate:**
- Strategiile Naționale privind Imigrația 2021–2024 și 2026–2030;
- Programul Național AMIF 2021–2027 și rapoartele anuale de performanță 2022–2024 (recuperate la reîncercare);
- raportul de integrare ANOFM (31.10.2026);
- raportul Ministerului Educației 2024–2025;
- UNHCR RRP 2025–2026;
- rapoartele de țară AIDA 2022–2025.

**Atenție:** datele ANOFM și ale Ministerului Educației identifică persoanele după **cetățenia ucraineană, nu după statutul de protecție**. Conform EGRISS, ele nu pot fi numărate ca statistici despre refugiați fără o variabilă de statut.

## 2. Meaningful Participation (lectură)

**Întrebarea:** participă persoanele strămutate și organizațiile lor la ciclul de viață al statisticilor?

**Cum se transferă metoda:**
- Se inventariază operațiunile statistice: SEIS 2024 și 2025, UNHCR Participatory Assessment 2025, MSNA 2022.
- Se codează, pentru fiecare operațiune, rolurile organizațiilor conduse de refugiați sau comunitare: proiectare, testare, colectare, validare, diseminare.
- Aceeași scală 0–3: deloc, consultate, implicate într-o etapă, implicate în mai multe etape cu influență documentată.

**Dovezi deja colectate:**
- SEIS 2024 listează un ONG național (CNRR) printre producători (catalogul de microdate al Băncii Mondiale, metadate DDI).
- Fișa RLO/CBO (noiembrie 2026) și UNHCR Participatory Assessment 2025 documentează consultarea.
- **Comitetul de Monitorizare AMIF (lista membrilor v3, 2023):** UNHCR România e membru cu drepturi depline, dar nicio organizație condusă de refugiați sau comunitară nu e, și nici institutul de statistică. E un fapt de guvernanță codabil pentru un indicator de participare (locuri formale deținute de organizații reprezentative).

**Limită:** ce e documentat arată mai des consultare decât influență. Un al doilea test ar avea nevoie de procesele-verbale ale ședințelor.

## 3. Data Production (lectură)

**Întrebarea:** pot persoanele strămutate să fie identificate în sursele naționale?

**Cum se transferă metoda:**
- Se codează fiecare sursă națională după existența unei variabile pentru statutul de protecție: recensământul, ancheta forței de muncă, EU-SILC și registrele administrative (IGI, ANOFM, Ministerul Educației).
- Căutarea pe numele tabelelor din INS TEMPO (1.939 de tabele, 0 potriviri pentru azil, refugiat, protecție sau apatridie) e un test direct și reproductibil. Limita lui: o căutare pe nume nu vede categoriile din interiorul unui tabel; apatrizii apar ca o categorie de cetățenie în POP105B, găsită la verificarea surselor din 3 decembrie 2026.
- Testul statistic H1 (o subpopulație nedocumentată) se aplică și producției. Arată că sursa administrativă *poate* separa solicitanții ucraineni. E o capacitate de producție pe care diseminarea nu o arată.

**Indicatorii propuși:**
- **P1, rata de identificabilitate:** sursele relevante care pot identifica populația direct sau condiționat, împărțite la sursele relevante;
- **P2, rata de identificare directă:** sursele care o identifică după statutul legal, nu după cetățenie sau țara nașterii, împărțite la sursele relevante.

**Pilotul ilustrativ al României (5 surse):**

| Sursă | Identificare | P1 | P2 |
|---|---|---|---|
| Registrele IGI | directă (statut legal) | da | da |
| Recensământul 2021 | condiționată (cetățenie, țara nașterii) | da | nu |
| ANOFM | indirectă (cetățenie) | nu | nu |
| Ministerul Educației | indirectă (cetățenie) | nu | nu |
| INS Tempo | niciuna | nu | nu |

P1 = 2 din 5 = 40%; P2 = 1 din 5 = 20%. Lista trebuie completată cu anchetele INS (forța de muncă, EU-SILC) după verificarea chestionarelor; nu am inclus ce nu am verificat.

**Date colectate, dar nepublicate (dovezi pentru Production și Dissemination împreună):**
- Date de anchetă despre refugiații din România se produc, dar de actori internaționali: UNHCR Microdata Library listează 16 anchete (2022–2024, acces licențiat), niciuna făcută de o instituție publică română. Indicatorul pe anchete numără doar anchetele naționale, deci acestea nu intră.
- INS numără persoanele cu protecție temporară în populația rezidentă, dar nu publică câte sunt (nota metodologică, 1.01.2025).
- DGASPC Sector 1 raportează lunar despre copiii refugiați din Ucraina aflați în protecție specială și despre ucrainenii cu certificat de handicap; la nivel național ambele rămân nepublicate (raportul de activitate 2025, p. 32–33).

## 4. Governance and Standards (lectură)

**Întrebarea:** atribuie cadrele legale și de planificare responsabilitatea pentru statisticile despre persoanele strămutate și apatride, inclusiv pentru diseminarea națională?

**Surse:** ODD 17.18.2 (legea statisticii conformă cu Principiile Fundamentale); Programul Statistic Național Anual, aprobat în fiecare an prin Hotărâre de Guvern; legea statisticii (Legea 226/2009); cadrul european (Regulamentul (CE) 862/2007).

**Cum se transferă metoda:** pentru fiecare dintre cele 6 statistici de bază (S1–S6; cele 13 statistici ale diagnosticului pe canale ca variantă extinsă) se codează trei elemente din program: e numit un producător; e declarat un format de diseminare națională (tabel, date deschise, calendar); e fixată o dată de publicare. Aceeași scală 0–3.

**Dovezi verificate pentru România:**
- Programul 2025 (Monitorul Oficial nr. 982 bis/24.10.2025, p. 281) are o intrare IGI, „Statistici privind migrația și protecția internațională”. Obiectivul ei e „colectarea și transmiterea datelor către EUROSTAT”, iar beneficiarul extern e Eurostat. Pentru diseminarea națională declară doar un comunicat de presă.
- Calendarele de publicare INS pentru 2026 nu conțin niciun element despre azil sau protecție.

**Limită:** conformitatea generală cu 17.18.2 nu spune nimic despre aceste populații; testul util e la nivel de intrare, statistică cu statistică.

## 5. Data Financing (lectură)

**Întrebarea:** sunt finanțate produsele statistice despre persoanele strămutate și apatride, iar finanțarea e vizibilă?

**Surse:** ODD 17.18.3 (plan statistic național complet finanțat și în implementare, PARIS21); Programul Național AMIF 2021–2027 și rapoartele anuale de performanță; Programul Statistic Național, unde e listată o lucrare statistică.

**Cum se transferă metoda:** coșul devine o listă de verificare: pentru fiecare statistică, există o linie finanțată (în programul statistic sau într-un program cu finanțare UE) și citează documentul finanțat o sursă statistică pentru propriile cifre?

**Dovezi colectate pentru România:** Programul Național AMIF 2021–2027 conține 8 afirmații statistice, și doar una își numește sursa, Eurostat (testul Data Use de mai sus). Finanțarea statisticilor de migrație și azil nu e vizibilă la nivelul produselor individuale.

**Limită:** bugetele sunt rar publicate pe statistică, deci această lectură e o verificare de fezabilitate, nu un scor.

## 6. Formulele pentru factorii ilustrativi din Background paper (adăugat pe 29.11.2026)

Background paper-ul (p. 2) listează factori ilustrativi pentru fiecare dimensiune. Mai jos, trei dintre ei devin formule cu numărător, numitor, reguli de eligibilitate, exemple de codare și, unde dovezile ne permit, o aplicare pe România. **Unde nu avem dovezi, nu dăm niciun număr.**

### 6.1 Data Use: ponderea documentelor de politici care folosesc substanțial statisticile

Factorul din Background paper: „proportion of relevant national policy and planning documents that substantively reference or use statistics on forcibly displaced and stateless populations”.

**Formula:** U = (documentele eligibile cu cel puțin o folosire statistică substanțială) ÷ (documentele eligibile) × 100.

- **Eligibile:** documentele naționale de politici, planificare sau programare adoptate sau în vigoare în fereastra de referință, al căror subiect include azilul, migrația, integrarea, protecția temporară sau apatridia. Excluse: comunicatele de presă, rapoartele de proiect ale actorilor nestatali și documentele publicate doar ca proiect.
- **Folosire substanțială:** un număr, o rată sau o tendință despre populație, folosite pentru a justifica, ținti sau monitoriza o acțiune (de exemplu un nivel de bază, o țintă sau o estimare a nevoilor). O mențiune a populației fără cifră nu se numără. Nici un câmp de responsabilitate de forma *„Responsabil: MAI prin IGI”*, care a fost eroarea din v1.
- **Varianta strictă U+:** aceeași regulă, dar afirmația trebuie să-și numească și sursa.
- **Exemple de codare:** „În 2025 au fost depuse 1.200 de cereri de azil (IGI)” = substanțial, cu sursă. „România găzduiește refugiați din Ucraina” = nesubstanțial. Un rând de plan de acțiune cu țintă și fără cifră = nesubstanțial.

**Aplicarea pe România (4 documente, regula v2):** 3 din 4 documente conțin cel puțin o afirmație statistică, deci U = 75%. Strategia 2026–2030 și Programul AMIF numesc sursa pentru cel puțin una, deci U+ = 50%. **Atenție:** regula v2 a fost ajustată pe aceleași 50 de propoziții pe care a fost verificată, iar a doua codare a fost asistată de AI. Sunt ilustrații până la codarea eșantionului uman nou (sarcina A).

### 6.2 Data Production: ponderea surselor care permit identificarea

Factorii din Background paper: „proportion of major national censuses and household surveys in which forcibly displaced and stateless populations can be appropriately identified” și „proportion of relevant national administrative data systems that enable the statistical identification…”. Îi păstrăm ca **două rapoarte separate**, ca în document.

**Formule:**
- P-SURV = Σ scorul de identificare pe recensămintele și anchetele majore în gospodării ÷ numărul acestor operațiuni × 100;
- P-ADM = Σ scorul de identificare pe sistemele administrative relevante ÷ numărul acestor sisteme × 100.

**Scorul pe sursă:**
- 1 = identificare directă după statutul legal, conform EGRISS (IRRS, IROSS);
- 0,5 = identificare condiționată printr-o aproximare (cetățenie, țara nașterii, motivul migrației);
- 0 = nicio identificare.

**Surse eligibile:**
- ultimul recensământ;
- anchetele naționale în gospodării din programul oficial (forța de muncă, EU-SILC, bugetele de familie);
- sistemele administrative care înregistrează aceste persoane: registrele de azil și ședere, serviciile de ocupare, educația și starea civilă.

Bazele de date de diseminare, ca TEMPO, nu sunt surse și sunt excluse. Asta diferă de tabelul P1/P2 de mai sus, care includea TEMPO.

**Exemple de codare:**
- registrele IGI înregistrează statutul legal (1);
- recensământul 2021 înregistrează cetățenia și țara nașterii, dar nu statutul de protecție: 0,5 pentru refugiați și ceilalți beneficiari de protecție. Pentru apatrizi e 1, pentru că „Apatrid” e o categorie a întrebării despre cetățenie, cum recomandă IROSS;
- ANOFM și Ministerul Educației identifică ucrainenii doar după cetățenie (0,5, ca aproximare). Conform EGRISS, ele **nu** se numără ca statistici despre refugiați fără o variabilă de statut, deci P-ADM se raportează cu și fără aproximări.

**Aplicarea pe România:**
- P-SURV, 1 operațiune verificată: 0,5 pentru refugiați, 1 pentru apatrizi. Chestionarele anchetei forței de muncă și EU-SILC nu au fost verificate, deci **P-SURV e incomplet și nu se raportează ca măsurătoare**.
- P-ADM, pe cele 3 sisteme verificate (IGI, ANOFM, Ministerul Educației): (1 + 0,5 + 0,5) ÷ 3 = 66,7% cu aproximări, 1 ÷ 3 = 33,3% doar după statutul legal.

### 6.3 Meaningful Participation: ponderea operațiunilor statistice cu consultare formală

Factorul din Background paper: „proportion of relevant national statistical processes, including the preparation or review of the NSDS, in which organizations representing forcibly displaced and stateless populations are formally consulted”.

**Formula:** M = (procesele eligibile cu consultare formală documentată a unei organizații reprezentative) ÷ (procesele eligibile) × 100.

- **Procese eligibile:**
  - pregătirea sau revizuirea strategiei statistice naționale sau a Programului Statistic Național Anual;
  - ultimul recensământ;
  - anchetele naționale care acoperă aceste populații;
  - produsele oficiale de statistică administrativă despre ele.

  Operațiunile conduse de agenții internaționale (de exemplu SEIS) se înregistrează, dar rămân în afara raportului național.
- **Consultare formală:** o înregistrare scrisă (proces-verbal, raport de consultare, listă de respondenți, termeni de referință) care arată că o organizație condusă de refugiați sau comunitară, ori o organizație mandatată să reprezinte aceste persoane, a fost invitată și a răspuns. O consultare publică generală se numără doar dacă o astfel de organizație apare printre respondenți.
- **Organizație reprezentativă:** condusă de persoane strămutate sau apatride ori responsabilă față de ele (de exemplu RLO și CBO din fișa UNHCR). Un ONG de servicii, ca CNRR, se numără într-o variantă separată „societate civilă”, nu în raportul principal.

**Exemple de codare:**
- SEIS 2024 listează CNRR printre producători: o operațiune condusă internațional, doar în varianta „societate civilă”.
- Comitetul de Monitorizare AMIF nu are niciun membru condus de refugiați, dar nu e un proces statistic. Se înregistrează la Governance, nu aici.

**Aplicarea pe România:** **necalculat.** Nu am colectat înregistrările consultărilor pentru procesele statistice naționale (pregătirea programului, recensământul 2021). Pasul următor e cererea lor de la INS și ministere, cu lista eligibilă de mai sus ca numitor.

## De ce abordarea se transferă

- **Aceeași unitate de dovadă peste tot:** un rând de sursă cu URL, dată și stare.
- **Aceeași scală de codare peste tot:** 0–3 cu criterii scrise, gândită pentru doi codori independenți și κ (făcută pentru codurile de diseminare; pentru Data Use, sarcina A are deocamdată un singur fișier de adnotator).
- **Același set de instrumente statistice:** teste exacte și intervale potrivite pentru n mic, corecția Holm și un Monte Carlo pentru ponderi și praguri.
- **Acces independent de țară:** portalurile CKAN, API-urile SDMX și API-ul UNHCR există în multe țări. Se schimbă doar lista canalelor naționale.

## Ipoteze cheie

- Documentele publice reflectă practica reală. Ipoteza e mai slabă pentru Participation, unde multă activitate e informală.
- Documentele de politici în limba națională pot fi scanate după numere și atribuiri de sursă. Expresiile regulate trebuie adaptate pe limbă și validate cu κ.
