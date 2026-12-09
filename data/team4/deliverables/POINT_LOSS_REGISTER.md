# Point-loss register, adversarial reviews and institutional action plan

Current method (1 Dec 2026): Romania **47.2** (90% interval 31.3–67.6; I1 77.5, I2 39.6, I3 24.4), Bulgaria 55.0, Poland 74.1; values from `analysis/v2/rezultate_v2.json`. The earlier method’s figures (Romania 49.8) are labelled as the baseline.

## 1. Point-loss register

Where a demanding judge could still take points off, what we have done and what remains. Ordered by likely impact.

| # | Criterion | Risk | Mitigation already in place | What is still open | Owner |
|---|---|---|---|---|---|
| R1 | Robustness (35) | single human coding; second pass AI-assisted; AI-assisted source audit (not blind) on 3 Dec 2026; human recoding planned | disclosed everywhere; Validation Lab ready (task E, two blind coders, adjudication, κ/α/AC1) | **two human codings** | team (A + B) 👤 |
| R2 | Scalability (20) | pilot countries coded with AI assistance, then by two team members blind and adjudicated | Bulgaria and Poland coded with the unchanged codebook (`PILOT_INTERNATIONAL.md`, `pages/pilot.html`); onboarding template | an outside coder for the pilot cells | team 👤 |
| R3 | Robustness (35) | NLP extraction not validated by humans (0 of 113 sampled sentences extracted) | reported as a finding, not hidden; tasks A–D prepared | tasks A–D | team 👤 |
| R4 | Robustness (35) | thresholds 25/50/75 are conventions | classified in `CODEBOOK.md` §3; the score reports P(≥ 50) directly (Romania 0.38, “low”) | — | — |
| R5 | Conceptual (25) | D1 overlaps with Production | decision tree and rule in `CODEBOOK.md` §5; for Romania S3 is produced (sent to Eurostat) but not published | done: said on the “what is scored” slide | — |
| R6 | Robustness (35) | unknown evidence | unknown = 0.5 with bounds 42.1–55.4; Monte Carlo interval 31.3–67.6 | — | — |
| R7 | Robustness (35) | no code for justified suppression | do-no-harm flag; codebook L2; task G | — | — |
| R8 | Clarity (20) | pitch not timed | 17-slide deck (EN and RO) and two extended decks (30 and 25 slides), all with per-slide timings and speaker notes | **timed rehearsal** | team 👤 |
| R9 | Clarity (20) | H1 needed a clear figure | done: 22-month chart on the “trust” slide | — | — |
| R10 | Robustness (35) | H3b not significant after Holm (p 0.077) | reported as not significant | — | — |
| R11 | Reproducibility (20) | snapshot private (third-party PDFs) | SHA-256 manifest, URLs in `registru_surse.md` | — | — |
| R12 | Bonus | Data Use only document-level, not human-validated | pilot in `5_BONUS_EXTENSION.md` §1 | task B | team 👤 |

## 2. Adversarial reviews (simulated)

These are **simulated** reviews written by the team (with AI assistance) to stress-test the submission. They are not real external reviews.

| Reviewer | Main objection | Our answer | Residual |
|---|---|---|---|
| A · statistician | “Equal weights are arbitrary.” | Equal weights on the 3 indicators are a stated convention. We report Dirichlet weight sensitivity (90% range 31.3–67.6; weights explain most of the variance, Sobol total effect 0.81) and other aggregations: geometric mean 42.1, Mazziotta–Pareto 36.6, minimum 24.4. Poland stays first under every rule; Romania and Bulgaria swap places (Romania above under the arithmetic mean, below under the other three), consistent with their difference not being distinguishable. | weights not elicited from users |
| B · EGRISS expert | “Is your population list an EGRISS list?” | No: an operational selection of IRRS/ISRS concepts (IROSS §338–339). IDPs (S7) are added where they exist; not applicable to Romania. | expert sign-off pending |
| C · data protection officer | “Do you reward publishing small cells?” | The score alone can (up to +5 through D4 in the adversarial test), so protection is a separate do-no-harm flag beside every score that marks cells 1–4; the privacy–utility experiment is synthetic and labelled as such. | done: “protected” code (L2) |
| D · national statistician (INS/IGI) | “The IGI sheet is not wrong, you misread its scope.” | We say the scope is **undocumented**, not wrong; the deviation is temporary (Jul–Aug 2026); the questions for IGI are listed in `OUTSTANDING_VALIDATION.md` §2. | institutional answer not received |
| E · reproducibility reviewer | “Can I run it?” | Fresh clone + release + one script → exit 0; in the browser, reproduction 4/4 and audit 3/3; on GitHub, every push runs the checks on Linux (Python 3.9 and 3.12, Node, Chromium). | Windows and Linux (CI) tested; macOS only partly |
| F · policy user | “What should a ministry do on Monday?” | 18 proposals in order: 47.2 → 84.6 (first 12) → 92.9 (14) → 100 (18). The first 12 mostly publish and document statistics already produced. | real costs not estimated |

## 3. Institutional action plan (no response expected before submission)

| Institution | Request | Why | Effect on score if done |
|---|---|---|---|
| IGI | document the scope of the monthly sheet (“cumulat” vs stock), publish it as open data with metadata | central finding (D2, D6) | coherence and documentation components rise (phase 1 of the simulator) |
| INS | publish the stateless/asylum tables already sent to Eurostat | D1 coverage S3; S4 as a structured table | D1 to D4 rise |
| data.gov.ro | CSV with stable URLs for the existing IGI datasets | D3, D5 | accessibility components rise |
| Government (strategy owners) | cite sources for statistical statements in policy documents | Data Use (bonus) | document-level use indicator |
| All | Romanian + English metadata and a language field | diagnostic (language 0/8) | diagnostic improves |
