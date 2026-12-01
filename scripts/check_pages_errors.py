"""Loads every page of the site in a headless browser (Edge by default; VERIFY_BROWSER=chrome or chromium elsewhere) and reports console errors, JavaScript errors and failed
requests (HTTP 400 or more, or no response). Also clicks every county on the explorer map and every tab of
IncNav-X. Needs the local server on http://localhost:8770 (python validare/server.py).
Usage: python scripts/check_pages_errors.py   (exit code 1 if a problem is found)"""
import os
import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
BASE = "http://localhost:8770/"
PAGES = ["index.html", "explorator.html", "laborator.html", "analiza.html", "surse.html", "metodologie.html",
         "politici.html", "incnavx.html", "pilot.html", "reproducere.html", "audit.html", "juriu.html", "recodare.html",
         "ua.html", "validare/index.html", "validare/utilizatori.html", "validare/adjudecare.html",
         "mentor/indicatori_explicati.html", "mentor/intalnire_mentor.html", "mentor/intalnire_mentor_complet.html",
         "deck/en/index.html", "data/team4/analysis/app/index.html", "data/team4/notebooks/IncNav_Dissemination_Romania.html",
         "data/team4/deliverables/evaluare_interna.html", "data/team4/deliverables/print.html?doc=1_DIMENSION_CARD.md"]
IGNORE = ("favicon.ico",)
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
        pg.goto(BASE + page, timeout=120000, wait_until="load")
        pg.wait_for_timeout(3000)
        extra = ""
        if page == "explorator.html":
            n = pg.evaluate("""async () => { const ps = [...document.querySelectorAll('#roMap path')];
                let k = 0; for (const el of ps) { el.dispatchEvent(new MouseEvent('click', {bubbles: true})); k++; await new Promise(r => setTimeout(r, 30)); } return k; }""")
            extra = f" · map shapes clicked: {n}"
        if page == "incnavx.html":
            n = pg.evaluate("""async () => { const bs = [...document.querySelectorAll('#tabs button')]; for (const x of bs) { x.click(); await new Promise(r => setTimeout(r, 150)); } return bs.length; }""")
            extra = f" · tabs opened: {n}"
        cons = [c for c in cons]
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
