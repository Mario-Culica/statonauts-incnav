# Dimension card · IncNav Data Use · Statonauts (Team 4) · bonus

**Question:** are statistics on forcibly displaced and stateless persons used in national policy, and can a reader trace where each figure comes from?

**Why this dimension:** dissemination only matters if the published figures reach decisions. It reuses our evidence inventory, rule-based coding and document corpus, so it is the natural next step after Data Dissemination.

**Boundary:** Dissemination asks whether a statistic is released usably; Data Use starts once a number is in a policy document. A fact is scored once per dimension.

## Indicators

| Indicator | Definition | Romania |
|---|---|---|
| **U** document-level use (Background paper factor) | eligible policy documents with at least one substantive statistical use ÷ eligible documents | **75%** (3 of 4) |
| **U+** strict variant | the same, but the statement also names its source | **50%** (2 of 4) |
| **U2** source traceability | statistical statements that name a public source | **16.7%** (4 of 24; IGI 3, Eurostat 1) |
| **U3** official-statistics reliance | statements citing the national statistical system or Eurostat | **4.2%** (1 of 24; Eurostat 1, INS 0) |
| **U1** statistical grounding | statistical statements per 10,000 words | **3.8** (24 in 63,395 words) |
| **U4** monitoring link | AMIF Programme result indicators with a 2029 target and a named data source | **26.7%** (4 of 15; SIMS 3, Eurostat 1) |

**Documents (in force, 2021–2030):** National Immigration Strategies 2021–2024 and 2026–2030 (Annex 1), National AMIF Programme 2021–2027, AMIF performance report 2024.

**Substantive use:** a number, rate or trend used to justify, target or monitor an action. A mention without a figure does not count, nor does a responsibility field (“Responsabil: MAI prin IGI”).

## Reading for Romania

- Most policy documents use figures (U 75%), but readers can rarely trace them: 4 of 24 statements name a source (IGI 3, Eurostat 1), and none cites INS.
- With one statement in the 2021–2024 annex, the two strategies cannot be compared over time.
- Of the AMIF Programme's 15 targets, 4 name a data source and 5 state that no data were identified.

## Limits

- Four documents only; no composite score is given.
- U4 covers the AMIF Programme only: the 2021–2024 action plan has no target or data-source field, and the 2026–2030 plan (Annex 2) is not yet collected. The U4 coding is AI-assisted and needs a human check.
- The extraction rule was corrected after a hand check showed the first rule counted responsibility fields (κ = 0); the corrected rule was tuned on the same 50 sentences, and the second coding was AI-assisted. A fresh human-coded sample (lab task A, 66 sentences coded blind by two professors from the University of Bucharest (Marian Necula and Viorel Mihăilă), 7 Dec 2026) found no false detections (2 of 2 correct) but low recall: 2 of 18 statistical statements (11%; Romanian 2 of 8, English 0 of 10; answers corrected on 9 Dec 2026). The counts are therefore lower bounds.

**Details:** `5_BONUS_EXTENSION.md` §1 and §6.1; rules in `analysis/data_use_rules.py`.
