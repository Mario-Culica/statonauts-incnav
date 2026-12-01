"""IncNav-X · the items for the Human Validation Lab (the new tasks K, I, O, Q).

  K · Knowledge Graph: the relation between two figures (all the alerts + a sample of pairs without an alert, so that missed alarms can also be measured);
  I · Invisibility: cells (statistic × type) from Romania's map: is the statistic invisible for this reason?
  O · The observatory alerts: confirmation, legitimate revision, false alarm or insufficient evidence;
  Q · The answer key of the user task benchmark: is it correct against the evidence?
The AI code (referinta_*.json) appears only after the task is locked. The practice exercises (set = antrenament, i.e. training) are kept separate from the final sample.
The sampling is fixed by the seed 20261205.
"""
import json
import os
import random

import core
from knowledge_graph import CONCEPTS as KGC

OUT = os.path.join(core.ROOT, "validare", "date")
rng = random.Random(20261205)
KG_OPT = ["coerente (același concept, diferență mică)", "contradicție (același concept, diferență > 5%)", "conflict de concept (aceeași cifră, etichete diferite)",
          "subpopulație nedeclarată", "necomparabile (concepte diferite, documentate)", "dovezi insuficiente"]
KG_MAP = {"coherent": KG_OPT[0], "minor": KG_OPT[0], "legit_rounding": KG_OPT[0], "contradiction": KG_OPT[1], "concept_conflict": KG_OPT[2],
          "undeclared_subpopulation": KG_OPT[3], "not_comparable": KG_OPT[4], "subset": KG_OPT[3]}
I_OPT = ["da, invizibilă din acest motiv", "parțial", "nu", "dovezi insuficiente"]
O_OPT = ["confirmată (problemă reală de raportare)", "revizie sau schimbare legitimă, documentată", "alarmă falsă", "dovezi insuficiente"]
Q_OPT = ["cheia e corectă", "cheia e greșită", "dovezi insuficiente"]


def fmt(x):
    return f"{x:,.0f}".replace(",", ".")


