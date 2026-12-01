"""IncNav-X · I. Statistical Knowledge Graph.

G = (V, E, W):
  V = statistical statements (claim), concepts (SKOS), institutions (PROV Agent), evidence (PROV Entity / DCAT Distribution);
  E = typed relations (equivalentTo, comparableWith, incompatibleWith, subsetOf, aggregatesTo, contradicts, duplicates,
      publishedBy, producedBy, hasDefinition, hasPopulation, hasReferencePeriod, hasEvidence, revisedBy, hasConfidentialityRule);
  W = the weight of a derived relation = the confidence of the rule (1 for relations stated in the evidence; 0.5–0.9 for numerical inferences,
      depending on how reliable the rule is); it is not a calibrated probability.

The statements come only from evidence the project has already archived: the coherence audit (13 checks), the monthly IGI vs Eurostat series,
the temporary-protection stock, stateless persons and the 103 statements extracted by NLP. Nothing is generated.
The basic rule: the absence of a relation does not mean falsity. Every alert has evidence and alternative explanations.
"""
import csv
import json
import math
import os

import core

ROUND5 = 2.5  # Eurostat rounds to a multiple of 5: the real value lies in [v − 2.5, v + 2.5)

PENDING_ES = {"2022-12": 1290, "2023-12": 1620, "2024-12": 390, "2025-12": 295}  # Eurostat migr_asypenctzm, RO, TOTAL (CSV archived 23.11.2026)

CONCEPTS = {
    "asy_app_total": ("Cereri de azil, toate cetățeniile (flux lunar)", "flow", "S1"),
    "asy_app_UA": ("Cereri de azil, cetățeni ucraineni (flux lunar)", "flow", "S1"),
    "asy_app_annual": ("Cereri de azil, total anual", "flow", "S1"),
    "asy_app_partial": ("Cereri de azil, perioadă parțială sau neprecizată", "flow", "S1"),
    "asy_dec_positive": ("Decizii pozitive în primă instanță, anual", "flow", "S2"),
    "tp_stock": ("Beneficiari de protecție temporară, stoc la sfârșitul perioadei", "stock", "S5"),
    "tp_cumulative": ("Permise de protecție temporară emise de la începutul conflictului (cumulat)", "cumulative", "S5"),
    "tp_permits_month": ("Permise de protecție temporară emise în lună (flux)", "flow", "S5"),
    "stateless_census": ("Apatrizi, autodeclarați la recensământ", "stock", "S6"),
    "stateless_admin": ("Apatrizi, evidență administrativă", "stock", "S6"),
    "asy_pending": ("Cereri de azil în curs, stoc la sfârșitul anului (toate instanțele)", "stock", "S3"),
    "ip_tp_all": ("Refugiați în sensul UNHCR (protecție internațională + temporară), stoc", "stock", "S4"),
}
METHOD = {"Eurostat": "Reg. (CE) 862/2007; metadate ESMS migr_asy (rotunjire la 5)", "UNHCR": "UNHCR Refugee Data Finder, metodologia raportării anuale",
          "IGI": "nedocumentată în fișiere și pe pagini", "INS": "metodologia recensământului 2021 (autodeclarare)"}
BROADER = {"asy_app_UA": "asy_app_total"}  # skos:broader / subsetOf
INCOMPATIBLE = {frozenset(("tp_stock", "tp_cumulative")), frozenset(("tp_stock", "tp_permits_month")), frozenset(("stateless_census", "stateless_admin"))}


def claim(cid, value, concept, period, publisher, producer, source, declared=None, geo="RO", loc=None, round_rule=None, conf=1.0, status="empirical", note="",
          published=None, version=None):
    lab, kind, stat = CONCEPTS[concept]
    return {"id": cid, "value": value, "unit": "persoane" if "stock" in kind else "cereri" if stat == "S1" else "persoane/decizii",
            "concept": concept, "concept_label": lab, "measure_type": kind, "statistic": stat, "population": core.POP.get(stat),
            "legal_status": core.POP_GROUP.get(stat), "citizenship": "UA" if concept.endswith("_UA") else "toate",
            "sex": "total", "age": "total", "disability": "total", "geography": geo, "reference_period": period,
            "declared_concept": declared or concept, "publisher": publisher, "producer": producer, "source": source,
            "rounding": round_rule, "confidentiality": "fără regulă publicată" if publisher == "IGI" else "regulă publicată (Eurostat: rotunjire la 5)" if publisher == "Eurostat" else None,
            "uncertainty": ([value - ROUND5, value + ROUND5] if round_rule == "5" else [value, value]),
            "provenance": source, "extraction_confidence": conf, "location": loc, "status": status, "note": note,
            "publication_date": published, "methodology": METHOD.get(publisher), "version": version}


