# Pitch rehearsal (15 minutes)

Open `deck/en/index.html` and press “Speaker notes”. Time every rehearsal. The target is to finish “Close” at 15:00 without rushing the last three slides.

| # | Slide | Time | Key sentence |
|---|---|---|---|
| 1 | Cover | 0:00–0:45 | Who we are and which dimension we chose |
| 2 | Hook | 0:45–2:00 | “35.5 out of 100. The system is built for Eurostat.” |
| 3 | What UNHCR asks | 2:00–3:00 | What the Task Outline asks: open format, timeliness, disaggregation |
| 4 | The EGRISS basket | 3:00–4:00 | 6 core statistics, plus 13 in the diagnostic basket |
| 5 | The method | 4:00–5:30 | 3 indicators (I1 = D1, D7; I2 = D2, D5, D6; I3 = D3, D4); one defect, one component; each release credited for the share of the population it covers |
| 6 | The result | 5:30–7:00 | The profile and the channel gap, 48 against 66 |
| 7 | Disaggregation | 7:00–8:00 | Sex and age yes, counties and disability no |
| 8 | The map | 8:00–8:45 | Where local decisions are made, the data are missing |
| 9 | Time | 8:45–9:30 | More regular, not faster |
| 10 | Trust | 9:30–9:50 | The asylum file counts only Ukrainians, without saying so |
| 11 | Language | 9:50–10:15 | 0 of 7, and we gave the results back in Ukrainian |
| 12 | Scale | 10:15–11:00 | 31 countries, automatically on the international channel |
| 13 | AI | 11:00–11:30 | Demo: “What data does Timiș have?” |
| 14 | Robustness | 11:30–12:30 | 19.2–51.4; “low” in 93% of the scenarios; said openly |
| 15 | Recommendations | 12:30–13:45 | “One line in the National Statistical Programme”, no new data |
| 16 | Close | 13:45–15:00 | “The data exist. They just need to reach home.” |
| 17 | Demo backup | — | Only if the live demo fails |
| 18 | IncNav-X (annex) | — | Only if the jury asks; short version in `deck/INCNAVX_PITCH_EN.md` |

## Before the presentation

- **Demo:** open the app locally (`python validare/server.py`, then `http://localhost:8770/explorator.html`). Clear the assistant history (the restart button) and try the question “What data does Timiș have?” once.
- **Backup:** if it fails, go straight to slide 17. For IncNav-X, `incnavx_offline.html` works without a server or internet.
- **Internet:** the assistant needs no internet for its answers, only for the fonts.

## Likely jury questions

**“Why 35.5?” (the prepared answer, say it as it is)** Because Romania releases at home only part of what it produces, and a release gets credit only for the share of the population it covers. Four of the six core statistics have a national release; pending applications and the stock of protection holders are produced and sent to Eurostat, but not published in Romania. The releases that exist cover only part of the population: the open asylum sheet counts Ukrainian applicants only (38.5% of all applications), and the temporary-protection sheet counts permits issued, not the people under protection. Timeliness and detail are the weakest part (I3 11.4): decisions appear once a year in a PDF, and there are no county or disability breakdowns.

*The three questions below only if the jury asks about earlier figures; the app shows only the published method.*

**“Why 35.5 and not 43.7?” (earlier draft)** An adversarial test showed that a perfect sheet covering only a small part of the population was credited like a complete release. The asylum sheet covers 38.5% of applicants, and the temporary-protection sheet counts permits, not the stock. A release now gets credit only for the share of the population it covers. Bulgaria and Poland do not change. Every version stays visible.

**“Why 43.7 and not 49.8?” (earlier drafts)** The final audit found one defect scored up to three times (the Ukrainians-only sheet in D2, D5 and D6), the licence counted as metadata, and timeliness measured on a single series. Since v2, each defect is scored once, and timeliness and breakdowns are measured per statistic. The rules were fixed before we looked at the results; v1 (49.8) stays as the baseline.

**“Why 49.8 and not 54.6?” (v1, historical)** In v1, D3 (timeliness) was capped at D1 (availability), as in ODIN: publishing one statistic quickly does not make the system up to date. Without the cap v1 would have been 54.6. In v2.2 timeliness is measured per statistic, so the cap is no longer needed.

**“Who vouches for the hand-coded scores?”** Every code links to its archived evidence, and the codes are labelled as AI-assisted wherever they appear. The Task Outline treats our outputs as exploratory inputs for UNHCR's later review and validation; the Validation Lab in the app is ready for that step. Do not quote an agreement figure: none has been measured.

**“Isn’t it too complicated? IncNav asks for 1–2 indicators.”** One score for IncNav, from 3 indicators: availability and findability, open and documented format, timeliness and detail. I1 and I2 are the two illustrative indicators of the Background paper; I3 answers “how often” and “how detailed” from the Task Outline. One diagnostic, channel and language, explains where the gaps come from. The rest is complementary and outside the score.

**“Why is the score the mean of the 3 indicators?”** Since v2 the score is the mean of I1–I3, so each indicator weighs one third regardless of how many components it has. The other aggregation rules tested (geometric mean, Mazziotta–Pareto, minimum) keep the same country order. (In v1 the score was the mean of the 7 components; that rule is kept only in the v1 baseline.)

**“Why are language and channel not in the score?”** The channel gap is a difference between two scores computed from the same elements, so they would be counted twice. The relevant language differs by country (Ukrainian here, Arabic or Dari elsewhere), and the score must be comparable across countries. They are shown up front as a diagnostic, not hidden.

**“Is it the Romanian institutions’ fault?”** No. The 2025 National Statistical Programme says the IGI work is done to transmit the data to Eurostat, and for the public it provides only press releases. It is a design choice, and the fix is cheap: one line in the programme entry.

**“Can it be applied in another country?”** The international channel already runs automatically for 31 countries. Bulgaria and Poland were coded with the same codebook (preliminary, AI-assisted). The national channel is coded with the same protocol and sheet, directly in the app.

**“And refugee participation?”** It is a separate dimension. We measured whether refugees can read the data (0 of 7 in Ukrainian) and gave the results back. Validation with a refugee organisation is the next step; we report no results we do not have.

**“What do you do about small cells?”** The protection flag: cells under 5 persons should be rounded or suppressed before any new breakdown. Eurostat rounds to multiples of 5; IGI does not. Justified suppression is never penalised.

**“How can we check the figures ourselves?”** Open `reproducere.html`: with no installation, the page recomputes in the browser the scores and bounds for Romania, Bulgaria and Poland from the published files, checks that publishing more never lowers the score, recomputes the same result from the coding sheet alone, and checks the SHA-256 fingerprints of the project files. All 4 checks pass. For the whole pipeline: `bash data/team4/run_all.sh` and `python data/team4/analysis/v2/metodologie_v2.py`; the same checks run on GitHub at every push.

**“Where do we find each criterion of the grid?”** In `juriu.html`: every question of the official grid, with the answer and the link to the evidence.

**“What is IncNav-X?” (annex, only if asked)** The score measures whether the figures exist. IncNav-X measures whether people can find, reuse and read them correctly. Example: the “asylum applications” sheet actually counts Ukrainians, except in July–August 2026; the observatory saw the change in the month of release. The access figures come from a model, not from tests with users; the test is ready, without participants. The headline score stays 35.5.

**“Does your simulator use made-up costs?”** Yes, they are hypothetical and declared as such, with ranges. The conclusion holds across 400 cost draws: correct definitions (P1) appear in every optimal plan.
