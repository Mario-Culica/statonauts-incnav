"""Findability test: analysis. Combines
  1. the crawl (crawl_gasire.py): clicks from the authority's home page to its statistics page, to the first 2025-26
     asylum file and to the 2025 figure itself, looked for in the visited pages and in every candidate file
     (XLSX, XLS, CSV, PDF, downloaded and read here);
  2. people (validare/utilizatori.html?set=tari, files validare/adnotari/gasire_*.json, trial runs excluded): share who
     found the right figure, median time and clicks, give-ups; with no participants the results are "no participants yet",
     never estimated;
  3. D7 of the adjudicated coding sheet, for comparison.
An answer is right when within 2% of the national key or of the Eurostat value (the D6 slots of the adjudicated sheet);
T1 = asylum applications in 2025, T2 = first-instance decisions in 2025, all outcomes;
for Romania T2 the right answer is "the information is not available" (not published nationally for 2025).
Writes rezultate/gasire.json. Usage: python validare/gasire/analiza_gasire.py
"""
import csv, glob, io, json, re, statistics, sys, time, urllib.request
from pathlib import Path

HERE = Path(__file__).absolute().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from crawl_gasire import KEYS, key_hits  # noqa: E402

ACCEPT = {("RO", "T1"): [1200, 1185], ("BG", "T1"): [3895], ("PL", "T1"): [13232, 13230],
          ("RO", "T2"): None, ("BG", "T2"): [4662, 4655], ("PL", "T2"): [7587, 7590]}
# a published figure with another definition: BG prints a 'total decisions' of 7,090 that adds discontinued procedures
ALT = {("BG", "T2"): [7090]}
TASK = {"G-RO1": ("RO", "T1"), "G-BG1": ("BG", "T1"), "G-PL1": ("PL", "T1"),
        "G-RO2": ("RO", "T2"), "G-BG2": ("BG", "T2"), "G-PL2": ("PL", "T2")}
NA = re.compile(r"not available|nu este disponibil|nu exist|not published|nepublicat", re.I)
UA = "Mozilla/5.0 (research findability test)"
import threading  # noqa: E402
PDF_LOCK = threading.Lock()


def download(url, limit_s=90, max_bytes=25_000_000):
    """Download with a hard time limit (a server sending tiny pieces never trips the socket timeout)."""
    from crawl_gasire import iri
    r = urllib.request.urlopen(urllib.request.Request(iri(url), headers={"User-Agent": UA}), timeout=30)
    t0, chunks, n = time.time(), [], 0
    while True:
        c = r.read(262_144)
        if not c:
            break
        chunks.append(c); n += len(c)
        if n > max_bytes or time.time() - t0 > limit_s:
            raise TimeoutError(f"stopped after {round(time.time() - t0)} s and {n} bytes")
    return b"".join(chunks), (r.headers.get("Content-Type") or "").lower()


def pdf_text(b, limit_s=120):
    """Read a PDF in a separate process: a damaged file can crash MuPDF, and must not take the analysis with it."""
    import subprocess, tempfile, os
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        f.write(b); name = f.name
    try:
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", "-c",
                            "import sys,fitz; sys.stdout.reconfigure(encoding='utf-8'); "
                            "print(' '.join(p.get_text() for p in fitz.open(sys.argv[1])))", name],
                           capture_output=True, timeout=limit_s, encoding="utf-8", errors="ignore")
        if r.returncode != 0:
            raise RuntimeError(f"PDF reader exited with code {r.returncode}")
        return r.stdout
    finally:
        os.unlink(name)


def file_text(url):
    b, ct = download(url)
    low = url.lower().split("?")[0]
    if low.endswith(".pdf") or "pdf" in ct:
        return pdf_text(b)
    if low.endswith((".docx", ".odt")) or "wordprocessingml" in ct or "opendocument.text" in ct:
        import zipfile
        z = zipfile.ZipFile(io.BytesIO(b))
        xml = z.read("word/document.xml" if "word/document.xml" in z.namelist() else "content.xml").decode("utf-8", "ignore")
        return re.sub(r"<[^>]+>", " ", xml)
    if low.endswith((".xlsx", ".xls")) or "sheet" in ct or "excel" in ct:
        try:
            import openpyxl
            wb = openpyxl.load_workbook(io.BytesIO(b), read_only=True, data_only=True)
            return " ".join(str(c) for ws in wb for row in ws.iter_rows(values_only=True) for c in row if c is not None)
        except Exception:  # noqa: BLE001  (old .xls)
            import pandas as pd
            return " ".join(str(v) for df in pd.read_excel(io.BytesIO(b), sheet_name=None, header=None).values() for v in df.values.ravel())
    return re.sub(r"<[^>]+>", " ", b.decode("utf-8", "ignore"))


