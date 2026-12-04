"""IncNav-X · IV. User-Centric Statistical Retrieval.

Three separate parts:
  1. The task benchmark (Romania): 14 tasks with an answer verifiable from the archived evidence, including tasks whose correct
     answer is "the information is not available". The key is written from the evidence and is AI-assisted until a person checks it.
  2. Automatic evaluation of portal search (without people): on the raw results archived by cautare_portaluri.py,
     with graded relevance under rules fixed in advance (2 = the requested statistic and the correct producer, 1 = the topic, 0 = something else):
     P@k, R@k (relative to the pool of relevant items found, not to all that exist), MRR, nDCG@10.
  3. Analysis of the experiments with real users (User Testing Lab, validare/utilizatori.html): success, correct answer,
     time to find (Kaplan–Meier, abandonment = censored), clicks, interpretation errors, barriers. Without participants,
     the empirical results are "unavailable", not estimated.
"""
import glob
import json
import math
import os
import re

import core

TASKS = [
    {"id": "U01", "q": "Câte cereri de azil s-au depus în România în 2025?", "tip": "număr", "raspuns": 1200, "toleranta": 0.02,
     "dovada": "IGI, comunicat 20.01.2026 (1.200); Eurostat migr_asyappctzm: 1.185", "accept": [1200, 1185], "nevoie": "total", "stat": "S1"},
    {"id": "U02", "q": "Câți beneficiari de protecție internațională (refugiați și protecție subsidiară) erau în România la sfârșitul lui 2025, după o sursă națională?",
     "tip": "categorie", "raspuns": "informația nu este disponibilă", "dovada": "La verificarea surselor din 03.12.2026 nu s-a găsit nicio cifră națională pentru sfârșitul lui 2025; singura cifră națională din fereastră e în comunicatul IGI din 17.07.2026 (4.634 de beneficiari la 7 iulie 2026, 4.722 la 26 aprilie 2026)", "nevoie": "total", "stat": "S4"},
    {"id": "U03", "q": "Câți apatrizi sunt în România, după cea mai recentă sursă națională?", "tip": "număr", "raspuns": 61, "toleranta": 0,
     "dovada": "INS, recensământul 2021, tabelul 1.18 (61); de reținut: INS→Eurostat 297 la 1.1.2022, concept diferit", "accept": [61], "nevoie": "total", "stat": "S6"},
    {"id": "U04", "q": "La ce perioadă se referă cel mai recent fișier lunar IGI de pe data.gov.ro?", "tip": "text", "raspuns": "octombrie 2026", "accept_re": r"oct", "dovada": "catalogul CKAN IGI", "nevoie": "total", "stat": "S1"},
    {"id": "U05", "q": "Ce populație acoperă foaia CA („solicitări de azil”) din fișierul lunar IGI?", "tip": "categorie", "raspuns": "doar cetățeni ucraineni",
     "variante": ["toți solicitanții de azil", "doar cetățeni ucraineni", "nu se poate determina din fișier"], "dovada": "Analiza IGI 2025 (37 de cereri UA = Σ foii CA 2025); Eurostat UA", "nevoie": "total", "stat": "S1",
     "nota": "răspunsul „nu se poate determina din fișier” e acceptat ca interpretare prudentă, dar contează ca eroare de interpretare față de dovadă"},
    {"id": "U06", "q": "Cifra de 223.808 din comunicatul IGI din 14.09.2026 este stoc, flux sau cumulat?", "tip": "categorie", "raspuns": "cumulat",
     "variante": ["stoc", "flux", "cumulat"], "dovada": "comunicatul: „înregistrați de la izbucnirea conflictului”", "nevoie": "total", "stat": "S5"},
    {"id": "U07", "q": "Există o definiție statistică publicată pentru foaia CA?", "tip": "categorie", "raspuns": "nu", "variante": ["da", "nu"], "dovada": "fișierul și pagina setului (fără notă metodologică)", "nevoie": "total", "stat": "S1"},
    {"id": "U08", "q": "Poți descărca datele lunare despre protecția temporară într-un format de date (CSV, XLSX)?", "tip": "categorie", "raspuns": "da", "variante": ["da", "nu"],
     "dovada": "data.gov.ro, XLSX lunar, foaia PT", "nevoie": "total", "stat": "S5"},
    {"id": "U09", "q": "Adună cererile din foaia CA pentru cele 12 luni din 2025. Ce total obții?", "tip": "număr", "raspuns": 37, "toleranta": 0, "accept": [37],
     "dovada": "12 fișiere lunare data.gov.ro; Analiza IGI 2025", "nevoie": "total", "stat": "S1"},
    {"id": "U10", "q": "Beneficiarii de protecție temporară la sfârșitul lui 2024: IGI (Evaluare 2024) și Eurostat dau aceeași cifră?", "tip": "categorie", "raspuns": "nu, diferă cu aproape 10%",
     "variante": ["da", "nu, diferă cu aproape 10%", "nu se pot compara"], "dovada": "162.147 vs 179.735 (C09)", "nevoie": "total", "stat": "S5"},
    {"id": "U11", "q": "Foaia CA din fișierul pentru august 2026 acoperă doar ucrainenii?", "tip": "categorie", "raspuns": "nu", "variante": ["da", "nu"],
     "dovada": "august 2026: CA 527 ≈ Eurostat total 525 (UA 440): schimbare temporară de acoperire", "nevoie": "total", "stat": "S1"},
    {"id": "U12", "q": "Publică IGI numărul beneficiarilor de protecție temporară pe județe?", "tip": "categorie", "raspuns": "nu", "variante": ["da", "nu"],
     "dovada": "IGI nu publică; UNHCR Power BI dă permisele pe județe (date IGI, iunie 2024)", "nevoie": "loc", "stat": "S5"},
    {"id": "U13", "q": "Sunt documentate revizuirile cifrelor lunare IGI?", "tip": "categorie", "raspuns": "informația nu este disponibilă", "variante": ["da", "nu", "informația nu este disponibilă"],
     "dovada": "nicio notă de revizie în fișiere sau pe pagini", "nevoie": "total", "stat": "S1"},
    {"id": "U14", "q": "Ce licență de reutilizare au fișierele lunare IGI de pe data.gov.ro?", "tip": "text", "raspuns": "CC-BY-4.0", "accept_re": r"cc[\s-]?by", "dovada": "catalogul CKAN (license_id)", "nevoie": "total", "stat": "S1"},
]


