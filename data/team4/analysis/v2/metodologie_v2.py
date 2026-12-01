"""Metodologia v2 (auditul metodologic final, 30.11.2026). Baseline-ul (v1, 49,8) rămâne neschimbat în team4-engine.js
și e raportat alături. v2 schimbă doar ce e conceptual greșit sau redundant în v1:

  regula „un defect, o componentă”:
    nepublicat → D1 · format sau licență → D2 · întârziere sau neregularitate → D3 · defalcări lipsă → D4 ·
    metadate lipsă sau greșite (inclusiv o subpopulație nedeclarată) → D5 · cifre diferite pentru același concept → D6 ·
    greu de găsit sau instabil → D7
  numitorul rămâne cele 6 statistici aplicabile (ca ODIN): o statistică nepublicată are 0 la fiecare proprietate
  de diseminare. E o penalizare încuibată, intenționată: păstrează monotonia (a publica mai mult nu scade niciodată scorul).
  Varianta condiționată (numitor = statisticile publicate, ca indicatorul ilustrativ din Background paper) e raportată:
  elimină penalizarea încuibată, dar poate face ca publicarea unei statistici noi să scadă scorul.

  D1 neschimbat: o statistică e disponibilă dacă există o publicare națională publică (orice format) pentru populația ei.
     Capacitatea de producție (date trimise la Eurostat, dar nepublicate) nu contează.
  D2 = media pe 6 statistici a (format + licență) / 2. Format: 1 dacă există o publicare structurată (CSV, XLSX, API), 0 altfel.
     Licență: 1 dacă publicarea structurată sau principală declară o licență deschisă, 0 dacă nu declară.
     Completitudinea (subpopulația) nu mai intră aici: e o problemă de metadate (D5).
  D3 = media pe 6 statistici a (0,5 × întârziere + 0,5 × regularitate). Regularitatea se măsoară față de periodicitatea legală
     Eurostat (Reg. 862/2007, Reg. 2020/851): S1, S3, S5 lunar; S2 trimestrial; S4, S6 anual; fereastra nov. 2024–oct. 2026.
     Plafonul min(D3, D1) dispare: cu numitorul 6, D3 nu poate depăși D1.
  D4 = matricea statistică × defalcare (sex, vârstă pe clase standard, cetățenie, loc, dizabilitate), media pe 6 statistici a
     cotei de defalcări publicate dintre cele aplicabile (cetățenia nu se aplică apatrizilor; nici protecției temporare
     acordate doar ucrainenilor). Orice format: formatul e penalizat doar în D2.
  D5 = 6 elemente (licența a trecut în D2), notate pe existență ȘI corectitudine: 1 există și e corect, 0,5 parțial,
     0 lipsește sau e greșit (de exemplu un titlu care descrie totalul, dar fișierul are doar o subpopulație).
  D6 = nucleul comparabil între țări: pentru S1, S2 și S5, totalul național anual pe 2024 și 2025 față de Eurostat,
     doar unde conceptul e același. Perechile cu concept diferit (apatrizi la recensământ vs UNHCR, cumulat vs stoc)
     trec în auditul național extins (raportat, nu notat), pentru că problema lor e deja notată în D5.
  D7 = 5 elemente, fără „institutul de statistică publică” (neutru instituțional).
  Scorul = media celor 3 indicatori (I1 = D1, D7 · I2 = D2, D5, D6 · I3 = D3, D4). Ponderile nu mai depind de câte
     componente are un indicator.

  Necunoscut ≠ 0: un element nemăsurat primește 0,5 (mijlocul intervalului), nu media celor măsurate, ca să rămână
  monoton; limitele (necunoscut = 0 și = 1) sunt raportate mereu, iar fiecare necunoscut e trecut pe lista de verificat.

Codurile v2 pe statistică vin din fișierele arhivate. Pentru România le-am extras cu asistență AI din fișiere pe care echipa
le-a codat deja la nivel de țară; pentru Bulgaria și Polonia sunt preliminare (asistate de AI). Toate trebuie verificate de
un om (laboratorul, sarcinile E și P). Rulare: python metodologie_v2.py [radacina_repo]"""
import json
import math
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")
A = os.path.join(ROOT, "data", "team4", "analysis")
S = ["S1", "S2", "S3", "S4", "S5", "S6"]
DIMS = ["sex", "age", "cit", "loc", "dis"]
META6 = ["pop", "concept", "period", "producer", "date", "method"]
FIND5 = ["link", "portal", "calendar", "stable_site", "stable_portal"]
TRI = {"yes": 1, "protected": 1, "partial": .5, "no": 0}
U = None  # necunoscut
LEG = {"S1": "lunar", "S2": "trimestrial", "S3": "lunar", "S4": "anual", "S5": "lunar", "S6": "anual", "S7": "anual"}  # S7 (persoane strămutate intern): anual, ca raportarea IDMC/UNHCR


# v2.2: pragul de întârziere depinde de periodicitatea cerută (1, 2, 3 perioade de referință, convenție):
# lunar 30/60/90 de zile (pragurile v1), trimestrial 45/90/135, anual 90/180/270. Un prag unic de 30 de zile nu e potrivit pentru date anuale.
PRAG = {"lunar": 30, "trimestrial": 45, "anual": 90}


def lag_score(d, D=30):
    return 1 if d <= D else 2 / 3 if d <= 2 * D else 1 / 3 if d <= 3 * D else 0


def tim(lag, reg, D=30):
    """timeliness = 0,5 × scorul întârzierii + 0,5 × regularitate; None dacă una lipsește; nicio publicare în fereastră = 0."""
    if lag is None and reg == 0:
        return 0.0
    if lag is None or reg is None:
        return None
    return .5 * lag_score(lag, D) + .5 * reg


