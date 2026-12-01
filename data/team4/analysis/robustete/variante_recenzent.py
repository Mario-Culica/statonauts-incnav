"""Robustness variants requested by the 29.11.2026 review (items 4–9). The main score does NOT change (49.8).
The variants are reported alongside, as a sensitivity analysis. All inputs are the ones published in the project:
out/results.json (Romania) and pilot/pilot_tari.json (Bulgaria, Poland, preliminary AI-assisted coding).
The per-statistic D4 coding for Romania comes from the archived files cited in the `dovada` field.
Run: python variante_recenzent.py [repo_root]   → robustete/variante_recenzent.json + VARIANTE_RECENZENT.md"""
import json
import math
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")
A = os.path.join(ROOT, "data", "team4", "analysis")
D = json.load(open(os.path.join(A, "out", "results.json"), encoding="utf-8"))
P = json.load(open(os.path.join(A, "pilot", "pilot_tari.json"), encoding="utf-8"))

S = ["S1", "S2", "S3", "S4", "S5", "S6"]
DIMS = ["sex", "age", "cit", "loc", "dis"]
META = ["pop", "concept", "period", "producer", "date", "licence", "method"]
FIND = ["link", "portal", "nso", "calendar", "stable_site", "stable_portal"]
TRI = {"yes": 1, "protected": 1, "partial": .5, "no": 0}
COH = {"coerent": "aligned", "diferență minoră (2–5%)": "aligned", "diferență neexplicată (>5%)": "aligned",
       "coerent doar cu o definiție nepublicată": "undocumented", "conflict de concept": "different", "concepte diferite": "different"}


def r1(x):
    return None if x is None else round(x * 10) / 10  # the same rounding as the engine


def romania():
    m = D["matrix"]
    core = {k: {"a": max(m[k]["INS_TEMPO"], m[k]["INS_census"]), "b": m[k]["IGI_web"], "c": m[k]["IGI_opendata"]} for k in S}
    return {"cod": "RO", "core": core, "lag": D["timeliness"]["monthly_median_lag_last12"], "exp": 24, "pub": round(D["timeliness"]["regularity_24m"] * 24),
            "dims": {"sex": "yes", "age": "partial", "cit": "no", "loc": "no", "dis": "no"},
            "meta": {"pop": "no", "concept": "partial", "period": "yes", "producer": "yes", "date": "yes", "licence": "yes", "method": "no"},
            "coh": [{"id": c["id"], "label": c["comparatie"], "nat": c["valoare_nationala"], "ref": c["valoare_eurostat"], "type": COH.get(c["verdict"], "aligned")} for c in D["coherence"]],
            "find": {"link": "no", "portal": "yes", "nso": "partial", "calendar": "no", "stable_site": "partial", "stable_portal": "yes"}}


def lag_score(d):
    return 1 if d <= 30 else 2 / 3 if d <= 60 else 1 / 3 if d <= 90 else 0


def coh_pts(c):
    if c["type"] == "undocumented":
        return .25
    if c["type"] == "different":
        return 0
    n, r = c["nat"], c["ref"]
    if not r or n is None:
        return None
    d = abs((n - r) / r * 100)
    return 1 if d <= 2 else .5 if d <= 5 else 0


def best(t, k):
    return max(t["core"][k]["a"], t["core"][k]["b"], t["core"][k]["c"])


def score(t, find_keys=FIND, d3=None, d6=None):
    d1 = 100 * sum(best(t, k) >= 1 for k in S) / 6
    d2 = 100 * sum({0: 0, 1: 0, 2: .5, 3: 1}[best(t, k)] for k in S) / 6
    struct = any(best(t, k) >= 2 for k in S)
    reg = min(1, t["pub"] / t["exp"])
    d3raw = 100 * (.5 * lag_score(t["lag"]) + .5 * reg) if struct else 0
    v = {"D1": d1, "D2": d2, "D3": min(d3raw, d1) if d3 is None else d3,
         "D4": 100 * sum(TRI[t["dims"][k]] for k in DIMS) / 5, "D5": 100 * sum(TRI[t["meta"][k]] for k in META) / 7}
    pts = [x for x in map(coh_pts, t["coh"]) if x is not None]
    v["D6"] = (100 * sum(pts) / len(pts)) if d6 is None else d6
    v["D7"] = 100 * sum(TRI[t["find"][k]] for k in find_keys) / len(find_keys)
    v = {k: r1(x) for k, x in v.items()}
    return v, r1(d3raw)