def crawl_part(country, max_files=None):
    """Cached in rezultate/figura_<country>.json for the same crawl run."""
    c = json.load(open(HERE / "rezultate" / f"crawl_{country}.json", encoding="utf-8"))
    cache = HERE / "rezultate" / f"figura_{country}.json"
    if cache.exists():
        old = json.load(open(cache, encoding="utf-8"))
        if old.get("run") == c["run"]:
            return old
    res = _crawl_part(country, c, max_files)
    json.dump(res, open(cache, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return res


def _crawl_part(country, c, max_files):
    figure, page_checks = {}, []
    from crawl_gasire import fetch
    for p in c["pages"]:                          # pages flagged during the crawl are re-read with the final rule
        if p.get("key_hits"):
            ctx = []
            hits = key_hits(fetch(p["url"])[2], country, ctx)
            page_checks.append(dict(url=p["url"], clicks=p["depth"], key_hits=hits, contexts=ctx))
            for t in hits:
                if t not in figure or p["depth"] < figure[t]["clicks"]:
                    figure[t] = dict(clicks=p["depth"], url=p["url"], where="page", contexts=ctx)
    checked = []
    readable = re.compile(r"\.(xlsx?|csv|ods|pdf|docx|odt)(\?|$)|gov\.pl/attachment/|/resource/", re.I)
    cand = [f for f in c.get("candidate_files", []) if readable.search(f["url"])][:max_files]

    def read(f):
        ctx = []
        try:
            hits, err = key_hits(file_text(f["url"]), country, ctx), None
        except Exception as e:  # noqa: BLE001
            hits, err = [], f"{type(e).__name__}: {str(e)[:80]}"
        return dict(f, key_hits=hits, error=err, contexts=ctx)

    # level by level (fewest clicks first), 6 files at a time; once every figure is found and all files at fewer
    # clicks have been read, the minimum is fixed and the remaining files cannot change it
    from concurrent.futures import ThreadPoolExecutor
    for level in sorted({f["clicks"] for f in cand}):
        if all(t in figure and figure[t]["clicks"] < level for t in KEYS[country]):
            break
        batch = [f for f in cand if f["clicks"] == level]
        with ThreadPoolExecutor(6) as ex:
            for r in ex.map(read, batch):
                checked.append(r)
                print(country, len(checked), "/", len(cand), r["clicks"], "clicks", r["key_hits"] or "", r["error"] or "", r["url"][-55:], flush=True)
                for t in r["key_hits"]:
                    if t not in figure or r["clicks"] < figure[t]["clicks"]:
                        figure[t] = dict(clicks=r["clicks"], url=r["url"], where="file", on_page=r["on_page"], text=r["text"],
                                         path=r.get("path"), contexts=r["contexts"])
    g = c["found"]
    return dict(run=c["run"], rules=c["rules"], files_read=len(checked), files_readable=len(cand), pages_visited=c["pages_visited"], pages_failed=c["pages_failed"],
                stats_page_clicks=g.get("A_stats_page", {}).get("clicks"), stats_page_path=g.get("A_stats_page", {}).get("path"),
                first_statistical_file_clicks=g.get("B_statistical_file_2025_26", {}).get("clicks"),
                first_statistical_file=g.get("B_statistical_file_2025_26", {}).get("url"),
                first_statistical_file_path=g.get("B_statistical_file_2025_26", {}).get("path"),
                candidate_files=len(c.get("candidate_files", [])),
                figure_2025={t: figure.get(t) for t in KEYS[country]}, pages_rechecked=page_checks, files_checked=checked)


def right(ans, key):
    if key is None:
        return bool(ans) and bool(NA.search(str(ans)))
    m = re.findall(r"\d[\d .,\u00a0\u202f]*", str(ans or ""))
    nums = [float(re.sub(r"[ .,\u00a0\u202f]", "", x)) for x in m if re.sub(r"[ .,\u00a0\u202f]", "", x)]
    return any(abs(n - k) <= 0.02 * k for n in nums for k in key)


def people_part():
    files = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(str(ROOT / "validare" / "adnotari" / "gasire_*.json")))]
    files = [f for f in files if f.get("consimtamant") and not f.get("test")]
    out = {"participants": len(files)}
    for (c, t) in ACCEPT:
        rows = [r for f in files for r in f["raspunsuri"] if TASK.get(r["sarcina"]) == (c, t)]
        if not rows:
            out[f"{c}_{t}"] = "no participants yet"; continue
        ok = [right(r["raspuns"], ACCEPT[(c, t)]) for r in rows]
        alt = [right(r["raspuns"], ALT[(c, t)]) for r in rows] if (c, t) in ALT else [False] * len(rows)
        out[f"{c}_{t}"] = dict(n=len(rows), right=sum(ok), share_right=round(sum(ok) / len(rows), 2),
                               published_total_other_definition=sum(alt),
                               median_seconds=statistics.median(r["secunde"] for r in rows),
                               median_clicks=statistics.median(r["clicuri"] for r in rows),
                               gave_up=sum(bool(r["abandon"]) for r in rows), asked_help=sum(bool(r["ajutor"]) for r in rows))
    return out


