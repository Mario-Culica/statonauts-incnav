# The raw data: where they are and how to get them

The pipeline (`run_all.sh`) reads raw data that do not fit in the repository: 549 files, about 1 GB uncompressed.
- Each file has a row in `DATE_BRUTE_manifest.csv`, with the path, the size and the SHA-256 fingerprint.
- Where they exist, the row also gives the public URL and the ID in the evidence inventory (`_evidenta/inventar_dovezi.csv`).
- All files were accessed on 24.11.2026.

## Three groups

| Group | Contents | Where to get it |
|---|---|---|
| **1. In the repository** | the scripts, the coding inputs, the results, the deliverables, the notebook (93 files) | already here |
| **2. The data package** | 207 open-data files: Eurostat SDMX extracts, the IGI files from data.gov.ro, the list of INS Tempo tables, the UNHCR and data.europa.eu extracts, the collection logs (63.7 MB compressed) | `statonauts_date_brute_2026-11-24.zip`, a GitHub Release of the repository (see below) |
| **3. Public documents** | PDFs and HTML pages of the institutions: IGI reports, press releases, AIDA, UNHCR reports, EGRISS recommendations, ODIN and SPI guides | download them from the source, with the URL in the manifest: `bash descarca_surse.sh` |

The data package does not contain the PDFs of other institutions, because we have no right to redistribute them.
- The manifest gives the official URL of each one.
- A page that has changed since 24.11.2026 will have a different fingerprint, and the script reports it.
- Some URLs, for example on data.unhcr.org, lead to the document page, not directly to the PDF. The script marks them “different”. Download the PDF by hand from that page.
- On 10 Dec 2026 we added 88 source URLs to the manifest, taken from the inventory (`_evidenta/inventar_dovezi.csv`), the collection logs, each saved page's own canonical address, and the links in other saved pages; every address that was inferred rather than recorded was opened to check that it exists. 25 files still have no URL: 6 files of the team (including the withheld figure), which the script skips, and, listed as `fara_url`, 16 captures that failed on 24.11.2026 (UNHCR portal error pages “429 Too Many Requests”, an empty IOM page, an OECD bot-check page, an IGI “page not found”), and 3 PDFs without a stable direct link (the two ODIN methodology guides and the Eurostat compilers' manual).

**Not published at all:**
- the organisers' internal materials (`_brief_datathon/`, `_fisiere_primite/`), given to participants only;
- the figure `analysis/nlp/N5_topicuri_ro.png`, because it contains personal names (marked “withheld” in the manifest).

## Steps for a new analyst

1. Clone the repository and go to `data/team4/`.
2. Download and unzip the data package here:
   ```bash
   curl -LO https://github.com/razvanalecse/statonauts-incnav/releases/download/date-brute-2026-11-24/statonauts_date_brute_2026-11-24.zip
   unzip -o statonauts_date_brute_2026-11-24.zip -x DATE_BRUTE_manifest.csv
   ```
   The folder structure matches the paths in the scripts. The archive also holds an older copy of `DATE_BRUTE_manifest.csv` (without the source URLs added on 10 Dec 2026). `-x DATE_BRUTE_manifest.csv` keeps the repository's copy, and `-o` stops `unzip` from asking before it overwrites a file.
3. Download the public documents: `bash descarca_surse.sh`. The script checks each file against the manifest with SHA-256.
4. Run everything: `bash run_all.sh` (Python ≥ 3.9, tested only on 3.12.10; the packages are pinned in `analysis/requirements.txt`). This rebuilds the original (v1) pipeline.
5. Compute the primary method: `python analysis/v2/metodologie_v2.py`. It writes `analysis/v2/rezultate_v2.json`.
6. Expected results for Romania:
   - **Methodology v2.2 (primary): 47.2**, with a 90% interval of 31.3–67.6 (Bulgaria 55.0, Poland 74.1).
   - **v1 baseline of the `run_all.sh` pipeline: 49.8** (D3 capped at D1 under the ODIN rule), with a 90% interval of 39.7–58.8.

**Check without Python:** from the repository root, run `node scripts/sensibilitate_plafon_odin.js` and `node --test tests/team4.test.cjs`. Both check the v1 baseline.

## Where the data package is published

**Published on 10 Dec 2026** as a GitHub Release: [date-brute-2026-11-24](https://github.com/razvanalecse/statonauts-incnav/releases/tag/date-brute-2026-11-24).

- Link: https://github.com/razvanalecse/statonauts-incnav/releases/download/date-brute-2026-11-24/statonauts_date_brute_2026-11-24.zip
- Public mirror (same file): https://github.com/Mario-Culica/statonauts-incnav/releases/download/date-brute-2026-11-24/statonauts_date_brute_2026-11-24.zip
- Command: `curl -LO https://github.com/razvanalecse/statonauts-incnav/releases/download/date-brute-2026-11-24/statonauts_date_brute_2026-11-24.zip && unzip -o statonauts_date_brute_2026-11-24.zip -x DATE_BRUTE_manifest.csv`
- SHA-256 of the archive: `fa7dd9d6f648a8610fcd0c8c9dc6c177887f0227aee7d0089dd1ad396799d377`
