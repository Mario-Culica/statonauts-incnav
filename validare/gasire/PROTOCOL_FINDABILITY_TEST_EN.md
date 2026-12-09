# Findability test: protocol (one page)

**Question.** Can a person find the 2025 asylum figures, starting from the national asylum authority's website, in Romania, Bulgaria and Poland? D7 (findability) says Romania and Poland are equally findable (80) and Bulgaria less so (60). This test checks D7 against behaviour.

**Two parts, the same tasks.**

| | Part 1: crawl (done) | Part 2: people (ready, no participants yet) |
|---|---|---|
| Who | a script that follows every link, breadth-first, in a rendered browser | 5–10 people who did not work on the project |
| Start | the authority's home page (IGI, SAR, UdSC) | the same |
| Allowed | the authority's site and the national open-data portal, up to 3 clicks deep | the site, its menus and its own search box, pages it links to, an online translator; no web search engine |
| Measures | fewest clicks to the statistics page, to a 2025–26 asylum file, to the 2025 figure | right answer, time, clicks, give-ups, help asked |
| Tool | `crawl_gasire.py` | `validare/utilizatori.html?set=tari` |

**Tasks (same wording for each country).**
- **T1.** How many people applied for international protection in 2025?
- **T2.** How many first-instance decisions on applications for international protection were taken in 2025 (positive and negative)?

**Answer keys.** The national 2025 values of the adjudicated coding sheet (D6 slots):
- T1: RO 1,200, BG 3,895, PL 13,232.
- T2: BG 4,662, PL 7,587. For Romania the right answer is "the information is not available" (not published nationally for 2025).

An answer within 2% of the national or the Eurostat value counts as right.

**Running part 2.**
1. Start the lab server: `python validare/server.py`. Then open `http://localhost:8770/validare/utilizatori.html?set=tari`.
2. Do one trial run with "This is a trial run" ticked.
3. Each participant does the 6 tasks in a random order, about 30 minutes in all. Do not help; if they ask, they tick "I asked for help".
4. Answers are saved as `validare/adnotari/gasire_<code>.json`. They stay out of git and never mix with the Romanian 14-task benchmark.
5. Run `python validare/gasire/analiza_gasire.py`. It adds the people's results next to the crawl in `rezultate/gasire.json`.

**What to tell the jury.** The number of participants and who they were, by category. The sample is small and not representative. The crawl is a lower bound on effort: it knows nothing, but it tries every link.

**Why navigation and not web search.** D7 codes what the producer offers: links, the portal, a calendar, stable addresses. Navigation from the producer measures exactly that. Web search also depends on the search engine. We tried to record it automatically, but the search engine flagged our queries as bot traffic, and we did not try to get around that. A search variant can be added to part 2 by allowing a search engine in the task text; its results would then be reported separately.
