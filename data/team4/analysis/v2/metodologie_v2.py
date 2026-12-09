"""Methodology v2 (final methodological audit, 30.11.2026). The baseline (v1, 49.8) stays unchanged in team4-engine.js
and is reported alongside. v2 changes only what is conceptually wrong or redundant in v1:

  the rule "one defect, one component":
    not published → D1 · format or licence → D2 · lateness or irregularity → D3 · missing breakdowns → D4 ·
    missing or wrong metadata (including an undeclared subpopulation) → D5 · different figures for the same concept → D6 ·
    hard to find or unstable → D7
  the denominator stays the 6 applicable statistics (as in ODIN): an unpublished statistic scores 0 on every dissemination
  property. This nested penalty is intended: it keeps monotonicity (publishing more never lowers the score).
  The conditional variant (denominator = the published statistics, as in the Background paper's illustrative indicator) is reported:
  it removes the nested penalty, but publishing a new statistic can then lower the score.

  D1 unchanged: a statistic is available if a public national release exists for its population (any format).
     Production capacity (data sent to Eurostat but not published) does not count.
  D2 = mean over the 6 statistics of (format + licence) / 2. Format: 1 if a structured release exists (CSV, XLSX, API), 0 otherwise.
     Licence: 1 if the structured or main release declares an open licence, 0 if it declares none.
     Completeness (the subpopulation) no longer counts here: it is a metadata problem (D5).
  D3 = mean over the 6 statistics of (0.5 × lag + 0.5 × regularity). Regularity is measured against the legal Eurostat
     periodicity (Reg. 862/2007, Reg. 2020/851): S1, S3, S5 monthly; S2 quarterly; S4, S6 annual; window Nov 2024–Oct 2026.
     The min(D3, D1) cap disappears: with denominator 6, D3 cannot exceed D1.
  D4 = the statistic × breakdown matrix (sex, age in standard classes, citizenship, location, disability), the mean over the 6
     statistics of the share of applicable breakdowns published (citizenship does not apply to stateless persons, nor to temporary
     protection granted only to Ukrainians). Any format: format is penalised only in D2.
  D5 = 6 elements (the licence moved to D2), scored on presence AND correctness: 1 present and correct, 0.5 partial,
     0 missing or wrong (for example a title that describes the total while the file holds only a subpopulation).
  D6 = the core comparable across countries: for S1, S2 and S5, the national annual total for 2024 and 2025 against Eurostat,
     only where the concept is the same. Pairs with different concepts (stateless persons in the census vs UNHCR, cumulative vs stock)
     go to the extended national audit (reported, not scored), because their problem is already scored in D5.
  D7 = 5 elements, without "the statistics office publishes" (institution-neutral).
  The score = the mean of the 3 indicators (I1 = D1, D7 · I2 = D2, D5, D6 · I3 = D3, D4). The weights no longer depend on how many
     components an indicator has.

  Unknown ≠ 0: an unmeasured element takes 0.5 (the midpoint), not the mean of the measured ones, so that the score stays
  monotone; the bounds (unknown = 0 and = 1) are always reported, and each unknown is put on the list to check.

The v2 per-statistic codes come from the archived files. For Romania we extracted them with AI assistance from files the team
had already coded at country level; for Bulgaria and Poland they are AI-assisted. All were then coded blind by two team members and adjudicated (8 Dec 2026); originally they were to be checked by
a person (the lab, tasks E and P). Since 1 Dec 2026 the coding sheet (CSV) is the authority for the codes (see apply_sheet).
Run: python metodologie_v2.py [repo_root]"""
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


def tv(x, u=.5):
    """A breakdown, metadata or findability code as a number: 'unknown' (human code: necunoscut or temporarily inaccessible)
    takes the unknown value u (0.5, or the bound); Monte Carlo and Sobol may put a drawn number in its place."""
    return x if isinstance(x, (int, float)) else (u if x == "unknown" else TRI[x])


def cov_of(c, u=.5):
    """Share of the statistic's population covered by the structured release: missing = 1; None = unknown (u)."""
    return (u if c["cov"] is None else c["cov"]) if "cov" in c else 1
LEG = {"S1": "lunar", "S2": "trimestrial", "S3": "lunar", "S4": "anual", "S5": "lunar", "S6": "anual", "S7": "anual"}  # S7 (internally displaced persons): annual, like IDMC/UNHCR reporting