def refresh_t(T):
    """Recalculează actualitatea din întârziere și regularitate, cu pragul periodicității fiecărei statistici."""
    for k, c in T["statistici"].items():
        for rel in (c, c.get("full")):
            if rel and rel.get("p", 1) and ("lag" in rel or "reg" in rel):
                rel["t"] = tim(rel.get("lag"), rel.get("reg"), PRAG[LEG[k]])


def pts(nat, ref):
    d = abs((nat - ref) / ref * 100)
    return 1 if d <= 2 else .5 if d <= 5 else 0


# ------------------------------------------------------------------ codurile v2
# p = publicat național; f = format structurat; lic = licență deschisă declarată; t = actualitate; d4 = defalcări
# sursa = de unde vine codul; status = cine trebuie să-l verifice
RO = {
    "statistici": {
        "S1": {"p": 1, "f": 1, "lic": 1, "lag": 14, "reg": 1.0, "t": tim(14, 1.0), "d4": {"sex": "yes", "age": "partial", "cit": "no", "loc": "no", "dis": "no"},
               "cov": round(1122 / 2915, 3),  # foaia CA acoperă 1.122 din 2.915 cereri (Eurostat), nov. 2024–oct. 2026 (results.json, series_asylum)
               "full": {"f": 0, "lic": 0, "lag": 20, "reg": 0, "d4": {"sex": "no", "age": "no", "cit": "no", "loc": "no", "dis": "no"},
                        "sursa": "comunicatul IGI din 20.01.2026: 1.200 de cereri în 2025 (total, fără serie lunară, fără defalcări; site „Copyright”)"},
               "sursa": "data.gov.ro, foaia CA (CC-BY-4.0 în catalogul CKAN); întârziere mediană 14 zile, 24/24 luni; acoperă doar 38,5% din cereri; analiza IGI 2025 nu dă cererile pe cetățenii"},
        "S2": {"p": 1, "f": 0, "lic": 0, "lag": 105, "reg": 1 / 8, "t": tim(105, 1 / 8), "d4": {"sex": "no", "age": "no", "cit": "no", "loc": "no", "dis": "no"},
               "sursa": "doar Evaluarea IGI 2024 (PDF creat pe 15.04.2025, ≈105 zile după anul de referință; 1 publicare din 8 trimestre așteptate); decizii doar pe tip; site „Copyright © DGCTI”, fără licență deschisă"},
        "S3": {"p": 0}, "S4": {"p": 0},
        "S5": {"p": 1, "f": 1, "lic": 1, "lag": 14, "reg": 1.0, "t": tim(14, 1.0), "d4": {"sex": "yes", "age": "partial", "cit": "n/a", "loc": "no", "dis": "no"},
               "cov": 0.0,  # foaia PT numără permisele emise în lună (flux), nu stocul: nu acoperă statistica S5 (stoc)
               "full": {"f": 0, "lic": 0, "lag": 105, "reg": 1 / 24, "d4": {"sex": "no", "age": "no", "cit": "n/a", "loc": "no", "dis": "no"},
                        "sursa": "stocul apare doar în Evaluarea IGI 2024 (162.147, PDF din 15.04.2025); analiza 2025 (21.05.2026) dă doar cumulul 201.890"},
               "sursa": "data.gov.ro, foaia PT (CC-BY-4.0): permise emise lunar, nu stocul; cetățenia nu se aplică"},
        "S6": {"p": 1, "f": 1, "lic": U, "lag": None, "reg": 0, "t": 0.0, "d4": {"sex": "yes", "age": "no", "cit": "n/a", "loc": "yes", "dis": "no"},
               "sursa": "recensământul 2021, tabelul 1.18 (pe sexe și județe); nicio publicare națională în fereastră (Eurostat primește anual cifra de la INS); licența site-ului INS neverificată"},
    },
    "meta": {"pop": "no", "concept": "partial", "period": "yes", "producer": "yes", "date": "yes", "method": "no"},
    "meta_corectitudine": "pop testat și greșit (H1: foaia CA are doar ucraineni, titlul nu spune); concept parțial (H2: „cumulat” prezentat ca beneficiari); celelalte elemente nu au un test de corectitudine",
    "d6_nucleu": [("S1", 2024, 2467, 2400, "C03"), ("S1", 2025, 1200, 1185, "C04"), ("S2", 2024, 724, 745, "Evaluarea IGI 2024: 724 soluționate pozitiv vs Eurostat 745"),
                  ("S5", 2024, 162147, 179735, "C09")],
    "d6_lipsa": [("S2", 2025, "nepublicat"), ("S5", 2025, "necomparabil")],
    "d6_exclus": ["S2 2025: nepublicat național (0 în D6, ca la celelalte componente)", "S5 2025: cumulat vs stoc, concept diferit (C10; 0 în D6)",
                  "S6: recensământ vs UNHCR și vs INS→Eurostat, concepte diferite (C12, C13)"],
    "find": {"link": "no", "portal": "yes", "calendar": "no", "stable_site": "partial", "stable_portal": "yes"},
    "status": "coduri v2 pe statistică extrase cu asistență AI din fișierele arhivate; de verificat de doi oameni (sarcina E)",
}
BG = {
    "statistici": {
        "S1": {"p": 1, "f": 1, "lic": 0, "lag": 12, "reg": 22 / 24, "t": tim(12, 22 / 24), "d4": {"sex": "yes", "age": "yes", "cit": "yes", "loc": "no", "dis": "no"},
               "sursa": "ДАБ, XLSX lunar; fără licență pe pagină sau în fișiere; clase de vârstă Eurostat"},
        "S2": {"p": 1, "f": 1, "lic": 0, "lag": 12, "reg": 1.0, "t": tim(12, 1.0), "d4": {"sex": "yes", "age": "yes", "cit": "yes", "loc": "no", "dis": "no"},
               "sursa": "ДАБ, XLSX lunar cu decizii pe tip, cetățenie, sex, vârstă; toate trimestrele acoperite"},
        "S3": {"p": 0}, "S4": {"p": 0}, "S5": {"p": 0},
        "S6": {"p": 1, "f": 0, "lic": 0, "lag": None, "reg": 0, "t": 0.0, "d4": {"sex": "no", "age": "no", "cit": "n/a", "loc": "no", "dis": "no"},
               "sursa": "NSI, recensământul 2021, doar text PDF (539)"},
    },
    "meta": {"pop": "partial", "concept": "partial", "period": "yes", "producer": "yes", "date": "no", "method": "no"},
    "meta_corectitudine": "netestat",
    "d6_nucleu": [("S1", 2024, 12250, 12260, ""), ("S1", 2025, 3895, 3895, ""), ("S2", 2024, 8091, 8220, ""), ("S2", 2025, 4662, 4655, ""), ("S5", 2025, 20418, 20385, "înregistrări, același concept ca migr_asytpfm")],
    "d6_lipsa": [("S5", 2024, "neverificat")],
    "d6_exclus": ["S6: recensământ vs UNHCR, concepte diferite", "S5 2024: neverificat de noi (necunoscut, cu limite)"],
    "find": {"link": "yes", "portal": "no", "calendar": "no", "stable_site": "yes", "stable_portal": "partial"},
    "status": "preliminar, asistat de AI; de verificat de doi oameni (sarcina P)",
}
PL = {
    "statistici": {
        "S1": {"p": 1, "f": 1, "lic": 1, "lag": 21.5, "reg": 17 / 24, "t": tim(21.5, 17 / 24), "d4": {"sex": "yes", "age": "no", "cit": "yes", "loc": "no", "dis": "no"},
               "sursa": "UdSC XLSX anual și lunar; pe dane.gov.pl un set (Poliția de Frontieră) cu CC0; tabelele de azil fără clase de vârstă"},
        "S2": {"p": 1, "f": 1, "lic": 0, "lag": 21.5, "reg": 7 / 8, "t": tim(21.5, 7 / 8), "d4": {"sex": "yes", "age": "no", "cit": "yes", "loc": "no", "dis": "no"},
               "sursa": "UdSC XLSX pe gov.pl, fără licență declarată (CC0 doar pe dane.gov.pl); 7 din 8 trimestre"},
        "S3": {"p": 0},
        "S4": {"p": 1, "f": 1, "lic": 0, "t": U, "d4": {"sex": "no", "age": "no", "cit": "yes", "loc": "no", "dis": "no"},
               "sursa": "UdSC, stocul documentelor valabile la 01.01.2026, pe cetățenie; actualitatea nemăsurată"},
        "S5": {"p": 1, "f": 1, "lic": 1, "t": U, "d4": {"sex": "yes", "age": "yes", "cit": "n/a", "loc": "yes", "dis": "no"},
               "sursa": "dane.gov.pl, lunar, pe powiat, sex și an de naștere, CC0; actualitatea nemăsurată"},
        "S6": {"p": 1, "f": 1, "lic": U, "lag": None, "reg": 0, "t": 0.0, "d4": {"sex": "yes", "age": "yes", "cit": "n/a", "loc": "yes", "dis": "no"},
               "sursa": "GUS, recensământul 2021, XLSX (sex, vârstă, voievodat); licența neverificată"},
    },
    "meta": {"pop": "yes", "concept": "partial", "period": "yes", "producer": "yes", "date": "yes", "method": "partial"},
    "meta_corectitudine": "netestat",
    "d6_nucleu": [("S1", 2024, 17053, 16910, ""), ("S1", 2025, 13232, 13230, ""), ("S2", 2024, 8553, 8580, ""), ("S2", 2025, 7587, 7590, ""), ("S5", 2025, 969248, 969250, "stoc la 01.01.2026")],
    "d6_lipsa": [("S5", 2024, "neverificat")],
    "d6_exclus": ["S1 2025 pe harta migracje.gov.pl: cereri vs persoane, nedocumentat (notat în D5)", "S6: recensământ vs UNHCR, concepte diferite", "S5 2024: neverificat de noi (necunoscut, cu limite)"],
    "find": {"link": "yes", "portal": "partial", "calendar": "partial", "stable_site": "yes", "stable_portal": "yes"},
    "status": "preliminar, asistat de AI; de verificat de doi oameni (sarcina P)",
}
TARI = {"RO": RO, "BG": BG, "PL": PL}