def build():
    R = core.rd("out", "results.json")
    C = []
    # 1. the coherence audit (13 checks; the team's verdicts are the development reference, not human validation)
    cmap = {"C01": ("asy_app_annual", "asy_app_annual", "2022"), "C02": ("asy_app_annual", "asy_app_annual", "2023"), "C03": ("asy_app_annual", "asy_app_annual", "2024"),
            "C04": ("asy_app_annual", "asy_app_annual", "2025"), "C05": ("asy_app_partial", "asy_app_annual", "2026-01/2026-08"),
            "C06": ("asy_app_UA", "asy_app_annual", "2025"), "C07": ("asy_app_UA", "asy_app_total", "2026-10"),
            "C08": ("tp_stock", "tp_stock", "2023-12"), "C09": ("tp_stock", "tp_stock", "2024-12"), "C10": ("tp_cumulative", "tp_stock", "2025-12"),
            "C11": ("tp_cumulative", "tp_stock", "2026-08/09"), "C12": ("stateless_census", "stateless_admin", "2021-12"), "C13": ("stateless_census", "stateless_admin", "2021-12/2022-01")}
    declared_nat = {"C06": "asy_app_annual", "C07": "asy_app_total", "C11": "tp_stock"}  # what the title/label of the national publication suggests
    gt = {}
    for x in R["coherence"]:
        a, b, per = cmap[x["id"]]
        if x["id"] == "C05":
            a = "asy_app_annual"  # the same partial period in both sources: comparable
        pub_n = "INS" if x["id"] in ("C12", "C13") else "IGI"
        ref_pub = "UNHCR" if x["id"] == "C12" else "Eurostat"
        C.append(claim(x["id"] + "-nat", x["valoare_nationala"], a, per, pub_n, pub_n, x["sursa_nationala"], declared_nat.get(x["id"]), note=x["nota"]))
        C.append(claim(x["id"] + "-ref", x["valoare_eurostat"], b, per, ref_pub, "INS" if x["id"] == "C13" else "IGI" if ref_pub == "Eurostat" else "UNHCR",
                       x["sursa_eurostat"], round_rule="5" if ref_pub == "Eurostat" and b.startswith("asy") else None))
        gt[(x["id"] + "-nat", x["id"] + "-ref")] = {"coerent": "coherent", "diferență minoră (2–5%)": "minor", "diferență neexplicată (>5%)": "contradiction",
                                                     "conflict de concept": "concept_conflict", "concepte diferite": "not_comparable",
                                                     "coerent doar cu o definiție nepublicată": "undeclared_subpopulation"}[x["verdict"]]
    # 2. the monthly IGI series (the CA sheet, labelled "solicitări de azil", i.e. asylum applications) vs Eurostat total and UA
    for r in R["series_asylum"]:
        m = r["month"]
        # R3: the real concept is inferred from the data (the closest reference), not fixed by hand
        real = "asy_app_UA" if abs(r["igi_ca"] - r["es_ua"]) <= abs(r["igi_ca"] - r["es_total"]) else "asy_app_total"
        C.append(claim(f"CA-{m}", r["igi_ca"], real, m, "IGI", "IGI", "data.gov.ro, foaia CA", declared="asy_app_total",
                       note="conceptul real se deduce din comparație (vezi regulile R2, R3); eticheta fișierului spune „solicitări de azil”"))
        C.append(claim(f"ES-T-{m}", r["es_total"], "asy_app_total", m, "Eurostat", "IGI", "migr_asyappctzm, TOTAL", round_rule="5"))
        C.append(claim(f"ES-UA-{m}", r["es_ua"], "asy_app_UA", m, "Eurostat", "IGI", "migr_asyappctzm, UA", round_rule="5"))
    # 3. temporary protection: the Eurostat stock and the monthly IGI permits (flow)
    for r in R["series_tp"]:
        m = r["month"]
        C.append(claim(f"TP-ES-{m}", r["es_stock"], "tp_stock", m, "Eurostat", "IGI", "migr_asytpsm", round_rule="5"))
        if r.get("igi_pt_permits") is not None:
            C.append(claim(f"TP-IGI-{m}", r["igi_pt_permits"], "tp_permits_month", m, "IGI", "IGI", "data.gov.ro, foaia PT", declared="tp_stock",
                           note="fișierul se numește „protecție temporară”, fără să spună că numără permise emise în lună"))
    # 3b. UNHCR (from the observatory register: the live API observation) and Eurostat, pending applications at year end
    try:
        reg = [json.loads(l) for l in open(core.L(os.path.join(core.RESULTS, "observatory_registry.jsonl")), encoding="utf-8")]
        un = [o for o in reg if o["sursa"] == "unhcr-RO" and o["schema"].get("Romania")][-1]
        for y in un["schema"]["Romania"]:
            ts = un["timestamp"][:10]
            C.append(claim(f"UN-AS-{y['year']}", float(y["asylum_seekers"]), "asy_pending", str(y["year"]), "UNHCR", "IGI", "api.unhcr.org population (asylum_seekers)", published=ts, version=un["hash"][:12]))
            C.append(claim(f"UN-ST-{y['year']}", float(y["stateless"]), "stateless_admin", str(y["year"]), "UNHCR", "IGI/INS", "api.unhcr.org population (stateless)", published=ts, version=un["hash"][:12]))
            C.append(claim(f"UN-RF-{y['year']}", float(y["refugees"]), "ip_tp_all", str(y["year"]), "UNHCR", "IGI", "api.unhcr.org population (refugees, include protecția temporară)", published=ts, version=un["hash"][:12]))
    except Exception as e:  # the register is missing: the graph is built without UNHCR, and the gap is reported, not hidden
        C.append(claim("UN-LIPSA", 0, "asy_pending", "?", "UNHCR", None, f"registrul observatorului indisponibil: {e}", status="insufficient_evidence"))
    for per, v in PENDING_ES.items():
        C.append(claim(f"ES-PEN-{per[:4]}", v, "asy_pending", per[:4], "Eurostat", "IGI", "migr_asypenctzm, TOTAL, decembrie", round_rule="5", version="LAST UPDATE 23/11/26"))
    corpus = {r["doc_id"]: r for r in csv.DictReader(open(core.L(os.path.join(core.ANALYSIS, "nlp", "N1_corpus_documente.csv")), encoding="utf-8-sig"))}
    # 4. the statements extracted by NLP (algorithm-assisted; the extraction was validated on 40 figures, recall not measured)
    rows = list(csv.DictReader(open(core.L(os.path.join(core.ANALYSIS, "nlp", "N2_N3_afirmatii_extrase_si_verificate.csv")), encoding="utf-8-sig")))
    for i, r in enumerate(rows):
        try:
            v = float(r["valoare"])
        except ValueError:
            continue
        conc = "asy_app_partial" if r["partial_sau_cumul"] == "True" or not r["an"] else ("asy_app_annual" if r["metric"] == "cereri_azil" else "tp_cumulative" if "cumul" in r["propozitie"].lower() or "de la început" in r["propozitie"].lower() else "tp_stock")
        doc = corpus.get(r["doc_id"], {})
        C.append(claim(f"NLP-{i}", v, conc, (r["an"] or "?").replace(".0", ""), r["grup"].split(" ·")[0], None, f"document {r['doc_id']} ({doc.get('fisier', '?')})", loc=f"pagina {r['pagina']}",
                       conf=.7, status="ai_assisted", note=r["propozitie"][:220], published=(doc.get("an_doc") or "").replace(".0", "") or None))
    return C, gt