# v2.2: the lag threshold depends on the required periodicity (1, 2, 3 reference periods, a convention):
# monthly 30/60/90 days (the v1 thresholds), quarterly 45/90/135, annual 90/180/270. A single 30-day threshold does not suit annual data.
PRAG = {"lunar": 30, "trimestrial": 45, "anual": 90}


def lag_score(d, D=30):
    return 1 if d <= D else 2 / 3 if d <= 2 * D else 1 / 3 if d <= 3 * D else 0


def tim(lag, reg, D=30):
    """timeliness = 0.5 × the lag score + 0.5 × regularity; None if one is missing; no release in the window = 0."""
    if lag is None and reg == 0:
        return 0.0
    if lag is None or reg is None:
        return None
    return .5 * lag_score(lag, D) + .5 * reg


def refresh_t(T):
    """Recomputes timeliness from lag and regularity, with the periodicity threshold of each statistic."""
    for k, c in T["statistici"].items():
        for rel in (c, c.get("full")):
            if rel and rel.get("p", 1) and ("lag" in rel or "reg" in rel):
                rel["t"] = tim(rel.get("lag"), rel.get("reg"), PRAG[LEG[k]])


def pts(nat, ref):
    d = abs((nat - ref) / ref * 100)
    return 1 if d <= 2 else .5 if d <= 5 else 0


