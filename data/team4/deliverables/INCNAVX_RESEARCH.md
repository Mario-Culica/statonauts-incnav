# IncNav-X · cercetare: literatură, originalitate, ipoteze, articol

**Statonauts · 1 decembrie 2026.**

## Cât de completă e căutarea

Nu am făcut o căutare sistematică a literaturii (PRISMA). Referințele de mai jos sunt de două feluri:
- **[V]** verificate prin căutare în această sesiune;
- **[C]** lucrări și standarde larg cunoscute, citate din cunoștințe, fără re-verificare în această sesiune. Trebuie verificate înainte de o publicare academică.

Nu pretindem că vreo metodă e „prima din lume”.

## 1. Matricea de originalitate

Gradele de originalitate:
- **A:** algoritmică;
- **M:** metodologică;
- **I:** a integrării;
- **P:** a aplicării la statisticile despre persoane strămutate.

| Direcția | Ce există | Referințe | Ce facem noi | Diferența | Avantajul demonstrat | Limite | Grad |
|---|---|---|---|---|---|---|---|
| I · Knowledge Graph | vocabulare de proveniență și metadate; cuburi de date statistice; validarea formelor; MQA pe data.europa.eu | W3C PROV-O (2013) [C]; SKOS (2009) [C]; DCAT v3 (2024) [C]; SHACL (2017) [C]; SDMX [C]; W3C RDF Data Cube, Recomandare 2014, construit pe modelul SDMX [V]; MQA data.europa.eu: evaluare FAIR a metadatelor DCAT-AP, cu validare SHACL [V] | afirmații statistice cu concept declarat vs dedus, reguli de comparabilitate, subpopulație nedeclarată, schimbare de definiție, rotunjire ca incertitudine | regulile semantice specifice statisticilor de azil și protecție temporară, nu un nou vocabular | tipul problemei: 24 din 24 vs 1 din 24 la compararea numerică (set de dezvoltare); 0 alarme false în BG și PL | etichete AI-assisted; set mic | M, P |
| II · Invisibility | „invizibilitatea” refugiaților în statisticile oficiale, documentată ca problemă; recomandările EGRISS | UN Statistics blog despre invizibilitatea refugiaților [V]; Blitz, despre raportarea apatriei [V]; WEF 2021 [V]; IRRS (2018), IROSS (2023), IRIS (2020) [V pentru IRIS, C pentru celelalte] | o taxonomie operațională în 10 tipuri, cu măști pentru aplicabilitate, confidențialitate și necunoscut, și un indice necompensator | operaționalizarea măsurabilă, separată de producție | Spearman −0,76 cu scorul v2.2; 43% din perechile cu scor egal diferă cu ≥ 10 puncte | profilurile sunt cerințe, nu populații | M, P |
| III · Adversarial | legea lui Goodhart și a lui Campbell; testarea proprietăților indicilor compoziți; testarea adversarială în ML | Goodhart (1975) [C]; Campbell (1979) [C]; Nardo, Saisana, Saltelli, Tarantola, Hoffmann și Giovannini, *Handbook on Constructing Composite Indicators*, OECD/JRC 2008, ISBN 978-92-64-04345-9 [V]; Saltelli et al. (2010) [C] | catalogul atacurilor de diseminare și al controalelor negative; câștigul strategic ΔS − ΔU; căutarea automată de contraexemple | aplicarea la un indice de diseminare, cu o utilitate separată de scor | v2.2 rezistă la 15 atacuri; v2.1 și 5 baseline-uri cad | U e un model, nu o măsurare | M, I |
| IV · Retrieval | evaluarea căutării (MRR, nDCG, P@k); studii de utilizabilitate; supraviețuire pentru timpul până la eveniment | Järvelin și Kekäläinen (2002), nDCG [C]; Manning, Raghavan și Schütze (2008) [C]; Kaplan și Meier (1958) [C] | sarcini cu răspunsul „nu e disponibil” ca răspuns corect; distincția stoc / flux / cumulat ca sarcină de interpretare | evaluarea interpretării, nu doar a găsirii | protocol arhivat, rezultate identice la repetare | fără participanți | M, P |
| V · Digital Twin | gemeni digitali în industrie și, mai recent, în administrația publică; valori Shapley; optimizare multiobiectiv | Grieves și Vickers (2017) [C]; recenzii sistematice despre gemenii digitali în sectorul public: Rullo (2024), *Rivista di Digital Politics* [V], și „Lost in translation”, *Data & Policy*, 2025 [V]; Shapley (1953) [C]; Castro, Gómez și Tejada (2009), Shapley prin eșantionare, *Computers & Operations Research* 36:1726–1730 [V]; Banzhaf (1965) [C] | simulator de intervenții de diseminare cu enumerare exactă, Shapley exact, interacțiuni, dependențe, Pareto și șocuri | optimizarea după acces, nu după scor; interacțiuni măsurate, nu presupuse | la același buget: U 47,4 vs 13,9 | costuri ipotetice; fără dinamică calibrată | I, P |
| VI · Observatory | detectarea punctelor de schimbare; „data observability” în ingineria datelor | Page (1954), CUSUM [C]; Killick, Fearnhead și Eckley (2012), PELT, JASA 107(500) [V]; Adams și MacKay (2007), BOCPD, arXiv:0710.3742 [V] | regula semantică de apartenență (ce populație urmărește un fișier), evaluare walk-forward fără scurgere, alerte explicabile cu stări | detectarea schimbărilor de *raportare*, nu de *populație* | întârziere 0 luni și 0 alarme false; z robust și CUSUM eșuează | un singur eveniment real | M, P |

