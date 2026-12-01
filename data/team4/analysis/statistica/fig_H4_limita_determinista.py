"""H4 după audit (AUD-05): diferența anuală IGI − Eurostat față de limita deterministă de rotunjire ±24.
Valorile reale sunt întregi; Eurostat rotunjește fiecare lună la multiplu de 5, deci o lună e greșită cu cel mult 2,
iar un an (12 luni) cu cel mult ±24. Doar diferențele din afara benzii nu pot veni din rotunjire.
Intrare: H4_coerenta_anuala.csv (aceeași ca în statistica.py). Ieșire: H4_limita_determinista.png."""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, "H4_coerenta_anuala.csv"), encoding="utf-8-sig")))
ani = [int(r["an"]) for r in rows]
dif = [int(r["dif_IGI_Eurostat"]) for r in rows]
LIM = 24
fig, ax = plt.subplots(figsize=(7.5, 4.2), dpi=150)
ax.axhspan(-LIM, LIM, color="#D3EBE8", label="explainable by rounding (±24)")
ax.axhline(0, color="#4F656C", lw=0.8)
for a, d in zip(ani, dif):
    out = abs(d) > LIM
    ax.scatter(a, d, s=90, color="#B4361B" if out else "#0C6A66", zorder=3)
    ax.annotate(f"{d:+d}" + (" · outside the limit" if out else " · within the limit"), (a, d), textcoords="offset points", xytext=(10, -4), fontsize=10)
ax.set_xticks(ani)
ax.set_xlim(min(ani) - 0.5, max(ani) + 0.9)
ax.set_ylim(-35, 85)
ax.set_ylabel("IGI − Eurostat monthly sum (asylum applications / year)")
ax.set_title("H4. Annual difference vs the deterministic rounding limit", fontsize=11, fontweight="bold")
ax.legend(loc="upper left", frameon=False, fontsize=9)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.text(0.01, 0.01, "Source: H4_coerenta_anuala.csv (IGI: annual analyses; Eurostat migr_asyappctzm). Limit: 12 months × 2 = 24 (audit 28 Nov 2026, AUD-05).", fontsize=7, color="#4F656C")
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(os.path.join(HERE, "H4_limita_determinista.png"))
print("scris H4_limita_determinista.png")