# ------------------------------------------------------------------ codurile v2
# p = published nationally; f = structured format; lic = open licence declared; t = timeliness; d4 = breakdowns
# sursa = where the code comes from; status = who has to check it
RO = {
    "statistici": {
        "S1": {"p": 1, "f": 1, "lic": 1, "lag": 14, "reg": 1.0, "t": tim(14, 1.0), "d4": {"sex": "yes", "age": "partial", "cit": "no", "loc": "no", "dis": "no"},
               "cov": round(1122 / 2915, 3),  # sheet CA covers 1,122 of 2,915 applications (Eurostat), Nov 2024–Oct 2026 (results.json, series_asylum)
               "full": {"f": 0, "lic": 0, "lag": 20, "reg": 0, "d4": {"sex": "no", "age": "no", "cit": "no", "loc": "no", "dis": "no"},
                        "sursa": "comunicatele IGI din 20.01.2026 (1.200 de cereri în 2025), 14.09.2026 (935 în ian.–aug. 2026, din care 466 ale ucrainenilor) și 28.10.2026 (1.369 în ian.–sep. 2026): totaluri anuale sau cumulate de la începutul anului, fără serie lunară, fără defalcări; site „Copyright”. Ca la comunicatul din ianuarie, totalurile cumulate nu se numără ca perioade lunare (regularitate 0); întârzierea mediană 20 de zile (20, 14, 28)"},
               "sursa": "data.gov.ro, foaia CA (CC-BY-4.0 în catalogul CKAN); întârziere mediană 14 zile, 24/24 luni; acoperă doar 38,5% din cereri; analiza IGI 2025 nu dă cererile pe cetățenii"},
        "S2": {"p": 1, "f": 0, "lic": 0, "lag": 105, "reg": 1 / 8, "t": tim(105, 1 / 8), "d4": {"sex": "no", "age": "no", "cit": "no", "loc": "no", "dis": "no"},
               "sursa": "doar Evaluarea IGI 2024 (PDF creat pe 15.04.2025, ≈105 zile după anul de referință; 1 publicare din 8 trimestre așteptate); decizii doar pe tip; site „Copyright © DGCTI”, fără licență deschisă"},
        "S3": {"p": 0},
        "S4": {"p": 1, "f": 0, "lic": 0, "lag": 10, "reg": 0.5, "t": tim(10, 0.5), "d4": {"sex": "no", "age": "no", "cit": "no", "loc": "no", "dis": "no"},
               "sursa": "comunicatul IGI din 17.07.2026: 4.634 de beneficiari de protecție internațională cu drept de ședere valabil la 7 iulie 2026 (4.722 la 26 aprilie); text, fără tabel, fără defalcări, site fără licență deschisă; o publicare confirmată în fereastră din două anuale (găsit la verificarea surselor din 03.12.2026)"},
        "S5": {"p": 1, "f": 1, "lic": 1, "lag": 14, "reg": 1.0, "t": tim(14, 1.0), "d4": {"sex": "yes", "age": "partial", "cit": "n/a", "loc": "no", "dis": "no"},
               "cov": 0.0,  # sheet PT counts the permits issued in the month (a flow), not the stock: it does not cover statistic S5 (stock)
               "full": {"f": 0, "lic": 0, "lag": 105, "reg": 1 / 24, "d4": {"sex": "no", "age": "no", "cit": "n/a", "loc": "no", "dis": "no"},
                        "sursa": "stocul apare doar în Evaluarea IGI 2024 (162.147, PDF din 15.04.2025); analiza 2025 (21.05.2026) dă doar cumulul 201.890"},
               "sursa": "data.gov.ro, foaia PT (CC-BY-4.0): permise emise lunar, nu stocul; fără defalcare pe cetățenie (adjudecare 08.12.2026: «nu», nu «nu se aplică»)"},
        "S6": {"p": 1, "f": 1, "lic": U, "lag": None, "reg": 0.5, "t": None, "d4": {"sex": "yes", "age": "yes", "cit": "n/a", "loc": "yes", "dis": "no"},
               "sursa": "INS TEMPO, matricea POP105B (populația rezidentă la 1 ianuarie pe vârste, sexe și cetățenie), categoria „Apatrid”: 296 (2024), 293 (2025), serie anuală 2014–2025, actualizată pe 19.10.2026 (găsit la verificarea surselor din 03.12.2026); data primei publicări a fiecărei valori nu e confirmată, deci întârzierea rămâne necunoscută; regularitate 0,5. Defalcarea pe județe vine din recensământul 2021, tabelul 1.18. Licența: insse.ro permite reutilizarea „conform licenței pentru o guvernare deschisă”, dar pagina TEMPO și site-ul recensământului nu o repetă; rămâne necunoscută"},
    },
    "meta": {"pop": "no", "concept": "partial", "period": "yes", "producer": "yes", "date": "yes", "method": "no"},
    "meta_corectitudine": "pop testat și greșit (H1: foaia CA are doar ucraineni, titlul nu spune); concept parțial (H2: „cumulat” prezentat ca beneficiari); celelalte elemente nu au un test de corectitudine",
    "d6_nucleu": [("S1", 2024, 2467, 2400, "C03"), ("S1", 2025, 1200, 1185, "C04"), ("S2", 2024, 724, 745, "Evaluarea IGI 2024: 724 soluționate pozitiv vs Eurostat 745"),
                  ("S5", 2024, 162147, 179735, "C09")],
    "d6_lipsa": [("S2", 2025, "nepublicat"), ("S5", 2025, "necomparabil")],
    "d6_exclus": ["S2 2025: nepublicat național (0 în D6, ca la celelalte componente)", "S5 2025: cumulat vs stoc, concept diferit (C10; 0 în D6)",
                  "S6: recensământ vs UNHCR și vs INS→Eurostat, concepte diferite (C12, C13)"],
    "find": {"link": "yes", "portal": "yes", "calendar": "no", "stable_site": "partial", "stable_portal": "yes"},
    "status": "coduri pe statistică extrase cu asistență AI din fișierele arhivate, apoi verificate orb de doi membri ai echipei (sarcinile E și V); cele 12 + 48 de dezacorduri adjudecate pe 08.12.2026, iar regula ferestrei aplicată pe 09.12.2026 la 3 itemi; foaia folosită: coding_sheet_v2_RO_BG_PL_human_adjudicated.csv",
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
    "status": "asistat de AI, apoi verificat orb de doi membri ai echipei (sarcinile P și V); dezacordurile adjudecate pe 08.12.2026",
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
    "status": "asistat de AI, apoi verificat orb de doi membri ai echipei (sarcinile P și V); dezacordurile adjudecate pe 08.12.2026",
}
TARI = {"RO": RO, "BG": BG, "PL": PL}


