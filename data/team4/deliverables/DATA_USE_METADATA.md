# Indicator metadata sheet · IncNav Data Use (bonus) · Statonauts (Team 4)

The fields follow the UNHCR Global Data Service presentation *Indicators: Concepts, Methods and Use* (Romania Datathon, 27 Nov 2026), as in `INDICATOR_METADATA.md` for Data Dissemination. Values are those of `5_BONUS_EXTENSION.md` §1 and §6.1, `analysis/statistica/U1_U4_data_use.json` and `analysis/statistica/U4_AMIF_indicatori_rezultat.csv`. This is an exploratory test of the method on Romania, not an official IncNav assessment.

## 1. The indicator set at a glance

| | QUESTION it answers | WHAT | HOW MUCH (Romania) | FORM |
|---|---|---|---|---|
| **U** document-level use | Are statistics on these populations used in policy? | share of eligible policy documents with at least one substantive statistical use (the Background paper's factor) | **75%** (3 of 4) | proportion |
| **U+** strict variant | Is that use traceable? | the same, and the statement names its source | **50%** (2 of 4) | proportion |
| **U1** statistical grounding | How much do documents rely on figures? | statistical statements per 10,000 words | **3.8** (24 in 63,395 words) | rate; a descriptor, not an evaluation |
| **U2** source traceability | Can a reader trace each figure? | statements that name a public source ÷ statements | **16.7%** (4 of 24: IGI 3, Eurostat 1) | proportion |
| **U3** official-statistics reliance | Do documents rely on official statistics? | statements citing the national statistical system or Eurostat ÷ statements | **4.2%** (1 of 24: Eurostat 1, INS 0) | proportion |
| **U4** monitoring link | Are policy targets measurable from a named source? | result indicators with a target and a named data source ÷ result indicators | **26.7%** (4 of 15, AMIF Programme) | proportion |

**Who and where:** national policy, planning and programming documents of Romania. **When:** documents in force 2021–2030.

## 2. Metadata, field by field

### What is measured

| Field | Content |
|---|---|
| **Definition and rationale** | U is the Background paper's illustrative factor for Data Use (p. 2): “proportion of relevant national policy and planning documents that substantively reference or use statistics on forcibly displaced and stateless populations”. U+ and U1–U4 describe *how well* figures are used: whether they are traceable, official and tied to measurable targets. |
| **Concepts and population coverage** | *Substantive use:* a number, rate or trend about forcibly displaced or stateless persons used to justify, target or monitor an action. A mention without a figure does not count, nor does a responsibility field (“Responsabil: MAI prin IGI”). *Public source:* the statement names the producer or publication of the figure (IGI, INS, Eurostat, UNHCR and others). *Named data source* (U4): a specific system or producer (SIMS, Eurostat); “national databases” without a name does not count. |
| **Eligibility** | national policy, planning or programming documents in force in the window whose subject includes asylum, migration, integration, temporary protection or statelessness. Excluded: press releases, non-state project reports, drafts. |
| **Unit** | U, U+, U2, U3, U4: percent; U1: statements per 10,000 words |

### How it is produced

| Field | Content |
|---|---|
| **Method of computation** | Statements are found by the rule in `analysis/data_use_rules.py`: a sentence with a term for these populations and a quantity next to a population noun, excluding action-plan scaffolding; a source is detected by named producers after phrases such as “conform”, “potrivit” or “la nivelul IGI au fost înregistrate”. U and U+ count documents; U2 and U3 count statements; U1 divides statements by the words of the PDF text; U4 reads the “Source of data” column of the AMIF Programme's result-indicator tables. No composite score is computed. |
| **Data source and collection method** | four public documents, downloaded from official sites on 24 Nov 2026: National Immigration Strategies 2021–2024 and 2026–2030 (Annex 1), National AMIF Programme 2021–2027 (v2.0), AMIF performance report 2024. No new data collection and no personal data. |
| **Data provider and compiling organisation** | providers: the Government of Romania (strategies) and the AMIF managing authority, the Ministry of Internal Affairs, Directorate for External Funds (programme and report); compiled by Statonauts (Team 4) for the UNHCR Datathon 2026. |
| **Validation and quality assurance** | A first rule was withdrawn after 50 random sentences were coded a second time (κ = 0: it counted responsibility fields). The corrected rule matches that second coding on the same 50 sentences, but it was tuned on them, so this is not independent validation. A hand check of all 24 statements on 3 Dec 2026 found one missed source (“Conform EUROSTAT, …”) and corrected U+, U2 and U3. The second coding, the hand check and the U4 coding were AI-assisted. A fresh human-coded sample (lab task A) was coded blind by two professors from the University of Bucharest (Marian Necula and Viorel Mihăilă) on 7 Dec 2026: 66 sentences, no false detections (2 of 2) but recall 2 of 18 (11%; answers corrected on 9 Dec 2026), so the counts are lower bounds. A human check of the U4 coding and a second independent coder on task A are still to do. |

### When and where it applies

| Field | Content |
|---|---|
| **Reference period** | documents in force 2021–2030; statements coded 3 Dec 2026 |
| **Geographic coverage** | national (Romania). Other countries need rules in their language. |
| **Frequency** | proposed: recode when a strategy or programme is adopted, and each year for the AMIF performance reports |
| **Available disaggregations** | by document (statements 1, 15, 8 and 0; sourced 0, 3, 1 and 0) and by source named (IGI 3, Eurostat 1). By population group (asylum, temporary protection, stateless persons) the statements could be split, but this is not done. |
| **Date of latest update** | 3 December 2026 |

### How it should be used

| Field | Content |
|---|---|
| **Interpretation and appropriate uses** | U answers whether documents use figures at all; U+, U2 and U3 show whether a reader can check them; U4 shows whether targets can be monitored. Appropriate uses: a conversation with policy owners about citing sources and naming data sources for targets. |
| **Not appropriate for** | ranking countries or documents; judging whether a policy is good; concluding that a figure is wrong. A high U1 does not mean better use: a longer statistical annex raises it. |
| **Comparability** | over time: not yet, since the 2021–2024 Strategy has one statement and the 2026–2030 Strategy fifteen; across countries: the definitions transfer, the rule does not (it reads Romanian only). |
| **Data gaps, adjustments and limitations** | four documents only; the rule reads Romanian, while the AMIF Programme's template headings and indicator tables are in English, so English statements can be missed; two of the 24 statements are long passages around objective headings in the AMIF Programme rather than clean sentences; U4 covers the AMIF Programme only, because the 2021–2024 action plan has no target or data-source field and the 2026–2030 action plan (Annex 2) is not yet collected. No imputation or weighting. |
| **Related or complementary indicators** | Data Dissemination I1 (a statistic that is not released cannot be cited); the Background paper's factors for the other dimensions (`5_BONUS_EXTENSION.md` §6) |

## 3. The seven selection criteria

| Criterion | Our answer | Weak point |
|---|---|---|
| **1. Conceptually relevant** | U is the Background paper's factor; U+, U2, U3 and U4 measure traceability and monitoring, which the factor does not | U1 measures density, not quality of use, so it is kept as a descriptor |
| **2. Clear and measurable** | numerator, denominator, eligibility and coding examples for each measure; “public source” and “named data source” are defined above | the line between a named and a generic source still needs a human coder's judgement in edge cases |
| **3. Methodologically sound** | a written rule, a withdrawn first version with the reason, a hand check of every statement | no agreed standard for coding policy use; the rule was tuned on its validation sample; coding so far AI-assisted |
| **4. Feasible** | public documents only; no new data collection | each new country needs a rule in its language |
| **5. Comparable and can be disaggregated** | by document and by source; the definitions work for any country | too few statements for comparison over time; not yet split by population group |
| **6. Sustainable and do no harm** | public documents, no personal data, no risk to the people counted | strategies change every four or five years, so the series is sparse |
| **7. Useful** | it points to concrete fixes: 5 of the AMIF Programme's 15 targets state that no data were identified, and only 1 of 24 statements cites official statistics | four documents are a test, not a measurement |
