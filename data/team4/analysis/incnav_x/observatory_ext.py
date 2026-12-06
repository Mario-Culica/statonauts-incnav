"""IncNav-X · VI. Observatory, the extension.

  connectors: SDMX (the Eurostat dataflow structure), the IGI institutional site, PDF (HEAD), XLSX (the latest monthly IGI file in CKAN: sheets and headers),
              INS (the census table), plus a check of all the evidence links used in the codes;
  detection: dead links, missing periods (Eurostat), values changed between observations (revisions), licences and formats, file structure;
  additional sequential detectors in walk-forward: EWMA, Isolation Forest (the existing method in ml.py), BOCPD (Adams and MacKay 2007, Gaussian);
  operation: per-source frequency configuration, incremental execution (skips recently checked sources), run log, error handling;
  historical reproduction: snapshots of the codes and of the results (hash) and evaluate_at(date);
  the post-intervention loop: verify_plan(plan, snapshot_before, snapshot_after) says which interventions are actually visible in the data.
It is not a running service: it runs on demand or on a schedule set by the user.
"""
import datetime
import glob
import hashlib
import io
import json
import math
import os
import shutil
import sys
import time

import numpy as np

import core
import observatory as ob

CONF = os.path.join(core.HERE, "observatory_config.json")
LOG = os.path.join(core.RESULTS, "observatory_log.jsonl")
SNAP = os.path.join(core.RESULTS, "snapshots")
DEFAULT_CONF = {"frecventa_ore": {"ckan-igi": 24, "eurostat-asy-RO": 24, "eurostat-tp-RO": 24, "unhcr-RO": 168, "sdmx-asy": 168, "igi-site": 24, "igi-pdf-evaluare": 168,
                                  "igi-xlsx-ultimul": 24, "ins-recensamant": 720, "linkuri": 168},
                "pauza_intre_cereri_s": 3, "reincercari": 3}
LINKS = {"S1 · data.gov.ro, setul lunar IGI": "https://data.gov.ro/dataset/luna-octombrie-2026-protectie-temporara-si-solicitari-azil",
         "S2 · Evaluarea IGI 2024 (PDF)": "https://igi.mai.gov.ro/wp-content/uploads/2025/04/Evaluare.pdf",
         "S6 · recensământ, tabelul 1.18": "https://www.recensamantromania.ro/wp-content/uploads/2023/05/Tabel-1.18.xls",
         "IGI · site": "https://igi.mai.gov.ro/", "data.gov.ro · organizația IGI": "https://data.gov.ro/organization/inspectoratul-general-pentru-imigrari",
         "Eurostat · migr_asyappctzm": "https://ec.europa.eu/eurostat/databrowser/view/migr_asyappctzm/default/table"}


