"""Downloads the Eurostat references for the pilot (dissemination API 1.0, JSON-stat) and saves them raw."""
import json, sys, urllib.request, os, hashlib
sys.stdout.reconfigure(encoding="utf-8")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input")
BASE = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
Q = {
 "asyappctza": "migr_asyappctza?citizen=TOTAL&sex=T&age=TOTAL&applicant=TOTAL&unit=PER&time=2024&time=2025",
 "asyappctza_frst": "migr_asyappctza?citizen=TOTAL&sex=T&age=TOTAL&applicant=FRST&unit=PER&time=2024&time=2025",
 "asyappctzm": "migr_asyappctzm?citizen=TOTAL&sex=T&age=TOTAL&applicant=TOTAL&unit=PER&sinceTimePeriod=2025-01",
 "asyappctzm_UA": "migr_asyappctzm?citizen=UA&sex=T&age=TOTAL&applicant=TOTAL&unit=PER&sinceTimePeriod=2025-01",
 "asydcfsta": "migr_asydcfsta?citizen=TOTAL&sex=T&age=TOTAL&decision=TOTAL&unit=PER&time=2024&time=2025",
 "asypenctzm": "migr_asypenctzm?citizen=TOTAL&sex=T&age=TOTAL&unit=PER&sinceTimePeriod=2025-09",
 "asytpsm": "migr_asytpsm?citizen=TOTAL&sex=T&age=TOTAL&unit=PER&sinceTimePeriod=2024-12",
 "asytpfm": "migr_asytpfm?citizen=TOTAL&sex=T&age=TOTAL&unit=PER&sinceTimePeriod=2025-01",
}
for geo in sys.argv[1:]:
    for k, q in Q.items():
        url = BASE + q + "&geo=" + geo
        try:
            b = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research"}), timeout=60).read()
        except Exception as e:
            print(geo, k, "EROARE", e); continue
        open(os.path.join(OUT, f"{geo}_{k}.json"), "wb").write(b)
        d = json.loads(b)
        t = d["dimension"]["time"]["category"]["index"]; inv = {v: kk for kk, v in t.items()}
        sizes = d["size"]; ntime = sizes[-1]
        vals = {inv[int(i) % ntime]: v for i, v in d["value"].items()}
        print(geo, k, hashlib.sha256(b).hexdigest()[:12], d.get("updated"), dict(sorted(vals.items())))