def d4_stat(c):
    app = [k for k in DIMS if c["d4"][k] != "n/a"]
    return sum(TRI[c["d4"][k]] for k in app) / len(app)


def d6(T, fill="medie"):
    """D6 pe 6 locuri fixe (S1, S2, S5 × 2024, 2025), ca celelalte componente: o țară cu puține verificări nu e avantajată.
    verificat → puncte · nepublicat național sau concept necomparabil → 0 · neverificat de noi → necunoscut (media celor verificate, sau limita)."""
    seen, uniq, miss = set(), [], []
    for x in T["d6_nucleu"]:  # un loc (statistică, an) se numără o singură dată
        if (x[0], x[1]) not in seen:
            seen.add((x[0], x[1])); uniq.append(x)
    for x in T.get("d6_lipsa", []):
        if (x[0], x[1]) not in seen:
            seen.add((x[0], x[1])); miss.append(x)
    done = [pts(n, r) for _, _, n, r, _ in uniq]
    unk = sum(1 for x in miss if x[2] == "neverificat")
    assert len(done) + len(miss) == 6, len(done) + len(miss)
    f = .5 if fill == "medie" else fill  # neverificat de noi = 0,5, cu limitele 0 și 1
    return 100 * (sum(done) + unk * f) / 6


def comp(T, fill="medie", conditional=False, core6=False):
    """fill: 'medie' (media elementelor măsurate de același tip), 0 sau 1 (limite)."""
    refresh_t(T)
    st = T["statistici"]
    # S7 (IDP) intră doar unde se aplică (țara are persoane strămutate intern); atunci numitorul e 7. core6=True dă scorul pe nucleul comun de 6, pentru comparații.
    SS = S + (["S7"] if (not core6 and st.get("S7", {}).get("aplicabil")) else [])
    N = len(SS)
    pub = [k for k in SS if st[k].get("p")]
    u = .5 if fill == "medie" else fill  # necunoscut = 0,5 (mijlocul intervalului), nu media: media strică monotonia

    def val(rel, field):
        return rel[field] if rel.get(field) is not None else u

    def credit(k, q):
        """v2.2: o proprietate se creditează pe publicarea care o are, înmulțită cu cât din populația statisticii acoperă acea publicare."""
        c = st[k]; best = c.get("cov", 1) * q(c)
        return max(best, q(c["full"])) if c.get("full") else best

    den = len(pub) if conditional else N
    v = {"D1": 100 * sum(max(st[k].get("cov", 1), 1 if st[k].get("full") else 0) for k in pub) / N,
         "D2": 100 * sum(credit(k, lambda r: (r["f"] + val(r, "lic")) / 2) for k in pub) / den,
         "D3": 100 * sum(credit(k, lambda r: val(r, "t")) for k in pub) / den,
         "D4": 100 * sum(credit(k, d4_stat) for k in pub) / den,
         "D5": 100 * sum(TRI[T["meta"][k]] for k in META6) / 6,
         "D6": d6(T, fill),
         "D7": 100 * sum(TRI[T["find"][k]] for k in FIND5) / 5}
    v = {k: rh(x) for k, x in v.items()}
    ind = {"I1": rh((v["D1"] + v["D7"]) / 2), "I2": rh((v["D2"] + v["D5"] + v["D6"]) / 3), "I3": rh((v["D3"] + v["D4"]) / 2)}
    return {"componente": v, "indicatori": ind, "scor": rh(sum(ind.values()) / 3)}


