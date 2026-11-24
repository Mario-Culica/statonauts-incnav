"""Inter-coder agreement (Cohen's kappa) for the two hand-coded validation samples.

N6: 40 random figures extracted by analysis/nlp.py — coder 1 (team analyst) vs coder 2 (independent second pass).
H6: 50 random sentences from the national strategies — automated rule v1 and v2 vs coder 2.
Coder 2 was an AI-assisted second pass (Claude), not a second human; see the note in the output.
Output: analysis/statistica/kappa_validare.json
"""
import json
import os
import sys

import numpy as np
import pandas as pd
from sklearn.metrics import cohen_kappa_score

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data_use_rules import is_attributed, is_stat  # noqa: E402


def kappa_ci(a, b, B=5000, seed=2026):
    a, b = np.asarray(a), np.asarray(b)
    rng = np.random.default_rng(seed); ks = []
    for _ in range(B):
        i = rng.integers(0, len(a), len(a))
        if len(set(a[i]) | set(b[i])) > 1:
            ks.append(cohen_kappa_score(a[i], b[i]))
    k = cohen_kappa_score(a, b) if len(set(a) | set(b)) > 1 else 1.0
    return {"n": int(len(a)), "agreement": round(float((a == b).mean()), 3), "kappa": round(float(k), 3),
            "kappa_CI95_bootstrap": [round(float(x), 3) for x in np.nanpercentile(ks, [2.5, 97.5])] if ks else None}


n6 = pd.read_csv("analysis/nlp/N6_validare_manuala_etichetata.csv")
yr = n6.dropna(subset=["an_corect", "coder2_year_correct"])
h6 = pd.read_csv("analysis/statistica/H6_esantion_dubla_codare.csv")
c2_stat, c2_src = h6["codor2_statistica_FDP(0/1)"].astype(int), h6["codor2_sursa_publica(0/1)"].astype(int)
v2_stat = h6.propozitie.map(is_stat).astype(int)
v2_src = h6.propozitie.map(lambda s: is_stat(s) and is_attributed(s)).astype(int)

out = {
    "coder2": "AI-assisted independent second pass (Claude, Anthropic), not a second human coder. Coder 2 checked "
              "four figures whose value lay outside the stored text window against the source PDF page.",
    "N6_extraction": {
        "value_correct": kappa_ci(n6.valoare_corecta, n6.coder2_value_correct),
        "year_correct": kappa_ci(yr.an_corect, yr.coder2_year_correct),
        "audit_decision_correct": kappa_ci(n6.decizie_audit_corecta, n6.coder2_audit_decision_correct),
        "coder2_precision": {"value": round(float(n6.coder2_value_correct.mean()), 3),
                             "year": round(float(n6.coder2_year_correct.dropna().mean()), 3),
                             "audit_decision": round(float(n6.coder2_audit_decision_correct.mean()), 3)},
        "disagreements": n6.index[(n6.valoare_corecta != n6.coder2_value_correct) |
                                  (n6.decizie_audit_corecta != n6.coder2_audit_decision_correct)].tolist(),
        "reading": "Year and audit decision agree well. 'Value correct' was read differently: coder 1 also judged whether the "
                   "number measures the stated metric (e.g. decisions vs applications); coder 2 judged whether the number "
                   "was read correctly, and verified two values coder 1 could not see in the truncated window. "
                   "A future codebook should separate 'number read correctly' from 'right metric'.",
    },
    "H6_data_use": {
        "rule_v1_attributed_vs_coder2": kappa_ci(h6.clasificare_automata_atribuita, c2_src),
        "rule_v1_false_positives": int(((h6.clasificare_automata_atribuita == 1) & (c2_src == 0)).sum()),
        "coder2_statistical_statements": int(c2_stat.sum()),
        "rule_v2_statistical_vs_coder2": kappa_ci(v2_stat, c2_stat),
        "rule_v2_attributed_vs_coder2": kappa_ci(v2_src, c2_src),
        "reading": "v1 counted any number near an FDP term and any 'IGI' as a source; all 14 v1 attributions were "
                   "'Responsabil: MAI prin IGI' action-plan fields, and only 4 of 50 sentences were statistical statements. "
                   "v2 (analysis/data_use_rules.py) matches coder 2 on this sample. It was tuned on the same sample, so a "
                   "fresh sample is needed for an unbiased estimate.",
    },
}
json.dump(out, open("analysis/statistica/kappa_validare.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