# --- The coding sheet (CSV) is the authority for the codes. The dictionaries above keep the sources and notes; when a code
# in coding_sheet_v2_RO_BG_PL_ai_assisted.csv differs (for example after the human check), the sheet's value is used and
# the change is printed. Regenerate the sheet from coduri_v2.json with export_fisa_codare_v2.py only to start a new sheet.
def apply_sheet(tari, path):
    import csv
    # Windows: a path over 260 characters needs the \\?\ form, or the sheet is taken as missing
    if os.name == "nt" and not path.startswith("\\\\?\\"):
        path = "\\\\?\\" + os.path.abspath(path)
    if not os.path.exists(path):
        print("coding sheet not found, embedded codes used:", path)
        return []
    num = lambda v: None if v.strip() in ("", "unknown") else (int(float(v)) if float(v).is_integer() and "." not in v else float(v))
    D4 = {"sex": "sex", "age": "age", "citizenship": "cit", "location": "loc", "disability": "dis"}
    ST = {"not_published": "nepublicat", "not_comparable": "necomparabil", "not_checked": "neverificat"}
    changes = []

    def put(obj, key, val, where, default=None):
        if obj.get(key, default) != val:
            changes.append(f"{where} {key}: {obj.get(key, default)!r} -> {val!r}")
            obj[key] = val

    for r in csv.DictReader(open(path, encoding="utf-8-sig")):
        c = r["country"]
        if c not in tari:
            continue
        T, rt, it = tari[c], r["record_type"], r["item"]
        if rt in ("statistic", "full_release"):
            stat = T["statistici"].setdefault(it, {"p": 0})
            rel = stat if rt == "statistic" else stat.setdefault("full", {})
            where = f"{c} {it}{' full' if rt == 'full_release' else ''}"
            if rt == "statistic":
                put(rel, "p", num(r["published"]) or 0, where)
                if not rel["p"]:
                    continue
                cov = num(r["coverage_share"])
                put(rel, "cov", None if r["coverage_share"].strip() == "unknown" else 1 if cov is None else cov, where, default=1)
            put(rel, "f", num(r["structured"]), where)
            put(rel, "lic", num(r["open_licence"]), where)
            if "lag" in rel or r["lag_days"].strip() or r["regularity_share"].strip():
                put(rel, "lag", num(r["lag_days"]), where)
                put(rel, "reg", num(r["regularity_share"]), where)
            put(rel, "d4", {D4[k]: r[k].strip() for k in D4}, where)
        elif rt == "metadata":
            put(T["meta"], it, r["code"].strip(), f"{c} metadata")
        elif rt == "findability":
            put(T["find"], it, r["code"].strip(), f"{c} findability")
        elif rt == "d6_slot":
            s, y = it.split()
            y = int(y)
            done = [x for x in T["d6_nucleu"] if (x[0], x[1]) == (s, y)]
            miss = [x for x in T["d6_lipsa"] if (x[0], x[1]) == (s, y)]
            if r["status"] == "checked":
                new = (s, y, num(r["national_value"]), num(r["reference_value"]), done[0][4] if done else r["notes"])
                if not done or tuple(done[0][:4]) != new[:4]:
                    changes.append(f"{c} D6 {it}: {done[0][:4] if done else miss} -> {new[:4]}")
                    T["d6_nucleu"] = [x for x in T["d6_nucleu"] if (x[0], x[1]) != (s, y)] + [new]
                    T["d6_lipsa"] = [x for x in T["d6_lipsa"] if (x[0], x[1]) != (s, y)]
            elif r["status"] in ST:
                new = (s, y, ST[r["status"]])
                if done or not miss or miss[0][2] != new[2]:
                    changes.append(f"{c} D6 {it}: -> {new[2]}")
                    T["d6_nucleu"] = [x for x in T["d6_nucleu"] if (x[0], x[1]) != (s, y)]
                    T["d6_lipsa"] = [x for x in T["d6_lipsa"] if (x[0], x[1]) != (s, y)] + [new]
    print(f"coding sheet: {len(changes)} code(s) differ from the embedded values" + (", the sheet is used:" if changes else ""))
    for x in changes:
        print("   ", x)
    return changes


# 9 Dec 2026: the scored sheet is the human-adjudicated one (two blind coders, 82 disagreements adjudicated, window rule
# applied to 3 items), built by validare/fisa_din_coduri_umane.py; the AI-assisted sheet stays as the starting point.
SHEET_CHANGES = apply_sheet(TARI, os.path.join(os.path.dirname(os.path.abspath(__file__)), "coding_sheet_v2_RO_BG_PL_human_adjudicated.csv"))


def d4_stat(c, u=.5):
    app = [k for k in DIMS if c["d4"][k] != "n/a"]
    return sum(tv(c["d4"][k], u) for k in app) / len(app)


