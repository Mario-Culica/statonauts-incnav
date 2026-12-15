# Bonus: methodological extension to other IncNav dimensions · Statonauts (Team 4)

Our method has three parts:
1. an **evidence inventory** (one row per source, with URL, date, HTTP status and format);
2. **rule-based coding** with the evidence attached;
3. **statistical testing** of the claims the codes support.

None of these is specific to dissemination. Below is how each transfers, what we already tested, and which data sources we mapped. Our pilot dimension is **Data Dissemination**; this file covers the other five dimensions as an optional bonus:

| Dimension | Why we propose it | Status | Section |
|---|---|---|---|
| Data Use | Dissemination is only useful if published figures reach policy; our document corpus and rule-based extraction already exist | piloted on Romania (H6) | 1 |
| Meaningful Participation | EGRISS asks that displaced persons take part in the data cycle; our pilot already found who sits on the relevant committees | readout with evidence | 2 |
| Data Production | Our pilot showed statistics that are produced but not published (S3), so the line between producing and releasing must be measurable | readout with an illustrative pilot | 3 |
| Governance and Standards | The Romanian programme assigns IGI's statistics to Eurostat transmission, which explains the dissemination gap | readout with evidence | 4 |
| Data Financing | Funding decides whether national releases can be sustained | readout (feasibility) | 5 |

**No double counting.** The same piece of evidence may serve several dimensions, but each dimension scores it against its own question. "The National Statistical Programme plans only a press release for IGI's statistics" is a *mandate* fact under Governance; the missing national tables are a *release* fact under Dissemination. A fact is scored once per dimension, never twice within one.

## 1. Data Use (piloted)

**Question:** are statistics on displaced and stateless persons used in policy, and is the use traceable?

**Proposed indicators:**
- **U1 Statistical grounding**: statistical statements about these populations per policy document, normalised per 10,000 words.
- **U2 Source traceability**: share of those statements that name a public source.
- **U3 Official-statistics reliance**: share citing the national statistical system or Eurostat, rather than internal administrative counts.
- **U4 Monitoring link**: share of action-plan targets that have a quantified indicator with a named data source.

These statement-level measures describe *how well* statistics are used. The document-level ratio U (§6.1) answers the Background paper's factor, *whether* documents use them. Romania, four documents: **U2 = 4 of 24 statements (16.7%)**: 3 cite IGI and 1 cites Eurostat; **U3 = 1 of 24 (4.2%)**: Eurostat 1, INS 0. **U1 = 3.8** statistical statements per 10,000 words (24 in 63,395 words; by document 0.5, 7.6, 4.6 and 0). **U4 = 4 of 15 (26.7%)**: the AMIF Programme's 15 result indicators all have a 2029 target, but only 4 name a data source (SIMS 3, Eurostat 1); 3 say “national databases”, 2 cite transfer quotas, 1 is a note and 5 state that no data were identified. U4 covers the AMIF Programme only: the 2021–2024 action plan has no target or data-source field, and the 2026–2030 plan (Annex 2) is not yet collected. The U4 coding is AI-assisted and needs a human check. Files: `analysis/statistica/U1_U4_data_use.json`, `analysis/statistica/U4_AMIF_indicatori_rezultat.csv`.

**Romania test (H6, corrected rule):**

| Document | Statistical statements on FDP | Naming a source | Eurostat / INS citations |
|---|---|---|---|
| National Immigration Strategy 2021–2024 (Annex 1) | 1 | 0 | 0 / 0 |
| National Immigration Strategy 2026–2030 (Annex 1) | 15 | 3 | 0 / 0 |
| National AMIF Programme 2021–2027 (v2.0) | 8 | 1 | 1 / 0 |
| AMIF performance report 2024 | 0 | 0 | 0 / 0 |

- Across four documents, only 4 of 24 statistical statements say where the figure comes from (16.7%): three cite IGI, one cites Eurostat, none cites INS. INS appears in the 2026–2030 Strategy only in lists of institutions, never next to a figure.
- With one statement in the 2021–2024 annex, the two strategies cannot be compared.

**Corrected on 3 Dec 2026:** a hand check of all 24 statements found that the rule missed “Conform EUROSTAT, în 2020 în RO au fost înregistrate 6155 cereri azil” (AMIF Programme), and that the earlier “INS 2” counted the name of the institute anywhere in a document. The rule now also accepts “conform/potrivit” followed by a named producer; it gives the same result on the 50-sentence sample. This check was AI-assisted.

**Withdrawn after second coding:** an initial rule reported 56% attribution in 2021–2024 against 8% in 2026–2030 (Fisher p < 10⁻⁹). Coding 50 random sentences by hand showed the result was an artefact:
- all 14 sentences the initial rule counted as “attributed” were action-plan fields reading *“Responsabil: MAI prin IGI”*, so the initial rule vs hand coding gave κ = 0;
- only 4 of the 50 sentences were statistical statements.