def rel(a, b, t, w, rule, why, ev):
    return {"from": a, "to": b, "type": t, "weight": w, "rule": rule, "explanation": why, "evidence": ev}


def diff_pct(a, b):
    return 100 * (a["value"] - b["value"]) / b["value"] if b["value"] else math.inf


def interval_gap(a, b):
    """The relative distance between the uncertainty intervals (0 if they overlap): propagates the Eurostat rounding."""
    lo = max(a["uncertainty"][0], b["uncertainty"][0]); hi = min(a["uncertainty"][1], b["uncertainty"][1])
    if lo <= hi:
        return 0.0
    return 100 * (lo - hi) / max(abs(b["value"]), 1)


def classify(a, b):
    """Rules R1, R4, R5, R8, R9 for a pair declared to be "the same figure" in one source and another."""
    ca, cb = a["concept"], b["concept"]
    if frozenset((ca, cb)) in INCOMPATIBLE:
        if a["declared_concept"] != ca and a["declared_concept"] == cb:  # the label claims the other one's concept
            return "concept_conflict", "R4/R5: aceeași cifră e numită „" + CONCEPTS[a["declared_concept"]][0] + "” la o sursă și altfel la cealaltă"
        if ca.startswith("stateless") or "permits" in ca:
            return "not_comparable", "R1: concepte diferite, documentate în dovezi; nu se compară numeric"
        return "concept_conflict", "R4: stoc vs cumulat/flux pentru aceeași populație"
    if BROADER.get(ca) == cb or BROADER.get(cb) == ca or (ca == "asy_app_UA" and cb in ("asy_app_annual", "asy_app_total")):
        if a["declared_concept"] in ("asy_app_total", "asy_app_annual"):
            return "undeclared_subpopulation", "R2: cifra e etichetată ca total, dar corespunde unei subpopulații (cetățeni ucraineni)"
        return "subset", "subsetOf: subpopulație declarată"
    d = abs(diff_pct(a, b)); g = interval_gap(a, b)
    if g == 0 and d > 2:
        return "legit_rounding", "R8/R9: diferența intră în intervalul de rotunjire al Eurostat"
    if d <= 2:
        return "coherent", "R1: același concept, diferență ≤ 2%"
    if d <= 5:
        return "minor", "R1: același concept, diferență între 2% și 5%"
    return "contradiction", "R1: același concept și perioadă, diferență > 5% fără explicație în metadate"