def d6(T, fill="medie"):
    """D6 on 6 fixed slots (S1, S2, S5 × 2024, 2025), like the other components: a country with few checks is not favoured.
    checked → points · not published nationally or a non-comparable concept → 0 · not checked by us → unknown (the midpoint, or the bound)."""
    seen, uniq, miss = set(), [], []
    for x in T["d6_nucleu"]:  # a slot (statistic, year) counts only once
        if (x[0], x[1]) not in seen:
            seen.add((x[0], x[1])); uniq.append(x)
    for x in T.get("d6_lipsa", []):
        if (x[0], x[1]) not in seen:
            seen.add((x[0], x[1])); miss.append(x)
    done = [pts(n, r) for _, _, n, r, _ in uniq]
    unk = sum(1 for x in miss if x[2] == "neverificat")
    assert len(done) + len(miss) == 6, len(done) + len(miss)
    f = .5 if fill == "medie" else fill  # not checked by us = 0.5, with bounds 0 and 1
    return 100 * (sum(done) + unk * f) / 6


def comp(T, fill="medie", conditional=False, core6=False):
    """fill: 'medie' (unknown = 0.5), 0 or 1 (bounds)."""
    refresh_t(T)
    st = T["statistici"]
    # S7 (IDPs) counts only where it applies (the country has internally displaced persons); the denominator is then 7. core6=True gives the score on the common core of 6, for comparisons.
    SS = S + (["S7"] if (not core6 and st.get("S7", {}).get("aplicabil")) else [])
    N = len(SS)
    pub = [k for k in SS if st[k].get("p")]
    u = .5 if fill == "medie" else fill  # unknown = 0.5 (the midpoint), not the mean: the mean breaks monotonicity

    def val(rel, field):
        return rel[field] if rel.get(field) is not None else u

    def credit(k, q):
        """v2.2: a property is credited on the release that has it, multiplied by how much of the statistic's population that release covers."""
        c = st[k]; best = cov_of(c, u) * q(c)
        return max(best, q(c["full"])) if c.get("full") else best

    den = len(pub) if conditional else N
    v = {"D1": 100 * sum(max(cov_of(st[k], u), 1 if st[k].get("full") else 0) for k in pub) / N,
         "D2": 100 * sum(credit(k, lambda r: (r["f"] + val(r, "lic")) / 2) for k in pub) / den,
         "D3": 100 * sum(credit(k, lambda r: val(r, "t")) for k in pub) / den,
         "D4": 100 * sum(credit(k, lambda r: d4_stat(r, u)) for k in pub) / den,
         "D5": 100 * sum(tv(T["meta"][k], u) for k in META6) / 6,
         "D6": d6(T, fill),
         "D7": 100 * sum(tv(T["find"][k], u) for k in FIND5) / 5}
    v = {k: rh(x) for k, x in v.items()}
    ind = {"I1": rh((v["D1"] + v["D7"]) / 2), "I2": rh((v["D2"] + v["D5"] + v["D6"]) / 3), "I3": rh((v["D3"] + v["D4"]) / 2)}
    return {"componente": v, "indicatori": ind, "scor": rh(sum(ind.values()) / 3)}


def rh(x):
    """Round to one decimal, half up, like Math.round in team4-engine-v2.js (Python round() rounds half to even)."""
    return math.floor(x * 10 + .5 + 1e-9) / 10


BASE = {"RO": 49.8, "BG": 53.4, "PL": 76.5}
out = {"versiune": "v2.2 · 01.12.2026 (acoperirea publicării; praguri pe periodicitate)", "baseline": "v1 (team4-engine.js): media celor 7 componente, D3 plafonat la D1", "tari": {}}
for c, T in TARI.items():
    r = comp(T)
    r["limite_necunoscute"] = {"necunoscut = 0": comp(T, 0)["scor"], "necunoscut = 1": comp(T, 1)["scor"]}
    r["varianta_conditionata_pe_publicate"] = comp(T, conditional=True)["scor"]
    r["baseline_v1"] = BASE[c]
    r["necunoscute"] = [f"{k} {f}" for k in S for f in ("lic", "t") if T["statistici"][k].get("p") and T["statistici"][k].get(f) is None] \
        + [f"{k} acoperire" for k in S if T["statistici"][k].get("p") and "cov" in T["statistici"][k] and T["statistici"][k]["cov"] is None] \
        + [f"{k} {d}" for k in S if T["statistici"][k].get("p") for d in DIMS if T["statistici"][k]["d4"].get(d) == "unknown"] \
        + [f"{part} {k}" for part in ("meta", "find") for k, x in T[part].items() if x == "unknown"] \
        + [f"D6 {x[0]} {x[1]}" for x in T.get("d6_lipsa", []) if x[2] == "neverificat"]  # D6 slots we did not check also take 0.5, with bounds
    r["d4_matrice"] = {k: round(100 * d4_stat(T["statistici"][k]), 1) for k in S if T["statistici"][k].get("p")}
    r["d6_nucleu"] = [{"statistica": s, "an": y, "national": n, "eurostat": rf, "puncte": pts(n, rf), "nota": note} for s, y, n, rf, note in T["d6_nucleu"]]
    r["d6_exclus_in_auditul_extins"] = T["d6_exclus"]
    r["status_coduri"] = T["status"]
    out["tari"][c] = r

