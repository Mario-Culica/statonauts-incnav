"""IncNav Human Validation Lab – pregătirea automată a eșantioanelor (versiunea v1, 28.11.2026).

Rulare din data/team4 (cu instantaneul de date dezarhivat lângă run_all.sh):
    python analysis/validare/pregateste_validare.py
Scrie în ../../validare/date/ (rădăcina site-ului):
    itemi_<sarcina>.json        – ce vede adnotatorul (fără predicțiile modelului și fără codarea echipei)
    referinta_<sarcina>.json    – predicțiile modelului / codarea echipei, încărcate DOAR după blocare, pentru comparație
    cadru_esantionare.json      – sămânța, cadrul, straturile, probabilitățile de includere, împărțirea pe documente, versiunea
Împărțirea se face pe DOCUMENTE (nu pe propoziții), ca să nu existe scurgeri între seturi:
    antrenament (15%) · ghid (10%) · calibrare (10%) · evaluare finală blocată (55%) · provocare (10%).
Eșantionul final e probabilistic (stratificat după limbă × relevanță), cu probabilitățile de includere salvate,
ca rezultatele să poată fi ponderate. Setul de provocare e îmbogățit cu cazuri dificile și se raportează separat.
"""
import csv
import hashlib
import json
import os
import random
import re
from collections import defaultdict

import fitz

SEED = 20261128
VERSION = "v1-2026-11-28"
ROOT = "."                      # data/team4
SITE = os.path.join("..", "..")  # rădăcina repository-ului
OUT = os.environ.get("VALIDARE_OUT", os.path.join(SITE, "validare", "date"))
os.makedirs(OUT, exist_ok=True)
rng = random.Random(SEED)

KW = re.compile(r"azil|refugia|protec[țţt]i|apatri|ucrain|solicitan|str[ăa]in|migra|asylum|refugee|stateless|temporary protection|displaced|beneficiar", re.I)
NUM = re.compile(r"(?<![\w/])\d{1,3}(?:[.,\s]\d{3})+(?!\d)|(?<![\w/.,])\d{2,}(?![\w/])")
YEAR = re.compile(r"^(19|20)\d{2}$")

# ------------------------------------------------------------------ URL-uri publice din manifest
public = {}
try:
    for r in csv.DictReader(open("DATE_BRUTE_manifest.csv", encoding="utf-8")):
        if r.get("public_url"):
            public[r["path"].replace("\\", "/")] = r["public_url"]
except FileNotFoundError:
    pass

# ------------------------------------------------------------------ corpusul și propozițiile candidate
docs = list(csv.DictReader(open("analysis/nlp/N1_corpus_documente.csv", encoding="utf-8")))


def sentences(text):
    text = re.sub(r"\s+", " ", text)
    return [s.strip() for s in re.split(r"(?<=[.!?;])\s+(?=[A-ZĂÂÎȘȚ„\"(•-])", text) if s.strip()]


def has_stat_number(s):
    for m in NUM.finditer(s):
        tok = re.sub(r"[.,\s]", "", m.group(0))
        if not YEAR.match(tok) and len(tok) >= 2:
            return True
    return False


frame = []
for d in docs:
    path = d["fisier"].replace("\\", "/")
    # documentele primite de la echipa UNHCR nu se redistribuie: nu intră în eșantioanele publicate
    if "rapoarte_primite_de_la_echipa" in path or "primite" in d.get("grup", ""):
        continue
    if not os.path.exists(path):
        continue
    try:
        pdf = fitz.open(path)
    except Exception:
        continue
    for pno, page in enumerate(pdf, 1):
        ss = sentences(page.get_text())
        for i, s in enumerate(ss):
            if not (40 <= len(s) <= 700) or not has_stat_number(s):
                continue
            frame.append({"doc_id": int(d["doc_id"]), "grup": d["grup"], "fisier": path, "limba": d["limba"], "an_doc": d["an_doc"],
                          "pagina": pno, "text": s, "context_inainte": " ".join(ss[max(0, i - 2):i]), "context_dupa": " ".join(ss[i + 1:i + 3]),
                          "relevant_kw": bool(KW.search(s)), "url_public": public.get(path, "")})