**Controlul dezvăluirii statistice:** Hundepool, Domingo-Ferrer, Franconi, Giessing, Schulte Nordholt, Spicer și de Wolf, *Statistical Disclosure Control*, Wiley 2012, ISBN 978-1-119-97815-2 [V]. Proiectul folosește principiul echilibrului dintre utilitate și protecție (agregate alternative, P20, P24), nu o regulă unică.

**MQA comparat cu D5 și KG:** MQA evaluează *prezența și conformitatea* metadatelor DCAT-AP pe patru dimensiuni FAIR. O critică recentă arată că un scor MQA bun și conformitatea DCAT-AP sunt aproape independente [V, arXiv]. IncNav-X (D5 și KG) evaluează *corectitudinea semantică* a cifrei față de o referință (subpopulație nedeclarată, stoc vs cumulat), lucru pe care MQA nu îl face.

**Cadrele de comparație** (din proiect, citate în rationale):
- ODIN (Open Data Watch);
- SPI (World Bank);
- GSBPM v5.1 (UNECE);
- EGRISS IRRS, IROSS și IRIS;
- MQA.

**Ce adaugă IncNav-X peste ele:**
- trecerea de la „publicat” la „accesibil și interpretabil corect”;
- detectarea defectelor semantice;
- testarea manipulabilității indicelui însuși.

## 2. Întrebări de cercetare și ipoteze

Toate ipotezele de mai jos sunt **exploratorii**. Au fost formulate după ce am văzut datele României, deci nu sunt preînregistrate.

| | Ipoteza | Dovezile de acum | Cum se confirmă |
|---|---|---|---|
| H1 | disponibilitatea nominală supraestimează accesul efectiv | 66,7 → 0,6 (model) | User Testing Lab, cu mai mulți participanți |
| H2 | auditul semantic vede defecte pe care disponibilitatea și formatul nu le văd | KG: 24/24 tipuri; baseline-urile cad la A05, A07 | sarcina K, pe un set independent |
| H3 | invizibilitatea diferă între populații | RO: protecție temporară 58% vs refugiați 100% sarcini blocate | validarea I; mai multe țări |
| H4 | indicii convenționali pot fi manipulați | indicele fără acoperire +10,2 la A05; volumul la A01–A03 | — (simulat) |
| H5 | găsibilitatea nu garantează interpretarea corectă | U05, U06, U11 (sarcini pregătite) | User Testing Lab |
| H6 | intervențiile au sinergii și dependențe | P1+P10 7,0; P17 depinde de P10 | costuri și efecte reale |
| H7 | monitorizarea continuă vede schimbările mai devreme decât evaluarea statică | 0 vs circa 6 luni (un eveniment) | mai multe evenimente, observatorul programat |
| H8 | sistemul integrat vede probleme pe care modulele individuale nu le văd | 12/12 vs 7/12 pentru scorul singur | o listă de probleme scrisă independent |

## 3. Structura articolului

**Titlul provizoriu:** *Beyond Data Availability: A Semantic, Adversarial and User-Centric Framework for Effective Statistical Inclusion.*