# --- monotonicity: each extra published statistic does not lower the score (denominator 6) vs the conditional variant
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

# --- the interventions for Romania under v2 (the same 14 proposals, applied to the v2 codes)
def fx(T, f):
    T = json.loads(json.dumps(T)); st = T["statistici"]
    full = lambda d4: {"p": 1, "f": 1, "lic": 1, "t": 1.0, "d4": d4}  # noqa: E731
    if f == 1: T["meta"]["pop"] = "yes"; T["meta"]["concept"] = "yes"
    if f == 2: st["S1"]["d4"].update(cit="yes", age="yes"); st["S1"].update(cov=1.0, lic=1)  # published as open data on data.gov.ro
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
        if "cov" in st["S2"]: st["S2"]["cov"] = 1.0  # the full quarterly series covers all decisions
        T["d6_lipsa"] = [(a_, y, "neverificat") if (a_ == "S2" and r_ == "nepublicat") else (a_, y, r_) for a_, y, r_ in T.get("d6_lipsa", [])]  # published, but not yet compared
    if f == 14: T["d6_nucleu"] = [x if x[0] != "S1" else (x[0], x[1], x[3], x[3], "reconciliat") for x in T["d6_nucleu"]]
    # 15–18: the gaps left after the first 14; Eurostat has S2, S3, S5 by citizenship, sex and age, but S4 (migr_resvalid) without sex and age
    if f == 15:
        for k in ("S1", "S2", "S3", "S4", "S5"):
            if st[k].get("p"): st[k]["d4"]["sex"] = "yes"; st[k]["d4"]["age"] = "yes"
    if f == 16:
        for k in ("S3", "S4", "S5"):  # S5 added 09.12.2026: the coders found no citizenship breakdown of the PT sheet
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

# --- the status of each statistic (the taxonomy of the final audit). The status decides the denominator and the treatment, not only 0/1.
#     not applicable → leaves the denominator · published / partly published / justifiably suppressed → counts as published
#     (suppression by a documented rule is not penalised) · produced but not published and not produced → 0 (a dissemination failure;
#     reported separately, because the first is a dissemination problem, the second also a production problem) · not published, production unverified → 0,
#     with a note that we do not know whether data exist · temporarily inaccessible → retry after ≥ 24 h; if it persists, unavailable to the user
#     · insufficient evidence → unknown, with bounds.
STARE = {
    "RO": {"S1": "publicat", "S2": "publicat", "S3": "produs_nepublicat", "S4": "publicat", "S5": "publicat", "S6": "publicat"},  # S4: IGI release of 17.07.2026, found in the source check of 03.12.2026
    # BG S3, S5 and PL S3: found by the human coders (task P) as PDF releases (BG: 6,051 pending on 31.12.2024; PL: about 6,900)
    "BG": {"S1": "publicat", "S2": "publicat", "S3": "publicat", "S4": "nepublicat_productie_neverificata", "S5": "publicat", "S6": "publicat"},
    "PL": {"S1": "publicat", "S2": "publicat", "S3": "publicat", "S4": "publicat", "S5": "publicat", "S6": "publicat"},
}
DOVADA_PRODUS = {"RO": "Eurostat are S3 (migr_asypenctzm) și S4 (migr_resvalid) pentru România (fișa de codare, nivel 3)",
                 "BG": "Eurostat are S3 (migr_asypenctzm: 905 în sept. 2026); pentru S4 (stoc) nu am verificat",
                 "PL": "Eurostat are S3 (migr_asypenctzm: 10.640 în aug. 2026)"}