def d7_part():
    sheet = ROOT / "data/team4/analysis/v2/coding_sheet_v2_RO_BG_PL_human_adjudicated.csv"
    codes = {}
    for r in csv.DictReader(open(sheet, encoding="utf-8")):
        if r["record_type"] == "findability":
            codes.setdefault(r["country"], {})[r["item"]] = r["code"]
    res = json.load(open(ROOT / "data/team4/analysis/v2/rezultate_v2.json", encoding="utf-8"))["tari"]
    return {c: dict(D7=res[c]["componente"]["D7"], codes=codes[c]) for c in codes}


def d7_sensitivity(d7, crawl):
    """What D7 would be with a sixth element: the statistics page is at most 2 clicks from the home page (yes 1, no 0).
    Reported only; the official D7 keeps its five elements."""
    sheet = ROOT / "data/team4/analysis/v2/coding_sheet_v2_RO_BG_PL_human_adjudicated.csv"
    res = json.load(open(ROOT / "data/team4/analysis/v2/rezultate_v2.json", encoding="utf-8"))["tari"]
    val = {"yes": 1, "partial": .5, "no": 0, "unknown": .5}
    out = {}
    for c, x in d7.items():
        depth = crawl[c]["stats_page_clicks"]
        extra = 1 if depth is not None and depth <= 2 else 0
        new_d7 = round(100 * (sum(val[v] for v in x["codes"].values()) + extra) / 6, 1)
        comp = res[c]["componente"]
        I1 = (comp["D1"] + new_d7) / 2
        I = res[c]["indicatori"]
        score = round((I1 + I["I2"] + I["I3"]) / 3, 1)
        out[c] = dict(stats_page_clicks=depth, extra_element=extra, D7_official=x["D7"], D7_with_depth=new_d7,
                      score_official=res[c]["scor"], score_with_depth=score)
    return out


if __name__ == "__main__":
    out = dict(run=time.strftime("%Y-%m-%dT%H:%M"), keys={f"{c}_{t}": v for (c, t), v in ACCEPT.items()},
               crawl={c: crawl_part(c) for c in ("RO", "BG", "PL")}, people=people_part(), d7=d7_part(),
               manual_checks=json.load(open(HERE / "rezultate" / "verificari_manuale.json", encoding="utf-8")))
    out["d7_sensitivity"] = d7_sensitivity(out["d7"], out["crawl"])
    # the result: fewest clicks to a hit that a person read and confirmed (automatic hits include false ones)
    summary = {}
    for c in ("RO", "BG", "PL"):
        row = dict(stats_page_clicks=out["crawl"][c]["stats_page_clicks"])
        for t in ("T1", "T2"):
            ok = [m for m in out["manual_checks"][c] if m.get("task", "T1") == t and m.get("verdict") in (True, "computed")]
            row[t] = (dict(clicks=min(m["clicks"] for m in ok), printed=all(m["verdict"] is True for m in ok if m["clicks"] == min(x["clicks"] for x in ok)))
                      if ok else "not published")
        summary[c] = row
    out["verified_summary"] = summary
    json.dump(out, open(HERE / "rezultate" / "gasire.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for c, v in out["crawl"].items():
        fig = {t: (x["clicks"], x["where"], x["url"][:70]) if x else None for t, x in v["figure_2025"].items()}
        print(c, "| D7", out["d7"][c]["D7"], "| pages", v["pages_visited"], "| stats page", v["stats_page_clicks"],
              "| first 2025-26 statistical file", v["first_statistical_file_clicks"], "of", v["candidate_files"], "| figure", fig)
    print("people:", out["people"]["participants"], "participants")
    print("D7 sensitivity:", out["d7_sensitivity"])
    print("VERIFIED:", out["verified_summary"])
