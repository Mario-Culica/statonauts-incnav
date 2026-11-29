# Point-loss register, adversarial reviews and institutional action plan

## 1. Point-loss register

Where a demanding judge could still take points off, what we have done and what remains. Ordered by likely impact.

| # | Criterion | Risk | Mitigation already in place | What is still open | Owner |
|---|---|---|---|---|---|
| R1 | Robustness (35) | single human coding; second pass AI-assisted | disclosed everywhere; Validation Lab ready (task E, two blind coders, adjudication, κ/α/AC1) | **two human codings** | team (A + B) 👤 |
| R2 | Scalability (20) | pilot countries coded with AI assistance only | Bulgaria and Poland coded with the unchanged codebook (`PILOT_INTERNATIONAL.md`, `pilot.html`); onboarding template | human check of the pilot cells | team 👤 |
| R3 | Robustness (35) | NLP extraction not validated by humans (0 of 113 sampled sentences extracted) | reported as a finding, not hidden; tasks A–D prepared | tasks A–D | team 👤 |
| R4 | Robustness (35) | thresholds 25/50/75 are conventions | classified in `CODEBOOK.md` §3; Romania sits on a threshold, said openly | — | — |
| R5 | Conceptual (25) | D1 overlaps with Production | decision tree and rule in `CODEBOOK.md` §5; for Romania S3/S4 are produced (sent to Eurostat) | one line in the pitch | speaker |
| R6 | Robustness (35) | unknown evidence scored 0 after retry | codebook L1; Monte Carlo interval 39.7–58.8 | done: bounds 48.7–51.0 (L1) | — |
| R7 | Robustness (35) | no code for justified suppression | do-no-harm flag; codebook L2; task G | — | — |
| R8 | Clarity (20) | pitch not timed | 17 slides with timings, speaker notes, emergency version | **timed rehearsal** | team 👤 |
| R9 | Clarity (20) | H1 needed a clear figure | done: 22-month chart on the “trust” slide | — | — |
| R10 | Robustness (35) | H3b not significant after Holm (p 0.077) | reported as not significant | — | — |
| R11 | Reproducibility (20) | snapshot private (third-party PDFs) | SHA-256 manifest, URLs in `registru_surse.md` | — | — |
| R12 | Bonus | Data Use only document-level, not human-validated | pilot in `5_BONUS_EXTENSION.md` §1 | task B | team 👤 |

## 2. Adversarial reviews (simulated)

These are **simulated** reviews written by the team (with AI assistance) to stress-test the submission. They are not real external reviews.

| Reviewer | Main objection | Our answer | Residual |
|---|---|---|---|
| A · statistician | “Seven components averaged equally is arbitrary.” | Equal weights are a stated convention; Dirichlet weight sensitivity is reported (90% range 39.7–58.9; mean unchanged across α = 0.5–20), plus the mean of the 3 indicators (50.7) and the geometric mean (46.9). | weights not elicited from users |
| B · EGRISS expert | “Is your population list an EGRISS list?” | No: an operational selection of IRRS/ISRS concepts (IROSS §338–339); IDPs not applicable to Romania. | expert sign-off pending |
| C · data protection officer | “Do you reward publishing small cells?” | No: the do-no-harm flag marks cells 1–4; the privacy–utility experiment is synthetic and labelled as such. | done: “protected” code (L2) |
| D · national statistician (INS/IGI) | “The IGI sheet is not wrong, you misread its scope.” | We say the scope is **undocumented**, not wrong; the deviation is temporary (Jul–Aug 2026); clarification request drafted. | institutional answer not received |
| E · reproducibility reviewer | “Can I run it?” | Fresh clone + release + one script → exit 0; 25/25 browser tests. | Linux untested |
| F · policy user | “What should a ministry do on Monday?” | 14 interventions in order, 49.8 → 88.8 → 97.1 → 100; the first phase alone reaches 88.8. | costs not estimated |

## 3. Institutional action plan (no response expected before submission)

| Institution | Request | Why | Effect on score if done |
|---|---|---|---|
| IGI | document the scope of the monthly sheet (“cumulat” vs stock), publish it as open data with metadata | central finding (D2, D6) | coherence and documentation components rise (phase 1 of the simulator) |
| INS | publish the stateless/asylum tables already sent to Eurostat | D1 coverage S3, S4 | D1 and capped D3 rise |
| data.gov.ro | CSV with stable URLs for the existing IGI datasets | D3, D5 | accessibility components rise |
| Government (strategy owners) | cite sources for statistical statements in policy documents | Data Use (bonus) | document-level use indicator |
| All | Romanian + English metadata and a language field | diagnostic (language 0/7) | diagnostic improves |
