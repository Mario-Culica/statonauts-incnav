# Statonauts · IncNav Data Dissemination · A guide to the application for the jury

<style>h2,h3,h4{break-after:avoid;page-break-after:avoid}table{break-inside:avoid}</style>

*UNHCR Datathon 2026 · Team 4 (Statonauts) · Romania, with Bulgaria and Poland as a test of transferability · figures as of 6 December 2026*

This handout goes with our live presentation. It tells the story behind the project, explains how we built the indicators, and walks through the application page by page: what each page shows, what to look at, and what it is useful for. Every figure in it comes from the project's published result files, which the application also reads.

## 1. The story in one page

**The question.** UNHCR's Statistical Inclusion Navigator (IncNav) asks how well a country's statistical system includes forcibly displaced and stateless persons. We were given one dimension, **Data Dissemination**: once statistics about these people exist, are they released in a way that people can find, open, understand and trust?

**What we found in Romania.** The data exist. Romanian institutions produce them and send them to Eurostat every month. But much of what reaches Brussels does not reach the Romanian public.

- **A national score of 47.2 out of 100, in the IncNav band "low"** (90% interval 31.3–67.6).
- **National channels score 49, while Eurostat and UNHCR score 66 on the same statistics.** The gap is in dissemination, not in production.
- **Pending asylum cases are sent to Eurostat by the immigration authority (IGI) but not published nationally.** The open asylum file is structured and monthly, but in 20 of 22 months it silently covers Ukrainian citizens only. Nothing in its title or metadata says so.
- **34 of the 42 non-zero cells of that file are groups of 1–4 people, unrounded.** More data is not always better: we flag this as a protection risk, and it never adds to the score.

**Our one-sentence answer:** *the data exist, but they cannot be seen*. Hence the project's tagline, "Data that make people visible".

**What we propose.** Eighteen concrete publication steps, each naming who acts and through which instrument. Most only publish what the state already sends to Eurostat. The first twelve take Romania from 47.2 to 84.6, and all eighteen to 100, without collecting anything new and without counting anyone twice.

## 2. How we designed the indicators

**We started from the official definition.** The IncNav Background paper defines Data Dissemination as the "timely, accessible, documented, appropriately disaggregated and confidentiality-protected release" of statistics. We built one component for each word:

| Word in the definition | Our component | Romania |
|---|---|---|
| accessible: is it published at all? | D1 Availability | 75.0 |
| accessible: can it be reused? | D2 Format and licence | 18.8 |
| accessible: can people find it? | D7 Findability | 80.0 |
| documented | D5 Metadata: present **and correct** | 66.7 |
| (our addition) | D6 Coherence with Eurostat | 33.3 |
| timely | D3 Timeliness | 33.7 |
| appropriately disaggregated | D4 Disaggregation | 15.0 |
| confidentiality-protected | a do-no-harm flag, outside the score | flag |

**Three indicators answer the organisers' three questions.**
- **I1 Availability and findability** (D1, D7) = **77.5**. Can people find the statistics?
- **I2 Open, documented format** (D2, D5, D6) = **39.6**. Are they in an accessible, open format?
- **I3 Timeliness and detail** (D3, D4) = **24.4**. How often are they updated, and how detailed are they?

The score is the mean of the three: (77.5 + 39.6 + 24.4) / 3 = **47.2**.

**What we measure.** Six core statistics taken from the UN recommendations EGRISS published for refugee statistics (IRRS) and for statelessness statistics (IROSS):
- S1 asylum applications;
- S2 first-instance decisions;
- S3 pending asylum cases;
- S4 international protection stock;
- S5 temporary protection;
- S6 stateless persons.

S7, internally displaced persons, counts only where a country has them.