def naive(a, b):
    """Baseline: simple numerical comparison, without concepts (same statistic and year; > 5% = contradiction)."""
    d = abs(diff_pct(a, b))
    return "coherent" if d <= 2 else "minor" if d <= 5 else "contradiction"


PROBLEM = {"contradiction", "concept_conflict", "undeclared_subpopulation"}
EXT = {}  # dissemination defects; "not_comparable" and "minor" are not alerts


def infer(C, gt):
    by = {c["id"]: c for c in C}
    E, alerts, pairs = [], [], []
    for c in C:
        E.append(rel(c["id"], c["concept"], "hasDefinition", 1.0, "declarat", "conceptul atribuit afirmației", c["source"]))
        E.append(rel(c["id"], c["publisher"] or "necunoscut", "publishedBy", 1.0, "declarat", "instituția care publică", c["source"]))
        if c["producer"]:
            E.append(rel(c["id"], c["producer"], "producedBy", 1.0, "declarat", "instituția care produce", c["source"]))
        E.append(rel(c["id"], c["reference_period"], "hasReferencePeriod", 1.0, "declarat", "", c["source"]))
        E.append(rel(c["id"], c["source"], "hasEvidence", 1.0, "declarat", "", c["source"]))
        if c["publisher"] == "Eurostat":
            E.append(rel(c["id"], "rotunjire la 5", "hasConfidentialityRule", 1.0, "declarat", "politica Eurostat", "metadate ESMS"))
    for k, b2 in BROADER.items():
        E.append(rel(k, b2, "subsetOf", 1.0, "SKOS", "cetățenii ucraineni ⊂ toți solicitanții", "definiție"))
    for p in INCOMPATIBLE:
        a_, b_ = sorted(p); E.append(rel(a_, b_, "incompatibleWith", 1.0, "SKOS", "concepte diferite (stoc, flux, cumulat, autodeclarare)", "definiție"))
    # pairs: the coherence audit + the monthly CA series vs Eurostat total
    for (x, y), lab in gt.items():
        pairs.append((x, y, lab, "audit de coerență"))
    for c in C:
        if c["id"].startswith("CA-"):
            m = c["id"][3:]
            # the reference: the temporary coverage change documented in the project (July–August 2026 the CA sheet ≈ total; otherwise ≈ Ukrainians)
            pairs.append((c["id"], f"ES-T-{m}", "coherent_or_rounding" if m in ("2026-07", "2026-08") else "undeclared_subpopulation", "seria lunară CA vs total"))
    out_pairs = []
    for x, y, lab, src in pairs:
        a, b = by[x], by[y]
        k, why = classify(a, b)
        nv = naive(a, b)
        t = {"coherent": "comparableWith", "minor": "comparableWith", "legit_rounding": "comparableWith", "contradiction": "contradicts",
             "concept_conflict": "incompatibleWith", "not_comparable": "incompatibleWith", "undeclared_subpopulation": "subsetOf", "subset": "subsetOf"}[k]
        w = {"comparableWith": .9, "contradicts": .8, "incompatibleWith": .9, "subsetOf": .7}[t]
        E.append(rel(x, y, t, w, why.split(":")[0], why, [a["source"], b["source"]]))
        if a["value"] == b["value"] and a["source"] != b["source"]:
            E.append(rel(x, y, "duplicates", 1.0, "R5", "aceeași valoare în două surse", [a["source"], b["source"]]))
        out_pairs.append({"a": x, "b": y, "sursa_perechii": src, "eticheta_referinta": lab, "KG": k, "baseline_numeric": nv})
        if k in PROBLEM:
            alerts.append({"id": f"KG-{len(alerts) + 1:03d}", "type": k, "claims": [x, y], "values": [a["value"], b["value"]], "period": a["reference_period"],
                           "statistic": a["statistic"], "population": a["population"], "explanation": why,
                           "alternatives": {"undeclared_subpopulation": "fișierul poate fi intenționat doar pentru ucraineni, dar nu o declară",
                                            "concept_conflict": "una dintre etichete poate fi o formulare de comunicat, nu o definiție",
                                            "contradiction": "revizie nedocumentată, excluderea procedurilor Dublin, dată de referință diferită"}[k],
                           "evidence": [a["source"], b["source"]], "indicators": {"undeclared_subpopulation": ["D1 acoperire", "D5"], "concept_conflict": ["D5", "D6"], "contradiction": ["D6"]}[k],
                           "state": "new", "status": "ai_assisted"})
    # R6 aggregation: Σ monthly CA 2025 vs the reported annual figure (C06)
    s25 = sum(by[f"CA-2025-{m:02d}"]["value"] for m in range(1, 13))
    E.append(rel("CA-2025-*", "C06-nat", "aggregatesTo", 1.0 if s25 == by["C06-nat"]["value"] else .3, "R6", f"Σ celor 12 luni = {s25}; cifra anuală = {by['C06-nat']['value']}", "data.gov.ro"))
    # R3 definition change: the closest concept changes over time (UA → total)
    close = []
    for c in C:
        if c["id"].startswith("CA-"):
            m = c["id"][3:]; t_, u_ = by[f"ES-T-{m}"]["value"], by[f"ES-UA-{m}"]["value"]
            close.append((m, "UA" if abs(c["value"] - u_) <= abs(c["value"] - t_) else "total"))
    switch = [close[i][0] for i in range(1, len(close)) if close[i][1] != close[i - 1][1]]
    if switch:
        alerts.append({"id": f"KG-{len(alerts) + 1:03d}", "type": "definition_change", "claims": [f"CA-{m}" for m in switch], "period": " și ".join(switch), "statistic": "S1",
                       "population": core.POP["S1"], "explanation": "R3: populația la care corespunde foaia CA se schimbă în " + " și apoi în ".join(switch) + " (ucraineni → total → ucraineni), fără notă în fișier",
                       "alternatives": "creștere reală a cererilor ucrainene în aceeași lună (verificat: Eurostat UA = 5 în iulie 2026, deci nu)", "evidence": ["data.gov.ro, foaia CA", "migr_asyappctzm"],
                       "indicators": ["D1 acoperire", "D5", "D6"], "state": "new", "status": "ai_assisted"})
    # hasPopulation: each statement → the statistic's population
    for c in C:
        E.append(rel(c["id"], c["population"] or "necunoscută", "hasPopulation", 1.0, "declarat", "populația statisticii", c["source"]))
    # equivalentTo: the same figure (within the rounding interval), the same concept and period, at two publishers
    for p in out_pairs:
        a_, b_ = by[p["a"]], by[p["b"]]
        if p["KG"] in ("coherent", "legit_rounding") and a_["concept"] == b_["concept"] and interval_gap(a_, b_) == 0 and abs(diff_pct(a_, b_)) <= 2:
            E.append(rel(p["a"], p["b"], "equivalentTo", .9, "R11", "aceeași valoare în intervalul de incertitudine, același concept și perioadă", [a_["source"], b_["source"]]))
    # derivedFrom: the Eurostat figures derive from the IGI administrative data (the producer), and the annual total from the monthly ones
    for c in C:
        if c["publisher"] == "Eurostat" and c["producer"] == "IGI":
            E.append(rel(c["id"], "IGI · date administrative", "derivedFrom", 1.0, "declarat", "Eurostat publică datele transmise de IGI (Reg. 862/2007)", c["source"]))
    E.append(rel("C06-nat", "CA-2025-*", "derivedFrom", 1.0, "R6", "totalul anual = suma celor 12 fișiere lunare", "data.gov.ro"))
    # R7 temporal mismatch: the reference period is after the document's publication year (impossible) → extraction alert
    t_bad = []
    for c in C:
        if c["id"].startswith("NLP") and c["publication_date"] and c["reference_period"][:4].isdigit() and int(c["reference_period"][:4]) > int(c["publication_date"][:4]):
            t_bad.append(c["id"])
            alerts.append({"id": f"KG-{len(alerts) + 1:03d}", "type": "temporal_inconsistency", "claims": [c["id"]], "values": [c["value"]], "period": c["reference_period"], "statistic": c["statistic"],
                           "population": c["population"], "explanation": f"R7: anul de referință {c['reference_period']} e după anul documentului {c['publication_date']}", "alternatives": "eroare de extragere a anului (cel mai probabil) sau o proiecție, nu o observație",
                           "evidence": [c["source"], c["location"]], "indicators": ["NLP"], "state": "new", "status": "ai_assisted"})
    # R10 revisions: the same statistic and year in different documents, different values → possible revision (if the document is newer) or conflict
    from collections import defaultdict
    grp = defaultdict(list)
    for c in C:
        if c["id"].startswith("NLP") and c["concept"] == "asy_app_annual" and c["reference_period"].isdigit():
            grp[c["reference_period"]].append(c)
    rev = []
    for y, cs in grp.items():
        cs = sorted(cs, key=lambda x: (x["publication_date"] or "0"))
        for i in range(len(cs) - 1):
            a_, b_ = cs[i], cs[i + 1]
            if a_["source"] != b_["source"] and a_["value"] and abs(diff_pct(b_, a_)) > 2:
                later = (b_["publication_date"] or "") > (a_["publication_date"] or "")
                E.append(rel(a_["id"], b_["id"], "revisedBy" if later else "contradicts", .5, "R10",
                             ("revizie posibilă: documentul mai nou dă altă valoare pentru același an" if later else "două documente din același an, valori diferite"), [a_["source"], b_["source"]]))
                rev.append({"an": y, "a": a_["id"], "b": b_["id"], "valori": [a_["value"], b_["value"]], "tip": "revizie posibilă" if later else "conflict", "nota": "nu se poate distinge revizia de un subtotal fără verificare umană"})
    # the IGI–Eurostat–UNHCR comparisons on the same concepts (pending applications, stateless persons)
    tri = []
    for y in ("2022", "2023", "2024", "2025"):
        if f"UN-AS-{y}" in by and f"ES-PEN-{y}" in by:
            a_, b_ = by[f"UN-AS-{y}"], by[f"ES-PEN-{y}"]
            k = "coherent" if abs(diff_pct(a_, b_)) <= 2 or interval_gap(a_, b_) == 0 else "minor" if abs(diff_pct(a_, b_)) <= 5 else "contradiction"
            E.append(rel(a_["id"], b_["id"], "comparableWith" if k != "contradiction" else "contradicts", .6, "R1",
                         "UNHCR asylum-seekers vs Eurostat cereri în curs: concepte apropiate, date de referință posibil diferite", [a_["source"], b_["source"]]))
            tri.append({"an": y, "UNHCR": a_["value"], "Eurostat": b_["value"], "IGI (național)": "nepublicat", "dif_pct": round(diff_pct(a_, b_), 1), "verdict": k})
            if k == "contradiction":
                alerts.append({"id": f"KG-{len(alerts) + 1:03d}", "type": "contradiction", "claims": [a_["id"], b_["id"]], "values": [a_["value"], b_["value"]], "period": y, "statistic": "S3",
                               "population": core.POP["S3"], "explanation": f"R1: UNHCR {a_['value']:.0f} vs Eurostat {b_['value']:.0f} cereri în curs la sfârșitul lui {y} ({diff_pct(a_, b_):+.0f}%); IGI nu publică cifra",
                               "alternatives": "definiții diferite (prima instanță vs toate instanțele), date de referință diferite, revizii Eurostat",
                               "evidence": [a_["source"], b_["source"]], "indicators": ["D1 (S3 nepublicat)", "D6"], "state": "new", "status": "ai_assisted"})
    for y in ("2021", "2022"):
        if f"UN-ST-{y}" in by:
            tri.append({"an": y, "UNHCR apatrizi": by[f"UN-ST-{y}"]["value"], "INS recensământ": 61, "INS→Eurostat": 297, "verdict": "concepte diferite (autodeclarare vs evidență)"})
    EXT.update({"neconcordante_temporale": t_bad, "revizii_sau_conflicte_NLP": rev, "comparatii_IGI_Eurostat_UNHCR": tri})
    return E, alerts, out_pairs