The corrected rule (`analysis/data_use_rules.py`) matches the hand coding on that sample.

**Validation:** the second coding was an AI-assisted pass (Claude), not a second human (`analysis/statistica/H6_esantion_dubla_codare.csv`, `analysis/statistica/kappa_validare.json`). The corrected rule was tuned on the same 50 sentences, so a fresh, human-coded sample was needed before U2 could be reported as a measurement. This is also why we keep Data Use as an extension.

**Fresh human check (lab task A, 7 Dec 2026; answers corrected on 9 Dec 2026).** Two professors from the University of Bucharest, Marian Necula and Viorel Mihăilă (annotator C; see `OUTSTANDING_VALIDATION.md` for their profiles), coded 66 sentences blind: 6 calibration and 60 final. The sentences come from 8 groups of documents (AIDA reports, IGI bulletins, surveys, UNHCR, EU and national strategies), in Romanian and English. They did not see the rule's answers, which the lab shows only after an answer is locked.
- The professors judged 18 of the 61 decided sentences to be statistical statements (30%; 95% CI 20–42%); 5 were marked unsure.
- **Precision is perfect.** The rule calls 2 sentences statistical, and both are. It rejects all 43 non-statistical ones, including the page numbers, legal references and policy targets that broke the first rule.
- **Recall is low: 2 of 18 (11%; 95% CI 3–33%).** The rule is written for Romanian, so it finds none of the 10 English statements. In Romanian it finds 2 of 8 (25%). Of the 6 Romanian misses, 4 are percentages from the FRA survey of people who fled Ukraine, worded without a population noun the rule looks for ("21 % față de 31 %"). The other 2 are counts of foreigners in general (for example 661 foreigners returned under escort), which the rule leaves out by design.
- **What this means:** U1 and U (§6.1) are lower bounds, and U2 is measured on the statements the rule finds, which are not all of them. Widening the rule to survey percentages and to English is the next step.
- Task A has one annotator file (C), so it gives no agreement between two independent coders. Results: `validare/rezultate/A_profesor_vs_regula.json`.

**Data sources mapped:**
- National Immigration Strategies 2021–2024 and 2026–2030;
- the National AMIF Programme 2021–2027 and its annual performance reports for 2022–2024 (recovered on retry);
- ANOFM integration report (31.10.2026);
- Ministry of Education report 2024–2025;
- the UNHCR RRP 2025–2026;
- AIDA country reports 2022–2025.

**Caution:** ANOFM and Ministry of Education data identify people by **Ukrainian citizenship, not protection status**. Under EGRISS they cannot be counted as statistics on refugees without a status variable.

## 2. Meaningful Participation (readout)

**Question:** do displaced persons and their organisations take part in the statistical life cycle?

**How the method transfers:**
- Inventory the statistical operations: SEIS 2024 and 2025, the UNHCR Participatory Assessment 2025, the MSNA 2022.
- Code, for each operation, the roles held by refugee-led or community-based organisations: design, testing, collection, validation, dissemination.
- Use the same 0–3 scale: none, consulted, involved in one stage, involved in several stages with documented influence.

**Evidence already collected:**
- SEIS 2024 lists a national NGO (CNRR) among its producers (World Bank microdata catalogue, DDI metadata).
- The RLO/CBO factsheet (November 2026) and the UNHCR Participatory Assessment 2025 document consultation.
- **AMIF Monitoring Committee (member list v3, 2023):** UNHCR Romania is a full member, but no refugee-led or community-based organisation is, and neither is the national statistics office. The committee is not a statistical process, so under the rule in §6.3 this fact is recorded under Governance, not in the Participation ratio.

**Limit:** what is documented shows consultation more often than influence. A second test would need meeting records.

## 3. Data Production (readout)

**Question:** can displaced persons be identified in national sources?

**How the method transfers:**
- Code each national source on whether it has a variable for protection status: the census, the labour force survey, EU-SILC and administrative registers (IGI, ANOFM, Ministry of Education).
- The table-name search we ran on INS TEMPO (1,939 tables, 0 matches for asylum, refugee, protection or statelessness) is a direct, reproducible test. Its limit: a name search misses categories inside a table; stateless persons appear as a citizenship category in POP105B, found at the source check of 3 December 2026.
- The statistical test of H1 (an undocumented subpopulation) also applies to production. It shows the administrative source *can* separate Ukrainian applicants. That is a production capacity the dissemination does not reveal.

**Proposed indicators:** the two ratios of §6.2, which follow the Background paper: **P-SURV** (censuses and household surveys) and **P-ADM** (administrative systems). Romania: P-ADM = 66.7% with proxies and 33.3% by legal status only; P-SURV is not reported because the survey questionnaires were not checked.