def geo(a):
    return math.exp(sum(math.log(max(x, 1e-9)) for x in a) / len(a))


def agg(v):
    xs = list(v.values())
    # indicators are rounded to one decimal, as in the app engine (58.4 · 45.2 · 48.4)
    ind = {"I1": r1((v["D1"] + v["D7"]) / 2), "I2": r1((v["D2"] + v["D5"] + v["D6"]) / 3), "I3": r1((v["D3"] + v["D4"]) / 2)}
    return {"media_7": round(sum(xs) / 7, 1), "media_3_indicatori": round(sum(ind.values()) / 3, 1),
            "geometrica_7": round(geo(xs), 1), "geometrica_3_indicatori": round(geo(list(ind.values())), 1),
            "minimul_indicatorilor": round(min(ind.values()), 1), "indicatori": {k: round(x, 1) for k, x in ind.items()}}


tari = {"RO": romania()}
for t in P["tari"]:
    tari[t["cod"]] = {**t, "core": {k: t["core"][k] for k in S}}
EXPECT = {"RO": 49.8, "BG": 53.4, "PL": 76.5}
base = {}
for c, t in tari.items():
    v, raw = score(t)
    base[c] = {"componente": v, "d3_brut": raw, **agg(v)}
    assert base[c]["media_7"] == EXPECT[c], (c, base[c]["media_7"])  # the same value as the app engine

out = {"nota": "Variante de sensibilitate; scorul principal rămâne media celor 7 componente. Bulgaria și Polonia: codare preliminară, asistată de AI, în curs de verificare umană (sarcina P).",
       "baza": base}

# --- 4. D3 per statistic (D3*) vs D3 capped at D1
#     Timeliness was measured only for the IGI monthly series on data.gov.ro (S1 sheet CA, S5 sheet PT).
#     S2 (the annual evaluation, PDF) and S6 (census, every ten years) exist, but their timeliness was not measured.
ro = tari["RO"]
lag1 = .5 * lag_score(ro["lag"]) + .5 * min(1, ro["pub"] / ro["exp"])
st = {}
for k in S:
    if best(ro, k) == 0:
        st[k] = {"disponibila": False, "scor": 0, "nota": "nepublicată național, deci 0"}
    elif k in ("S1", "S5"):
        st[k] = {"disponibila": True, "scor": round(lag1, 3), "nota": f"seria lunară data.gov.ro: întârziere mediană {ro['lag']:.0f} zile, {ro['pub']}/{ro['exp']} luni publicate"}
    else:
        st[k] = {"disponibila": True, "scor": None, "nota": "publicată, actualitate nemăsurată" + (" (evaluare anuală PDF)" if k == "S2" else " (recensământ 2021)")}
known = sum(x["scor"] for x in st.values() if x["scor"] is not None)
unk = sum(1 for x in st.values() if x["scor"] is None)
d3s = {"necunoscut = 0": r1(100 * known / 6), "necunoscut = 0,5": r1(100 * (known + .5 * unk) / 6), "necunoscut = 1": r1(100 * (known + unk) / 6)}
sc_d3 = {k: agg(score(ro, d3=v)[0])["media_7"] for k, v in d3s.items()}
out["D3_pe_statistica"] = {"pe_statistica": st, "D3_stelat": d3s, "D3_plafonat_folosit": base["RO"]["componente"]["D3"], "D3_brut": base["RO"]["d3_brut"],
                           "scor_dimensiune": sc_d3,
                           "citire": f"Plafonul min(D3, D1) = {base['RO']['componente']['D3']} coincide cu limita superioară a lui D3* (necunoscut = 1). Limita inferioară este {d3s['necunoscut = 0']}. Scorul dimensiunii rămâne între {min(sc_d3.values())} și {max(sc_d3.values())}. Scorul principal este deci capătul optimist: presupune că cele două serii necronometrate (S2, S6) sunt la fel de actuale ca seriile lunare. Dacă nu sunt, scorul scade până la {min(sc_d3.values())}."}

