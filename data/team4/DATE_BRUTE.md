# Datele brute: unde sunt și cum le aduci

Pipeline-ul (`run_all.sh`) citește date brute care nu încap în repo: 549 de fișiere, circa 970 MB necomprimat. Fiecare are un rând în `DATE_BRUTE_manifest.csv`, cu calea, dimensiunea, amprenta SHA-256 și, unde există, URL-ul public și ID-ul din inventarul de dovezi (`_evidenta/inventar_dovezi.csv`). Toate au fost accesate pe 24.11.2026.

## Trei grupuri

| Grup | Ce conține | De unde îl iei |
|---|---|---|
| **1. În repo** | scripturile, intrările de codare, rezultatele, livrabilele, notebook-ul (93 de fișiere) | sunt deja aici |
| **2. Pachetul de date** | 207 fișiere de date deschise: extrase Eurostat SDMX, fișierele IGI de pe data.gov.ro, lista tabelelor INS Tempo, extrasele UNHCR și data.europa.eu, jurnalele de colectare (63,7 MB comprimat) | `statonauts_date_brute_2026-11-24.zip`, publicat separat (vezi mai jos) |
| **3. Documente publice** | PDF-uri și pagini HTML ale instituțiilor: rapoarte IGI, comunicate, AIDA, rapoarte UNHCR, recomandări EGRISS, ghiduri ODIN și SPI | le descarci de la sursă, cu URL-ul din manifest: `bash descarca_surse.sh` |

Pachetul de date nu conține PDF-urile altor instituții, pentru că nu avem dreptul să le redistribuim. Manifestul dă pentru fiecare URL-ul oficial. O pagină care s-a schimbat de la 24.11.2026 va avea altă amprentă, iar scriptul raportează asta. Unele URL-uri, de exemplu pe data.unhcr.org, duc la pagina documentului, nu direct la PDF. Scriptul le marchează „diferit”, iar PDF-ul se descarcă manual de pe pagina respectivă.

**Nu sunt publicate deloc:**
- materialele interne ale organizatorilor (`_brief_datathon/`, `_fisiere_primite/`), primite doar pentru participanți;
- figura `analysis/nlp/N5_topicuri_ro.png`, pentru că conține nume de persoane (marcată „withheld” în manifest).

## Pași pentru un analist nou

1. Clonează repo-ul și intră în `data/team4/`.
2. Dezarhivează aici pachetul de date: `unzip statonauts_date_brute_2026-11-24.zip`. Structura de foldere se potrivește cu căile din scripturi.
3. Descarcă documentele publice: `bash descarca_surse.sh`. Scriptul verifică fiecare fișier cu SHA-256 față de manifest.
4. Rulează totul: `bash run_all.sh` (Python ≥ 3.9; pachetele sunt fixate în `analysis/requirements.txt`).
5. Rezultatul așteptat pentru România: **49,8** (D3 plafonat la D1 după regula ODIN), cu intervalul 90% de 39,7–58,8.

**Verificare fără Python:** `node scripts/sensibilitate_plafon_odin.js` și `node tests/team4.test.cjs`, din rădăcina repo-ului.

## Unde e publicat pachetul de date

**Nepublicat încă.** Pachetul e pregătit local și așteaptă decizia echipei: GitHub Release al repo-ului sau Zenodo (cu DOI). După publicare, treceți aici linkul și amprenta:

- Link: *(de completat după publicare)*
- SHA-256 al arhivei: `fa7dd9d6f648a8610fcd0c8c9dc6c177887f0227aee7d0089dd1ad396799d377`