def metrics(pairs, key):
    tp = fp = fn = tn = 0
    for p in pairs:
        y = p["eticheta_referinta"] in PROBLEM; yh = p[key] in PROBLEM
        tp += y and yh; fp += (not y) and yh; fn += y and not yh; tn += (not y) and not yh
    pr = tp / (tp + fp) if tp + fp else None; rc = tp / (tp + fn) if tp + fn else None
    f1 = 2 * pr * rc / (pr + rc) if pr and rc else 0.0
    typed = sum(1 for p in pairs if p["eticheta_referinta"] in PROBLEM and p[key] == p["eticheta_referinta"])
    return {"TP": tp, "FP": fp, "FN": fn, "TN": tn, "precizie": pr, "recall": rc, "F1": round(f1, 3), "rata_alarme_false": round(fp / (fp + tn), 3) if fp + tn else None,
            "tip_corect_din_problemele_reale": f"{typed} din {tp + fn}"}


def other_countries():
    """Test on countries the rules were not developed on: the D6 pairs of Bulgaria and Poland (the same concept)."""
    out = []
    for c in ("BG", "PL"):
        for s, y, n, r, note in core.country(c)["d6_nucleu"]:
            conc = {"S1": "asy_app_annual", "S2": "asy_dec_positive", "S5": "tp_stock"}[s]
            a = claim(f"{c}-{s}-{y}-nat", n, conc, str(y), "național", None, "pilot"); b = claim(f"{c}-{s}-{y}-ref", r, conc, str(y), "Eurostat", None, "Eurostat", round_rule="5")
            k, _ = classify(a, b)
            out.append({"tara": c, "loc": f"{s} {y}", "KG": k, "baseline_numeric": naive(a, b)})
    return out


