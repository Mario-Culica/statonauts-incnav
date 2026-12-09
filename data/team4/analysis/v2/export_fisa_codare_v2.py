"""Exports the v2.2 coding sheet: a blank version (for any new country) and the filled version for Romania, Bulgaria and Poland
from coduri_v2.json. The filled codes are AI-assisted and not yet checked by two people (lab task V).
Run: python export_fisa_codare_v2.py <coduri_v2.json> <output_folder>"""
import csv
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
C = json.load(open(sys.argv[1], encoding="utf-8"))
OUT = sys.argv[2]
_rz = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "rezultate_v2.json")
STARE = {c: x["stare"] for c, x in json.load(open(_rz, encoding="utf-8"))["diagnostice_v2"]["tari"].items()} if os.path.exists(_rz) else {}
EN = {"publicat": "published", "publicat_partial": "partly_published", "suprimat_justificat": "suppressed_by_rule", "produs_nepublicat": "produced_not_published",
      "neprodus": "not_produced", "nepublicat_productie_neverificata": "not_published_production_unverified", "temporar_inaccesibil": "temporarily_inaccessible",
      "dovezi_insuficiente": "insufficient_evidence", "neaplicabil": "not_applicable"}
STAT = {"S1": "Asylum applications (flow)", "S2": "First-instance decisions", "S3": "Pending applications (stock)",
        "S4": "Refugees and international protection beneficiaries (stock)", "S5": "Temporary protection", "S6": "Stateless persons (stock)",
        "S7": "Internally displaced persons (stock), only where IDPs exist"}
PER = {"S1": "monthly", "S2": "quarterly", "S3": "monthly", "S4": "annual", "S5": "monthly", "S6": "annual", "S7": "annual"}
META = ["pop", "concept", "period", "producer", "date", "method"]
FIND = ["link", "portal", "calendar", "stable_site", "stable_portal"]
COLS = ["record_type", "country", "item", "label", "status", "published", "coverage_share", "structured", "open_licence", "periodicity", "lag_days", "regularity_share",
        "sex", "age", "citizenship", "location", "disability", "code", "national_value", "reference_value", "evidence", "notes"]
HELP = {
    "status": "applicable statistics: published | partly_published | suppressed_by_rule | produced_not_published | not_produced | not_published_production_unverified | temporarily_inaccessible | insufficient_evidence | not_applicable",
    "published": "1 if any national public release exists for the statistic's population, else 0",
    "coverage_share": "v2.2: share of the statistic's population covered by the structured release (1 = all; e.g. 0.385 if the file covers only one citizenship; 0 if it counts another concept, such as permits issued instead of the stock). A separate full-population release (e.g. a PDF press release) is coded on its own row, record_type = full_release",
    "structured": "1 if a CSV, XLSX or API release exists, 0 if only PDF or web text",
    "open_licence": "1 open licence declared (CC BY, CC0, OGL), 0 none ('Copyright' = 0), blank = unknown",
    "periodicity": "required periodicity; lag thresholds are D, 2D, 3D days with D = 30 monthly, 45 quarterly, 90 annual. Outside the EU: the national statistical programme, otherwise annual",
    "lag_days": "days from end of reference period to the latest release; blank = unknown",
    "regularity_share": "share of required periods (EU: S1, S3, S5 monthly; S2 quarterly; S4, S6, S7 annual) with a national release, Nov 2024–Oct 2026",
    "S7": "add only where the country has IDPs (UNHCR or IDMC); the denominator becomes 7 and the core-6 score is reported for comparability",
    "breakdowns": "yes | partial (non-standard age classes) | no | n/a | protected | unknown",
    "metadata code": "yes (present and correct) | partial | no (missing or wrong)",
    "d6": "national and reference annual totals, same concept; or 'not_published' / 'not_comparable' / 'not_checked'",
}


