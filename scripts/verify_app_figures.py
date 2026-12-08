"""Checks the figures shown in every app page against the result files.

Loads each page in headless Edge (local server on http://localhost:8770), takes the page text
(hidden tabs included) and reports:
  1. the v2.2 headline values found, compared with analysis/v2/rezultate_v2.json;
  2. older headline values (v1 49.8, v2 45.7, v2.1 43.7, v1 path 88.8 / 97.1, v1 interval 39.7–58.8,
     v1 components) that appear without a version label nearby;
  3. leftover Romanian words outside a list of proper names and quoted source titles.
Usage: python scripts/verify_app_figures.py   (exit code 1 if a problem is found)
Browser: Edge by default; set VERIFY_BROWSER=chrome (or chromium) on macOS or Linux.
"""
import json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
BASE = "http://localhost:8770/"
V2 = json.loads((ROOT / "data/team4/analysis/v2/rezultate_v2.json").read_text(encoding="utf-8"))
PAGES = ["index.html", "explorator.html", "laborator.html", "evaluare.html", "cifre.html", "observator.html", "fisa.html?tara=RO", "fisa.html?tara=BG", "fisa.html?tara=PL", "analiza.html", "surse.html", "metodologie.html",
         "politici.html", "incnavx.html", "pilot.html", "reproducere.html", "audit.html", "juriu.html",
         "recodare.html", "ua.html", "validare/utilizatori.html", "validare/index.html",
         "mentor/indicatori_explicati.html", "mentor/intalnire_mentor.html",
         "data/team4/analysis/app/index.html"]

ro = V2["tari"]["RO"]
f1 = lambda x: f"{x:.1f}"
EXPECT = {"RO score": f1(ro["scor"]), "BG score": f1(V2["tari"]["BG"]["scor"]), "PL score": f1(V2["tari"]["PL"]["scor"]),
          "RO interval": f"{f1(ro['monte_carlo_90'][0])}–{f1(ro['monte_carlo_90'][1])}",
          **{k: f1(v) for k, v in ro["indicatori"].items()}}
# Figures that specific pages must show, read from the result files (not only the headline values).
CH = json.loads((ROOT / "data/team4/analysis/v2/diagnostic_channel_RO.json").read_text(encoding="utf-8"))
TW = json.loads((ROOT / "data/team4/analysis/incnav_x/results/twin.json").read_text(encoding="utf-8"))["shapley"]
chan = [("channel national", str(CH["national"]["index"])), ("channel international", str(CH["international"]["index"])),
        ("channel gap", str(CH["gap_points"]))]
comps = [(k, f1(v)) for k, v in ro["componente"].items()]
REQUIRE = {
    "laborator.html": [("RO score", f1(ro["scor"]))] + comps + chan + [("RO interval", EXPECT["RO interval"])],
    "metodologie.html": [("RO score", f1(ro["scor"]))] + chan,
    "politici.html": [(f"Shapley #{x['interventie']}", f"+{x['Shapley_S']:.2f}") for x in TW if x["Shapley_S"]],
    "evaluare.html": [("RO score", f1(ro["scor"]))] + comps,
    "fisa.html?tara=RO": [("RO score", f1(ro["scor"])), ("RO interval", EXPECT["RO interval"])] + comps,
    "fisa.html?tara=BG": [("BG score", f1(V2["tari"]["BG"]["scor"]))] + [(k, f1(v)) for k, v in V2["tari"]["BG"]["componente"].items()],
    "fisa.html?tara=PL": [("PL score", f1(V2["tari"]["PL"]["scor"]))] + [(k, f1(v)) for k, v in V2["tari"]["PL"]["componente"].items()],
    "cifre.html": [(f["id"], f"{f['value']:,}") for f in json.loads((ROOT / "data/cifre.json").read_text(encoding="utf-8"))["figures"]],
    "juriu.html": [("RO score", f1(ro["scor"])), ("RO interval", EXPECT["RO interval"]), ("P(>=50)", f"{ro['P_peste_50']:.2f}")],
}
LABEL = re.compile(r"v1|v2\b|v2\.1|baseline|source check|verificarea surselor|histor|earlier|previous|before|old|was |withdrawn|archiv|record", re.I)
# (?<![\d.,]) and (?!\d): skip digits inside a longer number, e.g. table cells 2.44|9.85 read as "2.449.85"
STALE = [r"(?<![\d.,])49[.,]8(?!\d)", r"(?<![\d.,])45[.,]7(?!\d)", r"(?<![\d.,])43[.,]7(?!\d)", r"(?<![\d.,])88[.,]8(?!\d)", r"(?<![\d.,])97[.,]1(?!\d)", r"39[.,]7\s*[–-]\s*58[.,][89]",
         r"(?<![\d.,])35[.,]5(?![\d%])", r"19[.,]2\s*[–-]\s*51[.,]4",  # v2.2 before the source check of 03.12.2026
         r"\bD2\D{0,8}25\b", r"\bD3\D{0,8}66[.,]7", r"\bD4\D{0,8}30\b", r"\bD5\D{0,8}64[.,]3", r"\bD6\D{0,8}46[.,]2"]
