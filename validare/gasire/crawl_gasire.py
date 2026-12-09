"""Findability test, part 1: from the asylum authority's home page, how many clicks to its statistics and to the 2025 figures?

A reproducible stand-in for a person browsing. Rules (set after one pilot run on 9 Dec 2026, which showed that a page cap
makes 'not found' inconclusive and that a loose file rule picks up non-statistical PDFs; unchanged since):
  * start at the home page of the national asylum authority (RO IGI, BG SAR, PL UdSC);
  * follow links breadth-first inside the authority's site, its own statistics portal (PL: migracje.gov.pl) and the
    national open-data portal - places a person may reach by clicking;
  * every page up to 2 clicks deep is opened (no page cap); the links on those pages are the 3-click targets, so the
    search is complete up to 3 clicks for links and files and up to 2 clicks for text shown on a page;
  * a page is read as served; when it shows fewer than 15 links (menus built by scripts) it is rendered in headless
    Edge; failures are retried 3 times;
  * target A, the statistics page: the page the coding sheet uses for D7 (validare/verificare_automata_D7.py);
  * candidate files: every link to a file (spreadsheet, PDF, document, gov.pl attachment, portal resource) whose
    link text or address names 2025 or 2026; files are never opened as pages;
  * target B, a 2025-26 statistical file: the nearest candidate whose link text or address also carries a statistics
    or asylum word (STATW), in any of the three languages;
  * target C, a 2025 figure: a visited page, or a candidate file (read by analiza_gasire.py), whose text mentions 2025
    and has a number within 2% of the answer key next to a word about the task (key_hits); every hit is then read in
    context by a person before it is reported (a pilot showed a chart axis tick of "1200" matching an exact-number rule);
  * clicks = links followed from the home page (home = 0). Breadth-first search gives the fewest clicks, a lower bound
    on what a person needs: the script knows nothing, but it tries every link.
Writes rezultate/crawl_<country>.json. Usage: python validare/gasire/crawl_gasire.py [RO BG PL]
"""
import json, re, sys, time, urllib.request
from collections import deque
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse, urldefrag, unquote, quote

HERE = Path(__file__).absolute().parent
OUT = HERE / "rezultate"
VISIT_DEPTH, PAUSE, UA = 2, 0.4, "Mozilla/5.0 (research findability test)"
SITES = {
    "RO": dict(home="https://igi.mai.gov.ro/", hosts=("igi.mai.gov.ro",), prefix="", portal="data.gov.ro",
               stats="https://igi.mai.gov.ro/informatii-publice/statistici/"),
    "BG": dict(home="https://aref.government.bg/", hosts=("aref.government.bg",), prefix="", portal="data.egov.bg",
               stats="https://aref.government.bg/актуална-информация/актуална-информация"),
    "PL": dict(home="https://www.gov.pl/web/udsc", hosts=("www.gov.pl", "migracje.gov.pl"), prefix="/web/udsc",
               portal="dane.gov.pl", stats="https://www.gov.pl/web/udsc/statystyki-migracyjne"),
}
# answer keys: national 2025 values of the adjudicated coding sheet (D6 slots). T1 = asylum applications (S1);
# T2 = first-instance decisions, all outcomes (S2; Romania: not published nationally for 2025, so no key)
KEYS = {"RO": {"T1": 1200}, "BG": {"T1": 3895, "T2": 4662}, "PL": {"T1": 13232, "T2": 7587}}
FILE = re.compile(r"\.(xlsx?|csv|ods|pdf|docx?|odt|pptx?|zip|rar|7z|jpe?g|png|gif|webp|mp4)(\?|$)|gov\.pl/attachment/|/resource/", re.I)
STATW = re.compile(r"statist|date deschise|analiz|evaluar|bilan|cereri|azil|"
                   r"статисти|данни|информация за лицата|молби|решения|"
                   r"statysty|dane|raport|informacja o dzia|wniosk|ochron|decyzj|закрила|статут|бежан", re.I)
