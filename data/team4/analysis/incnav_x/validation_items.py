"""IncNav-X · itemii pentru Human Validation Lab (sarcinile noi K, I, O, Q).

  K · Knowledge Graph: relația dintre două cifre (toate alertele + un eșantion de perechi fără alertă, ca să se poată măsura și alarmele ratate);
  I · Invizibilitate: celule (statistică × tip) din harta României: e statistica invizibilă din acest motiv?
  O · Alertele observatorului: confirmare, revizie legitimă, alarmă falsă sau dovezi insuficiente;
  Q · Cheia de răspuns a benchmarkului de sarcini pentru utilizatori: e corectă față de dovadă?
Codul AI (referinta_*.json) apare doar după blocarea sarcinii. Exercițiile (set = antrenament) sunt separate de eșantionul final.
Eșantionarea e fixată de sămânța 20261205.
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
    # K: toate perechile cu problemă după KG + tot atâtea perechi fără problemă (eșantion), ordine amestecată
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
    # I: celule din harta României (statistică × tip), eșantion stratificat pe tip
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
    # O: alertele observatorului + alertele KG de tip schimbare de definiție
    obs = core.rd("incnav_x", "results", "observatory.json")["retrospectiv"]["alerte"]
    O, OR = [], {}
    for n, a in enumerate(obs, 1):
        iid = f"O-{n:03d}"
        O.append({"id": iid, "sarcina": "O", "set": "final", "criteriu": "Observator · starea unei alerte", "element": a["explicatie"] + f" (detectată în {a['data_detectiei']})",
                  "context": "Explicații alternative: " + "; ".join(a["explicatii_alternative"]) + ". Verifică fișierul lunar de pe data.gov.ro și seria Eurostat migr_asyappctzm.",
                  "url_canal": "https://data.gov.ro/organization/inspectoratul-general-pentru-imigrari", "optiuni": O_OPT})
        OR[iid] = {"cod_ai": O_OPT[0] if a["severitate"] == "ridicată" else O_OPT[2]}
    write("O", O, OR)
    # Q: cheia de răspuns pentru utilizatori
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
