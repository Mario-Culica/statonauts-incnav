"""Sarcina R din Human Validation Lab: recall-ul extragerii NLP.
Sarcina A măsoară mai ales precizia: pornește de la propoziții deja găsite. Aici pornim de la pagini întregi, alese
fără să ne uităm la ce a extras modelul. Adnotatorul notează toate afirmațiile statistice de pe pagină. Abia după
blocare se compară cu ce a extras nlp.py pe aceeași pagină (referinta_R.json).

Selecția paginilor (sămânța 20261130), independentă de extractor:
- stratul M: pagini care numesc una dintre cele două mărimi pe care le extrage modelul („cerere de azil”,
  „protecție temporară”, „asylum application”, „temporary protection”) și au o cifră: 16 pagini;
- stratul T: alte pagini cu un termen tematic (refugiat, apatrid, azil, asylum, refugee…) și o cifră: 8 pagini;
- stratul R: restul paginilor cu text: 6 pagini, ca să vedem dacă afirmațiile apar și în afara filtrelor.
Cel mult 2 pagini din același document. Filtrele folosesc doar vocabularul, nu regulile sau rezultatele extractorului.
Probabilitatea de includere e salvată pe item, ca recall-ul să poată fi ponderat.
Rulare: python pregateste_recall.py <N1_corpus_documente.csv> <N2_N3_afirmatii.csv> <radacina_date_brute> <dosar_iesire>"""
import csv
import json
import os
import random
import re
import sys
from collections import defaultdict

import fitz

sys.stdout.reconfigure(encoding="utf-8")
N1, N2, RAW, OUT = sys.argv[1:5]
SEED, MAX_DOC = 20261130, 2
N = {"M": 16, "T": 8, "R": 6}
METRIC = re.compile(r"cereri(?:lor)? de azil|cerere de azil|protec[țţt]i(?:e|a) temporar|asylum applica|temporary protection", re.I)
TOPIC = re.compile(r"azil|refugia|protec[țţt]ie temporar|protec[țţt]ie interna|apatri|asylum|refugee|temporary protection|stateless|displaced", re.I)
DIGIT = re.compile(r"\d")

docs = list(csv.DictReader(open(N1, encoding="utf-8")))
pages = {"M": [], "T": [], "R": []}
for d in docs:
    f = os.path.join(RAW, d["fisier"].replace("\\", "/"))
    try:
        pdf = fitz.open(f)
    except Exception as e:
        print("nu pot deschide", d["fisier"], e)
        continue
    for k, pg in enumerate(pdf):
        t = pg.get_text().strip()
        if len(t) < 200:
            continue
        s = "M" if METRIC.search(t) and DIGIT.search(t) else "T" if TOPIC.search(t) and DIGIT.search(t) else "R"
        pages[s].append((int(d["doc_id"]), k + 1, d, t))

rng = random.Random(SEED)
chosen = []
for s, n in N.items():
    pool = pages[s][:]
    rng.shuffle(pool)
    per_doc = defaultdict(int)
    for x in pool:
        if len([c for c in chosen if c[0] == s]) >= n:
            break
        if per_doc[x[0]] >= MAX_DOC:
            continue
        per_doc[x[0]] += 1
        chosen.append((s, x))

ext = defaultdict(list)
for r in csv.DictReader(open(N2, encoding="utf-8")):
    ext[(int(r["doc_id"]), int(r["pagina"]))].append({"metric": r["metric"], "valoare": r["valoare"], "an": r["an"], "propozitie": r["propozitie"][:300]})

items, ref = [], {}
for s, (doc_id, p, d, t) in chosen:
    iid = f"R-{doc_id:03d}-p{p:03d}"
    items.append({"id": iid, "sarcina": "R", "set": "final", "strat": s, "doc_id": doc_id, "document": os.path.basename(d["fisier"].replace("\\", "/")),
                  "grup": d["grup"], "limba": d["limba"], "pagina": p, "text": t[:6000], "text_trunchiat": len(t) > 6000,
                  "fisier_local": "data/team4/" + d["fisier"].replace("\\", "/"),
                  "p_includere": round(N[s] / len(pages[s]), 6)})
    ref[iid] = {"afirmatii_extrase_de_model": ext.get((doc_id, p), []), "nota": "nlp.py extrage doar cereri de azil și beneficiari de protecție temporară"}
os.makedirs(OUT, exist_ok=True)
json.dump(items, open(os.path.join(OUT, "itemi_R.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
json.dump(ref, open(os.path.join(OUT, "referinta_R.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print(f"{len(items)} pagini R (" + ", ".join(f"{s} {n} din {len(pages[s])}" for s, n in N.items()) + f") · cu extrageri ale modelului: {sum(1 for v in ref.values() if v['afirmatii_extrase_de_model'])} · sămânța {SEED}")
