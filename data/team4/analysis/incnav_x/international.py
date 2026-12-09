"""IncNav-X · international validation.

Keeps four levels clearly separate:
  1. automatic screening: the 31 EU/EEA countries (from the existing analysis in tari/), plus a new NON-EU screening (Ukraine, Serbia, Republic of Moldova);
  2. full national audit: Romania, Bulgaria and Poland (AI-assisted coding, then coded blind by two team members and adjudicated, 8–9 Dec 2026);
  3. human validation: done for the codes (two team members, blind, adjudicated 8–9 Dec 2026); not done for the non-EU screening;
  4. external validation: not started (IGI, INS, expert).
The non-EU screening tests independence from Eurostat: the reference is UNHCR (annual), and the national portals are queried with fixed searches in the
national language (Ukrainian, Serbian). The absence of a result does not mean the statistic does not exist: it only means the protocol did not find it.
"""
import datetime
import json
import os
import re
import time
import urllib.parse

import core
import observatory as ob

NONEU = {
    "UKR": {"nume": "Ucraina", "portal": "data.gov.ua (CKAN)", "api": "https://data.gov.ua/api/3/action/package_search?rows=10&q={q}", "tip": "ckan", "limba": "ucraineană",
            "q": {"IDP (S7)": "ВПО", "refugiați (S4)": "біженці", "solicitanți de azil (S1)": "шукачі притулку", "apatrizi (S6)": "особи без громадянства"},
            "rel": {"IDP (S7)": r"ВПО|переміщ", "refugiați (S4)": r"біжен", "solicitanți de azil (S1)": r"притул", "apatrizi (S6)": r"без громадянства"}},
    "SRB": {"nume": "Serbia", "portal": "data.gov.rs (uDATA)", "api": "https://data.gov.rs/api/1/datasets/?page_size=10&q={q}", "tip": "udata", "limba": "sârbă",
            "q": {"refugiați (S4)": "izbeglice", "solicitanți de azil (S1)": "azil", "IDP (S7)": "raseljena lica", "apatrizi (S6)": "lica bez državljanstva"},
            "rel": {"refugiați (S4)": r"izbegl|избегл", "solicitanți de azil (S1)": r"azil|азил", "IDP (S7)": r"raselj|расељ", "apatrizi (S6)": r"državljanstv|држављанств"}},
    "MDA": {"nume": "Republica Moldova", "portal": "data.gov.md", "api": None, "tip": None, "limba": "română",
            "nota": "API-ul portalului nu a răspuns cu JSON la protocol (a întors o pagină HTML); nemăsurat, nu ghicit"},
}


def items(tip, js):
    if tip == "ckan":
        return [{"t": (d.get("title") or "") + " " + (d.get("notes") or ""), "titlu": d.get("title"), "org": (d.get("organization") or {}).get("title")} for d in js["result"]["results"]]
    return [{"t": (d.get("title") or "") + " " + (d.get("description") or ""), "titlu": d.get("title"), "org": (d.get("organization") or {}).get("name")} for d in js.get("data", [])]


def unhcr_reference():
    reg = [json.loads(l) for l in open(core.L(ob.REG), encoding="utf-8")]
    un = [o for o in reg if o["sursa"] == "unhcr-RO"]
    if not un:
        return {}
    r = ob.fetch(ob.SOURCES[3]["url"])
    js = json.loads(r["body"].decode("utf-8")); out = {}
    for c in ("UKR", "SRB", "MDA", "ROU"):
        rows = sorted([i for i in js["items"] if i.get("coa_iso") == c], key=lambda i: i["year"])
        if rows:
            last = rows[-1]
            out[c] = {k: last.get(k) for k in ("year", "refugees", "asylum_seekers", "stateless", "idps", "ooc")}
    return out


PERSONAL = {"author", "author_email", "maintainer", "maintainer_email", "creator_user_id", "contact_email", "contact_name"}


def redact(o):
    """Removes the personal fields (names, emails, user ids of dataset maintainers) from archived portal responses."""
    if isinstance(o, dict):
        return {k: ("[redacted]" if k in PERSONAL and v else redact(v)) for k, v in o.items()}
    if isinstance(o, list):
        return [redact(v) for v in o]
    return o