def write(t, items, ref):
    json.dump(items, open(core.L(os.path.join(OUT, f"itemi_{t}.json")), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    json.dump(ref, open(core.L(os.path.join(OUT, f"referinta_{t}.json")), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)


def main():
    kg = core.rd("incnav_x", "results", "kg.json"); by = {c["id"]: c for c in kg["afirmatii"]}
    # K: all the pairs with a problem according to the KG + as many pairs without a problem (sample), in shuffled order
    pr = kg["perechi"]; prob = [p for p in pr if p["KG"] in ("contradiction", "concept_conflict", "undeclared_subpopulation")]
    rest = [p for p in pr if p not in prob]; samp = prob + rng.sample(rest, min(len(rest), max(8, len(prob) // 2)))
    rng.shuffle(samp)
    K, KR = [{"id": "K-EX-1", "sarcina": "K", "set": "antrenament", "criteriu": "KG · relația dintre două cifre",
              "element": "Eurostat: 12.360 cereri de azil în România în 2022 (Σ lunar). IGI, Analiza 2023: 12.369 cereri în 2022. Ce relație e între ele?",
              "context": "Același concept (cereri de azil, total anual), aceeași țară și același an.", "optiuni": KG_OPT, "raspuns_exercitiu": KG_OPT[0],
              "explicatie_exercitiu": "Diferența e 0,1%, sub pragul de 2%: coerente."}], {}
    for n, p in enumerate(samp, 1):
        a, b = by[p["a"]], by[p["b"]]
        iid = f"K-{n:03d}"
        K.append({"id": iid, "sarcina": "K", "set": "final", "criteriu": "KG · relația dintre două cifre",
                  "element": f"Cifra 1: {fmt(a['value'])} · {a['source']} · perioada {a['reference_period']} · eticheta publicării: „{KGC[a['declared_concept']][0]}”. "
                             f"Cifra 2: {fmt(b['value'])} · {b['source']} · perioada {b['reference_period']}. Ce relație e între ele?",
                  "context": " · ".join(x for x in (a.get("note"), b.get("note")) if x and "regul" not in x), "optiuni": KG_OPT, "url_canal": None})
        KR[iid] = {"cod_ai": KG_MAP[p["KG"]], "eticheta_echipei": KG_MAP.get(p["eticheta_referinta"], p["eticheta_referinta"]), "perechea": [p["a"], p["b"]]}
    write("K", K, KR)
    # I: cells from Romania's map (statistic × type), a sample stratified by type
    inv = core.rd("incnav_x", "results", "invisibility.json")["tari"]["RO"]["harta"]
    I, IR = [{"id": "I-EX-1", "sarcina": "I", "set": "antrenament", "criteriu": "Invizibilitate · statistică × motiv",
              "element": "S4 (beneficiari de protecție internațională, stoc) · tipul „2 publicare”: e invizibilă din acest motiv?",
              "context": "Eurostat are stocul (migr_resvalid), transmis de IGI; nicio sursă națională nu îl publică.", "optiuni": I_OPT, "raspuns_exercitiu": I_OPT[0],
              "explicatie_exercitiu": "Statistica e produsă, dar nepublicată național: invizibilitate de publicare."}], {}
    cells = [(s, t, v) for s, row in inv.items() for t, v in row.items() if t != "1 producție"]
    rng.shuffle(cells); n = 0
    for s, t, v in cells[:30]:
        n += 1; iid = f"I-{n:03d}"
        I.append({"id": iid, "sarcina": "I", "set": "final", "criteriu": "Invizibilitate · statistică × motiv", "element": f"{s} ({core.POP[s]}) · tipul „{t}”: e statistica invizibilă din acest motiv, pentru utilizatorii ei?",
                  "context": "Deficitul calculat automat nu se arată până la blocare. Răspunde din sursele publice (data.gov.ro, igi.mai.gov.ro, INS).", "optiuni": I_OPT})
        IR[iid] = {"cod_ai": I_OPT[0] if v >= .67 else I_OPT[1] if v >= .2 else I_OPT[2], "deficit": v}
    write("I", I, IR)
    # O: the observatory alerts + the KG alerts of the definition-change type
    obs = core.rd("incnav_x", "results", "observatory.json")["retrospectiv"]["alerte"]
    O, OR = [], {}
    for n, a in enumerate(obs, 1):
        iid = f"O-{n:03d}"
        O.append({"id": iid, "sarcina": "O", "set": "final", "criteriu": "Observator · starea unei alerte", "element": a["explicatie"] + f" (detectată în {a['data_detectiei']})",
                  "context": "Explicații alternative: " + "; ".join(a["explicatii_alternative"]) + ". Verifică fișierul lunar de pe data.gov.ro și seria Eurostat migr_asyappctzm.",
                  "url_canal": "https://data.gov.ro/organization/inspectoratul-general-pentru-imigrari", "optiuni": O_OPT})
        OR[iid] = {"cod_ai": O_OPT[0] if a["severitate"] == "ridicată" else O_OPT[2]}
    write("O", O, OR)
    # Q: the answer key for users
    import retrieval
    Q, QR = [], {}
    for t in retrieval.TASKS:
        iid = f"Q-{t['id']}"
        Q.append({"id": iid, "sarcina": "Q", "set": "final", "criteriu": "User Retrieval · cheia de răspuns", "element": f"Sarcina: {t['q']} · Răspunsul din cheie: „{t['raspuns']}”. E corect?",
                  "context": "Dovada folosită pentru cheie: " + t["dovada"], "optiuni": Q_OPT})
        QR[iid] = {"cod_ai": Q_OPT[0]}
    write("Q", Q, QR)
    print("itemi:", {"K": len(K), "I": len(I), "O": len(O), "Q": len(Q)})


if __name__ == "__main__":
    main()
