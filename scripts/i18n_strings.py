"""Lists the Romanian data strings that the app pages display, for the English display dictionary.

The data files stay Romanian (they are fingerprinted and read by other code). The pages translate the
displayed text through data/i18n_en.json (exact Romanian string -> English), loaded by i18n.js.

Usage:
  python scripts/i18n_strings.py            list every candidate string (JSON on stdout)
  python scripts/i18n_strings.py --check    report strings missing from data/i18n_en.json (exit 1 if any)
"""
import csv, json, os, re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
if os.name == "nt":  # some paths exceed the Windows 260-character limit
    ROOT = Path("\\\\?\\" + str(ROOT))
A = ROOT / "data/team4/analysis"

# Fields that are identifiers or official titles: never translated.
SKIP_KEYS = {"url", "local_file", "product_title", "canale_url", "cod", "id", "publication_date", "issue_year",
             "dimension", "label", "type", "country"}
RO = re.compile(r"[ăâîșțşţĂÂÎȘȚ]|\b(si|și|de|din|la|pe|cu|nu|sau|fara|doar|pentru|este|sunt|care|lunar|anual|"
                r"trimestrial|nepublicat|necomparabil|neverificat|netestat|idem|pagina|fișier|foaia|cereri|decizii|recensământ|"
                r"suma|ian|pag|prin|metadate|gol|automat|disponibil|apatrizi|celule|fonduri)\b", re.I)
# Romanian public institutions shown by acronym only: expanded in English for display.
ACRONYMS = {"IGI", "INS", "MAI", "ANOFM"}


def walk(x, key, out, src):
    if isinstance(x, dict):
        for k, v in x.items():
            walk(v, k, out, src)
    elif isinstance(x, list):
        for v in x:
            walk(v, key, out, src)
    elif isinstance(x, str) and key not in SKIP_KEYS and (RO.search(x) or (key == "source_org" and x.split()[0] in ACRONYMS)):
        out.setdefault(x, set()).add(f"{src}:{key}")


def collect():
    out = {}
    walk(json.loads((A / "pilot/pilot_tari.json").read_text(encoding="utf-8")), None, out, "pilot_tari.json")
    walk(json.loads((A / "v2/coduri_v2.json").read_text(encoding="utf-8")), None, out, "coduri_v2.json")
    walk(json.loads((A / "app/evidence.json").read_text(encoding="utf-8")), None, out, "evidence.json")
    for path, cols in ((ROOT / "recodare/fisa_recodare_D1-D7.csv", ("statistic",)),
                       (A / "input/coding_sheet_core_statistics.csv", ("statistic",))):
        with open(path, encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                for c in cols:
                    if r.get(c):
                        out.setdefault(r[c], set()).add(f"{path.name}:{c}")
    return out


if __name__ == "__main__":
    S = collect()
    if "--check" in sys.argv:
        D = json.loads((ROOT / "data/i18n_en.json").read_text(encoding="utf-8"))
        missing = [s for s in S if s not in D]
        print(f"{len(S)} candidate strings, {len(D)} in the dictionary, {len(missing)} missing")
        for s in missing:
            print("  missing:", sorted(S[s]), s)
        sys.exit(1 if missing else 0)
    print(json.dumps({s: sorted(v) for s, v in S.items()}, ensure_ascii=False, indent=1))
