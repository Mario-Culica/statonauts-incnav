# Human validation: start here

*English translation of `docs/echipa/START_HERE_HUMAN_VALIDATION.md`. The annotation app's labels are in Romanian; the Romanian label is given in brackets where you need to click it.*

This file is for you and for the colleague who will annotate. The detailed guide to tasks E, V, P, A, R, B, C, D, G and F stays in `docs/echipa/HUMAN_TASKS_START_HERE.md` (English: `docs/echipa/HUMAN_TASKS_START_HERE_EN.md`). This file gives the exact steps, including the new IncNav-X tasks (K, I, O, Q) and the user test.

## 1. Start the app

From the repository folder, run:

```bash
bash run_annotation.sh
```

Without bash, run `python validare/server.py`.

Then open:
- the annotation lab: http://localhost:8770/validare/
- task U (Data Use on new documents, 84 sentences, ≈ 42 min per coder) is in the lab, in the “recommended” and “extended” workloads
- the weights survey (5–10 minutes, 5–10 people outside the team): http://localhost:8770/validare/ponderi.html; then `python data/team4/analysis/v2/ponderi_elicitate.py`
- the IncNav-X app, for context: http://localhost:8770/pages/incnavx.html

## 2. Task order (by impact on validity)

| # | Task | Items | Time per person | Who |
|---|---|---|---|---|
| 1 | **V** · Romania's v2.2 codes | 36 | ≈ 35 min | you (A) and the colleague (B), separately |
| 2 | **E** · D1–D7 coding | 42 | ≈ 55 min | A and B |
| 3 | **Q** · answer key of the user test (before the first participant!) | 14 | ≈ 10 min | A and B |
| 4 | **K** · relation between two figures (Knowledge Graph) | 35 + 3 practice items | ≈ 25 min | A and B |
| 5 | **P** · Bulgaria and Poland pilot | 50 | ≈ 65 min | A and B |
| 6 | **A** and **R** · NLP: precision and recall | 60 + 30 pages | ≈ 85 min | A and B |
| 7 | **I** · invisibility (statistic × reason) | 30 + 2 practice items | ≈ 20 min | A and B |
| 8 | **O** · observatory alerts | 3 + 1 practice item | ≈ 5 min | A and B |
| 8b | **X** · verdicts of the adversarial audit | 20 + 1 practice item | ≈ 15 min | A and B |
| 8c | **Z** · Data Production (is the statistic produced?) | 18 | ≈ 15 min | A and B |
| 8d | **M** · Meaningful Participation (documents) | 6 | ≈ 15 min | A and B (no automatic code) |
| 9 | B, C, D, G, F · the “recommended” workload | — | ≈ 65 min | A and B |
| 10 | **user test** | 14 tasks per participant | ≈ 30–60 min per participant | 5–10 real participants, not team members |

**Total for tasks 1–8d:** about 5 hours 45 minutes per person, over several sessions. The app resumes where you stopped.

## 3. How to work through an item

1. Choose **Annotator A** or **B** and the “recommended” workload (it contains K, I, O, Q, X, Z and M).
2. Read the question, the criterion and the context. Open the source if needed.
3. Choose the option with keys 1–9 and write the **reason**. The reason is mandatory for K, I, O, Q, X, Z, M and E.
4. “Insufficient evidence” is a valid answer. Do not guess.
5. `Enter` submits, `N` jumps to the next unanswered item, `S` skips, `U` marks “unsure”.
6. The first items marked “PRACTICE” show you the correct answer and do not count.
7. The AI code appears **only after you lock the whole task**. Do not look at your colleague's answers until you have both finished.

## 4. What the colleague does, independently

- They receive the repository. For tasks E and P they also receive the data archives (see `docs/echipa/HUMAN_TASKS_START_HERE_EN.md`).
- They choose **Annotator B** and do the same tasks on their own computer.
- They export the file with the “Export the annotations (JSON)” button and put it in `validare/adnotari/B.json`.

## 5. The user test

- **Participants:** people who have **not** worked on the project (students, journalists, NGOs and, if possible, a displaced person). Give them the link `validare/utilizatori.html` on your computer or theirs, with the server running.
- **Before you start:** check the answer key (task Q). If a key is wrong, tell me and I will fix it before the first participant.
- **What we collect:** the page asks for consent and does not collect names, e-mail addresses or IP addresses. Answers are saved in `validare/adnotari/utilizator_<code>.json`. These files are not committed to git.
- **Trial run:** for a trial run, tick “This is a trial run (not included in the results)”. It does not count in the results.
- **What we do not do:** do not help the participant find the answer. Only record whether they asked for help.

## 6. Adjudication

- Open http://localhost:8770/validare/adjudecare.html after you have both locked your tasks.
- You see only the disagreements. Choose the decision together and write the reason.
- The original A and B answers stay unchanged.

## 7. Results and regenerating the deliverables

```bash
python data/team4/analysis/validare/calculeaza_validare.py A B
python data/team4/analysis/incnav_x/retrieval.py
python data/team4/analysis/incnav_x/integrate.py
python data/team4/analysis/incnav_x/offline_demo.py
python tests/test_incnavx.py
```

**What each command computes:**
- **The first:** raw agreement, Cohen's κ (weighted for ordinal codes), Krippendorff's α, Gwet's AC1 and AC2 (quadratic, for ordinal codes), bootstrap intervals by document, human–AI agreement for K, I, O, Q, X and Z, and the v2.2 score recomputed on each coder's codes, with the same engine as the published score.
- **The second:** the user-test metrics (success, correct answer, interpretation errors, drop-out, Kaplan–Meier median time).
- **The last two:** rebuild the IncNav-X results and run the tests.

**Why these metrics:**
- Weighted κ, because the E, P and V codes are ordinal.
- AC1, because several categories are very unbalanced (kappa drops artificially when one category dominates).
- α, because it tolerates items that do not have both codes.
- For K, I, O and Q we report nominal agreement and agreement with the automatic code (the system's precision against a human).

Then tell me you have finished. I will integrate the results into the documents, the card and the deck. If agreement is low, we do not hide it: we analyse the cause and test any revised rule on a new sample.

## 8. What the AI cannot do for you

No annotation is filled in automatically. AI coding is not human validation, and we never present it as such.