def log(ev):
    os.makedirs(core.L(core.RESULTS), exist_ok=True)
    with open(core.L(LOG), "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"ora": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), **ev}, ensure_ascii=False) + "\n")


def conf():
    if not os.path.exists(core.L(CONF)):
        json.dump(DEFAULT_CONF, open(core.L(CONF), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    return json.load(open(core.L(CONF), encoding="utf-8"))


def head(url):
    import subprocess
    r = subprocess.run(["curl", "-s", "-I", "-L", "-m", "40", "-A", ob.UA, url], capture_output=True)
    h = r.stdout.decode("latin-1")
    codes = [int(x.split()[1]) for x in h.splitlines() if x.startswith("HTTP/") and len(x.split()) > 1 and x.split()[1].isdigit()]
    get = lambda k: next((x.split(":", 1)[1].strip() for x in h.splitlines() if x.lower().startswith(k)), None)  # noqa: E731
    return {"http": codes[-1] if codes else 0, "lungime": get("content-length"), "ultima_modificare": get("last-modified"), "tip": get("content-type")}


def due(src, prev, C, force):
    if force or src not in prev:
        return True
    try:
        t = datetime.datetime.fromisoformat(prev[src]["timestamp"])
    except Exception:
        return True
    return (datetime.datetime.now(datetime.timezone.utc) - t).total_seconds() / 3600 >= C["frecventa_ore"].get(src, 24)


def collect_ext(force=False):
    """Incremental execution: a source is checked only if the configured interval has passed (or with --force)."""
    C = conf(); prev = ob.last_obs(); new = []; t0 = time.time(); errors = []
    jobs = []
    if due("sdmx-asy", prev, C, force):
        jobs.append(("sdmx-asy", "SDMX", "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/dataflow/ESTAT/MIGR_ASYAPPCTZM/latest?detail=allstubs"))
    for sid, url in (("igi-site", LINKS["IGI · site"]), ("igi-pdf-evaluare", LINKS["S2 · Evaluarea IGI 2024 (PDF)"]), ("ins-recensamant", LINKS["S6 · recensământ, tabelul 1.18"])):
        if due(sid, prev, C, force):
            jobs.append((sid, "HEAD", url))
    for sid, typ, url in jobs:
        try:
            if typ == "SDMX":
                r = ob.fetch(url)
                body = r["body"] or b""; o = {"http": r["http"], "hash": hashlib.sha256(body).hexdigest(), "octeti": len(body),
                                              "schema": {"tip": "SDMX 2.1 dataflow", "contine_MIGR_ASYAPPCTZM": b"MIGR_ASYAPPCTZM" in body, "versiune": (body.split(b'version="')[1].split(b'"')[0].decode() if b'version="' in body else None)}}
            else:
                h = head(url); o = {"http": h["http"], "hash": hashlib.sha256(json.dumps(h, sort_keys=True).encode()).hexdigest(), "octeti": int(h["lungime"]) if (h["lungime"] or "").isdigit() else None,
                                    "schema": {"tip": "HEAD", "ultima_modificare": h["ultima_modificare"], "content_type": h["tip"]}}
            o.update({"sursa": sid, "tip": typ, "url": url, "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")})
            p = prev.get(sid); ch = []
            if p:
                if p.get("http") != o["http"]:
                    ch.append(f"status HTTP {p.get('http')} → {o['http']}")
                if p.get("schema", {}).get("ultima_modificare") != o["schema"].get("ultima_modificare") and o["schema"].get("ultima_modificare"):
                    ch.append("fișierul s-a modificat (Last-Modified)")
                if p.get("octeti") != o.get("octeti"):
                    ch.append("dimensiunea s-a schimbat")
            o["schimbari_fata_de_anterior"] = ch if p else ["prima observație"]
            if o["http"] >= 400 or o["http"] == 0:
                o["schimbari_fata_de_anterior"].append("LINK NEFUNCȚIONAL")
            new.append(o)
            with open(core.L(ob.REG), "a", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps(o, ensure_ascii=False) + "\n")
        except Exception as e:
            errors.append({"sursa": sid, "eroare": str(e)[:200]})
        time.sleep(C["pauza_intre_cereri_s"])
    # XLSX: the latest monthly IGI file in the catalogue (sheets, headers, hash); the file is not kept, only the fingerprint of its structure
    xl = None
    if due("igi-xlsx-ultimul", prev, C, force):
        try:
            ck = [json.loads(l) for l in open(core.L(ob.REG), encoding="utf-8") if '"ckan-igi"' in l]
            r = ob.fetch(ob.SOURCES[0]["url"]); js = json.loads(r["body"].decode("utf-8"))
            ds = sorted(js["result"]["results"], key=lambda d: d.get("metadata_created", ""), reverse=True)
            res = next((x for d in ds for x in d.get("resources", []) if (x.get("format") or "").upper().startswith("XLS")), None)
            if res:
                import subprocess
                b = subprocess.run(["curl", "-s", "-L", "-m", "90", "-A", ob.UA, res["url"]], capture_output=True).stdout
                import openpyxl
                wb = openpyxl.load_workbook(io.BytesIO(b), read_only=True, data_only=True)
                sheets = {ws.title: [str(c.value) for c in next(ws.iter_rows(min_row=1, max_row=1))][:12] for ws in wb.worksheets}
                xl = {"sursa": "igi-xlsx-ultimul", "tip": "XLSX", "url": res["url"], "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "http": 200,
                      "hash": hashlib.sha256(b).hexdigest(), "octeti": len(b), "schema": {"tip": "XLSX", "set": ds[0].get("title"), "foi": list(sheets), "antete": sheets,
                                                                                         "amprenta_structurii": hashlib.sha256(json.dumps(sheets, sort_keys=True).encode()).hexdigest()[:16]}}
                p = prev.get("igi-xlsx-ultimul")
                xl["schimbari_fata_de_anterior"] = (["prima observație"] if not p else (["structura fișierului s-a schimbat"] if p["schema"].get("amprenta_structurii") != xl["schema"]["amprenta_structurii"] else [])
                                                    + (["set nou"] if p and p["schema"].get("set") != xl["schema"]["set"] else []))
                new.append(xl)
                with open(core.L(ob.REG), "a", encoding="utf-8", newline="\n") as f:
                    f.write(json.dumps(xl, ensure_ascii=False) + "\n")
        except Exception as e:
            errors.append({"sursa": "igi-xlsx-ultimul", "eroare": str(e)[:200]})
    # check of the evidence links
    links = {}
    if due("linkuri", prev, C, force):
        for k, u in LINKS.items():
            h = head(u); links[k] = {"url": u, "http": h["http"], "functional": 200 <= h["http"] < 400}; time.sleep(1)
        o = {"sursa": "linkuri", "tip": "verificare linkuri", "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "http": 200,
             "hash": hashlib.sha256(json.dumps(links, sort_keys=True).encode()).hexdigest(), "schema": {"tip": "linkuri", "rezultat": links},
             "schimbari_fata_de_anterior": [f"LINK NEFUNCȚIONAL: {k}" for k, v in links.items() if not v["functional"]]}
        new.append(o)
        with open(core.L(ob.REG), "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")
    log({"eveniment": "colectare_extinsa", "surse_verificate": [o["sursa"] for o in new], "erori": errors, "secunde": round(time.time() - t0, 1)})
    return {"observatii_noi": new, "erori": errors}


def eurostat_checks():
    """Missing periods and values changed between the Eurostat observations in the register (revisions)."""
    reg = [json.loads(l) for l in open(core.L(ob.REG), encoding="utf-8")] if os.path.exists(core.L(ob.REG)) else []
    out = {}
    for sid in ("eurostat-asy-RO", "eurostat-tp-RO"):
        obs = [o for o in reg if o["sursa"] == sid]
        if not obs:
            continue
        last = obs[-1]; per = last["schema"].get("perioade") or []
        now = datetime.date.today(); exp = (now.replace(day=1) - datetime.timedelta(days=1 + 31 * 1)).strftime("%Y-%m")  # the expected month, with a delay of ~2 months
        out[sid] = {"ultima_perioada": per[-1] if per else None, "asteptata_cel_putin": exp, "perioada_lipsa": bool(per) and per[-1] < exp,
                    "observatii": len(obs), "continut_schimbat_intre_observatii": len({o["hash"] for o in obs}) > 1}
    return out


# ------------------------------------------------------------------ additional sequential detectors
def ewma(sig, warm=6, lam=.3, L=3):
    flags = []
    for t in range(warm, len(sig)):
        h = sig[:t]; m = float(np.median(h)); sd = float(np.median(np.abs(np.array(h) - m)) * 1.4826) or .25
        z = 0.0
        for x in sig[warm - 1:t + 1]:
            z = lam * (x - m) / sd + (1 - lam) * z
        if abs(z) > L * math.sqrt(lam / (2 - lam)):
            flags.append(t)
    return flags


def bocpd(sig, hazard=1 / 24, sd=.6, warm=6):
    """Gaussian BOCPD with known variance (Adams and MacKay 2007): flags t if P(run length = 0 | data up to t) > 0.5."""
    R = np.array([1.0]); flags = []; mus = [sig[0]]; ns = [1]
    for t in range(1, len(sig)):
        x = sig[t]
        pred = np.array([math.exp(-(x - mu) ** 2 / (2 * (sd ** 2 + sd ** 2 / n))) / math.sqrt(2 * math.pi * (sd ** 2 + sd ** 2 / n)) for mu, n in zip(mus, ns)])
        growth = R * pred * (1 - hazard); cp = float(np.sum(R * pred * hazard))
        R = np.r_[cp, growth]; R = R / R.sum()
        mus = [x] + [(mu * n + x) / (n + 1) for mu, n in zip(mus, ns)]; ns = [1] + [n + 1 for n in ns]
        if t >= warm and R[0] > .5:
            flags.append(t)
    return flags


def iforest(sig, warm=8):
    from sklearn.ensemble import IsolationForest
    flags = []
    for t in range(warm, len(sig)):
        m = IsolationForest(n_estimators=100, contamination="auto", random_state=0).fit(np.array(sig[:t]).reshape(-1, 1))
        if m.predict([[sig[t]]])[0] == -1 and m.score_samples([[sig[t]]])[0] < -0.6:
            flags.append(t)
    return flags


def retro_ext():
    R = core.rd("out", "results.json"); s = R["series_asylum"]; months = [r["month"] for r in s]
    sig = [math.log((r["igi_ca"] + 1) / (r["es_ua"] + 1)) for r in s]
    truth = {"2026-07", "2026-08"}; out = {}
    for name, f in (("EWMA", ewma), ("BOCPD", bocpd), ("Isolation Forest (din ml.py)", iforest)):
        fl = [months[i] for i in f(sig)]
        tp = [m for m in fl if m in truth]; fp = [m for m in fl if m not in truth]
        out[name] = {"semnalate": fl, "detectat": bool(tp), "intarziere_luni": (months.index(min(tp)) - months.index("2026-07")) if tp else None, "alarme_false": len(fp)}
    out["concluzie"] = "detectorii generici se compară cu regula de apartenență (observatory.json); îi păstrăm doar dacă aduc un câștig demonstrat"
    return out


# ------------------------------------------------------------------ historical reproduction and the post-intervention loop
def snapshot(label=None):
    d = datetime.date.today().isoformat() if not label else label
    p = os.path.join(SNAP, d); os.makedirs(core.L(p), exist_ok=True)
    for src, name in ((os.path.join(core.ANALYSIS, "v2", "coduri_v2.json"), "coduri_v2.json"), (os.path.join(core.ANALYSIS, "v2", "rezultate_v2.json"), "rezultate_v2.json")):
        shutil.copyfile(core.L(src), core.L(os.path.join(p, name)))
    man = {n: hashlib.sha256(open(core.L(os.path.join(p, n)), "rb").read()).hexdigest() for n in ("coduri_v2.json", "rezultate_v2.json")}
    json.dump({"data": d, "sha256": man, "registru_observatii": sum(1 for _ in open(core.L(ob.REG), encoding="utf-8")) if os.path.exists(core.L(ob.REG)) else 0},
              open(core.L(os.path.join(p, "manifest.json")), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return p


def evaluate_at(date):
    """Redoes the evaluation at a historical date: the most recent snapshot ≤ date, with hash verification, and the register observations ≤ date."""
    snaps = sorted(os.path.basename(x) for x in glob.glob(core.L(os.path.join(SNAP, "*"))))
    ok = [x for x in snaps if x <= date]
    if not ok:
        return {"data": date, "stare": "niciun instantaneu înainte de această dată"}
    p = os.path.join(SNAP, ok[-1]); man = json.load(open(core.L(os.path.join(p, "manifest.json")), encoding="utf-8"))
    intact = all(hashlib.sha256(open(core.L(os.path.join(p, n)), "rb").read()).hexdigest() == h for n, h in man["sha256"].items())
    C = json.load(open(core.L(os.path.join(p, "coduri_v2.json")), encoding="utf-8"))
    reg = [json.loads(l) for l in open(core.L(ob.REG), encoding="utf-8")] if os.path.exists(core.L(ob.REG)) else []
    seen = [o for o in reg if o["timestamp"][:10] <= date]
    return {"data": date, "instantaneu": ok[-1], "hash_uri_intacte": intact, "scoruri": {c: core.score(T)["scor"] for c, T in C["tari"].items()},
            "observatii_disponibile_la_data": len(seen)}


def _open(T, s):
    """Published as structured open data (published, structured format, open licence)."""
    x = T["statistici"][s]
    return bool(x.get("p") and x.get("f") and x.get("lic"))


# 3 and 4 publish S4 and S3 as structured open data: a text-only release before (S4 since the source check of 03.12.2026) does not count as done
CHECKS = {3: lambda b, a: not _open(b, "S4") and _open(a, "S4"), 4: lambda b, a: not _open(b, "S3") and _open(a, "S3"),
          5: lambda b, a: b["statistici"]["S5"].get("cov", 1) < 1 and a["statistici"]["S5"].get("cov", 1) == 1, 2: lambda b, a: b["statistici"]["S1"].get("cov", 1) < 1 and a["statistici"]["S1"].get("cov", 1) == 1,
          7: lambda b, a: b["find"]["calendar"] != "yes" and a["find"]["calendar"] == "yes", 1: lambda b, a: b["meta"]["pop"] != "yes" and a["meta"]["pop"] == "yes"}


def verify_plan(plan, before, after):
    """The Monitor loop: for each intervention in the plan, is it actually visible in the new codes? And how much did S and U change?"""
    res = {}
    for i in plan:
        f = CHECKS.get(i)
        res[i] = "verificat: efectul se vede în date" if f and f(before, after) else ("nu se vede încă" if f else "fără verificare automată (se verifică manual)")
    return {"interventii": res, "S_inainte": core.score(before)["scor"], "S_dupa": core.score(after)["scor"], "U_inainte": round(core.task_success(before)["U"], 1), "U_dupa": round(core.task_success(after)["U"], 1)}


def main(argv=()):
    force = "--force" in argv; out = {}
    if "--colectare" in argv:
        out["colectare_extinsa"] = collect_ext(force)
    out["verificari_eurostat"] = eurostat_checks()
    out["detectori_suplimentari"] = retro_ext()
    sp = snapshot(); out["instantaneu"] = os.path.relpath(sp, core.HERE)
    out["reproducere_istorica"] = evaluate_at(datetime.date.today().isoformat())
    # demonstration of the loop: a SYNTHETIC "after" (today's codes with P3 and P5 applied), labelled as such
    b = core.country("RO"); a = core.apply_fixes(core.country("RO"), [3, 5])
    out["bucla_dupa_interventie (demonstrație sintetică)"] = verify_plan([3, 5, 7], b, a)
    out["status"] = "conectori live (la cerere) · detectori: simulated walk-forward · bucla: demonstrație pe date sintetice"
    core.write("observatory_ext.json", out)
    print(json.dumps({k: v for k, v in out.items() if k != "colectare_extinsa"}, ensure_ascii=False)[:1500])
    if "colectare_extinsa" in out:
        for o in out["colectare_extinsa"]["observatii_noi"]:
            print(o["sursa"], o["http"], o["schimbari_fata_de_anterior"])
        print("erori:", out["colectare_extinsa"]["erori"])
    return out


if __name__ == "__main__":
    main(sys.argv[1:])
