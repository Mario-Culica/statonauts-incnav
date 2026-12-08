"""Daily observatory: asks the public sources whether anything changed, and publishes what did.

It reuses the connectors of the IncNav-X observatory (data/team4/analysis/incnav_x/observatory.py: CKAN, Eurostat JSON-stat,
UNHCR) and adds the Eurostat series for pending applications and decisions. It does not touch the IncNav-X results; it writes
only to observator/:
  observator/registry.jsonl  one line per run and source in which something changed (new period, HTTP status, datasets, licences)
  observator/latest.json     the state at the last run that changed something, per source
  observator/feed.xml        an RSS feed of the changes (newest first, 60 items)
Raw content changes (revisions, a new "updated" stamp) are not events: only what a user would notice is.
Run from the repository root: python scripts/observator_zilnic.py      (exit 0; prints "changed" or "no change")
Scheduled daily by .github/workflows/observatory.yml, which commits observator/ only when something changed.
"""
import datetime
import hashlib
import json
import os
import sys
import time
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "data", "team4", "analysis", "incnav_x"))
import observatory as OBS  # noqa: E402  (connectors: fetch, schema_of, SOURCES)

OUT = os.path.join(ROOT, "observator")
EU = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
EXTRA = [
    {"id": "eurostat-pending-RO", "type": "Eurostat", "url": EU + "migr_asypenctzm?geo=RO&citizen=TOTAL&sex=T&age=TOTAL&unit=PER&sinceTimePeriod=2025-01",
     "stat": ["S3"], "what": "pending asylum applications, Romania (monthly)"},
    {"id": "eurostat-decisions-RO", "type": "Eurostat", "url": EU + "migr_asydcfstq?geo=RO&citizen=TOTAL&sex=T&age=TOTAL&decision=TOTAL&unit=PER&sinceTimePeriod=2024-Q1",
     "stat": ["S2"], "what": "first-instance decisions, Romania (quarterly)"},
]
WHAT_EN = {"ckan-igi": "IGI datasets on data.gov.ro (catalogue)", "eurostat-asy-RO": "asylum applications, Romania, total and Ukrainian citizens (monthly)",
           "eurostat-tp-RO": "temporary protection stock, Romania (monthly)", "unhcr-RO": "UNHCR Refugee Data Finder (Romania extracted)"}
SITE = "https://github.com/razvanalecse/statonauts-incnav/blob/main/pages/observator.html"


def summarise(src, r):
    """What a user would notice: HTTP status, latest periods, datasets and licences, Romania's UNHCR rows."""
    s = {"id": src["id"], "what": WHAT_EN.get(src["id"], src.get("what")), "url": src["url"], "statistics": src["stat"], "http": r["http"]}
    try:
        sch = OBS.schema_of(json.loads(r["body"].decode("utf-8")))
    except Exception:
        sch = {"tip": "not JSON"}
    if sch.get("tip") == "JSON-stat":
        s["latest_periods"] = sch.get("perioade", [])
        s["updated"] = sch.get("actualizat")
    elif sch.get("tip") == "CKAN":
        s["datasets"] = sch.get("seturi")
        s["licences"] = sch.get("licente")
        s["last_modified"] = sch.get("ultima_modificare")
        s["titles_hash"] = hashlib.sha256("\n".join(sorted(t or "" for t in sch.get("titluri", []))).encode()).hexdigest()[:16]
    elif sch.get("tip") == "UNHCR":
        s["years"] = sch.get("ani", [])[-3:]
        s["romania"] = [x for x in sch.get("Romania", []) if x.get("year") in s["years"]]
    return s


def changes(prev, cur):
    if prev is None:
        return ["first observation"]
    ch = []
    if prev.get("http") != cur.get("http"):
        ch.append(f"HTTP status {prev.get('http')} → {cur.get('http')}")
    for k, label in (("latest_periods", "new period"), ("datasets", "number of datasets"), ("licences", "licences"), ("titles_hash", "dataset titles"),
                     ("years", "years available"), ("romania", "Romania's figures")):
        if k in cur and prev.get(k) != cur.get(k) and cur.get("http") == 200:
            if k == "latest_periods":
                new = [p for p in cur[k] if p not in (prev.get(k) or [])]
                ch.append(f"new period: {', '.join(new) or cur[k][-1]}")
            else:
                ch.append(f"{label} changed")
    return ch


def rss(events):
    items = []
    for e in events[:60]:
        title = f"{e['what']}: {'; '.join(e['changes'])}"
        items.append(f"<item><title>{escape(title)}</title><link>{escape(e['url'])}</link><guid isPermaLink=\"false\">{escape(e['id'] + '@' + e['checked'])}</guid>"
                     f"<pubDate>{datetime.datetime.fromisoformat(e['checked']).strftime('%a, %d %b %Y %H:%M:%S +0000')}</pubDate>"
                     f"<description>{escape(title + ' · statistics ' + ', '.join(e['statistics']))}</description></item>")
    return ("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<rss version=\"2.0\"><channel><title>Statonauts observatory · Romania</title>"
            f"<link>{SITE}</link><description>Changes in the public sources on refugees, asylum seekers, temporary protection and stateless persons in Romania.</description>"
            + "".join(items) + "</channel></rss>\n")


def main():
    os.makedirs(OUT, exist_ok=True)
    latest_path, reg_path = os.path.join(OUT, "latest.json"), os.path.join(OUT, "registry.jsonl")
    state = json.load(open(latest_path, encoding="utf-8")) if os.path.exists(latest_path) else {"sources": {}, "events": []}
    now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
    sources = [s for s in OBS.SOURCES if s["id"] in WHAT_EN] + EXTRA
    new_events = []
    for src in sources:
        r = OBS.fetch(src["url"])
        cur = summarise(src, r)
        ch = changes(state["sources"].get(src["id"]), cur)
        if ch:
            cur["changed"] = now.isoformat()
            state["sources"][src["id"]] = cur
            ev = {"id": src["id"], "what": cur["what"], "url": src["url"], "statistics": src["stat"], "checked": now.isoformat(), "changes": ch}
            new_events.append(ev)
        time.sleep(2)
    if not new_events:
        print("no change")
        return 0
    state["events"] = new_events + state.get("events", [])
    state["events"] = state["events"][:200]
    state["last_change"] = now.isoformat()
    json.dump(state, open(latest_path, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    with open(reg_path, "a", encoding="utf-8", newline="\n") as f:
        for e in new_events:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
    open(os.path.join(OUT, "feed.xml"), "w", encoding="utf-8", newline="\n").write(rss(state["events"]))
    print("changed:", "; ".join(f"{e['id']}: {', '.join(e['changes'])}" for e in new_events))
    return 0


if __name__ == "__main__":
    sys.exit(main())