*First version, superseded by §6.2:* P1 (sources that can identify the population directly or conditionally) and P2 (sources that identify it by legal status). It counted INS TEMPO as a source, which §6.2 excludes, because a dissemination database is not a source.

| Source | Identification | P1 | P2 |
|---|---|---|---|
| IGI registers | direct (legal status) | yes | yes |
| 2021 Census | conditional (citizenship, country of birth) | yes | no |
| ANOFM | indirect (citizenship) | no | no |
| Ministry of Education | indirect (citizenship) | no | no |
| INS Tempo | none | no | no |

P1 = 2 of 5 = 40%; P2 = 1 of 5 = 20% (superseded; see §6.2). The list must still be completed with INS surveys (labour force survey, EU-SILC) once their questionnaires are checked; we did not include what we did not verify.

**Data collected but not released (evidence for Production and Dissemination together):**
- Survey data on refugees in Romania are produced, but by international actors: the UNHCR Microdata Library lists 16 surveys (2022–2024, licensed access), none run by a Romanian public body. P-SURV counts national surveys only, so they do not enter it.
- INS counts temporary protection holders in the resident population but does not publish how many (methodological note, 1.01.2025).
- DGASPC Sector 1 reports monthly on refugee children from Ukraine in special protection and on Ukrainians with a disability certificate; nationally both remain unpublished (2025 activity report, p. 32–33).

## 4. Governance and Standards (readout)

**Question:** do the legal and planning frameworks assign responsibility for statistics on displaced and stateless persons, including national dissemination?

**Sources:** SDG 17.18.2 (statistics law compliant with the Fundamental Principles); the Annual National Statistical Programme, approved each year by Government Decision; the statistics law (Law 226/2009); the European framework (Regulation (EC) 862/2007).

**How the method transfers:** for each of the 6 core statistics (S1–S6; the 13 statistics of the channel diagnostic as an extended variant), code three items from the programme: is a producer named; is a national dissemination format stated (table, open data, calendar); is a release date set. Code each yes, partial or no, as in the dissemination coding sheet.

**Romania evidence already verified:**
- The 2025 Programme (Official Gazette no. 982 bis/24.10.2025, p. 281) has an IGI entry, “Statistics on migration and international protection”. Its objective is “collecting and transmitting data to EUROSTAT”, and its external beneficiary is Eurostat. For national dissemination it states only a press release.
- The 2026 INS release calendars contain no item on asylum or protection.

**Limit:** general compliance with 17.18.2 says nothing about these populations; the useful test is entry-level, statistic by statistic.

## 5. Data Financing (readout)

**Question:** are the statistical outputs on displaced and stateless persons funded, and is that funding visible?

**Sources:** SDG 17.18.3 (national statistical plan fully funded and under implementation, PARIS21); the National AMIF Programme 2021–2027 and its annual performance reports; the National Statistical Programme, where a statistical work is listed.

**How the method transfers:** the core statistics become a checklist: for each statistic, is there a funded line (in the statistical programme or in an EU-funded programme) and does the funded document cite a statistical source for its own figures?

**Romania evidence already collected:** the National AMIF Programme 2021–2027 contains 8 statistical claims, and only one names its source, Eurostat (Data Use test above). Funding for migration and asylum statistics is not visible at the level of individual outputs.

**Limit:** budgets are rarely published per statistic, so this readout is a feasibility check, not a score.

## 6. Formulas for the Background paper's illustrative factors (added 29.11.2026)

The Background paper (p. 2) lists illustrative factors for each dimension. Below, three of them become formulas with a numerator, a denominator, eligibility rules, coding examples and, where our evidence allows it, an application to Romania. **Where we lack the evidence, we give no number.**

### 6.1 Data Use: share of policy documents that use statistics substantively

Background paper factor: “proportion of relevant national policy and planning documents that substantively reference or use statistics on forcibly displaced and stateless populations”.

**Formula:** U = (eligible documents with at least one substantive statistical use) ÷ (eligible documents) × 100.

- **Eligible:** national policy, planning or programming documents adopted or in force during the reference window whose subject includes asylum, migration, integration, temporary protection or statelessness. Excluded: press releases, project reports by non-state actors, and documents published only in draft.
- **Substantive use:** a number, rate or trend about the population that is used to justify, target or monitor an action (for example a baseline, a target or a needs estimate). A mention of the population without a figure does not count. Neither does a responsibility field such as *“Responsabil: MAI prin IGI”*, which was the initial rule's error.
- **Strict variant U+:** the same rule, but the statement must also name its source.
- **Coding examples:** “In 2025, 1,200 asylum applications were lodged (IGI)” = substantive, with source. “Romania hosts refugees from Ukraine” = not substantive. An action-plan row with a target and no figure = not substantive.

