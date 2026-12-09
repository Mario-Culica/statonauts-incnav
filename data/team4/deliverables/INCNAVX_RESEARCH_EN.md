# IncNav-X · research: literature, originality, hypotheses, paper

**Statonauts · 1 December 2026.** *English translation of `INCNAVX_RESEARCH.md`.*

## How complete the search is

We did not run a systematic literature search (PRISMA). The references below are of two kinds:
- **[V]** verified by a search in this session;
- **[C]** widely known works and standards, cited from knowledge, not re-verified in this session. They must be checked before any academic publication.

We do not claim that any method is “the first in the world”.

## 1. Originality matrix

Grades of originality:
- **A:** algorithmic;
- **M:** methodological;
- **I:** integration;
- **P:** application to statistics on displaced persons.

| Direction | What exists | References | What we do | The difference | Demonstrated advantage | Limits | Grade |
|---|---|---|---|---|---|---|---|
| I · Knowledge Graph | provenance and metadata vocabularies; statistical data cubes; shape validation; MQA on data.europa.eu | W3C PROV-O (2013) [C]; SKOS (2009) [C]; DCAT v3 (2024) [C]; SHACL (2017) [C]; SDMX [C]; W3C RDF Data Cube, 2014 Recommendation, built on the SDMX model [V]; data.europa.eu MQA: FAIR assessment of DCAT-AP metadata, with SHACL validation [V] | statistical claims with a declared vs inferred concept, comparability rules, undeclared subpopulation, change of definition, rounding as uncertainty | semantic rules specific to asylum and temporary-protection statistics, not a new vocabulary | problem type: 24 of 24 vs 1 of 24 for numeric comparison (development set); 0 false alarms in BG and PL | AI-assisted labels; small set | M, P |
| II · Invisibility | the “invisibility” of refugees in official statistics, documented as a problem; the EGRISS recommendations | UN Statistics blog on the invisibility of refugees [V]; Blitz, on the reporting of statelessness [V]; WEF 2021 [V]; IRRS (2018), IROSS (2023), IRIS (2020) [V for IRIS, C for the others] | an operational taxonomy of 10 types, with masks for applicability, confidentiality and unknown, and a non-compensatory index | a measurable operationalisation, separate from production | Spearman −0.76 with the v2.2 score; 43% of pairs with equal scores differ by ≥ 10 points | the profiles are requirements, not populations | M, P |
| III · Adversarial | Goodhart's law and Campbell's law; property testing of composite indices; adversarial testing in ML | Goodhart (1975) [C]; Campbell (1979) [C]; Nardo, Saisana, Saltelli, Tarantola, Hoffmann and Giovannini, *Handbook on Constructing Composite Indicators*, OECD/JRC 2008, ISBN 978-92-64-04345-9 [V]; Saltelli et al. (2010) [C] | a catalogue of dissemination attacks and negative controls; the strategic gain ΔS − ΔU; automatic counterexample search | application to a dissemination index, with a utility separate from the score | v2.2 withstands 15 attacks; v2.1 and 5 baselines fail | U is a model, not a measurement | M, I |
| IV · Retrieval | search evaluation (MRR, nDCG, P@k); usability studies; survival analysis for time to event | Järvelin and Kekäläinen (2002), nDCG [C]; Manning, Raghavan and Schütze (2008) [C]; Kaplan and Meier (1958) [C] | tasks where “not available” is the correct answer; the stock / flow / cumulative distinction as an interpretation task | evaluates interpretation, not only finding | archived protocol, identical results on repeat | no participants yet | M, P |
| V · Digital Twin | digital twins in industry and, more recently, in public administration; Shapley values; multi-objective optimisation | Grieves and Vickers (2017) [C]; systematic reviews of digital twins in the public sector: Rullo (2024), *Rivista di Digital Politics* [V], and “Lost in translation”, *Data & Policy*, 2025 [V]; Shapley (1953) [C]; Castro, Gómez and Tejada (2009), Shapley by sampling, *Computers & Operations Research* 36:1726–1730 [V]; Banzhaf (1965) [C] | a simulator of dissemination interventions with exact enumeration, exact Shapley values, interactions, dependencies, Pareto front and shocks | optimises for access, not for the score; interactions are measured, not assumed | at the same budget: U 47.4 vs 13.9 | hypothetical costs; no calibrated dynamics | I, P |
| VI · Observatory | change-point detection; “data observability” in data engineering | Page (1954), CUSUM [C]; Killick, Fearnhead and Eckley (2012), PELT, JASA 107(500) [V]; Adams and MacKay (2007), BOCPD, arXiv:0710.3742 [V] | a semantic membership rule (which population a file tracks), walk-forward evaluation without leakage, explainable alerts with states | detects changes in *reporting*, not in *population* | 0-month delay and 0 false alarms; robust z and CUSUM fail | a single real event | M, P |

**Statistical disclosure control:** Hundepool, Domingo-Ferrer, Franconi, Giessing, Schulte Nordholt, Spicer and de Wolf, *Statistical Disclosure Control*, Wiley 2012, ISBN 978-1-119-97815-2 [V]. The project uses the principle of balancing utility and protection (alternative aggregates, P20, P24), not a single rule.

**MQA compared with D5 and the KG:** MQA assesses the *presence and conformity* of DCAT-AP metadata on four FAIR dimensions. A recent critique shows that a good MQA score and DCAT-AP conformity are almost independent [V, arXiv]. IncNav-X (D5 and the KG) assesses the *semantic correctness* of a figure against a reference (undeclared subpopulation, stock vs cumulative), which MQA does not do.

**Comparison frameworks** (from the project, cited in the rationale):
- ODIN (Open Data Watch);
- SPI (World Bank);
- GSBPM v5.1 (UNECE);
- EGRISS IRRS, IROSS and IRIS;
- MQA.

