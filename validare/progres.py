"""Writes validare/rezultate/progres.json: which annotator has finished which task.

Only counts and dates, never answers, so it can be shared on GitHub while the
annotation is still blind (validare/adnotari/*.json stays out of git until
every annotator has locked the task).

Run after a coding session:  python validare/progres.py
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).absolute().parent
SAVE = HERE / "adnotari"
OUT = HERE / "rezultate" / "progres.json"
NAMES = {"E": "D1–D7 coding", "V": "codes per statistic", "P": "Bulgaria–Poland pilot", "A": "statistical claims",
         "R": "recall (whole pages)", "Q": "user-test answer key", "K": "knowledge graph", "B": "source attribution",
         "U": "Data Use", "D": "comparability", "C": "value extraction", "G": "confidentiality", "F": "findability pilot",
         "I": "statistical invisibility", "O": "observatory alerts", "X": "adversarial audit", "Z": "Data Production", "M": "Meaningful Participation"}


def workload_sizes():
    """Item counts per task for each workload, read from lab.js so they never drift."""
    js = (HERE / "lab.js").read_text(encoding="utf-8")
    out = {}
    for key, body in re.findall(r"(\w+): \{ t: '[^']*', d: '[^']*', n: \{([^}]*)\}", js):
        out[key] = {k: int(v) for k, v in re.findall(r"(\w): (\d+)", body)}
    return out


def main():
    sizes = workload_sizes(); people = {}
    for f in sorted(SAVE.glob("*.json")):
        if f.stem.startswith("adjudecare"):
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        if not isinstance(d.get("raspunsuri"), dict):  # not a coder's file (AI proposals, user tests)
            continue
        tasks = {}
        for item, a in d.get("raspunsuri", {}).items():
            t = a.get("sarcina") or item.split("-")[0]
            if a.get("set") == "antrenament":
                continue
            x = tasks.setdefault(t, {"locked": 0, "skipped": 0})
            if a.get("blocat"): x["locked"] += 1
            elif a.get("sarit"): x["skipped"] += 1
        wl = d.get("volum", "recomandat"); n = sizes.get(wl, {})
        for t, x in tasks.items():
            total = min(n.get(t, 0), 998) or None
            x["of"] = total
            x["status"] = "done" if total and x["locked"] + x["skipped"] >= total else "in progress"
            x["name"] = NAMES.get(t, t)
        people[d.get("adnotator", f.stem)] = {"workload": wl, "last_saved": (d.get("modificat") or "")[:10], "tasks": tasks}
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps({"note": "Progress only: counts and dates, no answers. Answers stay in validare/adnotari/ (not in git) until every annotator has locked the task.",
                               "annotators": people}, ensure_ascii=False, indent=1), encoding="utf-8")
    for p, v in people.items():
        print(p, v["workload"], {t: f'{x["locked"] + x["skipped"]}/{x["of"]} {x["status"]}' for t, x in v["tasks"].items()})


if __name__ == "__main__":
    main()
