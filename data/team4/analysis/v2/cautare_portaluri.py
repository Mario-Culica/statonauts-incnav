"""D7 · protocol reproductibil de căutare pe portalurile naționale de date deschise (diagnostic, nu intră în scor).
Interogări fixe pe statistică, în limba națională, scrise înainte de rulare; regulile de relevanță sunt fixate tot înainte
(cuvinte-cheie în titlu sau descriere și, pentru România, producătorul). Se arhivează răspunsul brut (JSON) al fiecărei interogări
și se repetă căutarea, ca să se vadă dacă rezultatele sunt stabile. Măsuri: succes@1, succes@10, MRR (rangul reciproc mediu).
Bulgaria: API-ul data.egov.bg a răspuns 403, deci nu poate fi măsurată (raportat, nu ghicit).
Rulare: python cautare_portaluri.py <dosar_iesire> [repetari=2]"""
import datetime
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
OUT = sys.argv[1]
REP = int(sys.argv[2]) if len(sys.argv) > 2 else 2
UA = {"User-Agent": "statonauts-research/1.0 (reproducible portal search test)"}
K = 10
Q = {
    "RO": {"api": "https://data.gov.ro/api/3/action/package_search?rows={k}&q={q}",
           "q": {"S1": "cereri de azil", "S2": "decizii azil", "S3": "cereri de azil in curs", "S4": "refugiati", "S5": "protectie temporara", "S6": "apatrizi"},
           "rel": {"S1": r"azil", "S2": r"decizi|solu[tț]ion", "S3": r"[îi]n curs|pending", "S4": r"refugia|protec[tț]ie interna", "S5": r"protec[tț]ie temporar", "S6": r"apatri"},
           "prod": {"S1": r"imigr", "S2": r"imigr", "S3": r"imigr", "S4": r"imigr", "S5": r"imigr", "S6": r"statistic"}},
    "PL": {"api": "https://api.dane.gov.pl/1.4/datasets?per_page={k}&q={q}",
           "q": {"S1": "wnioski o ochronę międzynarodową", "S2": "decyzje ochrona międzynarodowa", "S3": "postępowania w toku ochrona międzynarodowa",
                 "S4": "status uchodźcy", "S5": "ochrona czasowa Ukraina", "S6": "bezpaństwowcy"},
           "rel": {"S1": r"wnios|ochron", "S2": r"decyz", "S3": r"w toku|toczą", "S4": r"uchodź|ochron[ay] uzupełniaj", "S5": r"ochron[ay] czasow|ukrai|UKR", "S6": r"bezpaństw"},
           "prod": None},
}


def fetch(url, tries=3):
    """curl (data.gov.ro închide conexiunea TLS deschisă de urllib); reîncercare de 3 ori, cu pauză."""
    import subprocess
    for i in range(tries):
        r = subprocess.run(["curl", "-s", "-m", "30", "-A", UA["User-Agent"], url], capture_output=True)
        if r.returncode == 0 and r.stdout.strip().startswith(b"{"):
            return json.loads(r.stdout.decode("utf-8"))
        time.sleep(3 * (i + 1))
    raise RuntimeError("nu am putut descărca " + url)


def items(c, js):
    if c == "RO":
        return [{"id": d["name"], "titlu": d.get("title", ""), "text": (d.get("title", "") + " " + (d.get("notes") or "")), "producator": (d.get("organization") or {}).get("title", "")}
                for d in js["result"]["results"]]
    return [{"id": d["id"], "titlu": d["attributes"].get("title", ""), "text": d["attributes"].get("title", "") + " " + (d["attributes"].get("notes") or ""), "producator": ""}
            for d in js.get("data", [])]


stamp = datetime.datetime.now().strftime("%Y-%m-%dT%H%M")
arch = os.path.join(OUT, "cautare", stamp)
os.makedirs(arch, exist_ok=True)
res = {"protocol": __doc__, "data": stamp, "k": K, "tari": {}, "Bulgaria": "API data.egov.bg: 403 la încercare; nemăsurat"}
for c, cfg in Q.items():
    runs = []
    for rep in range(REP):
        rr = {}
        for s, q in cfg["q"].items():
            url = cfg["api"].format(k=K, q=urllib.parse.quote(q))
            js = fetch(url)
            json.dump(js, open(os.path.join(arch, f"{c}_{s}_rep{rep + 1}.json"), "w", encoding="utf-8"), ensure_ascii=False)
            it = items(c, js)
            rank = None
            for i, d in enumerate(it, 1):
                ok = re.search(cfg["rel"][s], d["text"], re.I) and (cfg["prod"] is None or re.search(cfg["prod"][s], d["producator"], re.I))
                if ok:
                    rank = i
                    break
            rr[s] = {"interogare": q, "rang_primul_relevant": rank, "top3": [d["titlu"][:90] for d in it[:3]], "ids": [d["id"] for d in it]}
        runs.append(rr)
        time.sleep(3)
    r0 = runs[0]
    rr_ = [1 / x["rang_primul_relevant"] if x["rang_primul_relevant"] else 0 for x in r0.values()]
    stable = all(runs[0][s]["ids"] == runs[j][s]["ids"] for j in range(1, REP) for s in r0)
    res["tari"][c] = {"pe_statistica": r0, "succes_la_1": sum(1 for x in r0.values() if x["rang_primul_relevant"] == 1) / 6,
                      "succes_la_10": sum(1 for x in r0.values() if x["rang_primul_relevant"]) / 6, "MRR": round(sum(rr_) / 6, 3),
                      "rezultate_identice_la_repetare": stable}
json.dump(res, open(os.path.join(OUT, "cautare_portaluri.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for c, x in res["tari"].items():
    print(c, "succes@1", round(x["succes_la_1"], 2), "succes@10", round(x["succes_la_10"], 2), "MRR", x["MRR"], "stabil", x["rezultate_identice_la_repetare"])
    for s, y in x["pe_statistica"].items():
        print("  ", s, y["interogare"], "→ rang", y["rang_primul_relevant"], "|", y["top3"][:1])
print("arhivă:", arch)