def jsonld(C, E):
    """Minimal interoperable export: PROV-O (provenance), SKOS (concepts), DCAT (sources); W3C vocabularies, without heavy infrastructure."""
    ctx = {"prov": "http://www.w3.org/ns/prov#", "skos": "http://www.w3.org/2004/02/skos/core#", "dcat": "http://www.w3.org/ns/dcat#",
           "dct": "http://purl.org/dc/terms/", "ix": "https://statonauts.example/incnav-x#", "sdmx-measure": "http://purl.org/linked-data/sdmx/2009/measure#"}
    g = [{"@id": "ix:" + k, "@type": "skos:Concept", "skos:prefLabel": v[0], "ix:measureType": v[1], "ix:statistic": v[2]} for k, v in CONCEPTS.items()]
    for k, b in BROADER.items():
        g.append({"@id": "ix:" + k, "skos:broader": {"@id": "ix:" + b}})
    for c in C:
        g.append({"@id": "ix:" + c["id"], "@type": ["prov:Entity", "ix:StatisticalClaim"], "sdmx-measure:obsValue": c["value"], "ix:concept": {"@id": "ix:" + c["concept"]},
                  "ix:declaredConcept": {"@id": "ix:" + c["declared_concept"]}, "dct:temporal": c["reference_period"], "dct:spatial": c["geography"],
                  "dct:publisher": c["publisher"], "prov:wasAttributedTo": c["producer"], "prov:hadPrimarySource": c["source"], "ix:status": c["status"]})
    for e in E:
        if e["type"] in ("comparableWith", "contradicts", "incompatibleWith", "duplicates", "aggregatesTo") and str(e["from"]).startswith(("C", "N", "T", "E")):
            g.append({"@id": "ix:" + str(e["from"]), "ix:" + e["type"]: {"@id": "ix:" + str(e["to"])}})
    return {"@context": ctx, "@graph": g}


