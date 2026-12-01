"""Task P of the Human Validation Lab: human checking of the Bulgaria and Poland coding (preliminary, AI-assisted).
For each country: all 18 statistic × channel cells + 7 D4/D5/D7 elements chosen with a fixed seed = 25 items.
The AI code stays in referinta_P.json and is shown only after the answers are locked.
Run: python pregateste_pilot_verificare.py <pilot_tari.json> <output_folder>"""
import json
import os
import random
import sys

sys.stdout.reconfigure(encoding="utf-8")
SRC, OUT = sys.argv[1], sys.argv[2]
SEED = 20261129
P = json.load(open(SRC, encoding="utf-8"))
STAT = {"S1": "S1 Cereri de azil (flux)", "S2": "S2 Decizii în primă instanță", "S3": "S3 Cereri în curs de soluționare (stoc)",
        "S4": "S4 Beneficiari de protecție internațională (stoc)", "S5": "S5 Protecție temporară (stoc)", "S6": "S6 Apatrizi (stoc)"}
EL = {"dims": ("D4", {"sex": "Sex", "age": "Vârstă pe clase standard", "cit": "Cetățenie / țară de origine", "loc": "Localizare subnațională", "dis": "Dizabilitate"}),
      "meta": ("D5", {"pop": "Definiția populației acoperite", "concept": "Conceptul (flux sau stoc) și unitatea", "period": "Perioada de referință", "producer": "Producătorul",
                      "date": "Data publicării", "licence": "Licența deschisă", "method": "Metodologie, note, contact"}),
      "find": ("D7", {"link": "Pagina producătorului trimite la seturile de date", "portal": "Seturile apar pe portalul național de date deschise",
                      "nso": "Institutul național de statistică publică aceste statistici", "calendar": "Există un calendar de publicare anunțat",
                      "stable_site": "Acces stabil la site-ul instituției (verificări repetate)", "stable_portal": "Acces stabil la portalul de date deschise"})}
TRI = {"yes": "da (1)", "partial": "parțial (0,5)", "no": "nu (0)"}
OPT_C = ["0 nepublicat", "1 doar PDF sau pagină web", "2 structurat, dar parțial", "3 structurat și complet", "necunoscut", "nu se aplică", "temporar inaccesibil"]
OPT_E = ["da (1)", "parțial (0,5)", "nu (0)", "necunoscut", "nu se aplică", "temporar inaccesibil"]
D = "data/team4/pilot/"  # served locally from the evidence folder (INCNAV_RAW/pilot), not from git
EVID = {  # (country, statistic, channel 0/1/2) → the official file archived on 28.11.2026
    ("BG", "S6", 0): D + "BG/nsi/StatBook_Census2021.pdf",
    ("BG", "S1", 1): D + "BG/sar/C-Monthly-Applications-2026_10.xlsx", ("BG", "S2", 1): D + "BG/sar/C-Monthly-Decisions-2026_10.xlsx",
    ("BG", "S3", 1): D + "BG/sar/pagina_statistici.html", ("BG", "S4", 1): D + "BG/sar/pagina_statistici.html",
    ("BG", "S5", 1): D + "BG/sar/TPD_BG_0.pdf", ("BG", "S6", 1): D + "BG/sar/pagina_statistici.html",
    ("PL", "S6", 0): D + "PL/gus/nsp2021_aneks.xlsx",
    ("PL", "S1", 1): D + "PL/udsc/Zestawienie_roczne_2025.xlsx", ("PL", "S2", 1): D + "PL/udsc/Zestawienie_roczne_2025.xlsx",
    ("PL", "S3", 1): D + "PL/udsc/mies2026/UdSC_202609.xlsx", ("PL", "S4", 1): D + "PL/udsc/Zestawienie_roczne_2025.xlsx",
    ("PL", "S5", 1): D + "PL/udsc/Zestawienie_roczne_2025.xlsx",
    ("PL", "S1", 2): D + "PL/portal/ds372_res.json", ("PL", "S5", 2): D + "PL/portal/STATYSTYKI_POWIAT_UKR_20261116.xlsx",
}
PAGE = {("BG", "S6", 0): 34}
items, ref = [], {}
rng = random.Random(SEED)
for t in P["tari"]:
    c = t["cod"]
    for s in ["S1", "S2", "S3", "S4", "S5", "S6"]:
        for k, key in enumerate("abc"):
            iid = f"P-{c}-{s}-{key}"
            it = {"id": iid, "sarcina": "P", "tip": "statistica_canal", "set": "final", "tara": t["country"].replace(" (pilot)", ""), "cod_tara": c,
                  "statistica": STAT[s], "canal": t["ch"][k], "url_canal": t["canale_url"][k], "optiuni": OPT_C}
            if (c, s, k) in EVID:
                it["fisier_local"] = EVID[(c, s, k)]
                if (c, s, k) in PAGE:
                    it["pagina"] = PAGE[(c, s, k)]
            items.append(it)
            ref[iid] = {"nivel_ai": t["core"][s][key], "motiv_ai": t["core"][s]["motiv"]}
    pool = [(grp, comp, k, name) for grp, (comp, names) in EL.items() for k, name in names.items()]
    for grp, comp, k, name in rng.sample(pool, 7):
        iid = f"P-{c}-{comp}-{k}"
        items.append({"id": iid, "sarcina": "P", "tip": "element", "set": "final", "tara": t["country"].replace(" (pilot)", ""), "cod_tara": c,
                      "componenta": comp, "element": name, "canale": " · ".join(t["ch"]), "url_canal": t["canale_url"][1], "optiuni": OPT_E})
        ref[iid] = {"cod_ai": TRI[t[grp][k]], "nota_ai": t.get({"dims": "dims_nota", "meta": "meta_nota", "find": "find_nota"}[grp], "")}
os.makedirs(OUT, exist_ok=True)
json.dump(items, open(os.path.join(OUT, "itemi_P.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
json.dump(ref, open(os.path.join(OUT, "referinta_P.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print(len(items), "itemi P:", {c: sum(1 for i in items if i["cod_tara"] == c) for c in ("BG", "PL")}, "· sămânța", SEED)