# --- 6. D2 split: machine-readable vs complete
d2 = {}
for c, t in tari.items():
    struct = sum(best(t, k) >= 2 for k in S)
    full = sum(best(t, k) == 3 for k in S)
    d2a, d2b = r1(100 * struct / 6), r1(100 * full / 6)
    v = dict(base[c]["componente"])
    v8 = {**{k: x for k, x in v.items() if k != "D2"}, "D2a": d2a, "D2b": d2b}
    d2[c] = {"D2a_citibil_de_masina": d2a, "D2b_complet": d2b, "D2_actual": v["D2"], "statistici_structurate": struct, "statistici_complete": full,
             "scor_cu_8_componente": round(sum(v8.values()) / 8, 1)}
out["D2_impartit"] = {"tari": d2, "citire": "D2 actual = media celor două, (D2a + D2b) / 2. Împărțirea nu schimbă D2. Schimbă doar ponderea, dacă cele două devin componente separate."}

# --- 6b. D2c: the reuse licence of statistics published in structured form (review, second round)
#     Romania, per statistic: the IGI datasets on data.gov.ro carry CC-BY-4.0 in the CKAN catalogue
#     (IGI/5_data_gov_ro_XLSX/IGI_data_gov_ro_catalog_complet.json, 132 de seturi CC-BY-4.0, 12 OGL-ROU-1.0);
#     table 1.18 of the census on the INS site: the licence was not checked.
#     Bulgaria and Poland: only the country-level code (D5 “licence”), not per statistic.
LIC_RO = {"S1": ("da", "data.gov.ro, CC-BY-4.0"), "S5": ("da", "data.gov.ro, CC-BY-4.0"), "S6": (None, "site-ul INS, licență neverificată")}
ok = sum(1 for v in LIC_RO.values() if v[0] == "da")
lic = {"RO": {"pe_statistica": {k: {"licenta_deschisa": v[0] or "neverificat", "nota": v[1]} for k, v in LIC_RO.items()},
              "D2c_limita_inferioara": r1(100 * ok / 3), "D2c_limita_superioara": r1(100 * (ok + 1) / 3)}}
for c in ("BG", "PL"):
    lic[c] = {"cod_la_nivel_de_tara": tari[c]["meta"]["licence"], "D2c_aproximativ": r1(100 * TRI[tari[c]["meta"]["licence"]]), "nota": "codul D5 de licență, preliminar (asistat de AI); nu e verificat pe statistică"}
out["D2_licenta"] = {"tari": lic, "citire": "Formatul deschis nu garantează dreptul de reutilizare. D2c raportează ce parte din statisticile structurate are o licență deschisă declarată. Licența intră deja în D5 (un element din 7), deci D2c e o verificare, nu o componentă nouă."}

# --- 7. D6: coverage and a common benchmark
COMMON = {"RO": ["C03", "C04", "C12"], "BG": ["Asylum applications 2024", "Asylum applications 2025", "Stateless persons 2021"],
          "PL": ["Asylum applications 2024", "Asylum applications 2025 (persons)", "Stateless persons 2021"]}
STATMAP = [("asylum applications", "S1"), ("cereri de azil", "S1"), ("first-instance", "S2"), ("temporary protection", "S5"), ("beneficiari pt", "S5"), ("stateless", "S6"), ("apatrizi", "S6")]
d6 = {}
for c, t in tari.items():
    cov = sorted({s for x in t["coh"] for key, s in STATMAP if x["label"].lower().startswith(key)})
    picks = [x for x in t["coh"] if any((x.get("id") == p) or (c != "RO" and x["label"].startswith(p) and (p != "Asylum applications 2025" or x["label"] == p)) for p in COMMON[c])]
    assert len(picks) == 3, (c, [x["label"] for x in picks])
    pts = [coh_pts(x) for x in picks]
    bench = r1(100 * sum(pts) / 3)
    az = [p for x, p in zip(picks, pts) if not x["label"].lower().startswith(("stateless", "apatrizi"))]
    assert len(az) == 2
    bench2 = r1(100 * sum(az) / 2)  # without stateless persons: the census and UNHCR do not measure the same concept
    d6[c] = {"D6_actual": base[c]["componente"]["D6"], "verificari": len(t["coh"]), "statistici_verificate": cov, "acoperire": f"{len(cov)} din 6",
             "reper_comun": {x["label"]: p for x, p in zip(picks, pts)}, "D6_reper_comun": bench,
             "scor_cu_D6_reper_comun": agg(score(t, d6=bench)[0])["media_7"],
             "D6_reper_doar_azil": bench2, "scor_cu_D6_reper_doar_azil": agg(score(t, d6=bench2)[0])["media_7"]}