SHACL = """@prefix sh: <http://www.w3.org/ns/shacl#> . @prefix ix: <https://statonauts.example/incnav-x#> .
@prefix sdmx-measure: <http://purl.org/linked-data/sdmx/2009/measure#> . @prefix dct: <http://purl.org/dc/terms/> .
@prefix prov: <http://www.w3.org/ns/prov#> . @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
ix:ClaimShape a sh:NodeShape ; sh:targetClass ix:StatisticalClaim ;
  sh:property [ sh:path sdmx-measure:obsValue ; sh:minCount 1 ; sh:datatype xsd:decimal ] ;
  sh:property [ sh:path ix:concept ; sh:minCount 1 ; sh:maxCount 1 ] ;
  sh:property [ sh:path dct:temporal ; sh:minCount 1 ] ;
  sh:property [ sh:path prov:hadPrimarySource ; sh:minCount 1 ] .
"""


def validate_shape(C):
    """Shape validation (the SHACL equivalent above, executed in Python, without an RDF engine)."""
    bad = [c["id"] for c in C if not isinstance(c["value"], (int, float)) or not c["concept"] or not c["reference_period"] or not c["source"]]
    return {"afirmatii": len(C), "neconforme": bad}


def by_id(C, k):
    return next(c for c in C if c["id"] == k)