**Romania application (4 documents, corrected rule):** 3 of 4 documents contain at least one statistical statement, so U = 75%. The 2026–2030 Strategy and the AMIF Programme name a source for at least one, so U+ = 50%. **Caveat:** the corrected rule was tuned on the same 50 sentences it was checked on, and the second coding was AI-assisted. The fresh human sample (lab task A, coded by Marian Necula and Viorel Mihăilă, two professors from the University of Bucharest) shows that the rule makes no false detections but misses most statements (recall 11%), so U = 75% and U+ = 50% are lower bounds (§1).

### 6.2 Data Production: share of sources that allow identification

Background paper factors: “proportion of major national censuses and household surveys in which forcibly displaced and stateless populations can be appropriately identified” and “proportion of relevant national administrative data systems that enable the statistical identification…”. We keep them as **two separate ratios**, as the paper does.

**Formulas:**
- P-SURV = Σ identification score over major censuses and household surveys ÷ number of those operations × 100;
- P-ADM = Σ identification score over relevant administrative systems ÷ number of those systems × 100.

**Score per source:**
- 1 = direct identification by legal status, following EGRISS (IRRS, IROSS);
- 0.5 = conditional identification through a proxy (citizenship, country of birth, a reason for migration);
- 0 = no identification.

**Eligible sources:**
- the latest census;
- the national household surveys of the official programme (labour force survey, EU-SILC, household budget survey);
- administrative systems that record these persons: asylum and residence registers, employment services, education and civil registration.

Dissemination databases such as TEMPO are not sources and are excluded. This differs from our earlier P1/P2 table, which included TEMPO.

**Coding examples:**
- IGI registers record the legal status (1).
- The 2021 Census records citizenship and country of birth, but not protection status: 0.5 for refugees and other protection holders. For stateless persons it is 1, because “Apatrid” is a category of the citizenship question, which is how IROSS recommends identifying them.
- ANOFM and the Ministry of Education identify Ukrainians by citizenship only (0.5 as a proxy). Under EGRISS they do **not** count as refugee statistics without a status variable, so P-ADM is reported both with and without proxies.

**Romania application:**
- P-SURV, 1 verified operation: 0.5 for refugees, 1 for stateless persons. The labour force survey and EU-SILC questionnaires were not checked, so **P-SURV is incomplete and not reported as a measurement**.
- P-ADM, over the 3 verified systems (IGI, ANOFM, Ministry of Education): (1 + 0.5 + 0.5) ÷ 3 = 66.7% with proxies, 1 ÷ 3 = 33.3% by legal status only.

### 6.3 Meaningful Participation: share of statistical operations with formal consultation

Background paper factor: “proportion of relevant national statistical processes, including the preparation or review of the NSDS, in which organizations representing forcibly displaced and stateless populations are formally consulted”.

**Formula:** M = (eligible processes with documented formal consultation of a representative organisation) ÷ (eligible processes) × 100.

- **Eligible processes:**
  - the preparation or review of the national statistical strategy or the annual National Statistical Programme;
  - the latest census;
  - national surveys that cover these populations;
  - official administrative-statistics outputs on them.

  Operations led by international agencies (for example SEIS) are recorded but kept outside the national ratio.
- **Formal consultation:** a written record (minutes, a consultation report, a list of respondents, terms of reference) showing that a refugee-led or community-based organisation, or an organisation mandated to represent these persons, was invited and responded. A general public consultation counts only if such an organisation is listed among respondents.
- **Representative organisation:** led by or accountable to displaced or stateless persons (for example the RLOs and CBOs in the UNHCR factsheet). A service NGO such as CNRR counts in a separate “civil society” variant, not in the main ratio.

**Coding examples:**
- SEIS 2024 lists CNRR among its producers: an internationally led operation, civil-society variant only.
- The AMIF Monitoring Committee has no refugee-led member, but it is not a statistical process. It is recorded under Governance, not here.

**Romania application:** **not computed.** We did not collect consultation records for national statistical processes (programme preparation, census 2021). The next step is to request them from INS and the ministries, with the eligible list above as the denominator.

## Why the approach transfers

- **Same unit of evidence everywhere:** a source row with URL, date and status.
- **Same coding logic everywhere:** yes, partial or no with written criteria and the evidence attached, unknown = 0.5 with bounds, designed for two independent coders and κ (done for the dissemination codes; for Data Use, lab task A has one annotator file so far).
- **Same statistical toolkit:** exact tests and intervals suited to small n, Holm correction, and a Monte Carlo with Sobol indices for weights and thresholds.
- **Country-agnostic access:** CKAN portals, SDMX APIs and the UNHCR API exist in many countries. Only the list of national channels changes.

## Key assumptions

- Public documents reflect actual practice. This is weaker for Participation, where much of the activity is informal.
- Policy documents in the national language can be scanned for numbers and source attributions. The regular expressions must be adapted per language and validated with κ.