def rh(x):
    """Rotunjire la o zecimală, jumătatea în sus, ca Math.round din team4-engine-v2.js (Python round() rotunjește la par)."""
    return math.floor(x * 10 + .5 + 1e-9) / 10


BASE = {"RO": 49.8, "BG": 53.4, "PL": 76.5}
out = {"versiune": "v2.2 · 01.12.2026 (acoperirea publicării; praguri pe periodicitate)", "baseline": "v1 (team4-engine.js): media celor 7 componente, D3 plafonat la D1", "tari": {}}
for c, T in TARI.items():
    r = comp(T)
    r["limite_necunoscute"] = {"necunoscut = 0": comp(T, 0)["scor"], "necunoscut = 1": comp(T, 1)["scor"]}
    r["varianta_conditionata_pe_publicate"] = comp(T, conditional=True)["scor"]
    r["baseline_v1"] = BASE[c]
    r["necunoscute"] = [f"{k} {f}" for k in S for f in ("lic", "t") if T["statistici"][k].get("p") and T["statistici"][k].get(f) is None]
    r["d4_matrice"] = {k: round(100 * d4_stat(T["statistici"][k]), 1) for k in S if T["statistici"][k].get("p")}
    r["d6_nucleu"] = [{"statistica": s, "an": y, "national": n, "eurostat": rf, "puncte": pts(n, rf), "nota": note} for s, y, n, rf, note in T["d6_nucleu"]]
    r["d6_exclus_in_auditul_extins"] = T["d6_exclus"]
    r["status_coduri"] = T["status"]
    out["tari"][c] = r

# --- monotonie: fiecare statistică publicată în plus nu scade scorul (numitorul 6) vs varianta condiționată
def add_bare(T, k):
    T2 = json.loads(json.dumps(T))
    T2["statistici"][k] = {"p": 1, "f": 0, "lic": 0, "lag": None, "reg": 0, "t": 0.0, "d4": {d: "no" for d in DIMS}}
    return T2


mono = {}
for c, T in TARI.items():
    miss = [k for k in S if not T["statistici"][k].get("p")]
    if miss:
        k = miss[0]
        mono[c] = {"statistica_adaugata_minim": k, "v2_numitor_6": [out["tari"][c]["scor"], comp(add_bare(T, k))["scor"]],
                   "conditionat": [out["tari"][c]["varianta_conditionata_pe_publicate"], comp(add_bare(T, k), conditional=True)["scor"]]}
out["test_monotonie"] = {"descriere": "o statistică nouă publicată doar în PDF, fără licență, defalcări sau actualitate", "tari": mono}