out["D6_acoperire_si_reper"] = {"tari": d6, "reper": "cereri de azil 2024, cereri de azil 2025, apatrizi la recensământul 2021 vs UNHCR; aceleași trei verificări în fiecare țară",
                                "citire": "D6 actual folosește toate verificările disponibile, deci numărul lor diferă între țări. Reperul comun le face comparabile.",
                                "comparabilitate_conceptuala": "Verificarea apatrizilor (recensământ vs UNHCR) nu compară același concept: recensământul numără persoanele care s-au declarat fără cetățenie la data recensământului; cifra UNHCR (Refugee Data Finder) vine din altă sursă, cu altă definiție, iar în toate cele trei țări perechea e codată „concepte diferite” (la România, C12). Regula D6 dă 0 pentru „concepte diferite”, deci verificarea notează lipsa unei definiții reconciliate publicate, nu o eroare de calcul. De aceea raportăm și reperul doar cu cele două verificări de azil, unde conceptul (cereri depuse, Eurostat migr_asyappctza) este același."}

# --- 8. Institution-neutral D7 (without the “INS publishes” element)
neutral = [k for k in FIND if k != "nso"]
d7 = {c: {"D7_actual": base[c]["componente"]["D7"], "D7_neutru": score(t, find_keys=neutral)[0]["D7"], "scor_cu_D7_neutru": agg(score(t, find_keys=neutral)[0])["media_7"]} for c, t in tari.items()}
out["D7_neutru"] = {"tari": d7, "citire": "Elementul „institutul de statistică publică” favorizează un anumit model instituțional. Fără el, D7 măsoară doar găsirea și stabilitatea, oricine ar fi producătorul."}

# --- 9. Effective weights and aggregation rules
RULES = ("media_7", "media_3_indicatori", "geometrica_7", "geometrica_3_indicatori", "minimul_indicatorilor")
out["agregare"] = {"ponderi_efective_media_7": {"I1 (D1, D7)": "2/7", "I2 (D2, D5, D6)": "3/7", "I3 (D3, D4)": "2/7"},
                   "ponderi_media_3_indicatori": {"I1": "1/3 (D1, D7 câte 1/6)", "I2": "1/3 (D2, D5, D6 câte 1/9)", "I3": "1/3 (D3, D4 câte 1/6)"},
                   "tari": {c: {k: b[k] for k in RULES} for c, b in base.items()},
                   "ordinea_tarilor": {k: sorted(base, key=lambda c, k=k: -base[c][k]) for k in RULES}}

# --- 5. D4 statistic × breakdown (Romania), coded from the archived files
D4M = {
    "S1": {"sursa": "IGI data.gov.ro, foaia CA (doar cetățeni ucraineni)", "dovada": "IGI/5_data_gov_ro_XLSX/2026-11-13_luna-septembrie-2026-protectie-temporara-si-solicitari-azil__luna_septembrie-2026.xlsx, foaia CA",
           "sex": "yes", "age": "partial", "cit": "no", "loc": "no", "dis": "no", "celule_mici_neprotejate": True},
    "S2": {"sursa": "doar PDF (evaluarea anuală IGI)", "dovada": "IGI/2_Analize_anuale/Evaluare.pdf", "structurat": False},
    "S3": {"sursa": "nepublicat național", "structurat": False},
    "S4": {"sursa": "nepublicat național", "structurat": False},
    "S5": {"sursa": "IGI data.gov.ro, foaia PT", "dovada": "IGI/5_data_gov_ro_XLSX/2026-11-13_luna-septembrie-2026-protectie-temporara-si-solicitari-azil__luna_septembrie-2026.xlsx, foaia PT",
           "sex": "yes", "age": "partial", "cit": "no", "loc": "no", "dis": "no", "celule_mici_neprotejate": False},
    "S6": {"sursa": "INS, recensământ 2021, tabelul 1.18", "dovada": "INS_TEMPO/recensamant_2021/Tabel-1.18_populatie_dupa_cetatenie.xls",
           "sex": "yes", "age": "no", "cit": "n/a", "loc": "yes", "dis": "no", "celule_mici_neprotejate": None},
}
rows, shares = {}, []
for k in S:
    m = D4M[k]
    if m.get("structurat") is False:
        rows[k] = {**m, "scor": 0.0}
        shares.append(0.0)
        continue
    app = [d for d in DIMS if m[d] != "n/a"]
    sc = sum(TRI[m[d]] for d in app) / len(app)
    rows[k] = {**m, "aplicabile": len(app), "scor": round(100 * sc, 1)}
    shares.append(sc)
