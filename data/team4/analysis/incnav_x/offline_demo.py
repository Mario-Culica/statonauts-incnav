"""Fallback offline demo: pages/incnavx_offline.html, with all results embedded in the page (works without a server or network, by double-click)."""
import json
import os
import re

import core

NAMES = ["summary.json", "kg.json", "invisibility.json", "adversarial.json", "retrieval.json", "twin.json", "twin_tables.json", "observatory.json",
         "twin_ext.json", "benchmarks.json", "international.json", "observatory_ext.json", "twin_tables_BG.json", "twin_tables_PL.json", "../../v2/rezultate_v2.json"]


def main():
    src = open(core.L(os.path.join(core.ROOT, "pages", "incnavx.html")), encoding="utf-8").read()
    data = {}
    for n in NAMES:
        p = os.path.join(core.RESULTS, n)
        if os.path.exists(core.L(p)):
            data[n] = json.load(open(core.L(p), encoding="utf-8"))
    eng = open(core.L(os.path.join(core.ROOT, "assets", "js", "team4-engine-v2.js")), encoding="utf-8").read()
    shim = ("<script>window.__IX__ = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";</script>\n<script>" + eng + "</script>")
    out, n = re.subn(r'<script src="\.\./assets/js/team4-engine-v2\.js(\?v=[^"]*)?"></script>', lambda m: shim, src)
    assert n == 1, "the engine script tag was not found"
    out = out.replace("const get = n => fetch(R + n, { cache: 'no-store' }).then(r => { if (!r.ok) throw new Error(n); return r.json(); });",
                      "const get = n => window.__IX__ && window.__IX__[n] ? Promise.resolve(window.__IX__[n]) : Promise.reject(new Error(n));")
    out = out.replace("<title>IncNav-X · Statonauts</title>", "<title>IncNav-X · Statonauts (offline demo)</title>")
    assert "window.__IX__[n]" in out, "replacing the get function failed"
    p = os.path.join(core.ROOT, "pages", "incnavx_offline.html")
    open(core.L(p), "w", encoding="utf-8", newline="\n").write(out)
    print("written", p, round(len(out) / 1e6, 1), "MB")


if __name__ == "__main__":
    main()