**What IncNav-X adds to them:**
- the move from “published” to “accessible and correctly interpretable”;
- detection of semantic defects;
- testing whether the index itself can be manipulated.

## 2. Research questions and hypotheses

All hypotheses below are **exploratory**. They were formulated after we had seen Romania's data, so they are not pre-registered.

| | Hypothesis | Current evidence | How it is confirmed |
|---|---|---|---|
| H1 | nominal availability overestimates effective access | 66.7 → 0.6 (model) | User Testing Lab, with more participants |
| H2 | the semantic audit sees defects that availability and format do not | KG: 24/24 types; the baselines fail at A05, A07 | task K, on an independent set |
| H3 | invisibility differs between populations | RO: temporary protection 58% vs refugees 100% of tasks blocked | validation of task I; more countries |
| H4 | conventional indices can be manipulated | index without coverage +10.2 at A05; volume at A01–A03 | — (simulated) |
| H5 | findability does not guarantee correct interpretation | U05, U06, U11 (tasks prepared) | User Testing Lab |
| H6 | interventions have synergies and dependencies | P1 + P10 7.0; P17 depends on P10 | real costs and effects |
| H7 | continuous monitoring sees changes earlier than static assessment | 0 vs about 6 months (one event) | more events, the scheduled observatory |
| H8 | the integrated system sees problems that the individual modules do not | 12/12 vs 7/12 for the score alone | a problem list written independently |

## 3. Paper structure

**Working title:** *Beyond Data Availability: A Semantic, Adversarial and User-Centric Framework for Effective Statistical Inclusion.*

The marker **[TO BE COMPLETED]** shows sections that wait for human validation or user experiments.

1. **Abstract:** the thesis; the six modules; the Romania case. [TO BE COMPLETED: validation results]
2. **Introduction:** published ≠ included; Global Compact on Refugees; EGRISS.
3. **Related work:** §1 above. [TO BE COMPLETED: a systematic search]
4. **Research gap:** dissemination indices measure existence, not effective access and interpretation.
5. **Research questions:** H1–H8, marked exploratory.
6. **Mathematical framework:** the conditional chain; S, U, SII; the properties (`METHODOLOGY_AUDIT_V2.md` §3.1); the strategic gain; Shapley and Banzhaf.
7. **Architecture:** the contracts between modules (`INCNAVX_EN.md` §2).
8. **Knowledge Graph, Statistical Invisibility, Adversarial evaluation, User-centric retrieval, Digital twin, Continuous observatory:** `INCNAVX_EN.md` §3–8.
9. **Experimental design:** development set vs test set; walk-forward; the user protocol; human validation (K, I, O, Q, V, E).
10. **Romania case study:** the CA sheet; temporary protection; stateless persons.
11. **International validation:** BG and PL (codes checked by two people and adjudicated). [TO BE COMPLETED: a non-EU context]
12. **Results:** inter-coder agreement between two blind human coders: κ 0.65 (D1–D7), 0.50 (per-statistic checks), 0.49 (pilot codes); [TO BE COMPLETED for empirical U]
13. **Ablation studies, Sensitivity analysis:** `INCNAVX_EN.md` §9; Sobol.
14. **Ethical considerations:** do no harm; small cells; consent in the user test; no personal data.
15. **Limitations:** `INCNAVX_EN.md` §12.
16. **Policy implications:** the access-optimal plan.
17. **Conclusion.**

## 4. Sources verified in this session

- UN Statistics Division, “When data inform decisions for improving the lives of refugees and host communities”: https://unstats.un.org/unsd/undataforum/blog/when-data-inform-decisions-for-improving-the-lives-of-refugees
- World Economic Forum, on refugees and IDPs in official statistics (2021): https://weforum.org/agenda/2021/11/refugees-internally-displaced-people-data
- Blitz, a critical note on the statistical reporting of statelessness: https://law.unimelb.edu.au/centres/statelessness/critical-statelessness-studies-blog/statistical-reporting-and-the-representation-of-stateless-people-a-critical-note
- IRIS (Eurostat, manuals and guidelines, KS-GQ-20-005): https://ec.europa.eu/eurostat/web/products-manuals-and-guidelines/-/ks-gq-20-005
- Adams and MacKay (2007), arXiv:0710.3742: https://arxiv.org/abs/0710.3742
- Killick, Fearnhead and Eckley (2012), JASA 107(500), arXiv:1101.1438: https://arxiv.org/abs/1101.1438
- Hundepool et al. (2012), *Statistical Disclosure Control* (the handbook's CBS page): https://research.cbs.nl/casc/Handbook.htm
- OECD/JRC (2008), *Handbook on Constructing Composite Indicators*: https://publications.jrc.ec.europa.eu/repository/handle/JRC47008
- W3C, The RDF Data Cube Vocabulary (2014 Recommendation): https://w3.org/TR/vocab-data-cube/
- data.europa.eu, the MQA tool: https://data.europa.eu/en/news-events/news/enhancing-metadata-quality-across-europe-introducing-mqa-tool
- Castro, Gómez and Tejada (2009), Shapley by sampling: https://docta.ucm.es/entities/publication/a4e85348-fcc1-41ef-982f-a97b206be358
- “Lost in translation: why digital twins thrive in research but falter in politics and public administration”, *Data & Policy*: https://resolve-he.cambridge.org/core/journals/data-and-policy/article/lost-in-translation-why-digital-twins-thrive-in-research-but-falter-in-politics-and-public-administration/61B0FBDF11A6C9ED7AF7F950E81F6F0C
- Rullo (2024), Paths of digital twins in the public sector: https://www.iris.unina.it/handle/11588/1000634