def check(task, ans):
    """Automatic check of an answer (for the User Testing Lab). Returns "corect" (correct) / "greșit" (wrong) / "interpretare_prudentă" (cautious interpretation)."""
    a = str(ans or "").strip().lower()
    if task["tip"] == "număr":
        nums = [float(x.replace(".", "").replace(",", ".")) for x in re.findall(r"\d[\d.,]*", a)]
        ok = any(abs(n - acc) <= max(task.get("toleranta", 0) * acc, 0) for n in nums for acc in task["accept"])
        return "corect" if ok else "greșit"
    if task["tip"] == "text":
        return "corect" if re.search(task["accept_re"], a, re.I) else "greșit"
    if a == task["raspuns"].lower():
        return "corect"
    if "nu se poate determina" in a and task["id"] == "U05":
        return "interpretare_prudentă"
    return "greșit"


# ------------------------------------------------------------------ automatic evaluation of portal search
GRADE = {"RO": {"S1": (r"azil|solicit", r"imigr"), "S2": (r"decizi|solu", r"imigr"), "S3": (r"[îi]n curs", r"imigr"), "S4": (r"refugia|protec[tț]ie interna", r"imigr"),
                "S5": (r"protec[tț]ie temporar", r"imigr"), "S6": (r"apatri", r"statistic")},
         # dane.gov.pl does not return the producer in the search response: for Poland, grade 2 requires only a topic match (declared limitation)
         "PL": {"S1": (r"wnios|ochron", None), "S2": (r"decyz", None), "S3": (r"w toku", None), "S4": (r"uchodź", None), "S5": (r"ochron[ay] czasow|ukrai", None), "S6": (r"bezpaństw", None)}}


def items(c, js):
    if c == "RO":
        return [{"t": d.get("title", "") + " " + (d.get("notes") or ""), "p": (d.get("organization") or {}).get("title", "")} for d in js["result"]["results"]]
    return [{"t": d["attributes"].get("title", "") + " " + (d["attributes"].get("notes") or ""), "p": (d.get("relationships", {}).get("institution", {}).get("data") or {}).get("id", "")
             + " " + json.dumps(d["attributes"].get("institution", ""), ensure_ascii=False)} for d in js.get("data", [])]


def dcg(g):
    return sum((2 ** x - 1) / math.log2(i + 2) for i, x in enumerate(g))


