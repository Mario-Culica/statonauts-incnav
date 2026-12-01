"""End-to-end test of IncNav-X on a clean copy.

Copies the inputs IncNav-X needs into a short temporary folder, without any IncNav-X results,
runs integrate.py in full and the tests, then compares the new results with the repository's.
The comparison is written to data/team4/analysis/incnav_x/results/e2e.json.

Usage (from the repository root):  python scripts/e2e_incnavx.py [destination_folder]
The default destination is a new folder in the system temp directory; it is removed afterwards.
On Windows, a short destination avoids the 260-character path limit.
"""
import json, os, shutil, subprocess, sys, tempfile, time
sys.stdout.reconfigure(encoding="utf-8")


def L(p):
    """Long-path form on Windows, plain path elsewhere."""
    p = os.path.abspath(p)
    return "\\\\?\\" + p if os.name == "nt" and not p.startswith("\\\\?\\") else p


SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DST = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else tempfile.mkdtemp(prefix="ix_e2e_")
if os.path.exists(DST):
    shutil.rmtree(L(DST))
for rel in ["data/team4/analysis/v2", "data/team4/analysis/out", "data/team4/analysis/nlp", "data/team4/analysis/ml",
            "data/team4/analysis/tari", "data/team4/analysis/validare", "data/team4/analysis/incnav_x",
            "data/team4/analysis/pilot", "validare/date", "tests"]:
    shutil.copytree(L(os.path.join(SRC, rel)), L(os.path.join(DST, rel)), ignore=shutil.ignore_patterns("results", "__pycache__"))
os.makedirs(os.path.join(DST, "validare", "adnotari"), exist_ok=True)
# keep the observatory registry (the versioned evidence), but none of the computed results
os.makedirs(os.path.join(DST, "data/team4/analysis/incnav_x/results"), exist_ok=True)
shutil.copyfile(L(os.path.join(SRC, "data/team4/analysis/incnav_x/results/observatory_registry.jsonl")),
                os.path.join(DST, "data/team4/analysis/incnav_x/results/observatory_registry.jsonl"))
py = sys.executable
t = time.time()
env = dict(os.environ, PYTHONUTF8="1")
r1 = subprocess.run([py, "data/team4/analysis/incnav_x/integrate.py"], cwd=DST, capture_output=True, text=True, env=env)
r2 = subprocess.run([py, "tests/test_incnavx.py"], cwd=DST, capture_output=True, text=True, env=env)
sp = os.path.join(DST, "data/team4/analysis/incnav_x/results/summary.json")
if not os.path.exists(sp):
    print({"integrate_exit": r1.returncode, "error": r1.stderr[-1500:]})
    sys.exit(1)
a = json.load(open(sp, encoding="utf-8"))
b = json.load(open(L(os.path.join(SRC, "data/team4/analysis/incnav_x/results/summary.json")), encoding="utf-8"))
same = {k: a["tari"][k] == b["tari"][k] for k in a["tari"]}
out = {"integrate_exit": r1.returncode,
       "tests": r2.stdout.strip().splitlines()[-1] if r2.stdout else r2.stderr[-300:],
       "identical_results_per_country": same,
       "identical_integration": a["integrare"]["detectate_de_sistemul_integrat"] == b["integrare"]["detectate_de_sistemul_integrat"],
       "seconds": round(time.time() - t),
       "error": r1.stderr[-800:] if r1.returncode else ""}
json.dump(out, open(L(os.path.join(SRC, "data/team4/analysis/incnav_x/results/e2e.json")), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if len(sys.argv) <= 1:
    shutil.rmtree(L(DST), ignore_errors=True)
print(out)