pub = [rows[k]["scor"] / 100 for k in S if D4M[k].get("structurat") is not False]
out["D4_matrice"] = {"Romania": rows, "D4_actual_la_nivel_de_tara": base["RO"]["componente"]["D4"],
                     "D4_matrice_toate_6": r1(100 * sum(shares) / 6), "D4_matrice_doar_publicate_structurat": r1(100 * sum(pub) / len(pub)),
                     "reguli": "Se codează doar statisticile publicate structurat (nivel ≥ 2). Cetățenia nu se aplică apatrizilor. „Vârstă” = parțial dacă clasele nu sunt cele Eurostat. Celulele sub 5 nerotunjite sunt un semnal do no harm, separat de scor.",
                     "constatare": "Tabelul 1.18 din recensământ dă apatrizii pe macroregiuni, regiuni și județe. Codul la nivel de țară are loc = nu. Diferența intră la verificarea umană (itemul E-D4-loc). Codul de bază nu se schimbă până atunci.",
                     "Bulgaria_Polonia": "nu sunt codate pe statistică: codarea lor e în curs de verificare umană (sarcina P)"}

dest = os.path.join(A, "robustete")
json.dump(out, open(os.path.join(dest, "variante_recenzent.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)

# --- raport
L = ["# Variante de robustețe (recenzia din 29.11.2026)", "",
     "Generat de `variante_recenzent.py`. **Scorul principal nu se schimbă:** România 49,8 (media celor 7 componente). Variantele de mai jos sunt analize de sensibilitate. Bulgaria și Polonia au codare preliminară, asistată de AI, în curs de verificare umană.", "",
     "## D3 pe statistică (D3*) față de D3 plafonat", "",
     "| Statistică | Disponibilă | Scor actualitate | Notă |", "|---|---|---|---|"]
for k, x in st.items():
    L.append(f"| {k} | {'da' if x['disponibila'] else 'nu'} | {'—' if x['scor'] is None else x['scor']} | {x['nota']} |")
L += ["", f"D3 brut {out['D3_pe_statistica']['D3_brut']} · D3 plafonat (folosit) {out['D3_pe_statistica']['D3_plafonat_folosit']} · D3*: " + " · ".join(f"{k}: {v}" for k, v in d3s.items()),
      "", "Scorul dimensiunii cu D3*: " + " · ".join(f"{k}: {v}" for k, v in sc_d3.items()) + ". " + out["D3_pe_statistica"]["citire"], "",
      "## D2 împărțit", "", "| Țara | D2a citibil de mașină | D2b complet | D2 actual | Scor cu 8 componente |", "|---|---|---|---|---|"]
for c, x in d2.items():
    L.append(f"| {c} | {x['D2a_citibil_de_masina']} ({x['statistici_structurate']}/6) | {x['D2b_complet']} ({x['statistici_complete']}/6) | {x['D2_actual']} | {x['scor_cu_8_componente']} |")
L += ["", out["D2_impartit"]["citire"], "", "### Licența de reutilizare (D2c)", "",
      "România, pe statistică structurată: " + " · ".join(f"{k} {v['licenta_deschisa']} ({v['nota']})" for k, v in lic["RO"]["pe_statistica"].items()) + f". D2c = {lic['RO']['D2c_limita_inferioara']}–{lic['RO']['D2c_limita_superioara']} (după cum se dovedește licența INS).",
      "", f"Bulgaria: cod la nivel de țară „{lic['BG']['cod_la_nivel_de_tara']}” → {lic['BG']['D2c_aproximativ']} · Polonia: „{lic['PL']['cod_la_nivel_de_tara']}” → {lic['PL']['D2c_aproximativ']} (preliminar, nu pe statistică).", "", out["D2_licenta"]["citire"],
      "", "## D6: acoperire și reper comun", "", "| Țara | D6 actual | Verificări | Statistici verificate | D6 reper comun (3) | Scor | D6 doar azil (2) | Scor |", "|---|---|---|---|---|---|---|---|"]
for c, x in d6.items():
    L.append(f"| {c} | {x['D6_actual']} | {x['verificari']} | {x['acoperire']} ({', '.join(x['statistici_verificate'])}) | {x['D6_reper_comun']} | {x['scor_cu_D6_reper_comun']} | {x['D6_reper_doar_azil']} | {x['scor_cu_D6_reper_doar_azil']} |")
L += ["", "Reper comun: " + out["D6_acoperire_si_reper"]["reper"] + ". Cu reperul comun, România și Bulgaria ajung la același scor, deci ordinea dintre ele depinde de verificările de coerență numărate. Polonia rămâne prima.", "", "**Comparabilitate conceptuală:** " + out["D6_acoperire_si_reper"]["comparabilitate_conceptuala"], "", "## D7 neutru instituțional", "", "| Țara | D7 actual | D7 fără „INS publică” | Scor |", "|---|---|---|---|"]
for c, x in d7.items():
    L.append(f"| {c} | {x['D7_actual']} | {x['D7_neutru']} | {x['scor_cu_D7_neutru']} |")
L += ["", "## Ponderi și reguli de agregare", "", "Ponderi efective în media celor 7: I1 2/7, I2 3/7, I3 2/7. Sunt o alegere normativă: fiecare componentă contează la fel, deci indicatorul cu mai multe componente contează mai mult.", "",
      "| Țara | Media 7 (principal) | Media celor 3 indicatori | Geometrică 7 | Geometrică 3 | Minimul indicatorilor |", "|---|---|---|---|---|---|"]
for c, x in out["agregare"]["tari"].items():
    L.append(f"| {c} | {x['media_7']} | {x['media_3_indicatori']} | {x['geometrica_7']} | {x['geometrica_3_indicatori']} | {x['minimul_indicatorilor']} |")
same = len({tuple(v) for v in out["agregare"]["ordinea_tarilor"].values()}) == 1
L += ["", "Ordinea țărilor: " + ("aceeași la toate regulile (" + " > ".join(out["agregare"]["ordinea_tarilor"]["media_7"]) + ")." if same else json.dumps(out["agregare"]["ordinea_tarilor"], ensure_ascii=False)),
      "", "## D4: statistică × defalcare (România)", "", "| Statistică | Sursă | Sex | Vârstă | Cetățenie | Loc | Dizabilitate | Scor | Celule < 5 neprotejate |", "|---|---|---|---|---|---|---|---|---|"]
lab = {"yes": "da", "partial": "parțial", "no": "nu", "n/a": "nu se aplică"}
for k, x in rows.items():
    if x.get("structurat") is False:
        L.append(f"| {k} | {x['sursa']} | — | — | — | — | — | 0 | — |")
    else:
        cm = x["celule_mici_neprotejate"]
        L.append(f"| {k} | {x['sursa']} | " + " | ".join(lab[x[d]] for d in DIMS) + f" | {x['scor']} | {'da' if cm else 'nu, în fișierul verificat' if cm is False else 'neverificat'} |")
L += ["", f"D4 la nivel de țară (folosit): {out['D4_matrice']['D4_actual_la_nivel_de_tara']} · matrice, toate 6 statisticile: {out['D4_matrice']['D4_matrice_toate_6']} · matrice, doar cele publicate structurat: {out['D4_matrice']['D4_matrice_doar_publicate_structurat']}.",
      "", out["D4_matrice"]["reguli"], "", "**Constatare:** " + out["D4_matrice"]["constatare"], ""]
open(os.path.join(dest, "VARIANTE_RECENZENT.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("\n".join(L))