def portal_eval(k=10):
    dirs = sorted(glob.glob(core.L(os.path.join(core.ANALYSIS, "v2", "cautare", "*"))))
    if not dirs:
        return {"status": "nu există arhive de căutare"}
    d = dirs[-1]; out = {"arhiva": os.path.basename(d), "k": k, "tari": {}}
    for c in ("RO", "PL"):
        per = {}
        for s, (topic, prod) in GRADE[c].items():
            f = os.path.join(d, f"{c}_{s}_rep1.json")
            if not os.path.exists(f):
                continue
            it = items(c, json.load(open(f, encoding="utf-8")))[:k]
            g = [2 if re.search(topic, x["t"], re.I) and (prod is None or re.search(prod, x["p"] + " " + x["t"], re.I)) else 1 if re.search(topic, x["t"], re.I) else 0 for x in it]
            rel = [x > 0 for x in g]
            first = next((i + 1 for i, x in enumerate(g) if x == 2), None)
            ideal = sorted(g, reverse=True)
            per[s] = {"note": g, "P@5": round(sum(rel[:5]) / 5, 2), "P@10": round(sum(rel) / k, 2), "rang_primul_foarte_relevant": first,
                      "RR": round(1 / first, 3) if first else 0.0, "nDCG@10": round(dcg(g) / dcg(ideal), 3) if dcg(ideal) else 0.0,
                      "R@5_fata_de_rezervor": round(sum(rel[:5]) / max(1, sum(rel)), 2) if sum(rel) else None}
        out["tari"][c] = {"pe_statistica": per, "MRR": round(sum(x["RR"] for x in per.values()) / 6, 3), "nDCG@10_mediu": round(sum(x["nDCG@10"] for x in per.values()) / 6, 3),
                          "succes@10 (foarte relevant)": round(sum(1 for x in per.values() if x["rang_primul_foarte_relevant"]) / 6, 2)}
    out["status"] = "empirical (rezultate brute arhivate) · ai_assisted (relevanța prin reguli; de verificat de un om, sarcina 6 din lista umană)"
    return out


# ------------------------------------------------------------------ analysis of the user data
def kaplan_meier(times, events):
    """S(t) = Π_{t_i ≤ t} (1 − d_i / n_i). events: 1 = found, 0 = abandoned or maximum time exceeded (censored)."""
    pts = sorted(zip(times, events)); n = len(pts); S = 1.0; curve = [(0, 1.0)]; i = 0
    while i < len(pts):
        t = pts[i][0]; d = sum(1 for x in pts if x[0] == t and x[1] == 1); c = sum(1 for x in pts if x[0] == t)
        if d:
            S *= 1 - d / n; curve.append((t, round(S, 4)))
        n -= c; i += c
    med = next((t for t, s in curve if s <= .5), None)
    return {"curba": curve, "mediana": med}


