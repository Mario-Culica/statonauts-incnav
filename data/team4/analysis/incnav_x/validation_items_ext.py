"""IncNav-X · additional items for the Human Validation Lab:
  X · the adversarial audit (is the automatic verdict correct? is the scenario realistic for Romania?);
  Z · Data Production (is the statistic produced, i.e. transmitted to Eurostat?), for Romania, Bulgaria, Poland;
  M · Meaningful Participation (does the document describe a consultation with displaced persons or with organisations led by them?);
  plus: the page, table and link for the K items, and extra calibration exercises for K, I, O, Q.
The automatic codes appear only after locking; for M there is no automatic code (the result is compared only between annotators).
"""
import json
import os

import core

OUT = os.path.join(core.ROOT, "validare", "date")
X_OPT = ["verdict corect și scenariu realist", "verdict corect, scenariu puțin realist", "verdict greșit", "dovezi insuficiente"]
Z_OPT = ["produsă (există la Eurostat sau într-o sursă oficială)", "neprodusă", "dovezi insuficiente"]
M_OPT = ["da, consultare documentată cu persoane strămutate sau RLO", "parțial (doar ONG-uri de servicii sau o mențiune generală)", "nu", "dovezi insuficiente"]
ES = {"S1": "migr_asyappctzm", "S2": "migr_asydcfstq", "S3": "migr_asypenctzm", "S4": "migr_resvalid", "S5": "migr_asytpsm", "S6": "migr_pop1ctz (STLS)"}
URL_ES = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"


def rd(n):
    return json.load(open(core.L(os.path.join(OUT, n)), encoding="utf-8"))