# coverage of the structured release (diagnostic; in the score, an undeclared subpopulation is scored once, in D5)
ACOP_STRUCT = {"RO": {"S1": .5, "S2": 0, "S5": .5, "S6": 1}, "BG": {"S1": 1, "S2": 1, "S6": 0}, "PL": {"S1": 1, "S2": 1, "S4": 1, "S5": 1, "S6": 1}}
# D2 by element, tested on the archived Romanian files (pandas.read_excel): 156 separate XLSX files, one per month or week;
# sheets CA and PT hold two tables side by side (duplicate columns), so they cannot be read directly as one table; table 1.18 has a title
# and blank rows above the header; in the CKAN catalogue the format is written in three ways (XLSX, .XLSX, XLSX.).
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

# --- methodological uncertainty (the same procedure as v1): Dirichlet(1) weights on the 3 indicators, lag and coherence
#     thresholds ±5, each “partial” code between 0.25 and 0.75, unknowns between 0 and 1. 20,000 draws, seed 2026.
import random  # noqa: E402

rng = random.Random(2026)


def fill_unknowns(T2, draw):
    """Puts a drawn value in place of every unknown, in a fixed order: licence and timeliness (None), as before;
    then coverage (None) and the human code 'unknown' for breakdowns, metadata and findability."""
    for c in T2["statistici"].values():
        if c.get("p"):
            for f in ("lic", "t"):
                if c.get(f) is None:
                    c[f] = draw()
    for c in T2["statistici"].values():
        if c.get("p"):
            for rel in (c, c.get("full")):
                if rel and "cov" in rel and rel["cov"] is None:
                    rel["cov"] = draw()
                for d in DIMS:
                    if rel and rel.get("d4", {}).get(d) == "unknown":
                        rel["d4"][d] = draw()
    for part in ("meta", "find"):
        for k, x in T2[part].items():
            if x == "unknown":
                T2[part][k] = draw()


def mc_once(T):
    global lag_score, pts
    a, b = rng.uniform(-5, 5), rng.uniform(-1, 1)
    old_lag, old_pts = lag_score, pts
    lag_score = lambda d, D=30: 1 if d <= D + a else 2 / 3 if d <= 2 * D + a else 1 / 3 if d <= 3 * D + a else 0  # noqa: E731
    pts = lambda n, r: (lambda d: 1 if d <= 2 + b * .5 else .5 if d <= 5 + b else 0)(abs((n - r) / r * 100))  # noqa: E731
    TRI["partial"] = rng.uniform(.25, .75)
    T2 = json.loads(json.dumps(T))
    fill_unknowns(T2, rng.random)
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

# --- global sensitivity analysis (Sobol, Saltelli 2010 and Jansen estimators), over 7 sources of methodological uncertainty:
#     the indicator weights, the lag thresholds, the D6 tolerance, the value of the “partial” code, the unknown values,
#     the choice of statistics (one of the 6 left out) and the choice of D6 checks (one of the 6 slots left out).
#     Statistical uncertainty (coding error) is not here: human validation measures it (tasks E, P, V).
import numpy as np  # noqa: E402

FACT = ["ponderi", "prag_intarziere", "toleranta_D6", "cod_partial", "necunoscute", "selectia_statisticilor", "selectia_verificarilor_D6"]


def model(T, x):
    global lag_score, pts
    w3, x = x[:3], x[2:]  # x[0..2] = the weights (a group), then x[1..6] = the other 6 factors
    a, b = (x[1] - .5) * 10, (x[2] - .5) * 2
    o_lag, o_pts = lag_score, pts
    lag_score = lambda d, D=30: 1 if d <= D + a else 2 / 3 if d <= 2 * D + a else 1 / 3 if d <= 3 * D + a else 0  # noqa: E731
    pts = lambda n, r: (lambda d: 1 if d <= 2 + b * .5 else .5 if d <= 5 + b else 0)(abs((n - r) / r * 100))  # noqa: E731
    TRI["partial"] = .25 + .5 * x[3]
    T2 = json.loads(json.dumps(T))
    fill_unknowns(T2, lambda: x[4])
    drop = int(x[5] * 7)
    if 1 <= drop <= 6:  # without one statistic: the denominator becomes 5
        k = S[drop - 1]; T2["statistici"][k] = {"p": 0, "_exclus": True}
    dslot = int(x[6] * 7)
    slots = [(s_, y) for s_ in ("S1", "S2", "S5") for y in (2024, 2025)]
    r = comp(T2, fill=x[4])
    v = dict(r["componente"])
    if 1 <= drop <= 6:  # rescale D1–D4 to 5 statistics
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

