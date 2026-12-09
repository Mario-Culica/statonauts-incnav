# For a colleague: how to take over and continue the project

*English translation of `docs/echipa/PENTRU_COLEG.md`.*

State at 28.11.2026, with the figures updated to methodology v2.2 (1.12.2026).

**Current results (v2.2, primary):**
- Romania: **47.2** (90% interval 31.3–67.6; P(≥ 50) = 0.38).
- The 3 indicators: I1 77.5 · I2 39.6 · I3 24.4.
- Bulgaria 55.0, Poland 74.1 (AI-assisted coding, checked blind by two people and adjudicated).
- The intervention path: 47.2 → 84.6 (12) → 92.9 (14) → 100 (18).
- Source: `data/team4/analysis/v2/rezultate_v2.json`.

**History:**
- v1 49.8 (I1 58.4 · I2 45.2 · I3 48.4; interval 39.7–58.8). With all 14 v1 interventions, the v1 simulator reaches 100.
- v2 45.7, v2.1 43.7.
- v1 stays the baseline of the original pipeline.

The full audit is in `data/team4/deliverables/AUDIT_REPORT.md`.

## 1. The code

```bash
git config --global core.longpaths true      # on Windows, before cloning
git clone https://github.com/razvanalecse/statonauts-incnav.git
cd statonauts-incnav
```

Replace `<owner>` with the account that hosts the repository.

## 2. The raw data (not in git)

The full snapshot of 24.11.2026 is attached to the private Release **`date-2026-11-24`** of the team's working repository (`Mario-Culica/statonauts-incnav`, access on request; the public repository does not hold the raw data):
- the file `statonauts_instantaneu_complet_2026-11-24.zip` (≈ 614 MB; 1 GB unzipped; 450 files);
- the fingerprints are in `MANIFEST_instantaneu.csv`;
- the SHA-256 of the archive: `106516f15dba53811a4173792d8de0c28e378ce14f688292ee6f8bf56d723464`.

```bash
gh release download date-2026-11-24 -R Mario-Culica/statonauts-incnav
# unzip the contents into data/team4/ (next to run_all.sh), so that data/team4/eurostat_RO/, data/team4/IGI/ … exist
```

**Not in the archive:**
- the organisers' materials (`_brief_datathon`, `_fisiere_primite`);
- the 3 UNHCR documents in `UNHCR/rapoarte_primite_de_la_echipa`.

The 3 UNHCR documents are **public** on data.unhcr.org. We checked on 29.11.2026 that their SHA-256 fingerprint is identical to the copy we received. The links are in `data/team4/analysis/input/documente_unhcr_publice.csv`. To get the full NLP corpus (116 documents), download them into the right paths with `python analysis/input/descarca_documente_unhcr.py` (from `data/team4/`).

The archive is private because it contains documents of other institutions, which are not published.

**The evidence for the Bulgaria–Poland pilot** is in the same Release, separately:
- the file `statonauts_pilot_BG_PL_dovezi_2026-11-28.zip` (≈ 17 MB);
- 57 official files downloaded on 28.11.2026, plus `manifest_dovezi.csv` with the SHA-256 and the source link of each;
- the SHA-256 of the archive: `7f7f2bff8bf15bcdd6139d578f31780015dcda5e487a09db25b1f97639f8baad`.

```bash
gh release download date-2026-11-24 -R Mario-Culica/statonauts-incnav -p "statonauts_pilot_BG_PL*"
# unzip anywhere; open the file named in the reason of each cell in pilot.html (the paths are those in the manifest)
```

Use them when you check the pilot coding. The Bulgarian agency overwrites its files every month, so the site no longer shows exactly what we coded. You do not need them for the scores (`pages/pilot.html`): `data/team4/analysis/pilot/pilot_tari.json` is enough there.

## 3. Running the analyses

Python 3.12 (tested on 3.12.10, Windows 11). From `data/team4`:

```bash
python -m venv analysis/.venv
analysis/.venv/Scripts/python -m pip install -r analysis/requirements.txt    # Linux/macOS: analysis/.venv/bin/python
bash run_all.sh
python analysis/v2/metodologie_v2.py    # methodology v2.2 (primary) → analysis/v2/rezultate_v2.json
```

**What to expect:**
- `run_all.sh` takes about 6 minutes. It rebuilds the original pipeline, whose Romania result is the v1 baseline 49.8.
- `metodologie_v2.py` gives the primary v2.2 result: Romania 47.2, Bulgaria 55.0, Poland 74.1.
- `run_all.sh` was tested on 28.11.2026 exactly as above (fresh clone plus the Release archive): exit 0, results identical to those in the repository.
- The only difference is the NLP corpus: 113 documents instead of 116 if you do not download the 3 public UNHCR documents (see above).

**Notes:**
- `run_all.sh` sets UTF-8 itself and uses `python -m nbconvert`.
- On Windows, you may get a “path too long” error (the 260-character limit). Then copy `data/team4` to a short folder (for example `C:\st`) and run it from there.
- The exact versions are in `analysis/requirements-lock-py312-windows.txt`.

## 4. The app

The pages read JSON files, so they need a local server. From the repository root:

```bash
python -m http.server 8769
# then http://localhost:8769/index.html
```

The app is in English. The nav shows English page names, but the file names are unchanged (for example, “Explorer” is `pages/explorator.html`). A Romanian backup of the app is in `_legacy/app_ro_2026-12-01/`.

**Quick checks:**
- `pages/reproducere.html` and `pages/audit.html`, in the browser.
- `python scripts/verify_app_figures.py` checks the figures shown in every page against the result files (it needs the server on port 8770).

**Rebuilding:**
- the pitch data: `python scripts/build_wow_data.py`;
- the “Analysis” page: `python scripts/build_analysis.py`.

## 5. Where things are

| What | Where |
|---|---|
| The scoring engine (app) | `assets/js/team4-engine-v2.js` (v2.2, primary, 18 interventions); `assets/js/team4-engine.js` (v1 baseline, 3 indicators, 14 interventions) |
| Methodology v2.2 | `data/team4/analysis/v2/metodologie_v2.py` → `rezultate_v2.json` |
| The Python analyses | `data/team4/analysis/*.py`; audit: `audit_v2.py` |
| Results | `data/team4/analysis/out/`, `statistica/`, `audit/` … |
| Deliverables | `data/team4/deliverables/` (the one-page card, rationale, analyses, replication); Romanian versions in `data/team4/deliverables/ro/` |
| What has changed | `data/team4/deliverables/CHANGELOG_EN.md` (Romanian: `CHANGELOG.md`) |
| What is left | `data/team4/deliverables/AUDIT_TASKS.md`, `OUTSTANDING_VALIDATION.md` |
| The sources, figure by figure | `cod/registru_surse.md` |
| The version before the audit | `data/team4/_legacy/2026-11-27_inainte_de_audit/` |
| The pitch | `deck/pitch-10min/index.html` (10 minutes); the script: `deck/pitch-10min/SPEECH_EN.md`; the Romanian speaking guide: `deck/pitch-10min/CUM_SA_VORBESTI.md` |

## 6. What to do next

1. **Human recoding** (the most important): fill in the form in `pages/recodare.html` without looking at the team's coding, then run `node recodare/kappa_recodare.js`.
2. **The new NLP annotation**, following the protocol in `OUTSTANDING_VALIDATION.md` (two people, not AI).
3. Rehearse the pitch with the v2.2 figures: 47.2 → 84.6 (12) → 92.9 (14) → 100 (18). (The historical v1 path was 49.8 → 88.8 → 97.1 → 100.)

**Rules kept throughout the project:**
- Only real data, checked at source.
- “Unpublished” does not mean 0.
- No personal names: the NMF topic with names is redacted automatically, and the image `N5_topicuri_ro.png` is not uploaded.
- AI-assisted, simulated and synthetic material stays labelled, and nothing is presented as human-validated until two people have checked it.
