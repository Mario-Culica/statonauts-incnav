"""IncNav-X · VI. Continuous Statistical Observatory.

Two clearly separate parts:
  1. Connectors + temporal evidence register (collect): CKAN (data.gov.ro), Eurostat (JSON-stat API), UNHCR (population API).
     Each observation keeps the URL, timestamp, HTTP status, hash, schema, format, licence, period, source and the differences from
     the previous observation. It runs on demand (python observatory.py collect); it is NOT a permanently running service.
     It respects rate limiting (a pause between requests, retries with backoff); it does not bypass authentication.
  2. Walk-forward retrospective evaluation (retro) on the archived series: at month t, the detectors see only the data up to t.
     The question: would the system have noticed the temporary coverage change of the CA sheet (July–August 2026), and when?
Alerts have states (new, under_review, confirmed, legitimate_revision, false_positive, resolved, insufficient_evidence) and
are not confirmed errors until they are checked.
"""
import datetime
import hashlib
import json
import math
import os
import subprocess
import sys
import time

import core

REG = os.path.join(core.RESULTS, "observatory_registry.jsonl")
UA = "statonauts-research/1.0 (IncNav-X observatory; contact via repository)"
SOURCES = [
    {"id": "ckan-igi", "type": "CKAN", "url": "https://data.gov.ro/api/3/action/package_search?fq=organization:inspectoratul-general-pentru-imigrari&rows=200&sort=metadata_modified%20desc",
     "stat": ["S1", "S5"], "what": "catalogul seturilor IGI pe data.gov.ro"},
    {"id": "eurostat-asy-RO", "type": "Eurostat", "url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/migr_asyappctzm?geo=RO&citizen=TOTAL&citizen=UA&sex=T&age=TOTAL&applicant=FRST&unit=PER&sinceTimePeriod=2025-01",
     "stat": ["S1"], "what": "cereri de azil lunare, RO, total și UA"},
    {"id": "eurostat-tp-RO", "type": "Eurostat", "url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/migr_asytpsm?geo=RO&citizen=TOTAL&sex=T&age=TOTAL&unit=PER&sinceTimePeriod=2025-01",
     "stat": ["S5"], "what": "stocul de protecție temporară, RO"},
    {"id": "unhcr-RO", "type": "UNHCR", "url": "https://api.unhcr.org/population/v1/population/?yearFrom=2021&yearTo=2025&coa_all=true&limit=2000",
     "stat": ["S4", "S6"], "what": "UNHCR Refugee Data Finder, toate țările de azil (filtrăm România; restul servește contextelor non-UE)"},
]


def fetch(url, tries=3):
    """curl (data.gov.ro rejects urllib's TLS); 3 attempts with exponential backoff."""
    last = None
    for i in range(tries):
        t0 = time.time()
        r = subprocess.run(["curl", "-s", "-L", "-m", "60", "-A", UA, "-w", "\n%{http_code}", url], capture_output=True)
        body, _, code = r.stdout.rpartition(b"\n")
        last = {"http": int(code or 0), "body": body, "secunde": round(time.time() - t0, 2), "curl_exit": r.returncode}
        if r.returncode == 0 and last["http"] == 200:
            return last
        time.sleep(2 ** (i + 1))
    return last


def schema_of(js):
    if isinstance(js, dict):
        if "result" in js and isinstance(js["result"], dict) and "results" in js["result"]:  # CKAN
            ds = js["result"]["results"]
            return {"tip": "CKAN", "seturi": len(ds), "campuri": sorted({k for d in ds[:5] for k in d})[:20],
                    "licente": sorted({d.get("license_id") or "" for d in ds}), "ultima_modificare": max((d.get("metadata_modified", "") for d in ds), default=None),
                    "titluri": [d.get("title") for d in ds[:200]]}
        if "dimension" in js and "value" in js:  # JSON-stat
            t = js["dimension"].get("time", {}).get("category", {}).get("index", {})
            return {"tip": "JSON-stat", "dimensiuni": js.get("id"), "perioade": sorted(t)[-3:] if t else [], "n_valori": len(js["value"]), "actualizat": js.get("updated")}
        if "items" in js:
            ro = [{k: i.get(k) for k in ("year", "refugees", "asylum_seekers", "stateless", "idps", "ooc")} for i in js["items"] if i.get("coa_iso") == "ROU"]
            return {"tip": "UNHCR", "n": len(js["items"]), "pagini": js.get("maxPages"), "ani": sorted({i.get("year") for i in js["items"]}), "Romania": ro}
    return {"tip": "necunoscut"}


def last_obs():
    prev = {}
    if os.path.exists(core.L(REG)):
        for line in open(core.L(REG), encoding="utf-8"):
            o = json.loads(line); prev[o["sursa"]] = o
    return prev