def main():
    C, gt = build()
    E, alerts, pairs = infer(C, gt)
    # a single labelling test: the CA pairs from 2026-07 onwards are "coherent or rounding" (no problem)
    for p in pairs:
        if p["eticheta_referinta"] == "coherent_or_rounding":
            p["eticheta_referinta"] = "coherent"
    oc = other_countries()
    n6 = core.rd("nlp", "N6_metrici_validare.json")
    comp_gold = [p for p in pairs if p["sursa_perechii"] == "audit de coerență"]
    comparable = lambda k: k in ("coherent", "minor", "legit_rounding", "contradiction")  # noqa: E731
    cmp_ok = sum(1 for p in comp_gold if comparable(p["KG"]) == comparable(p["eticheta_referinta"]))
    typ = {"stoc": "stock", "flux": "flow", "cumulat": "cumulative"}
    conc_gold = {"C10-nat": "cumulative", "C11-nat": "cumulative", "C10-ref": "stock", "C11-ref": "stock", "C08-ref": "stock", "C09-ref": "stock", "C12-nat": "stock", "C13-nat": "stock"}
    conc_ok = sum(1 for k, v in conc_gold.items() if by_id(C, k)["measure_type"] == v)
    separate = {
        "1_extragerea_afirmatiilor": {"sursa": "N6 (40 de cifre etichetate de un analist; al doilea codor AI-assisted)", "precizie_valoare": n6["precizie_valoare"], "IC95": n6["IC95_valoare"],
                                      "precizie_an": round(n6["precizie_an"], 3), "recall": "nemăsurat încă (sarcina R din laborator)"},
        "2_clasificarea_conceptelor (stoc/flux/cumulat)": {"corecte": conc_ok, "din": len(conc_gold), "nota": "referința: verdictele documentate ale auditului de coerență; set mic"},
        "3_stabilirea_comparabilitatii": {"corecte": cmp_ok, "din": len(comp_gold), "nota": "comparabil vs necomparabil, pe cele 13 verificări de coerență"},
        "4_detectarea_neconcordantelor": "vezi KG / baseline_numeric (mai sus)"}
    res = {"status": "empirical (afirmații) · ai_assisted (concepte, etichete de referință)", "noduri": {"afirmatii": len(C), "concepte": len(CONCEPTS)},
           "n_relatii": len(E), "relatii_pe_tip": {t: sum(1 for e in E if e["type"] == t) for t in sorted({e["type"] for e in E})},
           "alerte": alerts, "validare": {
               "nota": ("Setul de dezvoltare: etichetele de referință vin din auditul de coerență al echipei și din Analiza IGI 2025 (37 de cereri UA), "
                        "deci regulile au fost scrise cunoscând aceste cazuri. Nu e un test independent. Testul independent: perechile Bulgariei și Poloniei "
                        "(mai jos) și eșantionul pentru validare umană (sarcina K din laborator)."),
               "KG": metrics(pairs, "KG"), "baseline_numeric": metrics(pairs, "baseline_numeric"),
               "tari_noi_BG_PL": {"perechi": len(oc), "alarme_false_KG": sum(1 for x in oc if x["KG"] in PROBLEM),
                                  "alarme_false_baseline": sum(1 for x in oc if x["baseline_numeric"] in PROBLEM), "detalii": oc},
               "pe_componente": separate}, "extinderi": EXT,
           "forma": validate_shape(C), "perechi": pairs}
    core.write("kg.json", {"afirmatii": C, "relatii": E, **{k: v for k, v in res.items() if k != "perechi"}, "perechi": pairs})
    core.write("kg.jsonld", jsonld(C, E))
    open(core.L(os.path.join(core.RESULTS, "kg_shapes.ttl")), "w", encoding="utf-8", newline="\n").write(SHACL)
    print("afirmații", len(C), "· relații", len(E), "· alerte", len(alerts))
    print("KG", res["validare"]["KG"]); print("baseline", res["validare"]["baseline_numeric"]); print("BG/PL", {k: v for k, v in res["validare"]["tari_noi_BG_PL"].items() if k != "detalii"})
    print("formă:", res["forma"]["neconforme"][:5])
    print("pe componente:", {k: (v if isinstance(v, str) else {x: y for x, y in v.items() if x != "nota"}) for k, v in res["validare"]["pe_componente"].items()})
    print("IGI–Eurostat–UNHCR:", EXT.get("comparatii_IGI_Eurostat_UNHCR")); print("revizii/conflicte NLP:", len(EXT.get("revizii_sau_conflicte_NLP", [])), "· temporale:", len(EXT.get("neconcordante_temporale", [])))
    return res


if __name__ == "__main__":
    main()