YEAR = re.compile(r"2025|2026")
SKIP = re.compile(r"facebook|twitter|x\.com|youtube|instagram|linkedin|mailto:|tel:|javascript:|wp-login|/feed|"
                  r"/print|lang=en|/en/|/ua/|/uk/|replytocom|\?share=|/tag/|/author/", re.I)


NUM = re.compile(r"(?<![\d.,])\d{1,3}(?:[ .,  ]\d{3})+(?![\d]|[.,]\d)|(?<![\d.,])\d+(?![\d]|[.,]\d)")
TOPIC = {"T1": re.compile(r"cereri(?:lor)? de (?:azil|protec)|solicit\w* de azil|молб|потърсили закрила|"
                          r"wniosk|o udzielenie ochrony|asylum application|applications? for (?:international )?protection", re.I),
         "T2": re.compile(r"hot[ăa]r[âa]r|decizi|solu[țţ]ionat|решени|decyzj|decisions?", re.I)}
WINDOW = 250   # characters on each side of the number


def key_hits(text, country, contexts=None):
    """Tasks whose key appears in a text that mentions 2025: a number within 2% of the key, written in any usual way
    (1199, 1.200, 13 232), with a word about the task within WINDOW characters. Contexts go to `contexts` for reading."""
    if "2025" not in text:
        return []
    text = re.sub(r"\s+", " ", text)
    out = []
    for t, k in KEYS[country].items():
        for m in NUM.finditer(text):
            v = int(re.sub(r"\D", "", m.group()))
            if abs(v - k) <= 0.02 * k:
                ctx = text[max(0, m.start() - WINDOW): m.end() + WINDOW]
                if TOPIC[t].search(ctx):
                    out.append(t)
                    if contexts is not None:
                        contexts.append(dict(task=t, value=v, context=text[max(0, m.start() - 160): m.end() + 80]))
                    break
    return out


class Links(HTMLParser):
    def __init__(self, base):
        super().__init__()
        self.base, self.out, self.cur, self.buf, self.text, self.skip = base, [], None, [], [], 0

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag in ("script", "style"):
            self.skip += 1
        if tag == "a" and a.get("href"):
            self.cur, self.buf = urljoin(self.base, a["href"]), [a.get("title") or a.get("aria-label") or ""]

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = max(0, self.skip - 1)
        if tag == "a" and self.cur:
            self.out.append([self.cur, re.sub(r"\s+", " ", " ".join(self.buf)).strip()[:140]])
            self.cur = None

    def handle_data(self, d):
        if not self.skip:
            self.text.append(d)
            if self.cur:
                self.buf.append(d)


def iri(u):
    p = urlparse(u)
    return p._replace(path=quote(unquote(p.path), safe="/%:@!$&'()*+,;="), query=quote(unquote(p.query), safe="=&%+")).geturl()


def fetch(url):
    err = None
    for i in range(3):
        try:
            r = urllib.request.urlopen(urllib.request.Request(iri(url), headers={"User-Agent": UA}), timeout=60)
            if "html" not in (r.headers.get("Content-Type") or "html"):
                return r.status, [], ""
            p = Links(r.geturl())
            p.feed(r.read(8_000_000).decode("utf-8", "ignore"))
            return r.status, p.out, " ".join(p.text)
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(3 * (i + 1))
    return f"error: {type(err).__name__} {getattr(err, 'code', '')}".strip(), [], ""


class Renderer:
    def __init__(self):
        self.pw = self.b = self.pg = None

    def get(self, url):
        if self.b is None:
            from playwright.sync_api import sync_playwright
            self.pw = sync_playwright().start()
            self.b = self.pw.chromium.launch(channel="msedge")
            self.pg = self.b.new_page(user_agent=UA)
        err = None
        for i in range(3):
            try:
                r = self.pg.goto(url, wait_until="domcontentloaded", timeout=60000)
                self.pg.wait_for_timeout(3000)
                links = self.pg.evaluate(r"""() => [...document.links].map(a => [a.href,
                    (a.innerText || a.title || a.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 140)])""")
                return (r.status if r else None), links, self.pg.evaluate("() => document.body ? document.body.innerText : ''")
            except Exception as e:  # noqa: BLE001
                err = e
                time.sleep(3 * (i + 1))
        return f"error: {type(err).__name__}", [], ""

    def close(self):
        if self.b:
            self.b.close()
            self.pw.stop()