# --- compensability: how far good availability can make up for weak metadata or coherence
def mpi(ind):  # Mazziotta–Pareto Index (penalty for an uneven profile; used by Istat)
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

# --- D6 broken down: numeric coherence, semantic comparability and coverage of the checks, reported separately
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


# --- differences between countries, on the same methodological scenarios (same weights, thresholds, partial code), not by overlapping intervals
def eval_params(T, prm, rng):
    global lag_score, pts
    a, b, part, w = prm
    o_lag, o_pts = lag_score, pts
    lag_score = lambda d, D=30: 1 if d <= D + a else 2 / 3 if d <= 2 * D + a else 1 / 3 if d <= 3 * D + a else 0  # noqa: E731
    pts = lambda n, r: (lambda d: 1 if d <= 2 + b * .5 else .5 if d <= 5 + b else 0)(abs((n - r) / r * 100))  # noqa: E731
    TRI["partial"] = part
    T2 = json.loads(json.dumps(T))
    fill_unknowns(T2, rng.random)  # the unknowns stay specific to each country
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
                               "nota": "Bulgaria și Polonia au coduri asistate de AI, verificate orb de doi oameni și adjudecate; diferențele nu includ incertitudinea de codare (validarea umană)."}
print("diferențe:", out["diferente_intre_tari"]["tari"])

# --- weights around equal (added 09.12.2026): the Monte Carlo above draws the three weights from Dirichlet(1), i.e. any
#     split of the weights is as likely as equal thirds. Here the same scenarios (thresholds, partial code, unknowns) use
#     Dirichlet(α, α, α): α = 1 repeats the main analysis; larger α keeps the weights closer to equal thirds
#     (90% of the time a weight lies between 0.08 and 0.66 for α = 2, 0.15 and 0.54 for α = 5, 0.20 and 0.48 for α = 10).
#     Reported next to the main result, not instead of it. Own seed, so nothing above changes.
prc = random.Random(20261209)
conc = {}
for alpha in (1, 2, 5, 10):
    conc[str(alpha)] = {}
    for c, T in TARI.items():
        xs = []
        for _ in range(20000):
            g = [prc.gammavariate(alpha, 1) for _ in range(3)]
            xs.append(eval_params(T, (prc.uniform(-5, 5), prc.uniform(-1, 1), prc.uniform(.25, .75), [x / sum(g) for x in g]), prc))
        xs.sort()
        conc[str(alpha)][c] = {"interval_90": [round(xs[int(.05 * len(xs))], 1), round(xs[int(.95 * len(xs))], 1)],
                               "P_sub_50": round(sum(x < 50 for x in xs) / len(xs), 2)}
out["ponderi_in_jurul_egalitatii"] = {
    "metoda": "aceleași scenarii ca Monte Carlo principal (praguri ±5, cod parțial 0,25–0,75, necunoscute 0–1), 20.000 pe țară, "
              "ponderi Dirichlet(α, α, α); α = 1 e analiza principală, α mai mare ține ponderile mai aproape de treimi egale; sămânța 20261209",
    "alfa": conc,
    "citire": "Analiza principală rămâne α = 1 (orice împărțire a ponderilor e la fel de probabilă). Variantele cu α mai mare arată cât de "
              "sigură e categoria pentru cine acceptă că cele trei întrebări contează cam la fel; sunt raportate alături, nu în loc."}
print("ponderi în jurul egalității:", {a: {c: v["P_sub_50"] for c, v in r.items()} for a, r in conc.items()})

dest = os.path.join(A, "v2")
json.dump(out, open(os.path.join(dest, "rezultate_v2.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
# the codes as used (sheet applied), read by team4-engine-v2.js (the app and the reproduction page)
json.dump({"versiune": out["versiune"], "periodicitate_legala": LEG, "tari": TARI}, open(os.path.join(dest, "coduri_v2.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for c, r in out["tari"].items():
    print(c, "v2", r["scor"], r["indicatori"], r["componente"], "| limite", r["limite_necunoscute"], "| condiționat", r["varianta_conditionata_pe_publicate"], "| v1", r["baseline_v1"], "| necunoscute", r["necunoscute"])
print("monotonie:", mono)
print("intervenții RO v2:", path)
