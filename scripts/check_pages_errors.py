"""Loads every page of the site in a headless browser (Edge by default; VERIFY_BROWSER=chrome or chromium elsewhere) and reports console errors, JavaScript errors and failed
requests (HTTP 400 or more, or no response). Also clicks every county on the explorer map and every tab of
IncNav-X. Needs the local server on http://localhost:8770 (python validare/server.py).
Usage: python scripts/check_pages_errors.py   (exit code 1 if a problem is found)"""
import os
import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
BASE = "http://localhost:8770/"
PAGES = ["index.html", "explorator.html", "laborator.html", "evaluare.html", "cifre.html", "cifre.html?lang=ro", "cifre.html?lang=uk", "index.html?lang=uk", "cifra-embed.html?id=temporary-protection-stock", "observator.html", "fisa.html?tara=RO", "fisa.html?tara=BG", "fisa.html?tara=PL", "analiza.html", "surse.html", "metodologie.html",
         "politici.html", "incnavx.html", "pilot.html", "reproducere.html", "audit.html", "juriu.html", "recodare.html",
         "harta3d.html", "harta3d.html?layer=an", "scenarii.html", "scenarii.html?plan=0:2027,11:2030", "compara.html", "compara.html?c=RO,RO12", "raport.html", "downloads.html", "informatie.html",
         "ua.html", "validare/index.html", "validare/utilizatori.html", "validare/adjudecare.html",
         "mentor/indicatori_explicati.html", "mentor/intalnire_mentor.html", "mentor/intalnire_mentor_complet.html",
         "deck/pitch-10min/index.html", "data/team4/analysis/app/index.html", "data/team4/notebooks/IncNav_Dissemination_Romania.html", "data/team4/deliverables/print.html?doc=1_DIMENSION_CARD.md"]
IGNORE = ("favicon.ico",)
# Web fonts come from Google Fonts; when that third-party host refuses a request the page still works with the
# fallback font, so these are reported as a note, not as a page problem (they made CI fail intermittently).
FONT_HOSTS = ("fonts.gstatic.com", "fonts.googleapis.com")
bad_pages = 0
with sync_playwright() as p:
    ch = os.environ.get("VERIFY_BROWSER", "msedge")  # chrome or chromium on macOS / Linux
    b = p.chromium.launch(channel=None if ch == "chromium" else ch, headless=True)
    ctx = b.new_context()
    for page in PAGES:
        pg = ctx.new_page()
        errs, cons, fails = [], [], []
        pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
        pg.on("console", lambda m: cons.append(m.text[:200]) if m.type == "error" else None)
        pg.on("response", lambda r: fails.append(f"{r.status} {r.url}") if r.status >= 400 and not r.url.endswith(IGNORE) else None)
        pg.on("requestfailed", lambda r: fails.append(f"failed {r.url}") if not r.url.endswith(IGNORE) else None)
        # the site pages live in pages/; entries with a folder (validare/, deck/, data/) are given in full
        pg.goto(BASE + ("" if "/" in page.split("?")[0] else "pages/") + page, timeout=120000, wait_until="load")
        pg.wait_for_timeout(3000)
        extra = ""
        if page == "explorator.html":
            n = pg.evaluate("""async () => { const ps = [...document.querySelectorAll('#roMap path')];
                let k = 0; for (const el of ps) { el.dispatchEvent(new MouseEvent('click', {bubbles: true})); k++; await new Promise(r => setTimeout(r, 30)); } return k; }""")
            extra = f" · map shapes clicked: {n}"
        if page == "incnavx.html":
            n = pg.evaluate("""async () => { const bs = [...document.querySelectorAll('#tabs button')]; for (const x of bs) { x.click(); await new Promise(r => setTimeout(r, 150)); } return bs.length; }""")
            extra = f" · tabs opened: {n}"
        font = [f for f in fails if any(h in f for h in FONT_HOSTS)]
        fails = [f for f in fails if f not in font]
        cons = [c for c in cons if not any(h in c for h in FONT_HOSTS)]
        n_generic = len(font)  # one generic "Failed to load resource" console line per failed font request
        cons = [c for c in cons if not (n_generic and c.startswith("Failed to load resource: net::ERR_FAILED") and (n_generic := n_generic - 1) >= 0)]
        if font:
            extra += f" · note: {len(font)} web-font request(s) refused by Google Fonts (fallback font used)"
        problem = bool(errs or cons or fails)
        bad_pages += problem
        print(("✗ " if problem else "✓ ") + page + extra)
        for x in errs[:5]:
            print("    JS error:", x)
        for x in cons[:5]:
            print("    console:", x)
        for x in fails[:8]:
            print("    request:", x)
        pg.close()
    b.close()
print("pages with problems:", bad_pages)
sys.exit(1 if bad_pages else 0)
