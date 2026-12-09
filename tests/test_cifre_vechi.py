"""Fails if a superseded headline figure appears in the current documents, the pitch or the app as if it were current.

Why: the scores changed several times (v1 49.8 → v2.2 35.5 → 42.5 → 45.8 → 47.2 after the human adjudication of 8–9 Dec 2026).
Old values left in a page or a slide contradict the result files. A mention is allowed when its line says it is history
(a transition such as "42.5 → 45.8", "from 45.8 to 47.2", or a word such as "before", "v1", "înainte").

Scope: Markdown, HTML, JS and JSON under the current folders; changelogs, archives, raw inputs and historical records are skipped.
Run:  python tests/test_cifre_vechi.py      (exit 1 and a list of file:line when something is found)
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).absolute().parent.parent

# superseded values, each with the context that makes it a headline claim (so ordinary numbers are not flagged)
D = r"[.,]"
OLD = [
    (rf"(?<![\d.,])45{D}8(?![\d])", "Romania 45.8 (AI-assisted codes, before the adjudication of 8–9 Dec 2026)"),
    (rf"(?<![\d.,])42{D}5(?![\d])", "Romania 42.5 (source check of 3 Dec, before the human checks)"),
    (rf"(?<![\d.,])35{D}5(?![\d])", "Romania 35.5 (v2.2 of 1 Dec, before the source check)"),
    (rf"(?<![\d.,])43{D}7(?![\d])", "Romania 43.7 (v2.1)"),
    (rf"(?i)(bulgar|\bBG\b)[^\n]{{0,40}}(?<![\d.,])43{D}0(?![\d])", "Bulgaria 43.0 (before the adjudication)"),
    (rf"(?i)(polan|polon|\bPL\b)[^\n]{{0,40}}(?<![\d.,])68{D}3(?![\d])", "Poland 68.3 (before the adjudication)"),
    (rf"29{D}2\s*[–-]\s*58{D}6", "interval 29.2–58.6 (old)"),
    (rf"29{D}8\s*[–-]\s*66{D}3", "interval 29.8–66.3 (old)"),
    (rf"19{D}2\s*[–-]\s*51{D}4", "interval 19.2–51.4 (old)"),
    (rf"44{D}0\s*[–-]\s*47{D}7|40{D}6\s*[–-]\s*44{D}3", "unknown bounds before the adjudication"),
    (r"(?<![\d.])0[.,]068\b|\b6[.,]8\s?%", "Sobol share 0.068 / 6.8% (30 Nov)"),
    (r"(?i)(ridicat|high)[^\n]{0,40}(?<![\d.,])7\s?%|(?<![\d.,])7\s?%[^\n]{0,20}(din|of the) 20[.,]000", "P(score ≥ 50) = 0.07 (old; now 0.38)"),
]
# a line that marks its figure as history
HISTORY = re.compile(r"→|->|\bfrom\b[^\n]{0,30}\bto\b|\bde la\b[^\n]{0,30}\bla\b|\bраніше\b|\bз\s[\d,.]+\s+до\b|"
                     r"(?i:\bbefore\b|\bearlier\b|\bprevious|\bold\b|\bv1\b|\bv2\.1\b|baseline|histor|istoric|înainte|anterio|"
                     r"\bwas\b|\bera\b|\bdădea\b|\bgave\b|superseded|raised|moved|a urcat|a ridicat|a coborât|a scăzut|dropped|rose|"
                     r"corrected|corectat|went|changed|schimbat|a mutat|до\b)")
SKIP_PARTS = ("_legacy", "/legacy", "vendor/", "/cautare/", "snapshots/", "/input/", "/istoric/", "node_modules", "/build/",
              "/notebooks/", "media/", "validare/adnotari/", "validare/date/", "/audit/")
SKIP_NAMES = ("CHANGELOG", "_arhiva", "ARCHIVE", "FINAL_REVIEW", "METHODOLOGY_AUDIT_V2_1", "AUDIT_REPORT", "RAPORT_AUDIT_INTERN",
              "provenance.json", "E_A_vs_model.json", "scor_pe_codor.json", "raport_validare.json", "test_cifre_vechi.py",
              "test_score_coding_sheet_v2.py", "coding_sheet_v2_RO_BG_PL_ai_assisted_scores.json")
FOLDERS = ("README.md", "pages/", "deck/pitch-10min/", "deck/wow/", "deck/en/", "deck/ro/", "assets/js/", "data/lang/",
           "data/cifre.json", "data/team4/deliverables/", "docs/", "mentor/", "data/team4/analysis/app/")


def files():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    for f in out:
        if not f.endswith((".md", ".html", ".js", ".json")) or not f.startswith(FOLDERS):
            continue
        if any(p in "/" + f for p in SKIP_PARTS) or any(n in f for n in SKIP_NAMES):
            continue
        yield f


def historical_record(text):
    head = text[:1500].lower()
    return "historical record" in head or "document istoric" in head or "arhivă" in head[:300]


def main():
    hits = []
    for f in files():
        text = (ROOT / f).read_text(encoding="utf-8", errors="replace")
        if historical_record(text):
            continue
        for n, line in enumerate(text.split("\n"), 1):
            for rx, why in OLD:
                for m in re.finditer(rx, line):
                    if m.start() and line[m.start() - 1] in "LMCQHVlmcqhv," or line[m.end():m.end() + 1] == "%":
                        continue  # SVG path coordinates and percentages are not scores
                    if line.lstrip().startswith("|") and HISTORY.search(line):
                        continue  # a table row that names an earlier version
                    # judge the sentence around the figure, not a whole minified line
                    s = max(line.rfind(". ", 0, m.start()), line.rfind("|", 0, m.start()), line.rfind(">", 0, m.start()), 0)
                    e = min([x for x in (line.find(". ", m.end()), line.find("|", m.end()), line.find("<", m.end())) if x != -1] or [len(line)])
                    if HISTORY.search(line[s:e]):
                        continue
                    hits.append(f"{f}:{n}: {why}: …{line[max(0, m.start() - 70):m.end() + 50].strip()}…")
    for h in hits:
        print(h)
    print(f"{len(hits)} superseded figure(s) presented as current" if hits else "no superseded figures presented as current")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