# --- intervențiile pentru România sub v2 (aceleași 14 propuneri, aplicate pe codurile v2)
def fx(T, f):
    T = json.loads(json.dumps(T)); st = T["statistici"]
    full = lambda d4: {"p": 1, "f": 1, "lic": 1, "t": 1.0, "d4": d4}  # noqa: E731
    if f == 1: T["meta"]["pop"] = "yes"; T["meta"]["concept"] = "yes"
    if f == 2: st["S1"]["d4"].update(cit="yes", age="yes"); st["S1"]["cov"] = 1.0
    if f == 3: st["S4"] = full({d: "no" for d in DIMS})
    if f == 4: st["S3"] = full({d: "no" for d in DIMS})  # noqa: E701
    if f == 5:
        if "cov" in st["S5"]: st["S5"]["cov"] = 1.0  # stocul publicat ca date deschise, declarat stoc
        T["d6_nucleu"] = [x if x[0] != "S5" else (x[0], x[1], x[3], x[3], "reconciliat") for x in T["d6_nucleu"]]
        if any(x[0] == "S5" and x[2] == "necomparabil" for x in T.get("d6_lipsa", [])):  # stocul declarat corect devine comparabil
            T["d6_lipsa"] = [x for x in T["d6_lipsa"] if not (x[0] == "S5" and x[2] == "necomparabil")]
            T["d6_nucleu"] = T["d6_nucleu"] + [("S5", 2025, 1, 1, "reconciliat")]
    if f == 6: T["find"]["link"] = "yes"
    if f == 7: T["find"]["calendar"] = "yes"
    if f == 8: T["meta"]["method"] = "yes"
    if f == 9:
        for k in ("S1", "S2", "S3", "S4", "S5"):
            if st[k].get("p"): st[k]["d4"]["loc"] = "yes"
    if f == 10: st["S6"].update(lic=1, t=1.0, lag=0, reg=1.0)
    if f == 11: T["find"]["stable_site"] = "yes"
    if f == 12:
        for k in S:
            if st[k].get("p"): st[k]["d4"]["dis"] = "yes"
    if f == 13:
        st["S2"].update(f=1, lic=1, t=1.0, lag=0, reg=1.0); st["S2"]["d4"]["cit"] = "yes"
        T["d6_lipsa"] = [(a_, y, "neverificat") if (a_ == "S2" and r_ == "nepublicat") else (a_, y, r_) for a_, y, r_ in T.get("d6_lipsa", [])]  # publicat, dar încă nu comparat
    if f == 14: T["d6_nucleu"] = [x if x[0] != "S1" else (x[0], x[1], x[3], x[3], "reconciliat") for x in T["d6_nucleu"]]
    # 15–18: golurile rămase după primele 14; Eurostat are S2, S3, S5 pe cetățenie, sex și vârstă, dar S4 (migr_resvalid) fără sex și vârstă
    if f == 15:
        for k in ("S1", "S2", "S3", "S4", "S5"):
            if st[k].get("p"): st[k]["d4"]["sex"] = "yes"; st[k]["d4"]["age"] = "yes"
    if f == 16:
        for k in ("S3", "S4"):
            if st[k].get("p") and st[k]["d4"]["cit"] != "n/a": st[k]["d4"]["cit"] = "yes"
    if f == 17 and st["S6"].get("p"): st["S6"]["d4"]["age"] = "yes"
    if f == 18:
        T["d6_nucleu"] = [x if x[0] != "S2" else (x[0], x[1], x[3], x[3], "reconciliat") for x in T["d6_nucleu"]]
        if any(x[0] == "S2" and x[2] == "neverificat" for x in T.get("d6_lipsa", [])):
            T["d6_lipsa"] = [x for x in T["d6_lipsa"] if not (x[0] == "S2" and x[2] == "neverificat")]
            T["d6_nucleu"] = T["d6_nucleu"] + [("S2", 2025, 1, 1, "reconciliat")]
    return T


cur, path = RO, []
for f in range(1, 19):
    cur = fx(cur, f)
    path.append(comp(cur)["scor"])
out["interventii_RO_v2"] = {"scor_dupa_fiecare_cumulat": path, "nota": "aceeași ordine ca în v1 pentru 1–14; 15–18 (adăugate pe 01.12.2026) acoperă golurile rămase (în mare parte date deja trimise la Eurostat; S4 pe sex și vârstă ar fi o tabulare nouă). 3, 4, 9, 12, 13, 15–17 se aplică pe codurile v2 pe statistică. Statisticile publicate prin intervenții primesc licență deschisă, actualitate și format structurat, dar doar defalcările pe care le numește propunerea."}

# --- starea fiecărei statistici (taxonomia din auditul final). Starea decide numitorul și tratamentul, nu doar 0/1.
#     neaplicabil → iese din numitor · publicat / publicat_partial / suprimat_justificat → contează ca publicat
#     (suprimarea după o regulă documentată nu e penalizată) · produs_nepublicat și neprodus → 0 (eșec de diseminare;
#     raportate separat, fiindcă primul e o problemă de diseminare, al doilea și una de producție) · nepublicat_productie_neverificata → 0,
#     cu nota că nu știm dacă există date · temporar_inaccesibil → reîncercare după ≥ 24 h; dacă persistă, nedisponibil pentru utilizator
#     · dovezi_insuficiente → necunoscut, cu limite.
STARE = {
    "RO": {"S1": "publicat", "S2": "publicat", "S3": "produs_nepublicat", "S4": "produs_nepublicat", "S5": "publicat", "S6": "publicat"},
    "BG": {"S1": "publicat", "S2": "publicat", "S3": "produs_nepublicat", "S4": "nepublicat_productie_neverificata", "S5": "nepublicat_productie_neverificata", "S6": "publicat"},
    "PL": {"S1": "publicat", "S2": "publicat", "S3": "produs_nepublicat", "S4": "publicat", "S5": "publicat", "S6": "publicat"},
}
DOVADA_PRODUS = {"RO": "Eurostat are S3 (migr_asypenctzm) și S4 (migr_resvalid) pentru România (fișa de codare, nivel 3)",
                 "BG": "Eurostat are S3 (migr_asypenctzm: 905 în sept. 2026); pentru S4 și S5 (stoc) nu am verificat",
                 "PL": "Eurostat are S3 (migr_asypenctzm: 10.640 în aug. 2026)"}
