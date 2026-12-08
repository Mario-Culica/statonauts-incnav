# Reproducere – Statonauts, IncNav Data Dissemination

Toate datele au fost extrase pe 24 noiembrie 2026.

## Fișiere

- `eurostat.ps1` – funcția `Get-Eurostat`: descarcă orice tabel Eurostat (JSON-stat 2.0) și îl transformă în rânduri plate.
- `ue_protectie_temporara_snapshot.csv` – ultima lună disponibilă, totalul, femeile, minorii și valorile „necunoscut” pentru 31 de țări (`migr_asytpsm`).
- `ue_coerenta_interna_2026-06.csv` – verifică dacă sexele și grupele de vârstă dau totalul (iunie 2026).
- `agent_prompt.md` – protocolul agentului AI pentru Indicatorul 1.

## Pași

1. Date europene (PowerShell):
   ```powershell
   . .\cod\eurostat.ps1
   Get-Eurostat "migr_asytpsm" "geo=RO&citizen=TOTAL&sex=T&age=TOTAL&sinceTimePeriod=2024-01"
   Get-Eurostat "migr_asyappctzm" "geo=RO&citizen=TOTAL&sex=T&age=TOTAL&sinceTimePeriod=2026-05"
   Get-Eurostat "migr_asytpfm" "geo=RO&citizen=TOTAL&sex=T&age=TOTAL&sinceTimePeriod=2026-05"
   ```
2. UNHCR: `https://api.unhcr.org/population/v1/population/?coa=ROM&yearFrom=2018&yearTo=2025`. Atenție: codul UNHCR pentru România e `ROM`, nu `ROU`.
3. INS Tempo, catalogul complet: `http://statistici.insse.ro:8077/tempo-ins/matrix/matrices?lang=ro`. Se filtrează numele matricelor după: cetățenie, străin, imigr, migr, azil, refugi, protecție, apatrid, ucrain.
4. data.gov.ro: `https://data.gov.ro/api/3/action/package_search?q=azil&rows=50`. Fișierele lunare IGI sunt XLSX, cu foile `PT` (permise de protecție temporară) și `CA` (cereri de azil).
5. Agentul: urmezi `agent_prompt.md`.
6. Indicii de canal (diagnosticul C1–C4) se calculează cu formulele din pagină: ponderi egale, C2 și C3 plafonate la C1 (regula ODIN), poarta de protecție cu pragul 5 pentru celulele mici. Scorul dimensiunii (3 indicatori, 7 componente D1–D7) se calculează separat, în `assets/js/team4-engine.js`.

## Limitări cunoscute

- Eurostat poate revizui cifrele lunare, așa că rezultatele sunt valabile pentru data snapshot-ului.
- Notele I1 sunt verificate de un singur codor până la recodarea independentă.
- Cifrele preluate din presă sunt folosite doar ca dovadă că informația există, nu ca statistică oficială.