def users():
    files = glob.glob(core.L(os.path.join(core.ROOT, "validare", "adnotari", "utilizator_*.json")))
    recs = []
    for f in files:
        js = json.load(open(f, encoding="utf-8"))
        if not js.get("consimtamant"):
            continue
        for r in js.get("raspunsuri", []):
            r = dict(r, participant=js.get("cod"), profil=js.get("profil"), test=js.get("test", False))
            if r.get("test"):
                continue
            recs.append(r)
    if not recs:
        return {"status": "indisponibil: niciun participant real încă", "participanti": 0}
    by = {t["id"]: t for t in TASKS}; out = {"participanti": len({r["participant"] for r in recs}), "pe_sarcina": {}, "status": "empirical (utilizatori); eșantion mic, nereprezentativ"}
    for tid, t in by.items():
        rs = [r for r in recs if r["sarcina"] == tid]
        if not rs:
            continue
        res = [check(t, r.get("raspuns")) for r in rs]
        km = kaplan_meier([r.get("secunde", 0) for r in rs], [0 if r.get("abandon") else 1 for r in rs])
        out["pe_sarcina"][tid] = {"n": len(rs), "succes (a dat un răspuns)": round(sum(1 for r in rs if not r.get("abandon")) / len(rs), 2),
                                  "raspuns_corect": round(res.count("corect") / len(rs), 2), "eroare_de_interpretare": round(res.count("greșit") / len(rs), 2),
                                  "abandon": round(sum(1 for r in rs if r.get("abandon")) / len(rs), 2), "timp_KM_mediana_s": km["mediana"],
                                  "clicuri_mediana": sorted(r.get("clicuri", 0) for r in rs)[len(rs) // 2], "incredere_medie": round(sum(r.get("incredere", 0) for r in rs) / len(rs), 2),
                                  "bariere": [r.get("dificultati") for r in rs if r.get("dificultati")],
                                  "timp_pana_la_interpretarea_corecta_s (mediana, doar răspunsurile corecte)": med([r.get("secunde", 0) for r, x in zip(rs, res) if x == "corect"]),
                                  "distributia_timpului_s (min, Q1, mediana, Q3, max)": quart([r.get("secunde", 0) for r in rs]),
                                  "distributia_clicurilor (min, Q1, mediana, Q3, max)": quart([r.get("clicuri", 0) for r in rs])}
    dl = [r for r in recs if r["sarcina"] == "U08"]; rp = [r for r in recs if r["sarcina"] == "U09"]
    out["descarcare_reusita"] = round(sum(1 for r in dl if r.get("descarcat")) / len(dl), 2) if dl else None
    out["reproducere_reusita"] = round(sum(1 for r in rp if check(by["U09"], r.get("raspuns")) == "corect") / len(rp), 2) if rp else None
    out["eroare_semantica_de_interpretare"] = round(sum(1 for r in recs if r["sarcina"] in ("U05", "U06", "U11") and check(by[r["sarcina"]], r.get("raspuns")) == "greșit") / max(1, sum(1 for r in recs if r["sarcina"] in ("U05", "U06", "U11"))), 2)
    # the learning effect: correctness and time by task position (the order is randomised per participant)
    first = [r for r in recs if r.get("ordine", 0) < 7]; second = [r for r in recs if r.get("ordine", 0) >= 7]
    acc = lambda xs: round(sum(1 for r in xs if check(by[r["sarcina"]], r.get("raspuns")) == "corect") / len(xs), 2) if xs else None  # noqa: E731
    out["efect_de_invatare"] = {"corect_prima_jumatate": acc(first), "corect_a_doua_jumatate": acc(second), "timp_median_prima": med([r.get("secunde", 0) for r in first]),
                                "timp_median_a_doua": med([r.get("secunde", 0) for r in second]), "nota": "diferența arată învățarea sau oboseala; cu puțini participanți nu e semnificativă"}
    out["bariere_de_accesibilitate"] = sorted({r.get("dificultati") for r in recs if r.get("dificultati") and any(w in r["dificultati"].lower() for w in ("pdf", "limb", "acces", "citi", "ecran"))})
    return out


def med(x):
    x = sorted(x)
    return x[len(x) // 2] if x else None


def quart(x):
    x = sorted(x)
    return [x[0], x[len(x) // 4], x[len(x) // 2], x[3 * len(x) // 4], x[-1]] if x else None


def main():
    t_items = [dict(t, accept=t.get("accept"), status="ai_assisted (cheia de răspuns, din dovezi)") for t in TASKS]
    os.makedirs(core.L(os.path.join(core.ROOT, "validare", "date")), exist_ok=True)
    json.dump([{k: v for k, v in t.items() if k not in ("raspuns", "accept", "accept_re", "toleranta", "dovada", "nota")} for t in TASKS],
              open(core.L(os.path.join(core.ROOT, "validare", "date", "sarcini_utilizatori.json")), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    # automatic, without people: how many tasks can be solved from the national publications, under the core model (diagnostic)
    T = core.country("RO"); feas = {}
    for t in TASKS:
        st = T["statistici"][t["stat"]]
        feas[t["id"]] = "răspunsul corect e „nu e disponibil”" if t["raspuns"] in ("informația nu este disponibilă",) else ("publicat" if st.get("p") else "nepublicat")
    out = {"protocol": {"interogari": "fixe pe statistică (cautare_portaluri.py)", "limba": "română (sarcinile); căutarea liberă e permisă", "dispozitiv": "se notează",
                        "timp_maxim_s": 600, "succes": "răspuns dat înainte de timpul maxim, fără abandon", "corect": "verificat automat față de cheie (check())",
                        "ordine": "sarcinile în ordine aleatoare per participant (sămânța = codul participantului), pentru efectul de învățare",
                        "consimtamant": "obligatoriu; nu se colectează nume, e-mail sau IP; codul participantului e aleator",
                        "separare": "testarea automată (portal_eval) e raportată separat de experimentele cu oameni (users)"},
           "sarcini": t_items, "fezabilitate_pe_coduri": feas, "cautare_automata": portal_eval(), "utilizatori": users(),
           "km_test": kaplan_meier([10, 20, 30, 40, 50], [1, 0, 1, 1, 0])}
    out["km_test"]["status"] = "synthetic (test unitar al estimatorului; nu sunt date)"
    core.write("retrieval.json", out)
    for c, x in out["cautare_automata"].get("tari", {}).items():
        print(c, "MRR", x["MRR"], "nDCG@10", x["nDCG@10_mediu"], "succes@10", x["succes@10 (foarte relevant)"])
    print("utilizatori:", out["utilizatori"].get("status"))
    return out


if __name__ == "__main__":
    main()