def norm(u):
    u = urldefrag(u)[0]
    p = urlparse(u)
    return f"{p.netloc.lower()}{unquote(p.path).rstrip('/')}{'?' + unquote(p.query) if p.query else ''}"


def inside(u, cfg):
    p = urlparse(u)
    if p.netloc in cfg["hosts"]:
        return p.netloc != "www.gov.pl" or unquote(p.path).startswith(cfg["prefix"])
    return p.netloc.endswith(cfg["portal"])


def crawl(country):
    cfg, R = SITES[country], Renderer()
    stats = norm(cfg["stats"])
    parent = {norm(cfg["home"]): None}
    pages, found, files = [], {}, {}
    q = deque([(cfg["home"], 0)])
    while q:
        url, d = q.popleft()
        status, links, text = fetch(url)
        rendered = False
        if len(links) < 15:
            status, links, text = R.get(url)
            rendered = True
        hits = key_hits(text, country)
        pages.append(dict(url=url, depth=d, status=status, rendered=rendered, links=len(links), key_hits=hits))
        if norm(url) == stats:
            found.setdefault("A_stats_page", dict(clicks=d, url=url))
        for t in hits:
            found.setdefault(f"C_{t}_figure_on_page", dict(clicks=d, url=url))
        for href, txt in links:
            if not href.startswith("http") or SKIP.search(href):
                continue
            n = norm(href)
            if n == stats:
                found.setdefault("A_stats_page", dict(clicks=d + 1, url=href, text=txt, on_page=url))
            if FILE.search(href):
                label = txt + " " + unquote(href)
                if YEAR.search(label) and n not in files:
                    files[n] = dict(clicks=d + 1, url=href, text=txt, on_page=url)
                continue
            if n not in parent and inside(href, cfg) and d < VISIT_DEPTH:
                parent[n] = dict(url=url, text=txt)
                q.append((href, d + 1))
        time.sleep(PAUSE)
    R.close()
    cand = sorted(files.values(), key=lambda f: f["clicks"])
    stat = [f for f in cand if STATW.search(f["text"] + " " + unquote(f["url"]))]
    if stat:
        found["B_statistical_file_2025_26"] = dict(stat[0])

    def path_to(u):
        out, cur = [], u
        while parent.get(norm(cur)):
            par = parent[norm(cur)]
            out.insert(0, dict(click=par["text"], to=cur))
            cur = par["url"]
        return out
    for v in list(found.values()) + cand:
        v["path"] = path_to(v.get("on_page") or v["url"]) + ([dict(click=v.get("text", ""), to=v["url"])] if "on_page" in v else [])
    res = dict(country=country, run=time.strftime("%Y-%m-%dT%H:%M"),
               rules=dict(pages_opened_up_to_clicks=VISIT_DEPTH, links_and_files_up_to_clicks=VISIT_DEPTH + 1),
               start=cfg["home"], stats_page=cfg["stats"], pages_visited=len(pages),
               pages_failed=sum(1 for p in pages if str(p["status"]).startswith("error")),
               found=found, candidate_files=cand, pages=pages)
    OUT.mkdir(exist_ok=True)
    json.dump(res, open(OUT / f"crawl_{country}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(country, "pages", len(pages), "failed", res["pages_failed"], "| files", len(cand),
          {k: (v["clicks"], v["url"][:80]) for k, v in found.items()}, flush=True)


if __name__ == "__main__":
    for c in sys.argv[1:] or list(SITES):
        crawl(c)