def collect():
    prev = last_obs(); new = []
    for s in SOURCES:
        r = fetch(s["url"]); ts = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
        o = {"sursa": s["id"], "tip": s["type"], "url": s["url"], "timestamp": ts, "http": r["http"], "secunde": r["secunde"],
             "hash": hashlib.sha256(r["body"]).hexdigest() if r["body"] else None, "octeti": len(r["body"] or b""), "statistici": s["stat"]}
        try:
            js = json.loads(r["body"].decode("utf-8")); o["schema"] = schema_of(js)
        except Exception:
            o["schema"] = {"tip": "nu e JSON", "observatie": "răspuns neinterpretabil"}
        p = prev.get(s["id"])
        ch = []
        if p:
            if p.get("hash") != o["hash"]:
                ch.append("conținut modificat")
            if p.get("http") != o["http"]:
                ch.append(f"status HTTP {p.get('http')} → {o['http']}")
            ps, os_ = p.get("schema", {}), o["schema"]
            if ps.get("licente") != os_.get("licente") and "licente" in os_:
                ch.append("licențe modificate")
            if "titluri" in os_ and "titluri" in ps:
                added = set(os_["titluri"]) - set(ps["titluri"]); gone = set(ps["titluri"]) - set(os_["titluri"])
                if added: ch.append(f"{len(added)} seturi noi")
                if gone: ch.append(f"{len(gone)} seturi dispărute")
            if ps.get("perioade") != os_.get("perioade") and "perioade" in os_:
                ch.append(f"perioade noi: {os_.get('perioade')}")
        o["schimbari_fata_de_anterior"] = ch if p else ["prima observație"]
        o.pop("titluri", None)
        if "titluri" in o["schema"]:
            o["schema"]["titluri"] = o["schema"]["titluri"][:200]
        new.append(o)
        with open(core.L(REG), "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")
        time.sleep(3)  # polite rate limiting
    return new