# acoperirea publicării structurate (diagnostic; în scor, o subpopulație nedeclarată e notată o singură dată, în D5)
ACOP_STRUCT = {"RO": {"S1": .5, "S2": 0, "S5": .5, "S6": 1}, "BG": {"S1": 1, "S2": 1, "S6": 0}, "PL": {"S1": 1, "S2": 1, "S4": 1, "S5": 1, "S6": 1}}
# D2 pe elemente, testat pe fișierele românești arhivate (pandas.read_excel): 156 de fișiere XLSX separate, câte unul pe lună sau săptămână;
# foile CA și PT au două tabele alăturate (coloane duplicate), deci nu se citesc direct ca un singur tabel; tabelul 1.18 are titlu
# și rânduri goale deasupra antetului; în catalogul CKAN formatul apare scris în trei feluri (XLSX, .XLSX, XLSX.).
D2_ELEM_RO = {"citibil_de_masina": "3 din 6 statistici (S1, S5, S6)", "licenta_deschisa": "2 din 3 verificate (S1, S5; S6 neverificat)",
              "descarcare_integrala": "1 din 3 (doar recensământul; seria IGI cere 156 de descărcări separate)",
              "parsare_fara_interventie": "0 din 3 (tabele alăturate în aceeași foaie; titlu și rânduri goale peste antet)",
              "format_declarat_consecvent": "nu (XLSX, .XLSX, XLSX. în catalog)"}
diag = {}
for c in TARI:
    st, stare = TARI[c]["statistici"], STARE[c]
    produse = [k for k in S if stare[k] in ("publicat", "publicat_partial", "suprimat_justificat", "produs_nepublicat")]
    publicate = [k for k in S if st[k].get("p")]
    assert all(stare[k] in ("publicat", "publicat_partial", "suprimat_justificat") for k in publicate)
    diag[c] = {"stare": stare, "dovada_productie": DOVADA_PRODUS[c],
               "D1_disponibilitate": round(100 * len(publicate) / 6, 1),
               "D1_conditionat_de_productie": round(100 * len(publicate) / len(produse), 1) if produse else None,
               "statistici_produse_nepublicate": [k for k in S if stare[k] == "produs_nepublicat"],
               "acoperire_structurata_completa": round(100 * sum(ACOP_STRUCT[c].values()) / 6, 1)}
diag["RO"]["D2_pe_elemente"] = D2_ELEM_RO
out["diagnostice_v2"] = {"tari": diag, "citire": "Diagnosticele nu intră în scor, ca să nu numărăm de două ori același defect. Ele separă: publicat vs produs-dar-nepublicat (D1 condiționat de producție), acoperirea completă a publicării structurate (unde contează foaia doar cu ucraineni) și elementele tehnice ale lui D2."}
for c, x in diag.items():
    print(c, "D1", x["D1_disponibilitate"], "| D1|producție", x["D1_conditionat_de_productie"], "| acoperire structurată completă", x["acoperire_structurata_completa"], "| produse nepublicate", x["statistici_produse_nepublicate"])

# --- incertitudine metodologică (aceeași procedură ca v1): ponderi Dirichlet(1) pe cei 3 indicatori, praguri de întârziere
#     și de coerență ±5, fiecare cod „partial” între 0,25 și 0,75, necunoscutele între 0 și 1. 20.000 de simulări, sămânța 2026.
import random  # noqa: E402

rng = random.Random(2026)


def mc_once(T):
    global lag_score, pts
    a, b = rng.uniform(-5, 5), rng.uniform(-1, 1)
    old_lag, old_pts = lag_score, pts
    lag_score = lambda d, D=30: 1 if d <= D + a else 2 / 3 if d <= 2 * D + a else 1 / 3 if d <= 3 * D + a else 0  # noqa: E731
    pts = lambda n, r: (lambda d: 1 if d <= 2 + b * .5 else .5 if d <= 5 + b else 0)(abs((n - r) / r * 100))  # noqa: E731
    TRI["partial"] = rng.uniform(.25, .75)
    T2 = json.loads(json.dumps(T))
    for k, c in T2["statistici"].items():
        if c.get("p"):
            for f in ("lic", "t"):
                if c.get(f) is None:
                    c[f] = rng.random()
    r = comp(T2)
    lag_score, pts, TRI["partial"] = old_lag, old_pts, .5
    g = [rng.gammavariate(1, 1) for _ in range(3)]
    w = [x / sum(g) for x in g]
    return sum(wi * r["indicatori"][k] for wi, k in zip(w, ("I1", "I2", "I3")))


for c, T in TARI.items():
    xs = sorted(mc_once(T) for _ in range(20000))
    out["tari"][c]["monte_carlo_90"] = [round(xs[int(.05 * len(xs))], 1), round(xs[int(.95 * len(xs))], 1)]
    out["tari"][c]["P_peste_50"] = round(sum(x >= 50 for x in xs) / len(xs), 2)
    print(c, "MC 90%", out["tari"][c]["monte_carlo_90"], "P(≥50)", out["tari"][c]["P_peste_50"])