# cele 40 de cifre deja folosite la validarea NLP anterioară (N6) nu mai sunt independente: ies din cadru
n6 = set()
for fn in ("analysis/nlp/N6_validare_manuala_etichetata.csv", "analysis/nlp/N6_esantion_validare_extractie_nou.csv"):
    if os.path.exists(fn):
        n6 |= {re.sub(r"\W+", "", r["propozitie"].lower()) for r in csv.DictReader(open(fn, encoding="utf-8-sig"))}
n6 = {x for x in n6 if len(x) > 40}
frame = [f for f in frame if not any(x[:80] in re.sub(r"\W+", "", f["text"].lower()) or re.sub(r"\W+", "", f["text"].lower())[:80] in x for x in n6)]

# deduplicare (același text în mai multe documente, de exemplu buletine repetate)
seen, uniq = set(), []
for f in frame:
    h = hashlib.sha1(re.sub(r"\W+", "", f["text"].lower()).encode()).hexdigest()
    if h in seen:
        continue
    seen.add(h); f["hash"] = h; uniq.append(f)
frame = uniq

# ------------------------------------------------------------------ împărțirea pe documente
doc_ids = sorted({f["doc_id"] for f in frame})
rng.shuffle(doc_ids)
n = len(doc_ids)
cuts = [int(n * x) for x in (0.15, 0.25, 0.35, 0.90)]
split_of = {}
for k, did in enumerate(doc_ids):
    split_of[did] = "antrenament" if k < cuts[0] else "ghid" if k < cuts[1] else "calibrare" if k < cuts[2] else "final" if k < cuts[3] else "provocare"
for f in frame:
    f["set"] = split_of[f["doc_id"]]


def item_id(prefix, f):
    return prefix + "-" + f["hash"][:10]