**Four rules keep the score honest.**
1. **One defect counts in one component only.** A wrong label lowers D5, not D2, D5 and D6 at once.
2. **The denominator is always 6.** An unpublished statistic scores 0, as in ODIN (the Open Data Inventory). Publishing more can never lower the score.
3. **A release is credited by the share of the population it covers.** A file covering 40% of applicants counts as 40% of a release.
4. **Timeliness depends on periodicity.** The lag limits are 30, 45 and 90 days for monthly, quarterly and annual statistics, following EU Regulation 862/2007.

**What we built on, and what we rejected.**
- **Built on:** ODIN (openness, the 0–100 scale), the World Bank's SPI pillar 2, the dissemination phase of GSBPM (the statistical production model), and EGRISS for the populations and breakdowns.
- **Rejected, each with a stated reason:** counting portal datasets, estimating hidden populations, using Ukrainian citizenship as a proxy for protection status, expert ratings, and search-rank metrics.

**How sure we are.**
- **What drives the uncertainty.** We recomputed the score 20,000 times with different weights, thresholds and partial codes. About 80% of the uncertainty comes from how the three indicators are weighted, which is a value choice, not the evidence.
- **The category.** Romania stays below 50 in two runs out of three (P(score ≥ 50) = 0.38). Less forgiving averages also keep it "low": 42.1 with the geometric mean, 36.6 with the Mazziotta–Pareto index.
- **The six unknown codes** move the score between 42.1 and 55.4.
- **Does it measure something real?** Our availability-and-findability indicator (I1) ranks Poland > Romania > Bulgaria, exactly as three independent open-data indices do (ODIN, the EU's Open Data Maturity 2025, World Bank SPI pillar 2). The overall score puts Bulgaria above Romania (not firmly), because of refugee-specific parts those indices do not measure: coherence with Eurostat, disaggregation, timeliness. Romania is 13th in the world in ODIN but scores 47.2 here. Full analysis §9.5.
- **Does it detect change?** Scored again for November 2024 with the same rules, Romania gets 46.5 (today 47.2). The headline barely moved, but underneath it availability rose (+16.7: the protection stock is now published) and coherence with Eurostat fell (−41.7: decisions and the temporary-protection total are no longer published). Both moves hold in all 20,000 scenarios of the uncertainty analysis; the headline change does not. Unchanged sources leave the other components unchanged. AI-assisted, not yet checked by a person. Full analysis §9.6.
- **Can a person find the figures?** A script opened every page up to 2 clicks from each asylum authority's home page and read every file they link to (1,498 pages, 376 files); every hit was then read in context.
  - **Romania:** the statistics page cannot be reached within 3 clicks, and the 2025 figure is found only inside the annual analysis PDF, at 3 clicks.
  - **Bulgaria:** statistics page at 1 click, figures at 2. But its printed "total decisions" (7,090) is 52% above the Eurostat-comparable total (4,662), which has to be added up from three columns.
  - **Poland:** 1 click to the statistics page, 3 to both figures.

  D7 misses this depth. Adding it would move Romania from 47.2 to 44.9 and change no ranking. The test with people is ready in the lab, with no participants yet. Full analysis §9.7.

**How a country is scored, start to finish.** Six phases; colours show who does each step. The same chart is Figure 1 of the replication guide and is on the Reproduction page of the app.

![How a country is scored: scope, collect, code, score, test, report, each step marked person, AI checked by people, or script](img/process_flow.svg)

**Who checked the codes.**
- **A person checked the D1–D7 coding.** On 6 December 2026 a team member re-coded the 42 D1–D7 codes for Romania without seeing ours. Agreement was 71% (Cohen's κ 0.63). A second team member then coded the same codes blind: the two people agree on 71.4% (κ 0.65).
- **The disagreements were settled at the source.** Of the 12, our AI-assisted code was right 9 times, and the person found the one error that mattered: the IGI statistics page does link to its open data. Correcting it raised Romania from 42.5 to 45.8.
- **What two people checked:** all codes, blind, with moderate agreement (κ 0.49–0.65); every disagreement was adjudicated at the source on 8 December 2026.

## 3. What the application is, and who it helps

The application is a set of web pages that opens in any browser. It needs no account and no installation, and runs from a copy of the repository with one command. Every page reads the same published result files, so a figure on screen is the figure in the documents.

| Who | What they get |
|---|---|
| **The producers** (IGI, the National Institute of Statistics, ministries) | exactly which statistic is missing, late, mislabelled or unfindable, and the concrete step that fixes it, with its effect on the score |
| **Policy makers and UNHCR** | a reproducible score, a diagnosis of where the gap sits, and a costed path of proposals |
| **NGOs, journalists, local authorities** | the key figures with their source and their warning, a county map, and a one-page brief on demand |
| **Refugees and stateless people** | a summary in Ukrainian and English: what is published about them, what is not, and where to find help |
| **Other countries and analysts** | the same rules applied in the browser to any country, and every result recomputable from the files |

**On every page:**
- **Languages:** English, Romanian and Ukrainian.
- **Quick search:** Ctrl K.
- **The Statonaut AI Assistant:** the round button at the bottom right. It answers only from the project's verified data, gives the source of every figure, and says so when nothing is published. It is rule-based: no API key, and questions are sent nowhere.

## 4. Page by page: what to show and why it matters

The menu groups the pages under **Results**, **Tools**, **Evidence** and **Method**. In the live demo we follow the route marked ★. The other pages are there for questions.

### ★ Home (`index.html`)
- **What it shows:** the project's question, "The data exist. But can they be seen?", answered with two numbers: Romania's score (47.2) and the channel gap (national 49 against international 66).
- **What to look at:** the two numbers, then the three paths: explore the data, see the analysis, or go to the page for the jury.
- **Why it matters:** the whole finding fits on one screen.

### Results

#### Key figures (`pages/cifre.html`)
- **What it shows:** the figures people ask for most, one card each, with the source, the definition and a warning about how the figure can be misread.
- **What to look at:** any card's warning, the ready citation, and the message that can be sent to the producer when something is missing.
- **Why it matters:** it turns statistics into something a journalist or an NGO can quote correctly. Cards can be embedded in other websites.

#### ★ Statonauts Lab (`pages/laborator.html`)
- **What it shows:** the score, the three indicators and the seven components, the score statistic by statistic, the findings, and a simulator.
- **What to look at:**
  - **The weights slider:** move the indicator weights and watch the category change.
  - **The simulator:** tick a few proposals and watch the score rise.
  - **The live Eurostat check:** ask Eurostat whether newer data exist than in our snapshot.
- **Why it matters:** the score is not a black box. Every number can be taken apart and moved.

#### Country sheet (`pages/fisa.html`)
- **What it shows:** one printable A4 page per country (Romania, Bulgaria, Poland): the score, the indicators, how each statistic was coded, and what would raise the score most.
- **Why it matters:** it is what a statistical office would put on a desk.

#### ★ Proposals (`pages/politici.html`)
- **What it shows:** 18 publication steps, each with who acts, the instrument, the decision it enables and who gains. The path runs from 47.2 to 84.6 after 12 steps and 100 after 18.
- **What to look at:** each proposal's contribution (its Shapley value: its average effect over every possible order of applying the proposals), and the fact that direct links from the IGI page are already in place, so that proposal adds 0.
- **Why it matters:** the project ends in actions with an owner, not in a ranking.

### Tools

#### Romania in 3D (`pages/harta3d.html`)
- **What it shows:** each county rises with the official figure of the chosen layer. Counties with no published figure stay flat and grey.
- **Why it matters:** missing data become visible as holes in the map.

#### Scenario studio (`pages/scenarii.html`)
- **What it shows:** each proposal placed in the year it could happen, from 2027 to 2030, with the score recomputed at once.
- **Why it matters:** the plan is saved in the link and can be sent to a ministry. It is a scenario, not a forecast.

#### Compare (`pages/compara.html`)
- **What it shows:** two or three profiles side by side (a country, Romania after some proposals, or a scenario), all scored with the same rules.

#### Report builder (`pages/raport.html`)
- **What it shows:** a one-page brief for a mayor, an NGO, a journalist or a ministry. You choose the reader, the county and the blocks; every figure keeps its source and warning.
- **Why it matters:** the evidence reaches people who will never open a dashboard.

#### ★ Score a country (`pages/evaluare.html`)
- **What it shows:** fill in or load the coding sheet, and the score is computed as you type, with the range when the unknowns are set to 0 or 1.
- **Why it matters:** this is how the method scales. Any country can be scored in the browser, and nothing leaves it.

#### Explorer (`pages/explorator.html`)
- **What it shows:**
  - what national institutions publish against international sources, for 31 countries;
  - the channel diagnostic: availability, format and metadata, timeliness, disaggregation (C1–C4);
  - the do-no-harm flag;
  - a county map.
- **Why it matters:** it shows where the gap sits, in national channels rather than in production.

#### Daily observatory (`pages/observator.html`)
- **What it shows:** every morning a scheduled job asks the public sources whether anything changed: a new month at Eurostat, a new IGI dataset, a changed licence, a site that stopped answering.
- **Why it matters:** the assessment stays current after the datathon, and can be followed by RSS.

#### IncNav-X (`pages/incnavx.html`)
- **What it shows:** our research extension. It follows the whole path from production to correct interpretation, with six modules:
  - a knowledge graph;
  - an invisibility index;
  - an adversarial audit;
  - user-centric retrieval;
  - an intervention simulator;
  - a continuous observatory.
- **Why it matters:** a statistic can be published and still be useless if nobody can find or read it correctly. The results are models, labelled as such.

### Evidence

#### Analysis (`pages/analiza.html`)
- **What it shows:** the whole analysis on one page: methods, hypothesis tests with the Holm correction, exploratory analysis, machine learning, text analysis and limits.
- **Why it matters:** every chart links to its exported values and its code.

#### ★ Sources (`pages/surse.html`)
- **What it shows:** the evidence library, 333 records searchable by institution and status, with format and collection status.
- **Why it matters:** every code in the score points to a piece of evidence.

#### ★ Reproduction (`pages/reproducere.html`)
- **What it shows:** "Don't take our word for it." The page recomputes the scores of Romania, Bulgaria and Poland in the browser and checks the SHA-256 fingerprint of every file.
- **Why it matters:** the jury can verify the results in seconds, without trusting us.
- **Below the check:** the process chart, "How a country is scored, start to finish": who does each step (person, AI checked by people, script).

#### Audit (`pages/audit.html`)
- **What it shows:** the checks of our internal audit, recomputed live from the files, with a fixed random seed. Simulations are labelled as simulations.

#### Open data downloads (`pages/downloads.html`)
- **What it shows:** every file behind the scores, in CSV and JSON, with its fingerprint.

#### Human Validation Lab (`validare/`, `pages/recodare.html`)
- **What it shows:** independent coders work in separate profiles and cannot see the other coder's answers, the AI's codes or the score until they lock their own.
- **What to look at:** the team-progress table. Two people coded tasks E, V and P blind; the 82 disagreements were settled at the source on 8–9 December 2026 by two professors from the University of Bucharest (Marian Necula and Viorel Mihăilă). The same professors coded task A (are these statistics?) blind.
- **Why it matters:** it turns "trust our AI-assisted coding" into a measured agreement.

### Method

#### ★ Methodology (`pages/metodologie.html`)
- **What it shows:** the definitions, how the indicators were chosen word by word, the rejected alternatives, what counts and only once, what remains to be checked, and how to apply the method elsewhere.
- **Why it matters:** this is where conceptual validity is argued.

#### Information loss and privacy (`pages/informatie.html`)
- **What it shows:** how much of the information produced about asylum applicants reaches the public, measured in bits, and the frontier between useful data and protected people.
- **Why it matters:** protecting people behind small numbers counts as protection, never as a gap.

#### International pilot (`pages/pilot.html`)
- **What it shows:** the same rules applied to Bulgaria (55.0) and Poland (74.1). Poland is above both; Bulgaria is ahead of Romania, but not firmly.
- **What to keep in mind:** these codes are AI-assisted, checked blind by two people and adjudicated.

#### For the jury (`pages/juriu.html`)
- **What it shows:** every question of the official scoring sheet, in its order, with our answer and a link to where it can be checked.

#### For refugees · UA (`pages/ua.html`)
- **What it shows:** a summary in Ukrainian and English for the people the statistics describe.
- **Why it matters:** the results go back to the people they are about.

## 5. A suggested 10-minute demo route

| Minutes | Page | The point to make |
|---|---|---|
| 0–1 | Home | The data exist but cannot be seen: 47.2 and the 49 vs 66 gap |
| 1–3 | Methodology | One component per word of the official definition; three indicators; four rules |
| 3–5 | Statonauts Lab | Take the score apart; move the weights; the category is likely "low", not certain |
| 5–6 | Sources → Reproduction | Every code has evidence, and the jury can recompute everything |
| 6–8 | Proposals | 18 steps with owners; 47.2 → 84.6 after 12, mostly by publishing what Eurostat already receives |
| 8–9 | Score a country | The method scales: any country in the browser |
| 9–10 | AI Assistant, Human Validation Lab | How AI was used, and how a person checked it |

## 6. What we do not claim

- **This is not an official IncNav assessment.** It is an exploratory test of a method.
- **We do not say Romania's figures are wrong.** We say they are hard to find, partly unusable, or labelled in ways that mislead. In one case two official definitions of the same series contradict each other.
- **The 25/50/75 bands are IncNav conventions, not calibrated thresholds.** That is why we report the probability of crossing 50.
- **Not every code has been checked by a person.** The D1–D7 coding was checked blind by one person. The per-statistic codes and the Bulgaria–Poland pilot have not been checked by a person yet, and we say so wherever they are used.
- **Some results are models, not observations.** IncNav-X results and the policy path are labelled as models or scenarios.

## 7. Key figures at a glance

| Figure | Value |
|---|---|
| Romania, dimension score | **47.2 / 100, "low"** (90% interval 31.3–67.6; P(≥ 50) = 0.38) |
| Indicators | I1 77.5 · I2 39.6 · I3 24.4 |
| Channel diagnostic | national 49 vs international 66 |
| Other countries | Bulgaria 55.0 · Poland 74.1 |
| Policy path | 84.6 after 12 proposals · 92.9 after 14 · 100 after 18 |
| Evidence | 333 records, each with URL, access date and status |
| Human check of the D1–D7 coding | 42 items, 71% agreement, κ 0.63; one error corrected (42.5 → 45.8) |
| Agreement between two blind human coders | D1–D7 71.4% (κ 0.65); per-statistic checks 55.6% (κ 0.50); pilot codes 56.0% (κ 0.49); all 82 disagreements adjudicated at source on 8–9 Dec 2026 |
| Statistics checked by two professors (lab task A) | Marian Necula (official statistics, formerly at INS) and Viorel Mihăilă (social research methods, migration), University of Bucharest; 66 sentences coded blind; the Data Use rule makes no false detections (2 of 2) but finds only 2 of 18 statements (11%), so its counts are lower bounds |
| Small cells | 34 of 42 non-zero cells in the open asylum file are 1–4 people (protection flag) |
| Uncertainty | about 80% from the indicator weights; the unknown codes move the score only between 42.1 and 55.4 |

*Statonauts (Team 4) · UNHCR Datathon 2026 · Repository: github.com/razvanalecse/statonauts-incnav (public)*