def rows(country, T=None):
    r = []
    for s, name in STAT.items():
        if s == "S7" and T and "S7" not in T.get("statistici", {}):
            continue
        x = (T or {}).get("statistici", {}).get(s, {}) if T else {}
        d4 = x.get("d4", {})
        lag = x.get("lag")
        r.append({"record_type": "statistic", "country": country, "item": s, "label": name, "status": EN.get(STARE.get(country, {}).get(s, ""), "") if T else "",
                  "published": x.get("p", "") if T else "", "coverage_share": (x.get("cov", 1) if x.get("p") else "") if T else "",
                  "periodicity": PER[s], "structured": x.get("f", "") if x.get("p") else "",
                  "open_licence": "" if x.get("lic") is None else x.get("lic"), "lag_days": "" if lag is None else lag,
                  "regularity_share": "" if x.get("reg") is None else x["reg"],
                  "sex": d4.get("sex", ""), "age": d4.get("age", ""), "citizenship": d4.get("cit", ""), "location": d4.get("loc", ""), "disability": d4.get("dis", ""),
                  "evidence": x.get("sursa", "")})
        fu = x.get("full")
        if fu:
            fd = fu.get("d4", {})
            r.append({"record_type": "full_release", "country": country, "item": s, "label": name + " · separate full-population release", "published": 1, "coverage_share": 1,
                      "periodicity": PER[s], "structured": fu.get("f", ""), "open_licence": "" if fu.get("lic") is None else fu.get("lic"),
                      "lag_days": "" if fu.get("lag") is None else fu["lag"], "regularity_share": "" if fu.get("reg") is None else fu["reg"],
                      "sex": fd.get("sex", ""), "age": fd.get("age", ""), "citizenship": fd.get("cit", ""), "location": fd.get("loc", ""), "disability": fd.get("dis", ""),
                      "evidence": fu.get("sursa", "")})
    for k in META:
        r.append({"record_type": "metadata", "country": country, "item": k, "code": (T or {}).get("meta", {}).get(k, "") if T else ""})
    for k in FIND:
        r.append({"record_type": "findability", "country": country, "item": k, "code": (T or {}).get("find", {}).get(k, "") if T else ""})
    slots = [(s, y) for s in ("S1", "S2", "S5") for y in (2024, 2025)]
    done = {(x[0], x[1]): x for x in (T or {}).get("d6_nucleu", [])} if T else {}
    miss = {(x[0], x[1]): x[2] for x in (T or {}).get("d6_lipsa", [])} if T else {}
    for s, y in slots:
        d = done.get((s, y))
        r.append({"record_type": "d6_slot", "country": country, "item": f"{s} {y}", "label": STAT[s],
                  "national_value": d[2] if d else "", "reference_value": d[3] if d else "",
                  "status": {"nepublicat": "not_published", "necomparabil": "not_comparable", "neverificat": "not_checked"}.get(miss.get((s, y)), "checked" if d else ""),
                  "notes": d[4] if d else ""})
    return r


os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "coding_sheet_v2_blank.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, COLS, lineterminator="\n"); w.writeheader(); w.writerows(rows("<country>"))
with open(os.path.join(OUT, "coding_sheet_v2_RO_BG_PL_ai_assisted.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, COLS, lineterminator="\n"); w.writeheader()
    for c in ("RO", "BG", "PL"):
        w.writerows(rows(c, C["tari"][c]))
with open(os.path.join(OUT, "coding_sheet_v2_instructions.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write("Statonauts · IncNav Data Dissemination · coding sheet v2.2 (1 Dec 2026)\n")
    f.write("One row per statistic, metadata element, findability element and D6 slot. Score with analysis/v2/metodologie_v2.py or team4-engine-v2.js.\n")
    f.write("The filled RO/BG/PL file is AI-assisted, checked blind by two people and adjudicated: it has not been checked by two independent people.\n\n")
    for k, v in HELP.items():
        f.write(f"- {k}: {v}\n")
print("scris: coding_sheet_v2_blank.csv, coding_sheet_v2_RO_BG_PL_ai_assisted.csv, coding_sheet_v2_instructions.txt")