def main():
    stamp = datetime.datetime.now().strftime("%Y-%m-%dT%H%M"); arch = os.path.join(core.RESULTS, "cautare_non_UE", stamp); os.makedirs(core.L(arch), exist_ok=True)
    out = {"niveluri": {"screening automat": "31 de țări UE/SEE + 3 non-UE", "audit național complet": "România, Bulgaria și Polonia (asistat de AI, codat orb de doi oameni, adjudecat 8–9.12.2026)",
                        "validare umană": "făcută pentru coduri (doi membri ai echipei, orb, adjudecat); nefăcută pentru screening-ul non-UE", "validare externă": "neîncepută"}, "non_UE": {}}
    ref = unhcr_reference()
    for c, cfg in NONEU.items():
        x = {"tara": cfg["nume"], "portal": cfg["portal"], "limba": cfg["limba"], "referinta_UNHCR": ref.get(c)}
        if cfg["api"]:
            per = {}
            for stat, q in cfg["q"].items():
                url = cfg["api"].format(q=urllib.parse.quote(q))
                try:
                    js = ob.fetch(url); js = json.loads(js["body"].decode("utf-8"))
                    json.dump(redact(js), open(core.L(os.path.join(arch, f"{c}_{re.sub(r'[^A-Za-z0-9]', '_', stat)}.json")), "w", encoding="utf-8"), ensure_ascii=False)
                    it = items(cfg["tip"], js); rank = next((i + 1 for i, d in enumerate(it) if re.search(cfg["rel"][stat], d["t"], re.I)), None)
                    per[stat] = {"interogare": q, "rezultate": len(it), "rang_primul_relevant": rank, "top3": [d["titlu"] for d in it[:3]]}
                except Exception as e:
                    per[stat] = {"interogare": q, "eroare": str(e)[:120]}
                time.sleep(2)
            ok = [v for v in per.values() if v.get("rang_primul_relevant")]
            x.update({"cautare": per, "succes@10": round(len(ok) / len(per), 2), "MRR": round(sum(1 / v["rang_primul_relevant"] for v in ok) / len(per), 3)})
        else:
            x["cautare"] = cfg["nota"]
        if x["referinta_UNHCR"]:
            idp = x["referinta_UNHCR"].get("idps")
            x["S7_aplicabil"] = bool(idp and str(idp) not in ("0", "-"))
            x["periodicitate_implicita"] = "anual (fără Eurostat: ciclul de raportare UNHCR), prag 90 de zile"
        out["non_UE"][c] = x
    try:
        t = core.rd("tari", "tari_rezultate.json")
        out["screening_31_tari"] = {"fisier": "analysis/tari/tari_rezultate.json", "chei": list(t)[:12], "nota": "canalul internațional, calculat automat din Eurostat și UNHCR (existent, păstrat)"}
    except Exception as e:
        out["screening_31_tari"] = {"stare": f"indisponibil: {e}"}
    out["adaptabilitate"] = {"alte limbi": "căutări fixe în ucraineană și sârbă; regulile de relevanță în alfabetul local", "alte sisteme instituționale": "fără Eurostat: referința e UNHCR",
                             "alte formate": "CKAN (UA), uDATA (RS); Moldova: API nemăsurabil", "alte frecvențe": "anual implicit, documentat",
                             "alte populații": "IDP (S7) se aplică Ucrainei: numitorul devine 7, iar scorul pe nucleul de 6 se raportează separat",
                             "țări cu date limitate": "o căutare fără rezultat e raportată ca „negăsit de protocol”, nu ca „nu există”"}
    out["arhiva"] = os.path.relpath(arch, core.HERE); out["status"] = "screening automat (căutare arhivată); nu e un audit național"
    core.write("international.json", out)
    for c, x in out["non_UE"].items():
        print(c, x.get("succes@10"), x.get("MRR"), x.get("S7_aplicabil"), x.get("referinta_UNHCR"))
    return out


if __name__ == "__main__":
    main()
