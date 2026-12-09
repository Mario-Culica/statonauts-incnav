# The Statonauts application: a guided tour

<style>.ag{break-inside:avoid;page-break-inside:avoid}.ag img{display:block;max-width:100%;max-height:92mm;margin:5pt auto;border:1px solid #d3dee1}h1{break-before:auto}</style>

The application is a set of static web pages. It opens in any browser, needs no account or installation, and runs from a copy of the repository with one command (`python -m http.server`, see the replication guide). Every page reads the project's published result files, so the figures on screen are the figures in this book. The screenshots below were taken on 4 December 2026 in English, at 1440 × 900 pixels.

The menu at the top of every page groups the pages under **Results**, **Tools**, **Evidence** and **Method**, plus **For refugees · UA**. The sections below follow that order.

<section class="ag">

## Features on every page

- **Three languages.** The EN, RO and UA buttons switch the menus and the main pages between English, Romanian and Ukrainian. The choice is remembered.
- **Quick search.** Ctrl K (⌘K on a Mac) opens a search box over pages, key figures and tools, in all three languages. Arrow keys choose a result and Enter opens it.
- **Keyboard shortcuts.** / opens the assistant (on the few pages without it, quick search); T switches between light and dark theme; G then H, F or L goes to the home page, the key figures or the Lab; J and K move to the next or previous section; ? lists every shortcut.
- **Reading aids.** Long pages get an "On this page" contents list and a back-to-top button. Technical terms on the English pages show a short definition on hover, focus or tap. Animations stop when the system asks for reduced motion.
- **What changed.** If the daily observatory recorded changes in the sources since your last visit, a short notice says how many and links to them.

<img src="app_guide/palette.jpg" alt="Quick search open on the home page">

*Quick search (Ctrl K) on the home page, with a search for Timiș.*

</section>

<section class="ag">

## The Statonaut AI Assistant

<img src="app_guide/assistant.jpg" alt="The assistant answering what data exist for Timiș on the 3D map">

The round button at the bottom right of most pages opens the assistant. It answers only from the project's verified data, in English or Romanian, and gives the source of every figure; where nothing is published it says so. It also acts in the app: it opens the map on a county, switches the country in the Explorer, ticks interventions in the simulator and recomputes the score with the scoring engine, and it can present the project in a two-minute guided tour across several pages. Questions can be spoken and answers read aloud through the browser. It is rule-based: it uses no API keys and sends the questions nowhere.

</section>

<section class="ag">

## Home

<img src="app_guide/index.jpg" alt="Home page">

The home page asks the project's question, "The data exist. But can they be seen?", and gives the answer in two numbers: the dimension score for Romania (47.2 out of 100) and the gap between what national channels publish and what Eurostat and UNHCR publish on the same statistics (49 against 66). The county map answers the pointer, and three paths lead on: explore the data, see the analysis, or go to the page for the jury.

</section>

# Results

<section class="ag">

## Key figures

<img src="app_guide/cifre.jpg" alt="Key figures page">

The figures people ask for most, each on its own card with its source, its definition and a warning about how it can be misread. Every card has a permanent link, a ready citation and a message that can be sent to the producer when something is missing or unclear. A card can be added to the report builder with "Add to report".

<img src="app_guide/embed.jpg" alt="A key figure as an embeddable card" style="width:45%">

*Any key figure can also be embedded in another website as a small card (`pages/cifra-embed.html?id=…`), with its source and warning.*

</section>

<section class="ag">

## Statonauts Lab

<img src="app_guide/laborator.jpg" alt="Statonauts Lab">

The Lab brings the score, the statistical analysis and the interventions together on one page. It shows the three indicators for Romania, then the score statistic by statistic, the findings the analysis supports, and what changes if publication improves. Each country sheet opens from here.

<img src="app_guide/laborator_tools.jpg" alt="The Lab's three tools">

*Three tools in the Lab: move the indicator weights and watch the category change; ask Eurostat, live, whether newer data exist than in the project's snapshot; open the printable country sheet.*

</section>

<section class="ag">

## Country sheet

<img src="app_guide/fisa.jpg" alt="Printable country sheet for Romania">

A one-page sheet per country (Romania, Bulgaria, Poland): the score, the three indicators and seven components, how each core statistic was coded, and what would raise the score the most. It is laid out for A4 and prints or saves as PDF from the button at the top.

</section>

<section class="ag">

## Proposals

<img src="app_guide/politici.jpg" alt="Policy proposals">

Concrete proposals for publishing the data the Romanian state already holds. Each says who acts, through which instrument, what decision becomes possible and who gains. The page shows how far the score would move, from 47.2 towards 100, without counting anyone again.

</section>

# Tools

<section class="ag">

## Romania in 3D

<img src="app_guide/harta3d.jpg" alt="3D map of Romania">

A 3D map of Romania. Each county rises with the official figure of the chosen layer (for example temporary protection permits or employment contracts); counties with no published figure stay flat and grey, so the gaps are visible. The panel lists the highest counties and how many have no published value. The map can be rotated, searched by county, and presented in a guided tour.

</section>

<section class="ag">

## Scenario studio

<img src="app_guide/scenarii.jpg" alt="Scenario studio">

Put each intervention in the year it could happen, from 2027 to 2030, by dragging it or choosing the year. The score is recomputed at once with the same engine as the Lab, on Romania's real codes. The plan is kept in the link, so it can be sent to someone. It is a hypothetical scenario, not a forecast.

</section>

<section class="ag">

## Compare

<img src="app_guide/compara.jpg" alt="Compare page">

Two or three profiles side by side: a country, Romania after some of the proposals, or a plan from the scenario studio. All are scored at the moment with the same engine and codebook, down to the seven components. Bulgaria and Poland are AI-assisted codes, checked blind by two people and adjudicated.

</section>

<section class="ag">

## Report builder

<img src="app_guide/raport.jpg" alt="Report builder">

A one-page brief for a mayor, an NGO, a journalist or a ministry. Choose who it is for, a county and the blocks to include; the brief is built from the project files as you click, with the source and warning of every figure, and prints or saves as PDF.

</section>

<section class="ag">

## Score a country

<img src="app_guide/evaluare.jpg" alt="Score a country">

Any country can be scored in the browser. Fill in the coding sheet, or load one, and the score is computed as you type: the seven components, the three indicators, the category, and the range when every unknown is set to 0 or to 1. The rules are the same as in `metodologie_v2.py`. Nothing leaves the browser.

</section>

<section class="ag">

## Explorer

<img src="app_guide/explorator.jpg" alt="Explorer">

The Explorer compares what national institutions publish with the international sources, for 31 countries. It shows the channel diagnostic (national 49 against international 66 for Romania), the basket of core statistics, the scanner behind every score (C1 availability, C2 format and metadata, C3 timeliness, C4 disaggregation), the do-no-harm flag and the channel index. The analysis downloads as CSV.

<img src="app_guide/explorator_map.jpg" alt="Explorer county map">

*The Explorer's map of Romania: pick a county and a layer to see what can be found out there.*

</section>

<section class="ag">

## Daily observatory

<img src="app_guide/observator.jpg" alt="Daily observatory">

Every morning a scheduled GitHub job asks the public sources whether anything changed: a new month at Eurostat, a new IGI dataset on data.gov.ro, a changed licence, a site that stopped answering. Only changes a user would notice are recorded, newest first, and they can be followed with an RSS feed.

</section>

<section class="ag">

## IncNav-X

<img src="app_guide/incnavx.jpg" alt="IncNav-X">

The research extension. A population can be in administrative databases and reported to Eurostat, and still be invisible to someone looking for the figures at home. IncNav-X follows the whole path, from production to publication, finding, access, reuse and correct interpretation, with one module per step: knowledge graph, invisibility index, adversarial audit, user-centric retrieval, intervention simulator and continuous observatory. An offline version of the page runs without the server.

</section>

# Evidence

<section class="ag">

## Analysis

<img src="app_guide/analiza.jpg" alt="Full analysis page">

The whole analysis on one page: methods, tests, charts, results and limits. It covers the three indicators and seven components for Romania, coherence, stateless persons and timeliness, every hypothesis test before and after the Holm correction, the exploratory analysis, machine learning, text analysis, scalability and validity, and accessibility. Every chart links to its exported values and code.

</section>

<section class="ag">

## Sources

<img src="app_guide/surse.jpg" alt="Evidence library">

The evidence library: the 333 records of the team's inventory, searchable and filterable by institution and status, with the format, the collection status and the observations next to each piece of evidence.

</section>

<section class="ag">

## Reproduction

<img src="app_guide/reproducere.jpg" alt="Reproduction page">

"Don't take our word for it." Below the check, a process chart shows the six phases for one country and who does each step. The page reads the published files and recomputes in the browser the scores of Romania, Bulgaria and Poland, from the published codes and from the coding sheet alone, and checks the SHA-256 fingerprint of every file against the register. Four checks run; at the time of the screenshot all four passed.

</section>

<section class="ag">

## Audit

<img src="app_guide/audit.jpg" alt="Audit page">

Recalculates the checks of the internal audit report directly from the project files: hypothesis H1 with its monthly table, the application totals, H2, H4 and H5, and a benchmark of the scoring rules on injected errors. The random generator has a fixed seed, and simulated results are labelled as simulations.

</section>

<section class="ag">

## Open data downloads

<img src="app_guide/downloads.jpg" alt="Downloads page">

Every file behind the scores and findings, in open formats (CSV, JSON), with its size and, where it is registered, its SHA-256 fingerprint, so a user can check that the downloaded file is the one used. The official sources keep their own terms of use.

</section>

<section class="ag">

## Independent recoding and the Human Validation Lab

<img src="app_guide/recodare.jpg" alt="Independent recoding form">

The form for a second, independent coder: the six core statistics × the national channels, in 30–45 minutes. The team's coding loads only after "Calculate agreement" is pressed, so it cannot influence the coder; the page then computes Cohen's kappa.

<img src="app_guide/validare.jpg" alt="Human Validation Lab">

*The Human Validation Lab (`validare/`) holds the other human checks. Each annotator works in their own profile and sees neither the other annotator's answers, the model's predictions nor the team's score until a task is locked. Answers are saved after every item and can be exported as JSON or CSV.*

</section>

# Method

<section class="ag">

## Methodology

<img src="app_guide/metodologie.jpg" alt="Methodology page">

The definitions behind the score: one dimension score from three indicators with seven components (D1–D7), and a diagnostic in two parts, channel (C1–C4) and language (C5), that explains where the gaps come from. The page also shows how the indicators were chosen: one component for each word of the official definition of dissemination, grouped into three indicators, with the alternatives we rejected and why. It covers what counts and only once, how each source describes the population, what remains to be checked, and how to apply the method to another country.

</section>

<section class="ag">

## Information loss and privacy

<img src="app_guide/informatie.jpg" alt="Information loss and privacy">

How much of the information produced about asylum applicants reaches the public, measured in bits with Shannon entropy on the Eurostat table that IGI sends for Romania, and what each way of publishing costs. Protecting the people behind small numbers counts as protection, never as a gap; the page shows the frontier between useful data and protected people.

</section>

<section class="ag">

## International pilot

<img src="app_guide/pilot.jpg" alt="International pilot">

The same rules as for Romania (codebook, six statistics, three national channels, thresholds) applied to the official sources of Bulgaria and Poland, downloaded on 28 November 2026. The scores are calculated in the browser by the app engine, and the coding sheet can be read cell by cell. The codes are AI-assisted, checked blind by two people and adjudicated.

</section>

<section class="ag">

## For the jury

<img src="app_guide/juriu.jpg" alt="For the jury">

Every question of the official scoring sheet, in its order (conceptual validity 25%, methodological robustness 35%, reproducibility and scalability 20%, clarity 20%, bonus up to +5), with the team's answer and a link to where it can be checked.

</section>

<section class="ag">

## For refugees · UA

<img src="app_guide/ua.jpg" alt="Page for refugees in Ukrainian">

A short summary for the people the statistics describe, in Ukrainian with an English version: what Romania does not publish, what the figures mean for them, where to look for information and help, and a way to say what is missing.

</section>