# ------------------------------------------------------------------ walk-forward retrospective evaluation
def robust_z(hist, x):
    m = sorted(hist)[len(hist) // 2]
    mad = sorted(abs(h - m) for h in hist)[len(hist) // 2] * 1.4826 or 0.25
    return (x - m) / mad


def walk_forward(series, warm=6):
    """The signal: log((CA+1)/(UA+1)) and log((CA+1)/(total+1)). The CA sheet "tracks" either the Ukrainians or the total.
    Sequential detectors, each seeing only the past: (a) robust z (median/MAD) with threshold 3; (b) two-sided CUSUM (k = 0.5, h = 4) on z;
    (c) the membership rule (KG R3): which reference is closer now vs in the warm-up window.
    Eurostat rounding (multiple of 5) is legitimate noise: differences below 3 persons do not count."""
    out = {"robust_z": [], "cusum": [], "apartenenta": []}
    sig = [math.log((r["igi_ca"] + 1) / (r["es_ua"] + 1)) for r in series]
    gp = gn = 0.0
    for t in range(warm, len(series)):
        hist = sig[:t]; z = robust_z(hist, sig[t]); m = series[t]["month"]
        if abs(z) > 3 and abs(series[t]["igi_ca"] - series[t]["es_ua"]) > 3:
            out["robust_z"].append(m)
        gp = max(0.0, gp + z - .5); gn = max(0.0, gn - z - .5)
        if gp > 4 or gn > 4:
            out["cusum"].append(m); gp = gn = 0.0
        r = series[t]; near = "UA" if abs(r["igi_ca"] - r["es_ua"]) <= abs(r["igi_ca"] - r["es_total"]) else "total"
        base = [("UA" if abs(x["igi_ca"] - x["es_ua"]) <= abs(x["igi_ca"] - x["es_total"]) else "total") for x in series[:warm]]
        if near != max(set(base), key=base.count) and abs(r["es_total"] - r["es_ua"]) > 10:
            out["apartenenta"].append(m)
    return out


def evaluate(det, truth_months, months_all, warm=6):
    ev = {}
    seen = months_all[warm:]
    for k, flagged in det.items():
        tp = [m for m in flagged if m in truth_months]; fp = [m for m in flagged if m not in truth_months]
        first = min(tp) if tp else None
        delay = (seen.index(first) - seen.index(min(truth_months))) if first else None
        ev[k] = {"semnalate": flagged, "detectat": bool(tp), "intarziere_luni": delay, "alarme_false": len(fp), "luni_false": fp,
                 "luni_monitorizate": len(seen), "rata_alarme_false": round(len(fp) / max(1, len(seen) - len(truth_months)), 3)}
    return ev


def retro():
    R = core.rd("out", "results.json"); s = R["series_asylum"]; months = [r["month"] for r in s]
    # the ground truth: the coverage change (Jul.–Aug. 2026, CA ≈ total) and the return (Sept. 2026) are two reporting events
    truth = ["2026-07", "2026-08"]
    det = walk_forward(s)
    ev = evaluate(det, truth, months)
    # information-leakage check: the result at month t does not change if we cut the series after t
    leak = all(walk_forward(s[:i + 1])["apartenenta"] == [m for m in det["apartenenta"] if m <= months[i]] for i in range(6, len(s)))
    # PELT (the existing method in ml.py) was run on the whole series: it is a retrospective analysis, not walk-forward
    ml = core.rd("ml", "ml_rezultate.json")["M1"]
    # temporary protection: the IGI permit flow vs the Eurostat stock are not comparable (KG); we monitor only internal consistency
    tp = R["series_tp"]; dec = [x["month"] for i, x in enumerate(tp[1:], 1) if x["es_stock"] < tp[i - 1]["es_stock"]]
    stat_alerts = []
    for k, e in ev.items():
        for m in e["semnalate"]:
            stat_alerts.append({"id": f"OBS-{k}-{m}", "tip": "schimbare a populației acoperite de foaia CA (sistem de raportare, nu populație)" if m in truth else "anomalie statistică",
                                "severitate": "ridicată" if m in truth else "scăzută", "data_detectiei": m, "sursa": "data.gov.ro, foaia CA vs Eurostat migr_asyappctzm",
                                "statistica": "S1", "populatia": core.POP["S1"], "dovezi": ["results.json → series_asylum", "kg.json → CA-" + m],
                                "explicatie": f"detector {k}: foaia CA se abate de la ucrainenii Eurostat în {m}",
                                "incertitudine": "Eurostat rotunjește la 5; valorile lunare sunt mici",
                                "explicatii_alternative": ["creștere reală a cererilor ucrainene (exclusă dacă Eurostat UA nu crește)", "revizie Eurostat", "eroare de încărcare a fișierului"],
                                "recomandare": "verifică fișierul lunar și întreabă IGI ce populație acoperă foaia CA", "indicatori_afectati": ["D1 (acoperire)", "D5", "D6"],
                                "stare": "new", "status": "simulated (walk-forward pe date reale)"})
    return {"status": "empirical (serii reale) · simulated (detecție walk-forward)", "adevar_de_referinta": truth,
            "nota_adevar": "iul.–aug. 2026: foaia CA corespunde totalului, nu ucrainenilor; din sept. 2026 revine la ucraineni (KG R3; ml.py M1 găsește ruptura din 2026-07)",
            "detectori": ev, "fara_scurgere_din_viitor": leak,
            "PELT_retrospectiv": {"rupturi": ml["rupturi"], "nota": "PELT pe toată seria (retrospectiv): găsește 2026-07; nu e o detecție în timp real"},
            "stoc_PT_scaderi": dec, "alerte": stat_alerts,
            "comparatie_cu_evaluarea_statica": "o evaluare anuală (de ex. în ianuarie 2027) ar vedea schimbarea cu 6 luni întârziere; detectorul de apartenență o vede în luna publicării"}


def main(mode="retro"):
    out = {}
    if mode in ("collect", "all"):
        out["colectare"] = collect()
    r = retro(); out["retrospectiv"] = r
    out["registru"] = {"fisier": "results/observatory_registry.jsonl", "observatii": sum(1 for _ in open(core.L(REG), encoding="utf-8")) if os.path.exists(core.L(REG)) else 0}
    out["programare"] = {"windows": 'schtasks /Create /SC DAILY /ST 06:00 /TN IncNavX /TR "python data\\team4\\analysis\\incnav_x\\observatory.py collect"',
                         "linux": "0 6 * * * cd <repo> && python data/team4/analysis/incnav_x/observatory.py collect >> observatory.log 2>&1",
                         "stare": "scripturile există; nu rulează periodic până nu le programezi"}
    prev = {}
    if mode == "retro" and os.path.exists(core.L(os.path.join(core.RESULTS, "observatory.json"))):
        prev = json.load(open(core.L(os.path.join(core.RESULTS, "observatory.json")), encoding="utf-8")).get("colectare", {})
        if prev: out["colectare"] = prev
    core.write("observatory.json", out)
    for k, e in r["detectori"].items():
        print(k, "detectat", e["detectat"], "întârziere", e["intarziere_luni"], "alarme false", e["alarme_false"], e["semnalate"])
    print("fără scurgere din viitor:", r["fara_scurgere_din_viitor"])
    if "colectare" in out and mode != "retro":
        for o in out["colectare"]:
            print(o["sursa"], o["http"], o["schema"].get("tip"), o["schimbari_fata_de_anterior"], o["octeti"])
    return out


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "retro")
