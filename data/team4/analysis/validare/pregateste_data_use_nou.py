"""Lab task U: the Data Use rule on policy documents it has never seen.

The Data Use rule (analysis/data_use_rules.py) was tuned on the national integration strategies and the AMIF documents.
This script builds a test from five other public Romanian policy documents (data/team4/_evidenta/data_use_nou/,
downloaded on 4 Dec 2026, listed with SHA-256 in manifest.csv; DU03 is left out because it is another version of DU02).

Sampling frame, chosen without the rule: every sentence (rule's own sentence splitter, at least 30 characters,
deduplicated) that mentions a displaced or stateless population (the rule's FDP term list) and contains any digit.
All sentences in the frame are coded (inclusion probability 1), so precision and recall of the rule can be read directly.

Writes:
- validare/date/itemi_U.json      the items the coders see (no rule decision in them)
- validare/date/referinta_U.json  the rule's decision per item, shown in the lab only after the task is locked
- validare/date/cadru_esantionare_U.json  frame size, counts and SHA-256 of both files (the sample is then frozen)

Text: data/team4/_evidenta/data_use_nou/text/*.json, extracted page by page with scripts/pdftext.swift (macOS PDFKit).
"""
import csv
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "data", "team4", "analysis"))
import data_use_rules as R  # noqa: E402

EV = os.path.join(ROOT, "data", "team4", "_evidenta", "data_use_nou")
DEST = os.path.join(ROOT, "validare", "date")
RULE_VERSION = "data_use_rules.py, 3 Dec 2026"


def main():
    man = {r["cod"]: r for r in csv.DictReader(open(os.path.join(EV, "manifest.csv"), encoding="utf-8"))}
    seen, items, ref = set(), [], {}
    for cod in sorted(man):
        m = man[cod]
        if not m["folosire"].startswith("inclus"):
            continue
        pages = json.load(open(os.path.join(EV, "text", m["fisier"][:-4] + ".json"), encoding="utf-8"))
        for p in pages:
            sents = R.split_sentences(p["text"])
            for k, s in enumerate(sents):
                key = re.sub(r"\W+", "", s.lower())
                if len(s) < 30 or key in seen:
                    continue
                seen.add(key)
                if not (R.FDP.search(s) and re.search(r"\d", s)):
                    continue
                iid = f"U-{cod}-p{p['pagina']:02d}-{k:03d}"
                items.append({"id": iid, "sarcina": "U", "set": "final", "doc_id": cod, "document": m["titlu"], "limba": "ro",
                              "pagina": p["pagina"], "text": s,
                              "context_inainte": sents[k - 1] if k > 0 else "", "context_dupa": sents[k + 1] if k + 1 < len(sents) else "",
                              "fisier_local": "data/team4/_evidenta/data_use_nou/" + m["fisier"], "url_public": m["url_public"], "p_includere": 1.0})
                ref[iid] = {"regula_statistica": R.is_stat(s), "regula_atribuita": R.is_stat(s) and R.is_attributed(s), "versiune_regula": RULE_VERSION}
    os.makedirs(DEST, exist_ok=True)
    pi, pr = os.path.join(DEST, "itemi_U.json"), os.path.join(DEST, "referinta_U.json")
    json.dump(items, open(pi, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    json.dump(ref, open(pr, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
    frame = {"creat": "2026-12-04", "documente": sorted(c for c in man if man[c]["folosire"].startswith("inclus")),
             "exclus": {c: man[c]["folosire"] for c in man if not man[c]["folosire"].startswith("inclus")},
             "criteriu": "sentence of >= 30 characters with an FDP term (data_use_rules.FDP) and any digit; deduplicated; all coded",
             "n_itemi": len(items), "regula_statistica": sum(r["regula_statistica"] for r in ref.values()),
             "regula_atribuita": sum(r["regula_atribuita"] for r in ref.values()),
             "pe_document": {c: sum(i["doc_id"] == c for i in items) for c in sorted(man)},
             "blocat": True, "sha256": {"itemi_U.json": sha(pi), "referinta_U.json": sha(pr)}}
    json.dump(frame, open(os.path.join(DEST, "cadru_esantionare_U.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print(f"{len(items)} items · rule: {frame['regula_statistica']} statistical, {frame['regula_atribuita']} attributed · {frame['pe_document']}")


if __name__ == "__main__":
    main()
