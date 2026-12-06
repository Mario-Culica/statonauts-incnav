"""Automatic second pass for the D7 'link' code (added 06.12.2026).

Why: in the human check of task E (06.12.2026) the only real error of the
AI-assisted coding was a missed link: the IGI 'Statistici' page does link to
its datasets on data.gov.ro ('Date deschise'), but it was coded 'no'.
A reader skimming the page misses a menu-like link; a parser does not.

What it does, for each country:
  1. loads the producer's statistics page (live, or a saved copy with --file);
  2. lists every <a href> on the page;
  3. flags links to the national open-data portal, to data files
     (.xlsx, .xls, .csv, .ods, .json, .xml, .zip) and to statistical documents
     (.pdf, .doc, gov.pl attachments); a page that yields no such link is
     rendered in headless Edge first, because some pages build their lists
     with JavaScript;
  4. proposes link = yes if at least one such link exists, else no;
  5. compares the proposal with the code in the coding sheet and writes
     validare/rezultate/D7_link_autocheck.json.

The checker only proposes. A disagreement with the sheet is never applied
automatically: it goes to a person, as in task E.

Usage:  python validare/verificare_automata_D7.py [--file RO=path.html ...]
"""
import csv, json, re, sys, time, urllib.request
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse

ROOT = Path(__file__).absolute().parents[1]
SHEET = ROOT / "data/team4/analysis/v2/coding_sheet_v2_RO_BG_PL_ai_assisted.csv"
OUT = ROOT / "validare/rezultate/D7_link_autocheck.json"

PAGES = {
    "RO": "https://igi.mai.gov.ro/informatii-publice/statistici/",
    "BG": "https://aref.government.bg/актуална-информация/актуална-информация",
    "PL": "https://www.gov.pl/web/udsc/statystyki-migracyjne",
}
PORTALS = {"RO": "data.gov.ro", "BG": "data.egov.bg", "PL": "dane.gov.pl"}
DATA_EXT = (".xlsx", ".xls", ".csv", ".ods", ".json", ".xml", ".zip")
DOC_EXT = (".pdf", ".doc", ".docx")
VENV_PY = Path.home() / ".venvs/statonauts/Scripts/python.exe"  # has Playwright


class Links(HTMLParser):
    def __init__(self, base):
        super().__init__(); self.base = base; self.links = []; self._a = None
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href")
            if href: self._a = [urljoin(self.base, href), ""]
    def handle_data(self, data):
        if self._a is not None: self._a[1] += data
    def handle_endtag(self, tag):
        if tag == "a" and self._a is not None:
            self.links.append((self._a[0], " ".join(self._a[1].split()))); self._a = None


def iri(url):
    """Percent-encode non-ASCII characters (the Bulgarian URL)."""
    from urllib.parse import quote
    return quote(url, safe=":/?#[]@!$&'()*+,;=%")


def render(url):
    """Load the page in headless Edge and return the HTML after scripts ran.
    Some pages (gov.pl) fill their list of reports with JavaScript."""
    import subprocess
    code = "\n".join([
        "import sys",
        "from playwright.sync_api import sync_playwright",
        "with sync_playwright() as p:",
        " b = p.chromium.launch(channel='msedge')",
        " pg = b.new_page()",
        " pg.goto(sys.argv[1], wait_until='load', timeout=60000)",
        " pg.wait_for_timeout(6000)",
        " sys.stdout.buffer.write(pg.content().encode('utf-8'))",
        " b.close()"])
    out = subprocess.run([str(VENV_PY), "-c", code, url], capture_output=True, timeout=120)
    if out.returncode: raise RuntimeError(out.stderr.decode("utf-8", "replace")[-300:])
    return out.stdout.decode("utf-8", "replace")


def fetch(url, tries=3):
    url = iri(url); last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research link check)"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8", "replace"), r.status, i + 1
        except Exception as e:  # noqa: BLE001 - we log any failure
            last = e; time.sleep(3)
    raise RuntimeError(f"{url}: {last}")


def sheet_codes():
    out = {}
    with open(SHEET, encoding="utf-8") as f:
        for row in csv.reader(f):
            if row and row[0] == "findability" and row[2] == "link":
                out[row[1]] = row[17]
    return out


def check(country, html, url):
    p = Links(url); p.feed(html)
    portal = [(h, t) for h, t in p.links if PORTALS[country] in urlparse(h).netloc]
    path = lambda h: urlparse(h).path.lower()
    files = [(h, t) for h, t in p.links if path(h).endswith(DATA_EXT)]
    docs = [(h, t) for h, t in p.links if path(h).endswith(DOC_EXT) or "/attachment/" in path(h)]
    return {"links_on_page": len(p.links),
            "portal_links": [{"href": h, "text": t} for h, t in portal[:10]],
            "data_file_links": len(files),
            "data_file_examples": [{"href": h, "text": t} for h, t in files[:5]],
            "document_links": len(docs),
            "document_examples": [{"href": h, "text": t} for h, t in docs[:5]],
            "proposed": "yes" if (portal or files or docs) else "no"}


def main(argv):
    files = dict(a.split("=", 1) for a in argv if "=" in a)
    codes = sheet_codes(); res = {}
    for c, url in PAGES.items():
        try:
            if c in files:
                html, status, tries = Path(files[c]).read_text("utf-8", "replace"), "file", 0
            else:
                html, status, tries = fetch(url)
            r = check(c, html, url); r.update(source=files.get(c, url), http=status, attempts=tries, rendered=False)
            if r["proposed"] == "no" and c not in files and VENV_PY.exists():
                # a 'no' is only trusted after the page has been rendered with its scripts
                r2 = check(c, render(iri(url)), url); r2.update(source=url, http=status, attempts=tries, rendered=True)
                r = r2
        except Exception as e:  # noqa: BLE001
            r = {"source": url, "error": str(e), "proposed": None}
        r["sheet_code"] = codes.get(c)
        r["agrees"] = (r["proposed"] == r["sheet_code"]) if r["proposed"] else None
        res[c] = r
        print(c, "proposed", r["proposed"], "| sheet", r["sheet_code"], "| agrees", r["agrees"])
    OUT.write_text(json.dumps({"run": time.strftime("%Y-%m-%dT%H:%M"), "rule": "link = yes if the producer's statistics page (after its scripts have run) has at least one link to the national open-data portal, to a data file or to a statistical document; a 'no' is only proposed after rendering", "note": "The checker proposes; a disagreement with the coding sheet goes to a person and is never applied automatically.", "results": res}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