# --- analiza globală a sensibilității (Sobol, estimatorii Saltelli 2010 și Jansen), pe 7 surse de incertitudine metodologică:
#     ponderile indicatorilor, pragurile de întârziere, toleranța D6, valoarea codului „parțial”, valorile necunoscute,
#     selecția statisticilor (fără una din cele 6) și selecția verificărilor D6 (fără unul din cele 6 locuri).
#     Incertitudinea statistică (eroarea de codare) nu e aici: o măsoară validarea umană (sarcinile E, P, V).
import numpy as np  # noqa: E402

FACT = ["ponderi", "prag_intarziere", "toleranta_D6", "cod_partial", "necunoscute", "selectia_statisticilor", "selectia_verificarilor_D6"]


def model(T, x):
    global lag_score, pts
    w3, x = x[:3], x[2:]  # x[0..2] = ponderile (grup), apoi x[1..6] = ceilalți 6 factori
    a, b = (x[1] - .5) * 10, (x[2] - .5) * 2
    o_lag, o_pts = lag_score, pts
    lag_score = lambda d, D=30: 1 if d <= D + a else 2 / 3 if d <= 2 * D + a else 1 / 3 if d <= 3 * D + a else 0  # noqa: E731
    pts = lambda n, r: (lambda d: 1 if d <= 2 + b * .5 else .5 if d <= 5 + b else 0)(abs((n - r) / r * 100))  # noqa: E731
    TRI["partial"] = .25 + .5 * x[3]
    T2 = json.loads(json.dumps(T))
    for c in T2["statistici"].values():
        if c.get("p"):
            for f in ("lic", "t"):
                if c.get(f) is None:
                    c[f] = x[4]
    drop = int(x[5] * 7)
    if 1 <= drop <= 6:  # fără o statistică: numitorul devine 5
        k = S[drop - 1]; T2["statistici"][k] = {"p": 0, "_exclus": True}
    dslot = int(x[6] * 7)
    slots = [(s_, y) for s_ in ("S1", "S2", "S5") for y in (2024, 2025)]
    r = comp(T2, fill=x[4])
    v = dict(r["componente"])
    if 1 <= drop <= 6:  # rescalăm D1–D4 la 5 statistici
        for kk in ("D1", "D2", "D3", "D4"):
            v[kk] = v[kk] * 6 / 5
    if 1 <= dslot <= 6:
        sl = slots[dslot - 1]
        done = {(z[0], z[1]): pts(z[2], z[3]) for z in T2["d6_nucleu"]}
        lip = {(z[0], z[1]): z[2] for z in T2.get("d6_lipsa", [])}
        tot = sum(done.get(q, (x[4] if lip.get(q) == "neverificat" else 0)) for q in slots if q != sl)
        v["D6"] = 100 * tot / 5
    lag_score, pts, TRI["partial"] = o_lag, o_pts, .5
    ind = [(v["D1"] + v["D7"]) / 2, (v["D2"] + v["D5"] + v["D6"]) / 3, (v["D3"] + v["D4"]) / 2]
    g = -np.log(np.clip(w3, 1e-12, 1))  # Dirichlet(1) exact, din trei uniforme (grupul „ponderi”)
    w = g / g.sum()
    return float(np.dot(w, ind))


GRUP = {"ponderi": [0, 1, 2], "prag_intarziere": [3], "toleranta_D6": [4], "cod_partial": [5], "necunoscute": [6], "selectia_statisticilor": [7], "selectia_verificarilor_D6": [8]}


def sobol(T, N=4096, seed=2026):
    rs = np.random.default_rng(seed)
    A_, B_ = rs.random((N, 9)), rs.random((N, 9))
    fA = np.array([model(T, r) for r in A_]); fB = np.array([model(T, r) for r in B_])
    var = np.var(np.concatenate([fA, fB]))
    S1, ST = {}, {}
    for name, cols in GRUP.items():
        AB = A_.copy(); AB[:, cols] = B_[:, cols]
        fAB = np.array([model(T, r) for r in AB])
        S1[name] = round(float(np.mean(fB * (fAB - fA)) / var), 3)          # Saltelli 2010
        ST[name] = round(float(.5 * np.mean((fA - fAB) ** 2) / var), 3)     # Jansen 1999
    return {"N": N, "varianta": round(float(var), 2), "S1_prim_ordin": S1, "ST_total": ST, "interactiuni": round(1 - sum(S1.values()), 3)}


sens = {c: sobol(T) for c, T in TARI.items()}
for c, x in sens.items():
    print(c, "Sobol ST:", x["ST_total"], "| S1:", x["S1_prim_ordin"], "| interacțiuni", x["interactiuni"])

# --- compensabilitate: cât poate o disponibilitate bună să acopere metadate sau coerență slabe
def mpi(ind):  # Mazziotta–Pareto Index (penalizare pentru profil neuniform; folosit de Istat)
    m = np.mean(ind); sd = np.std(ind)
    return round(float(m - sd * (sd / m)) if m else 0, 1)


agg = {}
for c, r in out["tari"].items():
    ind = list(r["indicatori"].values())
    agg[c] = {"medie_3 (principal)": r["scor"], "geometrica_3": round(float(np.exp(np.mean(np.log(np.maximum(ind, 1e-9))))), 1),
              "Mazziotta_Pareto": mpi(ind), "minimul": min(ind), "profil": r["indicatori"]}
