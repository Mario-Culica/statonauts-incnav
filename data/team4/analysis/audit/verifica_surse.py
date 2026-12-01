"""Searches the source documents (PDF/HTML in the snapshot) for passages that confirm or contradict the project's methodological claims.
Writes analysis/audit/verificare_surse.json with short excerpts (≤ 300 characters) and the page."""
import json
import re
import sys

import fitz

Q = {
    "IRRS_core_statistics": ("EGRISS/2024-EGRISS_IRRS_FINAL_WEB.pdf", [r"core (?:set of )?(?:statistics|indicators|tables)", r"minimum (?:set|tables)", r"basic (?:tables|statistics)"]),
    "IRRS_dissemination": ("EGRISS/2024-EGRISS_IRRS_FINAL_WEB.pdf", [r"disseminat\w+ .{0,60}(?:online|metadata|regular)"]),
    "IROSS_core": ("EGRISS/International_Recommendations_on_Statelessness_Statistics_Jan_2023_final.pdf", [r"core (?:set of )?(?:statistics|indicators|tables)", r"338", r"339"]),
    "Eurostat_rounding_asylum": ("eurostat_RO/metadata/migr_asyapp_esms_accessed_2026-11-24.pdf", [r"round\w*", r"multiple of 5", r"add up|sum of|additiv"]),
    "Eurostat_rounding_TP": ("eurostat_RO/metadata/migr_asytp_esms_accessed_2026-11-24.pdf", [r"round\w*", r"multiple of 5", r"add up|sum of|additiv"]),
    "Eurostat_rounding_compilers": ("eurostat_RO/metadata/migr_asyapp_esms_an_Compilers_manual.pdf", [r"round\w*", r"multiple of 5"]),
}
out = {}
for key, (path, pats) in Q.items():
    try:
        doc = fitz.open(path)
    except Exception as e:
        out[key] = {"eroare": str(e)}
        continue
    hits = []
    for pno, page in enumerate(doc, 1):
        t = " ".join(page.get_text().split())
        for p in pats:
            for m in re.finditer(p, t, flags=re.I):
                s = max(0, m.start() - 140); e = min(len(t), m.end() + 140)
                hits.append({"pagina": pno, "tipar": p, "fragment": t[s:e]})
                if len(hits) >= 12:
                    break
    out[key] = {"fisier": path, "pagini": len(doc), "potriviri": len(hits), "exemple": hits[:8]}
json.dump(out, open("analysis/audit/verificare_surse.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({k: v.get("potriviri") for k, v in out.items()})
