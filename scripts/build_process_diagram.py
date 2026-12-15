"""Draws the process chart of the Data Dissemination indicators (one country, start to finish).

Writes data/team4/deliverables/img/process_flow.svg (tall, for documents: 4_REPLICATION.md, the jury
handout, the reproduction page) and process_flow_wide.svg (one row, for the pitch slide "feasible"; copied
into deck/pitch-10min/img/).
Each step is marked by who does it: a person, the AI assistant (always checked by people) or a script.
Usage: python scripts/build_process_diagram.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).absolute().parent.parent
OUT = ROOT / "data/team4/deliverables/img/process_flow.svg"
OUT_WIDE = ROOT / "data/team4/deliverables/img/process_flow_wide.svg"
DECKS = [ROOT / "deck/pitch-10min/img"]

INK, MUTED, LINE, SURFACE = "#172c37", "#5a6d79", "#c9d6de", "#ffffff"
WHO = {  # fill, border, label colour, label
    "person": ("#fbede6", "#b35b35", "#8f4424", "PERSON"),
    "ai": ("#fff3d9", "#986b16", "#7a5510", "AI, CHECKED BY PEOPLE"),
    "script": ("#e1f2ed", "#08776b", "#065f56", "SCRIPT"),
    "rule": ("#edf2f5", "#5a6d79", "#3f505b", "RULE"),
}
W, LEFT, RIGHT, GAP = 900, 170, 856, 30
FONT = "Archivo, 'Segoe UI', system-ui, sans-serif"
FONT_DOC = "'Times New Roman', Times, 'Liberation Serif', serif"  # the tall figure sits in the documents: same face as their text

# (phase, title, [(who, text), ...]); the boxes of a row are read left to right
ROWS = [
    ("1", "Scope", [("rule", "6 core statistics on IRRS and IROSS populations: S1 asylum applications, S2 first-instance "
                             "decisions, S3 pending cases, S4 international protection, S5 temporary protection, "
                             "S6 stateless persons (S7 internally displaced persons where they exist)")]),
    ("2", "Collect", [("person", "Map the national channels: the statistics office, the producing agency, the open-data portal"),
                      ("script", "Save every file with its URL, access date and SHA-256 fingerprint in the evidence register")]),
    ("3", "Code", [("ai", "First codes in the coding sheet, one row per check, each with its evidence"),
                   ("person", "Two people re-code blind in the Validation Lab"),
                   ("person", "Every disagreement settled at the source: the adjudicated coding sheet")]),
    ("4", "Score", [("script", "D1–D7 for each statistic, weighted by the share of the population each release covers"),
                    ("script", "Three indicators: I1 availability and findability, I2 open, documented format, I3 timeliness and detail"),
                    ("script", "Score 0–100 = mean of I1–I3, read in four bands: very low, low, high, very high")]),
    ("5", "Test", [("script", "Unknown codes: lowest and highest possible score"),
                   ("script", "Monte Carlo, 20,000 runs: 90% interval and level of confidence"),
                   ("script", "Sobol indices: which choice moves the score most")]),
    ("6", "Report", [("person", "Score, interval and level of confidence, with every code traceable to a saved file"),
                     ("rule", "Outside the score: the channel and language diagnostic and the do-no-harm flag"),
                     ("person", "Proposals that name who acts, simulated on the real codes")]),
]


def wrap(text, width, size):
    """Greedy word wrap for an approximate glyph width of 0.49 em."""
    per_line = max(8, int(width / (size * 0.49)))
    lines, cur = [], ""
    for word in text.split():
        if cur and len(cur) + 1 + len(word) > per_line:
            lines.append(cur); cur = word
        else:
            cur = f"{cur} {word}".strip()
    return lines + [cur]


def build():
    size, lh, pad, tag = 16.5, 22, 14, 11.5
    parts, y = [], 96
    row_tops = []
    for phase, title, boxes in ROWS:
        n = len(boxes)
        bw = (RIGHT - LEFT - GAP * (n - 1)) / n
        wrapped = [wrap(t, bw - 2 * pad, size) for _, t in boxes]
        h = max(len(w) for w in wrapped) * lh + 2 * pad + 22
        row_tops.append((y, h))
        # phase label
        cy = y + h / 2
        parts.append(f'<circle cx="34" cy="{cy:.1f}" r="19" fill="{INK}"/>'
                     f'<text x="34" y="{cy + 6:.1f}" text-anchor="middle" font-size="17" font-weight="700" fill="#fff">{phase}</text>'
                     f'<text x="64" y="{cy + 6:.1f}" font-size="19" font-weight="700" fill="{INK}">{title}</text>')
        for i, ((who, _), lines) in enumerate(zip(boxes, wrapped)):
            fill, stroke, lab, label = WHO[who]
            x = LEFT + i * (bw + GAP)
            parts.append(f'<rect x="{x:.1f}" y="{y}" width="{bw:.1f}" height="{h:.1f}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
            parts.append(f'<text x="{x + pad:.1f}" y="{y + pad + 9}" font-size="{tag}" font-weight="700" letter-spacing="1.1" fill="{lab}">{label}</text>')
            ty = y + pad + 22 + size
            tl = "".join(f'<tspan x="{x + pad:.1f}" y="{ty + k * lh:.1f}">{escape(s)}</tspan>' for k, s in enumerate(lines))
            parts.append(f'<text font-size="{size}" fill="{INK}">{tl}</text>')
            if i < n - 1:  # arrow to the next box in the row
                ax = x + bw + 4
                parts.append(f'<path d="M{ax:.1f} {y + h / 2:.1f} h{GAP - 12}" stroke="{MUTED}" stroke-width="2" marker-end="url(#arr)"/>')
        y += h + 30
    # arrows between phases, down the left column
    for (y0, h0), (y1, h1) in zip(row_tops, row_tops[1:]):
        parts.append(f'<path d="M34 {y0 + h0 / 2 + 21:.1f} V{y1 + h1 / 2 - 25:.1f}" stroke="{MUTED}" stroke-width="2" marker-end="url(#arr)"/>')
    # refresh loop: report back to collect
    (yc, hc), (yr, hr) = row_tops[1], row_tops[-1]
    lx = W - 8
    parts.append(f'<path d="M{RIGHT:.1f} {yr + hr / 2:.1f} H{lx} V{yc + hc / 2:.1f} H{RIGHT + 4:.1f}" fill="none" stroke="{MUTED}" '
                 f'stroke-width="1.6" stroke-dasharray="5 5" marker-end="url(#arr)"/>')
    parts.append(f'<text transform="translate({lx + 14} {(yc + yr) / 2:.1f}) rotate(-90)" font-size="13" fill="{MUTED}" '
                 f'text-anchor="middle">next edition: refresh the files and re-code</text>')
    # reproduction band
    yb = y
    parts.append(f'<rect x="{LEFT}" y="{yb}" width="{RIGHT - LEFT}" height="74" rx="9" fill="{SURFACE}" stroke="{LINE}" stroke-width="1.6"/>'
                 f'<text font-size="15.5" fill="{INK}"><tspan x="{LEFT + 14}" y="{yb + 30}"><tspan font-weight="700">Reproduce:</tspan>&#160;'
                 f'one script rebuilds every number from a fresh clone;</tspan>'
                 f'<tspan x="{LEFT + 14}" y="{yb + 54}">a browser page recomputes the scores and checks the file fingerprints</tspan></text>')
    # header and legend
    head = (f'<text x="0" y="30" font-size="22" font-weight="800" fill="{INK}">How a country is scored, start to finish</text>'
            f'<text x="0" y="56" font-size="14.5" fill="{MUTED}">IncNav Data Dissemination · Statonauts (Team 4) · '
            f'about 2.5–4 hours per country for one coder, plus the blind second coding</text>')
    lx0, leg = 0, []
    for key in ("person", "ai", "script", "rule"):
        fill, stroke, lab, label = WHO[key]
        leg.append(f'<rect x="{lx0}" y="70" width="14" height="14" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>'
                   f'<text x="{lx0 + 20}" y="82" font-size="12.5" font-weight="700" letter-spacing=".8" fill="{lab}">{label}</text>')
        lx0 += 34 + len(label) * 8.6
    total_h = yb + 74 + 6
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 0 {W + 26} {total_h:.0f}" font-family="{FONT_DOC}" role="img" '
           f'aria-labelledby="t d"><title id="t">How a country is scored, start to finish</title>'
           f'<desc id="d">Six phases: scope, collect, code, score, test, report. Each step is marked by who does it: a person, '
           f'the AI assistant (always checked by two people) or a script.</desc>'
           f'<defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
           f'<path d="M0 0 L10 5 L0 10 z" fill="{MUTED}"/></marker></defs>'
           f'<rect x="-6" y="0" width="{W + 26}" height="{total_h:.0f}" fill="{SURFACE}"/>'
           + head + "".join(leg) + "".join(parts) + "</svg>")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(svg, encoding="utf-8")
    print(OUT.relative_to(ROOT), f"{total_h:.0f} px high")


# one row for a 16:9 slide: (phase, title, who, tag, short text)
WIDE = [
    ("1", "Scope", "rule", "RULE", "6 core statistics, IRRS and IROSS"),
    ("2", "Collect", "person", "PERSON + SCRIPT", "sources mapped, every file fingerprinted"),
    ("3", "Code", "ai", "AI, THEN 2 PEOPLE", "AI proposes; two people re-code blind and settle at source"),
    ("4", "Score", "script", "SCRIPT", "D1–D7 → I1–I3 → score 0–100"),
    ("5", "Test", "script", "SCRIPT", "unknowns as bounds, 20,000 runs, Sobol"),
    ("6", "Report", "person", "PERSON", "score, interval, and who can act"),
]


def build_wide():
    cols, colw, gap, size, lh, pad = len(WIDE), 250, 26, 17, 21, 12
    width = cols * colw + (cols - 1) * gap
    wrapped = [wrap(t, colw - 2 * pad, size) for *_, t in WIDE]
    h = max(len(w) for w in wrapped) * lh + 2 * pad + 50
    parts = []
    for c, ((phase, title, who, tag, _), lines) in enumerate(zip(WIDE, wrapped)):
        fill, stroke, lab, _ = WHO[who]
        x = c * (colw + gap)
        parts.append(f'<rect x="{x}" y="0" width="{colw}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>'
                     f'<text x="{x + pad}" y="{pad + 17}" font-size="19" font-weight="800" fill="{INK}">{phase} · {title}</text>'
                     f'<text x="{x + pad}" y="{pad + 37}" font-size="11.5" font-weight="700" letter-spacing="1" fill="{lab}">{tag}</text>')
        tl = "".join(f'<tspan x="{x + pad}" y="{pad + 50 + size + k * lh}">{escape(s)}</tspan>' for k, s in enumerate(lines))
        parts.append(f'<text font-size="{size}" fill="{INK}">{tl}</text>')
        if c < cols - 1:
            parts.append(f'<path d="M{x + colw + 3} {h / 2} h{gap - 8}" stroke="{MUTED}" stroke-width="2.2" marker-end="url(#arr)"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {h}" font-family="{FONT}" role="img" aria-labelledby="tw">'
           f'<title id="tw">How a country is scored: scope, collect, code, score, test, report. People map the sources, re-code blind and '
           f'settle disagreements; the AI proposes the first codes; scripts compute the score and its uncertainty.</title>'
           f'<defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
           f'<path d="M0 0 L10 5 L0 10 z" fill="{MUTED}"/></marker></defs>' + "".join(parts) + "</svg>")
    OUT_WIDE.write_text(svg, encoding="utf-8")
    for d in DECKS:
        if d.parent.exists():
            d.mkdir(exist_ok=True); (d / OUT_WIDE.name).write_text(svg, encoding="utf-8")
    print(OUT_WIDE.relative_to(ROOT), f"{width}x{h:.0f}", "and copied to", len(DECKS), "decks")


if __name__ == "__main__":
    build()
    build_wide()
