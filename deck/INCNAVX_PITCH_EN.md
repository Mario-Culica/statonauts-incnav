# IncNav-X · presentation materials

**Central idea:** *Published statistics do not necessarily imply effective statistical inclusion.*

**The main pitch** stays the 15-minute deck (17 slides, v2.2 score of 45.8). IncNav-X appears only in annex slide 18 and here. The mathematical details are in `data/team4/deliverables/INCNAVX_EN.md`.

## 1. Short version (3 minutes, on request)

| Time | What you say | What you show |
|---|---|---|
| 0:00–0:30 | “The score tells us whether the figures exist. We wanted to see whether people can also use them.” | slide 18 |
| 0:30–1:00 | “In July 2026, in the month of release, the observatory saw that the ‘asylum applications’ sheet no longer counts Ukrainians only, but everyone. In September it went back. There is no note in the file.” | `pages/incnavx.html#jury`, step 2 |
| 1:00–1:30 | “The graph explains it: the label says ‘all citizenships’, but the figure is the Ukrainians’. The type of problem is identified correctly in 24 of 24 cases; a simple numeric comparison gets 1 of 24.” | step 3 |
| 1:30–2:00 | “The result: 61.5% of asylum applications and the whole temporary-protection stock are missing from the open data.” | step 4 |
| 2:00–2:30 | “An index without coverage would give +10.2 points to a perfect file covering 2% of the people. v2.2 gives +0.2.” | step 5 |
| 2:30–3:00 | “For the same budget, the plan chosen for access unlocks 3.8 times more than the plan chosen for the score. The first lever: correct definitions. The costs are hypothetical, and access is a model, not a test with people.” | step 6 |

## 2. Live demonstration

1. Start the server with `python validare/server.py` and open `http://localhost:8770/pages/incnavx.html`.
2. **Dashboard:** the three countries, the v2.2 score against SII.
3. **Knowledge Graph:** pick `CA-2026-08` and show its neighbours and relations.
4. **Intervention simulator:** press “Find the optimal plan”, then switch the priority to the score and compare scenarios A and B.
5. **Observatory:** the walk-forward table.

## 3. Offline backup demonstration

Double-click `pages/incnavx_offline.html`. It works without a server and without internet (tested with the network blocked). Every section works, including the optimisation in the simulator.

## 4. Hard questions and evidence-based answers

| Question | Answer | Evidence |
|---|---|---|
| “Is U made up?” | It is a model built from the same codes, conjunctive (a stage at zero blocks the task). It is called a model everywhere; the user test will calibrate it. | `INCNAVX_EN.md` §1, §6 (U1–U4) |
| “Where do the costs come from?” | They are hypothetical, with ranges. The conclusion holds across 400 cost draws and for the “partial” value anywhere between 0.35 and 0.65 (100% of draws). | `twin.json`, `twin_ext.json` |
| “The benchmark is self-built.” | Yes: the reference series are real, the national ones are synthetic. There are three sets (RO, BG, PL), and the procedural deviation is declared. | `benchmarks.json` |
| “Does it work outside the EU?” | Screening only: Ukraine, with 3.7 million IDPs, has the statistic findable on its portal; Serbia returns no results; Moldova cannot be measured. It is a screening, not an audit. | `international.json` |
| “Why not change the headline score?” | IncNav-X is an extension. The v2.2 score stays comparable and reproducible. | `METHODOLOGY_AUDIT_V2.md` |
| “Who validated it?” | Nobody yet. The lab has 12 tasks ready, and no result is presented as validated. | `docs/echipa/START_HERE_HUMAN_VALIDATION_EN.md` |

## 5. Extended academic version

The paper structure is in `data/team4/deliverables/INCNAVX_RESEARCH_EN.md` §3. The full technical content is in `INCNAVX_EN.md`. Sections marked “[TO BE COMPLETED]” wait for human validation and the user tests.