def wr(n, x):
    json.dump(x, open(core.L(os.path.join(OUT, n)), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)


def main():
    adv = core.rd("incnav_x", "results", "adversarial.json")
    X, XR = [{"id": "X-EX-1", "sarcina": "X", "set": "antrenament", "criteriu": "Audit adversarial · verdictul și realismul",
              "element": "Atac: publicarea aceluiași set de 20 de ori. Verdict automat: „rezistent” (scorul v2.2 nu se schimbă). E corect?",
              "context": "Unitatea scorului e statistica, nu fișierul; duplicarea nu adaugă o statistică nouă.", "optiuni": X_OPT, "raspuns_exercitiu": X_OPT[0],
              "explicatie_exercitiu": "Verdict corect, iar duplicarea seturilor e un comportament real pe portaluri."}], {}
    for n, r in enumerate(adv["romania"]["atacuri"], 1):
        iid = f"X-{n:03d}"
        X.append({"id": iid, "sarcina": "X", "set": "final", "criteriu": "Audit adversarial · verdictul și realismul",
                  "element": f"{r['atac']}. Pe codurile reale ale României: ΔS v2.2 = {r['delta']['v2.2']:+.1f}, ΔS v2.1 = {r['delta']['v2.1 (fără acoperire)']:+.1f}, ΔU = {r['delta']['U']:+.2f}. Verdict automat: „{r['verdict_v2.2']}”. E corect?",
                  "context": r.get("nota") or "", "optiuni": X_OPT})
        XR[iid] = {"cod_ai": X_OPT[0]}
    wr("itemi_X.json", X); wr("referinta_X.json", XR)
    diag = core.rd("v2", "rezultate_v2.json")["diagnostice_v2"]["tari"]
    Z, ZR = [], {}
    for c in ("RO", "BG", "PL"):
        for s in ("S1", "S2", "S3", "S4", "S5", "S6"):
            st = diag[c]["stare"][s]; iid = f"Z-{c}-{s}"
            Z.append({"id": iid, "sarcina": "Z", "set": "final", "criteriu": "Data Production (extensie, separată de Data Dissemination)",
                      "element": f"{ {'RO': 'România', 'BG': 'Bulgaria', 'PL': 'Polonia'}[c] } · {core.POP[s]}: este statistica produsă?",
                      "context": f"Verifică dacă Eurostat are seria pentru țară ({ES[s]}). Producția nu înseamnă publicare națională.", "url_canal": URL_ES.format(ES[s].split()[0]), "optiuni": Z_OPT})
            ZR[iid] = {"cod_ai": Z_OPT[0] if st in ("publicat", "produs_nepublicat", "publicat_partial") else Z_OPT[1] if st == "neprodus" else Z_OPT[2], "stare_ai": st}
    wr("itemi_Z.json", Z); wr("referinta_Z.json", ZR)
    docs = [("SNI 2026–2030 (Strategia națională privind imigrația)", "data/team4/_evidenta (vezi registrul de dovezi)"), ("SNI 2021–2024", "registrul de dovezi"),
            ("PN AMIF 2021–2027 (v2.0)", "registrul de dovezi"), ("AMIF, raportul de performanță 2024", "registrul de dovezi"),
            ("UNHCR, factsheet RLO/CBO România (noiembrie 2026)", "registrul de dovezi"), ("UNHCR Participatory Assessment 2025", "registrul de dovezi")]
    M = [{"id": f"M-{n:02d}", "sarcina": "M", "set": "final", "criteriu": "Meaningful Participation (extensie; nu se calculează în scor)",
          "element": f"{d}: descrie documentul o consultare cu persoane strămutate sau cu organizații conduse de ele (RLO), la pregătirea datelor sau a politicii?",
          "context": f"Fișierul: {f}. Un ONG de servicii (de ex. CNRR) contează doar „parțial”.", "optiuni": M_OPT} for n, (d, f) in enumerate(docs, 1)]
    wr("itemi_M.json", M); wr("referinta_M.json", {})
    # K: the page, table and link; extra calibration exercises
    K = rd("itemi_K.json"); kg = core.rd("incnav_x", "results", "kg.json"); by = {c["id"]: c for c in kg["afirmatii"]}; KR = rd("referinta_K.json")
    for i in K:
        if i["set"] != "final":
            continue
        a, b = (by.get(x) for x in KR[i["id"]]["perechea"])
        tab = []
        for c in (a, b):
            if c["id"].startswith("CA-"):
                tab.append(f"{c['id']}: XLSX lunar IGI, foaia CA, coloana totalului (data.gov.ro)")
                i["url_canal"] = "https://data.gov.ro/organization/inspectoratul-general-pentru-imigrari"
            elif c["id"].startswith("ES-"):
                tab.append(f"{c['id']}: Eurostat {c['source']}"); i.setdefault("url_canal", URL_ES.format("migr_asyappctzm"))
            elif c.get("location"):
                tab.append(f"{c['id']}: {c['source']}, {c['location']}")
            else:
                tab.append(f"{c['id']}: {c['source']}")
        i["tabel_sau_pagina"] = " · ".join(tab); i["context"] = (i.get("context") or "") + (" · " if i.get("context") else "") + "Unde se vede: " + i["tabel_sau_pagina"]
    K[1:1] = [{"id": "K-EX-2", "sarcina": "K", "set": "antrenament", "criteriu": "KG · relația dintre două cifre",
               "element": "IGI, Analiza 2025: 201.890 de permise de protecție temporară „emise de la începutul conflictului”. Eurostat: 201.890 de beneficiari (stoc) la sfârșitul lui 2025. Ce relație e între ele?",
               "context": "Aceeași cifră, două etichete: „cumulat de la început” și „stoc la o dată”.", "optiuni": K[0]["optiuni"], "raspuns_exercitiu": K[0]["optiuni"][2],
               "explicatie_exercitiu": "Aceeași valoare, concepte diferite: conflict de concept."},
              {"id": "K-EX-3", "sarcina": "K", "set": "antrenament", "criteriu": "KG · relația dintre două cifre",
               "element": "Recensământul 2021: 61 de apatrizi. UNHCR: 316 apatrizi la sfârșitul lui 2021. Ce relație e între ele?",
               "context": "Recensământul folosește autodeclararea; UNHCR, evidența administrativă.", "optiuni": K[0]["optiuni"], "raspuns_exercitiu": K[0]["optiuni"][4],
               "explicatie_exercitiu": "Concepte diferite, documentate: nu se compară numeric."}]
    wr("itemi_K.json", K)
    I = rd("itemi_I.json")
    I.insert(1, {"id": "I-EX-2", "sarcina": "I", "set": "antrenament", "criteriu": "Invizibilitate · statistică × motiv",
                 "element": "S6 (apatrizi) · tipul „7 temporală”: e invizibilă din acest motiv?", "context": "Singura sursă națională e recensământul din 2021.",
                 "optiuni": I[0]["optiuni"], "raspuns_exercitiu": I[0]["optiuni"][0], "explicatie_exercitiu": "O cifră o dată la zece ani e prea veche pentru majoritatea nevoilor."})
    wr("itemi_I.json", I)
    O = rd("itemi_O.json")
    O.insert(0, {"id": "O-EX-1", "sarcina": "O", "set": "antrenament", "criteriu": "Observator · starea unei alerte",
                 "element": "Alertă: Eurostat a revizuit cifra din martie 2025 de la 125 la 130 de cereri, cu nota „revised”.",
                 "context": "Diferența e în intervalul de rotunjire și e marcată de Eurostat.", "optiuni": O[0]["optiuni"] if O else ["confirmată", "revizie legitimă", "alarmă falsă", "dovezi insuficiente"],
                 "raspuns_exercitiu": (O[0]["optiuni"] if O else [None, "revizie legitimă"])[1], "explicatie_exercitiu": "O revizie marcată de producător e legitimă."})
    wr("itemi_O.json", O)
    Q = rd("itemi_Q.json")
    Q.insert(0, {"id": "Q-EX-1", "sarcina": "Q", "set": "antrenament", "criteriu": "User Retrieval · cheia de răspuns",
                 "element": "Sarcina: Câte cereri de azil s-au depus în România în 2022? Cheia: „12.369”. E corectă?",
                 "context": "IGI, Analiza 2023: 12.369; Eurostat: 12.360 (rotunjit).", "optiuni": Q[0]["optiuni"], "raspuns_exercitiu": Q[0]["optiuni"][0],
                 "explicatie_exercitiu": "Ambele cifre sunt acceptabile; cheia e corectă."})
    wr("itemi_Q.json", Q)
    print({"X": len(X), "Z": len(Z), "M": len(M), "K": len(K), "I": len(I), "O": len(O), "Q": len(Q)})


if __name__ == "__main__":
    main()