def strat_sample(pool, n_total, key):
    """Eșantion stratificat cu alocare egală pe straturi; probabilitățile de includere se salvează pentru ponderare."""
    by = defaultdict(list)
    for f in pool:
        by[key(f)].append(f)
    N = len(pool)
    out = []
    for k, g in sorted(by.items()):
        nh = max(1, n_total // len(by)) if g else 0  # alocare egală pe straturi (ponderi = 1/p_includere)
        nh = min(nh, len(g))
        pick = rng.sample(g, nh)
        for f in pick:
            f2 = dict(f); f2["strat"] = k; f2["p_includere"] = nh / len(g); out.append(f2)
    rng.shuffle(out)
    return out


strat_key = lambda f: f"{f['limba']}|{'relevant' if f['relevant_kw'] else 'nerelevant'}"

# ------------------------------------------------------------------ Sarcina A – detectarea afirmațiilor statistice
final_pool = [f for f in frame if f["set"] == "final"]
A_final = strat_sample(final_pool, 80, strat_key)
A_train = rng.sample([f for f in frame if f["set"] == "antrenament"], min(8, len([f for f in frame if f["set"] == "antrenament"])))
A_calib = rng.sample([f for f in frame if f["set"] == "calibrare"], min(10, len([f for f in frame if f["set"] == "calibrare"])))
hard = [f for f in frame if f["set"] == "provocare" and f["relevant_kw"] and re.search(r"cumul|total|stoc|stock|since|de la|până|until|aproximativ|approximately|peste|over", f["text"], re.I)]
A_chal = rng.sample(hard, min(15, len(hard)))


def pack_A(lst, setname):
    return [{"id": item_id("A", f), "sarcina": "A", "set": setname, "doc_id": f["doc_id"], "document": os.path.basename(f["fisier"]), "grup": f["grup"],
             "limba": f["limba"], "pagina": f["pagina"], "text": f["text"], "context_inainte": f["context_inainte"], "context_dupa": f["context_dupa"],
             "fisier_local": "data/team4/" + f["fisier"], "url_public": f["url_public"], "strat": f.get("strat", ""), "p_includere": f.get("p_includere")} for f in lst]


# ------------------------------------------------------------------ Sarcina C – extragere numerică (pasaje relevante din setul final, fără predicții)
C_pool = [f for f in final_pool if f["relevant_kw"] and f["hash"] not in {x["hash"] for x in A_final}]
C_final = rng.sample(C_pool, min(30, len(C_pool)))

# ------------------------------------------------------------------ Sarcina D – comparabilitate (afirmațiile extrase × referința Eurostat)
claims = list(csv.DictReader(open("analysis/nlp/N2_N3_afirmatii_extrase_si_verificate.csv", encoding="utf-8")))
ref_text = {"cereri_azil": "Eurostat migr_asyappctzm: cereri de azil, România, toate cetățeniile, total anual (suma lunilor, valori rotunjite la 5)",
            "beneficiari_PT": "Eurostat migr_asytpsm: beneficiari de protecție temporară, România, stoc la sfârșitul lunii (interval min–max în anul respectiv)"}
D_items, D_ref = [], {}
cl = claims[:]
rng.shuffle(cl)
for c in cl[:24]:
    iid = "D-" + hashlib.sha1((c["doc_id"] + c["pagina"] + c["propozitie"][:80]).encode()).hexdigest()[:10]
    d0 = next((d for d in docs if d["doc_id"] == c["doc_id"]), {})
    D_items.append({"id": iid, "sarcina": "D", "set": "final" if split_of.get(int(c["doc_id"])) == "final" else "evaluare-mixta", "doc_id": int(c["doc_id"]),
                    "document": os.path.basename(d0.get("fisier", "")), "pagina": int(float(c["pagina"])), "afirmatia_1": c["propozitie"],
                    "valoare_1": c["valoare"], "an_1": c["an"], "afirmatia_2": ref_text.get(c["metric"], ""), "fisier_local": "data/team4/" + d0.get("fisier", "").replace("\\", "/")})
    D_ref[iid] = {"verdict_automat": c["verdict"], "dif_pct": c["dif_pct"], "scope_specific": c["scope_specific"], "posibil_subtotal": c["posibil_subtotal"]}

# ------------------------------------------------------------------ Sarcina B – atribuirea sursei (documente de politici)
# Antrenament: eșantionul H6 retras (50 de propoziții pe care regula v2 a fost ajustată). Final: propoziții NOI din aceleași documente,
# excluzând orice propoziție din H6 (scurgere la nivel de propoziție evitată; la nivel de document imposibil cu doar 4 documente – limitare raportată).
h6 = list(csv.DictReader(open("analysis/statistica/H6_esantion_dubla_codare.csv", encoding="utf-8")))
h6_text = {re.sub(r"\W+", "", r["propozitie"].lower()) for r in h6}
B_train = [{"id": "B-T" + str(i), "sarcina": "B", "set": "antrenament", "document": r["document"], "text": r["propozitie"]} for i, r in enumerate(h6[:10])]
pol = [f for f in frame if f["grup"] == "Strategii naționale" and re.sub(r"\W+", "", f["text"].lower()) not in h6_text]
B_final = rng.sample(pol, min(30, len(pol)))

# ------------------------------------------------------------------ Sarcina E – codarea D1–D7 (fără codurile echipei)
cs = list(csv.DictReader(open("analysis/input/coding_sheet_core_statistics.csv", encoding="utf-8")))
CH_URL = {"INS_TEMPO": "http://statistici.insse.ro:8077/tempo-online/", "INS_census": "https://www.recensamantromania.ro/rezultate-rpl-2021/",
          "IGI_web": "https://igi.mai.gov.ro/informatii-publice/statistici/", "IGI_opendata": "https://data.gov.ro/organization/inspectoratul-general-pentru-imigrari"}
E_items, E_ref = [], {}
for r in cs:
    if r["channel_type"] != "national":
        continue
    iid = f"E-{r['stat_id']}-{r['channel']}"
    E_items.append({"id": iid, "sarcina": "E", "tip": "statistica_canal", "set": "final", "statistica": f"{r['stat_id']} {r['statistic']}", "populatie_egriss": r["egriss_population"],
                    "canal": r["channel"], "url_canal": CH_URL.get(r["channel"], ""), "fisier_dovada": r["evidence_file"], "fisier_local": "data/team4/" + r["evidence_file"],
                    "optiuni": ["0 nepublicat", "1 doar PDF sau pagină web", "2 structurat, dar parțial", "3 structurat și complet", "necunoscut", "nu se aplică", "temporar inaccesibil"]})
    E_ref[iid] = {"nivel_echipa": r["level"], "nota_echipa": r["evidence_note"]}
DIM = [("sex", "Sex"), ("age", "Vârstă pe clase standard"), ("cit", "Cetățenie / țară de origine"), ("loc", "Localizare subnațională"), ("dis", "Dizabilitate")]
META = [("pop", "Definiția populației acoperite"), ("concept", "Conceptul (flux sau stoc) și unitatea"), ("period", "Perioada de referință"), ("producer", "Producătorul"),
        ("date", "Data publicării"), ("licence", "Licența deschisă"), ("method", "Metodologie, note, contact")]
FIND = [("link", "Pagina producătorului trimite la seturile de date"), ("portal", "Seturile apar pe portalul național de date deschise"), ("nso", "Institutul național de statistică publică aceste statistici"),
        ("calendar", "Există un calendar de publicare anunțat"), ("stable_site", "Acces stabil la site-ul instituției (verificări repetate)"), ("stable_portal", "Acces stabil la portalul de date deschise")]
team = json.load(open("analysis/out/results.json", encoding="utf-8"))
for grp, lst, comp in (("dims", DIM, "D4"), ("meta", META, "D5"), ("find", FIND, "D7")):
    for k, lab in lst:
        iid = f"E-{comp}-{k}"
        E_items.append({"id": iid, "sarcina": "E", "tip": "element", "set": "final", "componenta": comp, "element": lab,
                        "optiuni": ["da (1)", "parțial (0,5)", "nu (0)", "necunoscut", "nu se aplică", "temporar inaccesibil"],
                        "url_canal": CH_URL["IGI_opendata"] if comp != "D7" else CH_URL["IGI_web"]})
rng.shuffle(E_items)

# ------------------------------------------------------------------ Sarcina F – găsibilitate (pilot mic de utilizabilitate)
F_items = [{"id": f"F-{i+1}", "sarcina": "F", "set": "final", "sarcina_utilizator": t} for i, t in enumerate([
    "Găsește numărul total de cereri de azil depuse în România în 2025, dintr-o sursă oficială românească.",
    "Găsește numărul de apatrizi din România (orice an), dintr-o sursă oficială românească.",
    "Găsește cel mai recent stoc al beneficiarilor de protecție temporară din România.",
    "Găsește o defalcare oficială pe vârstă a solicitanților de azil sau a beneficiarilor de protecție temporară din România.",
    "Găsește un set de date prelucrabil automat (CSV, XLSX, API) despre refugiați sau protecție temporară în România.",
    "Găsește definiția populației acoperite de un tabel publicat de IGI (cine e numărat)."])]

# ------------------------------------------------------------------ Sarcina G – triere de confidențialitate (tabele SINTETICE)
G_items, G_ref = [], {}
for i in range(8):
    rows, cols = 4, 5
    mode = ["brut", "rotunjit5", "suprimat_primar", "suprimat_complementar"][i % 4]
    T = [[max(0, int(rng.gammavariate(0.8, 6 if i < 4 else 60))) for _ in range(cols)] for _ in range(rows)]
    disp = [[str(v) for v in r] for r in T]
    if mode == "rotunjit5":
        disp = [[str(5 * round(v / 5)) for v in r] for r in T]
    if mode.startswith("suprimat"):
        disp = [["*" if 0 < v < 5 else str(v) for v in r] for r in T]
        if mode == "suprimat_complementar":
            for r_ in range(rows):
                if sum(x == "*" for x in disp[r_]) == 1:
                    j = min((c for c in range(cols) if disp[r_][c] != "*"), key=lambda c: T[r_][c]); disp[r_][j] = "*"
    totals = [str(sum(r)) for r in T]
    iid = f"G-{i+1}"
    G_items.append({"id": iid, "sarcina": "G", "set": "final", "eticheta": "TABEL SINTETIC (generat, nu sunt date reale)", "coloane": [f"Luna {c+1}" for c in range(cols)],
                    "randuri": [f"Categoria {chr(65+r_)}" for r_ in range(rows)], "celule": disp, "totaluri_rand_publicate": totals if i % 2 == 0 else None})
    small = sum(1 for r in T for v in r if 0 < v < 5)
    G_ref[iid] = {"mod": mode, "celule_mici_reale": small, "are_celule_mici_vizibile": any(d.isdigit() and 0 < int(d) < 5 for r in disp for d in r),
                  "are_suprimate": any(d == "*" for r in disp for d in r), "rotunjit": mode == "rotunjit5",
                  "risc_complementar": mode == "suprimat_primar" and i % 2 == 0 and any(sum(d == "*" for d in r) == 1 for r in disp)}

# ------------------------------------------------------------------ scriere
def dump(name, obj):
    json.dump(obj, open(os.path.join(OUT, name), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


A_all = pack_A(A_train, "antrenament") + pack_A(A_calib, "calibrare") + pack_A(A_final, "final") + pack_A(A_chal, "provocare")
claim_txt = [re.sub(r"W+", "", c["propozitie"].lower())[:120] for c in claims]
A_ref = {a["id"]: {"model_a_extras_afirmatie": any(ct and ct[:60] in re.sub(r"W+", "", a["text"].lower()) for ct in claim_txt)} for a in A_all}
dump("referinta_A.json", A_ref)
dump("itemi_A.json", A_all)
dump("itemi_B.json", B_train + [{"id": item_id("B", f), "sarcina": "B", "set": "final", "doc_id": f["doc_id"], "document": os.path.basename(f["fisier"]), "pagina": f["pagina"],
                                 "text": f["text"], "context_inainte": f["context_inainte"], "context_dupa": f["context_dupa"], "fisier_local": "data/team4/" + f["fisier"],
                                 "url_public": f["url_public"]} for f in B_final])
dump("itemi_C.json", [{"id": item_id("C", f), "sarcina": "C", "set": "final", "doc_id": f["doc_id"], "document": os.path.basename(f["fisier"]), "pagina": f["pagina"],
                       "limba": f["limba"], "text": f["text"], "context_inainte": f["context_inainte"], "context_dupa": f["context_dupa"],
                       "fisier_local": "data/team4/" + f["fisier"], "url_public": f["url_public"]} for f in C_final])
dump("itemi_D.json", D_items); dump("referinta_D.json", D_ref)
dump("itemi_E.json", E_items); dump("referinta_E.json", {"celule": E_ref, "elemente": {"D4": team.get("dims", {}), "nota": "Codurile echipei pentru D4/D5/D7 sunt în team4-engine.js (romania()); comparația se face după blocare."}})
dump("itemi_F.json", F_items); dump("itemi_G.json", G_items); dump("referinta_G.json", G_ref)

sampling = {"versiune": VERSION, "samanta": SEED, "cadru": {"documente_corpus": len(docs), "documente_cu_candidati": len(doc_ids), "propozitii_candidate_dupa_deduplicare": len(frame),
            "criteriu": "propoziții de 40–700 de caractere care conțin un număr de cel puțin două cifre care nu e an"},
            "impartire_documente": {s: sorted(d for d, v in split_of.items() if v == s) for s in ("antrenament", "ghid", "calibrare", "final", "provocare")},
            "straturi_final_A": {k: sum(1 for f in final_pool if strat_key(f) == k) for k in sorted({strat_key(f) for f in final_pool})},
            "esantion_A": {"antrenament": len(A_train), "calibrare": len(A_calib), "final": len(A_final), "provocare": len(A_chal)},
            "esantion_B": {"antrenament_H6": len(B_train), "final_nou": len(B_final), "limitare": "doar 4 documente de politici; separarea e la nivel de propoziție, nu de document"},
            "esantion_C": len(C_final), "esantion_D": len(D_items), "esantion_E": len(E_items), "esantion_F": len(F_items), "esantion_G": len(G_items),
            "blocat": True, "hash_itemi": {n_: hashlib.sha256(open(os.path.join(OUT, n_), "rb").read()).hexdigest() for n_ in sorted(os.listdir(OUT)) if n_.startswith("itemi_")}}
dump("cadru_esantionare.json", sampling)
print(json.dumps({k: v for k, v in sampling.items() if k not in ("impartire_documente", "hash_itemi")}, ensure_ascii=False, indent=1))