Marcajul **[DE COMPLETAT]** indică secțiunile care așteaptă validarea umană sau experimentele cu utilizatori.

1. **Abstract:** teza; cele șase module; cazul României. [DE COMPLETAT: rezultatele validării]
2. **Introduction:** publicat ≠ inclus; Global Compact on Refugees; EGRISS.
3. **Related work:** §1 de mai sus. [DE COMPLETAT: o căutare sistematică]
4. **Research gap:** indicii de diseminare măsoară existența, nu accesul efectiv și interpretarea.
5. **Research questions:** H1–H8, marcate exploratorii.
6. **Mathematical framework:** lanțul condițional; S, U, SII; proprietățile (`METHODOLOGY_AUDIT_V2.md` §3.1); câștigul strategic; Shapley și Banzhaf.
7. **Architecture:** contractele dintre module (`INCNAVX.md` §2).
8. **Knowledge Graph, Statistical Invisibility, Adversarial evaluation, User-centric retrieval, Digital twin, Continuous observatory:** `INCNAVX.md` §3–8.
9. **Experimental design:** set de dezvoltare vs test; walk-forward; protocolul cu utilizatori; validarea umană (K, I, O, Q, V, E).
10. **Romania case study:** foaia CA; protecția temporară; apatrizii.
11. **International validation:** BG și PL (preliminar). [DE COMPLETAT: un context non-UE]
12. **Results:** acordul dintre doi codori umani orbi: κ 0,65 (D1–D7), 0,50 (verificările pe statistică), 0,49 (codurile pilot); [DE COMPLETAT pentru U empiric]
13. **Ablation studies, Sensitivity analysis:** `INCNAVX.md` §9; Sobol.
14. **Ethical considerations:** do no harm; celulele mici; consimțământul în testul cu utilizatori; fără date personale.
15. **Limitations:** `INCNAVX.md` §12.
16. **Policy implications:** planul optim după acces.
17. **Conclusion.**

## 4. Surse verificate în această sesiune

- UN Statistics Division, „When data inform decisions for improving the lives of refugees and host communities”: https://unstats.un.org/unsd/undataforum/blog/when-data-inform-decisions-for-improving-the-lives-of-refugees
- World Economic Forum, despre refugiați și IDP în statisticile oficiale (2021): https://weforum.org/agenda/2021/11/refugees-internally-displaced-people-data
- Blitz, notă critică despre raportarea statistică a apatriei: https://law.unimelb.edu.au/centres/statelessness/critical-statelessness-studies-blog/statistical-reporting-and-the-representation-of-stateless-people-a-critical-note
- IRIS (Eurostat, manuale și ghiduri, KS-GQ-20-005): https://ec.europa.eu/eurostat/web/products-manuals-and-guidelines/-/ks-gq-20-005
- Adams și MacKay (2007), arXiv:0710.3742: https://arxiv.org/abs/0710.3742
- Killick, Fearnhead și Eckley (2012), JASA 107(500), arXiv:1101.1438: https://arxiv.org/abs/1101.1438
- Hundepool et al. (2012), *Statistical Disclosure Control* (pagina CBS a manualului): https://research.cbs.nl/casc/Handbook.htm
- OECD/JRC (2008), *Handbook on Constructing Composite Indicators*: https://publications.jrc.ec.europa.eu/repository/handle/JRC47008
- W3C, The RDF Data Cube Vocabulary (Recomandare 2014): https://w3.org/TR/vocab-data-cube/
- data.europa.eu, instrumentul MQA: https://data.europa.eu/en/news-events/news/enhancing-metadata-quality-across-europe-introducing-mqa-tool
- Castro, Gómez și Tejada (2009), Shapley prin eșantionare: https://docta.ucm.es/entities/publication/a4e85348-fcc1-41ef-982f-a97b206be358
- „Lost in translation: why digital twins thrive in research but falter in politics and public administration”, *Data & Policy*: https://resolve-he.cambridge.org/core/journals/data-and-policy/article/lost-in-translation-why-digital-twins-thrive-in-research-but-falter-in-politics-and-public-administration/61B0FBDF11A6C9ED7AF7F950E81F6F0C
- Rullo (2024), Paths of digital twins in the public sector: https://www.iris.unina.it/handle/11588/1000634