RO_WORD = re.compile(r"\b[\wăâîșțĂÂÎȘȚ]*[ăâîșțĂÂÎȘȚ][\wăâîșțĂÂÎȘȚ]*\b|\b(și|pentru|este|sunt|care|nu este|din|privind)\b")
NAMES = {"București", "Constanța", "Iași", "Timiș", "Galați", "Brașov", "Mureș", "Bistrița", "Năsăud", "Argeș", "Neamț",
         "Vâlcea", "Botoșani", "Dâmbovița", "Buzău", "Brăila", "Călărași", "Ialomița", "Sălaj", "Maramureș", "Hunedoara",
         "Caraș", "Severin", "Bacău", "Vaslui", "Suceava", "Prahova", "Covasna", "Harghita", "Fierăscu", "Țării", "Româniă"}

problems = 0
with sync_playwright() as p:
    ch = os.environ.get("VERIFY_BROWSER", "msedge")
    b = p.chromium.launch(channel=None if ch == "chromium" else ch, headless=True)
    pg = b.new_page(reduced_motion="reduce")  # figures are read in their final state (no count-up animation)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    for page in PAGES:
        errs.clear()
        # the site pages live in pages/; entries with a folder (validare/, deck/, data/) are given in full
        pg.goto(BASE + ("" if "/" in page.split("?")[0] else "pages/") + page, timeout=120000, wait_until="load")
        pg.wait_for_timeout(2500)
        txt = pg.evaluate("""() => { const c = document.body.cloneNode(true);
            c.querySelectorAll('script,style,noscript,details.data-details,details.metric-details,[lang=ro],[lang=uk],blockquote,q,.src-excerpt').forEach(e => e.remove());
            return c.textContent.replace(/\\s+/g, ' '); }""")
        found = {k: v for k, v in EXPECT.items() if v in txt}
        stale = []
        for pat in STALE:
            for m in re.finditer(pat, txt):
                ctx = txt[max(0, m.start() - 700): m.end() + 160]  # a table heading may sit well before its cells
                if not LABEL.search(ctx):
                    stale.append(ctx.strip()[:200])
        words = [w for w in RO_WORD.findall(txt) if isinstance(w, str)]
        rows = re.findall(RO_WORD, txt)
        ro_words = sorted({(w if isinstance(w, str) else w[0]) for w in RO_WORD.finditer(txt) for w in [w.group(0)]} - NAMES)
        missing = [f"{k} {v}" for k, v in REQUIRE.get(page, []) if v not in txt]
        bad = bool(stale or errs or missing)
        problems += bad
        print(f"\n== {page}: headline values {sorted(found)}; unlabelled older values {len(stale)}; "
              f"Romanian words {len(ro_words)}; page errors {len(errs)}")
        for m in missing:
            print("   expected figure not shown:", m)
        for s in stale[:6]:
            print("   older value without a label:", s)
        if ro_words:
            print("   Romanian words:", ", ".join(ro_words[:40]))
        for e in errs[:3]:
            print("   page error:", e[:200])
    b.close()
print("\nexpected v2.2 values:", EXPECT)
print("pages with problems:", problems)
sys.exit(1 if problems else 0)