order = {k: sorted(agg, key=lambda c, k=k: -agg[c][k]) for k in ("medie_3 (principal)", "geometrica_3", "Mazziotta_Pareto", "minimul")}
out["sensibilitate_globala"] = {"metoda": "Sobol (Saltelli 2010 pentru S1, Jansen 1999 pentru ST), N = 4096 pe matrice, 7 factori (ponderile ca grup de 3, Dirichlet(1)), sămânța 2026",
                                "tari": sens, "agregari_cu_compensare_limitata": agg, "ordinea": order,
                                "citire": "ST arată cât din variația scorului vine din fiecare sursă, inclusiv interacțiunile. Diferența dintre suma S1 și 1 măsoară interacțiunile."}
print("agregări:", {c: {k: v for k, v in x.items() if k != "profil"} for c, x in agg.items()}, "| ordinea:", order)

# --- D6 descompus: coerența numerică, comparabilitatea semantică și acoperirea verificărilor, raportate separat
d6dec = {}
for c, T in TARI.items():
    lip = {(x[0], x[1]): x[2] for x in T.get("d6_lipsa", [])}
    done = [pts(x[2], x[3]) for x in T["d6_nucleu"]]
    nepub = sum(1 for v in lip.values() if v == "nepublicat"); necomp = sum(1 for v in lip.values() if v == "necomparabil")
    nev = sum(1 for v in lip.values() if v == "neverificat")
    d6dec[c] = {"locuri": 6, "publicate_national": 6 - nepub, "comparabile_semantic": 6 - nepub - necomp, "verificate_de_noi": len(done),
                "coerenta_numerica_pe_cele_verificate": round(100 * sum(done) / len(done), 1) if done else None,
                "necunoscute_neverificate": nev, "D6": out["tari"][c]["componente"]["D6"]}
out["D6_descompus"] = {"tari": d6dec, "citire": ("D6 = Σ puncte / 6. Un loc nepublicat național primește 0 din aceeași regulă ierarhică ca D1–D4 "
                       "(proprietatea nu există fără publicare), nu dintr-o a doua penalizare a aceluiași defect. Un loc necomparabil semantic "
                       "(ex. cumul în loc de stoc) înseamnă că statistica cerută, cu acel concept, nu e publicată pentru acel an: tot regula ierarhică. "
                       "Eticheta greșită a conceptului e alt defect și e notată o singură dată, în D5.")}
print("D6 descompus:", d6dec)


# --- diferențele dintre țări, pe aceleași scenarii metodologice (aceleași ponderi, praguri, cod parțial), nu prin suprapunerea intervalelor
def eval_params(T, prm, rng):
    global lag_score, pts
    a, b, part, w = prm
    o_lag, o_pts = lag_score, pts
    lag_score = lambda d, D=30: 1 if d <= D + a else 2 / 3 if d <= 2 * D + a else 1 / 3 if d <= 3 * D + a else 0  # noqa: E731
    pts = lambda n, r: (lambda d: 1 if d <= 2 + b * .5 else .5 if d <= 5 + b else 0)(abs((n - r) / r * 100))  # noqa: E731
    TRI["partial"] = part
    T2 = json.loads(json.dumps(T))
    for cc in T2["statistici"].values():
        if cc.get("p"):
            for f in ("lic", "t"):
                if cc.get(f) is None:
                    cc[f] = rng.random()  # necunoscutele rămân specifice fiecărei țări
    r = comp(T2)
    lag_score, pts, TRI["partial"] = o_lag, o_pts, .5
    return sum(wi * r["indicatori"][k] for wi, k in zip(w, ("I1", "I2", "I3")))


prs = random.Random(20261202)
diffs = {"RO−BG": [], "PL−RO": [], "PL−BG": []}
for _ in range(20000):
    g = [prs.gammavariate(1, 1) for _ in range(3)]
    prm = (prs.uniform(-5, 5), prs.uniform(-1, 1), prs.uniform(.25, .75), [x / sum(g) for x in g])
    sc_ = {c: eval_params(T, prm, prs) for c, T in TARI.items()}
    diffs["RO−BG"].append(sc_["RO"] - sc_["BG"]); diffs["PL−RO"].append(sc_["PL"] - sc_["RO"]); diffs["PL−BG"].append(sc_["PL"] - sc_["BG"])
out["diferente_intre_tari"] = {"metoda": "20.000 de scenarii metodologice comune (ponderi Dirichlet, praguri, cod parțial), aplicate simultan tuturor țărilor; necunoscutele sunt trase separat pe țară",
                               "tari": {k: {"medie": round(float(np.mean(v)), 1), "interval_90": [round(float(np.quantile(v, .05)), 1), round(float(np.quantile(v, .95)), 1)],
                                            "P_diferenta_pozitiva": round(float(np.mean(np.array(v) > 0)), 3)} for k, v in diffs.items()},
                               "nota": "Bulgaria și Polonia au coduri preliminare, asistate de AI; diferențele nu includ incertitudinea de codare (validarea umană)."}
print("diferențe:", out["diferente_intre_tari"]["tari"])

dest = os.path.join(A, "v2")
json.dump(out, open(os.path.join(dest, "rezultate_v2.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
# sursa unică a codurilor, citită și de team4-engine-v2.js (aplicația și pagina de reproducere)
json.dump({"versiune": out["versiune"], "periodicitate_legala": LEG, "tari": TARI}, open(os.path.join(dest, "coduri_v2.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for c, r in out["tari"].items():
    print(c, "v2", r["scor"], r["indicatori"], r["componente"], "| limite", r["limite_necunoscute"], "| condiționat", r["varianta_conditionata_pe_publicate"], "| v1", r["baseline_v1"], "| necunoscute", r["necunoscute"])
print("monotonie:", mono)
print("intervenții RO v2:", path)
