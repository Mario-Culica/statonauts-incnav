# IncNav Scanner – parcurge cataloagele publice și scrie un snapshot datat.
# Rulare:  powershell -ExecutionPolicy Bypass -File .\cod\scanner.ps1
# Ieșiri (în cod/): scanner_tempo.csv, scanner_datagov.csv, strat_international.csv (prin colecteaza_ue.ps1)
param([switch]$FaraEurostat)
$here = $PSScriptRoot
$zi = (Get-Date).ToString("yyyy-MM-dd")
$kw = '\b(cetatenie|cetatenia|strain|imigr|emigr|migr|azil|refugi|protectie internationala|protectie temporara|apatrid|ucrain|tara de nastere)'

# 1. INS Tempo: tot catalogul, filtrat după cuvinte-cheie în numele matricei
$tempo = Invoke-RestMethod "http://statistici.insse.ro:8077/tempo-ins/matrix/matrices?lang=ro" -TimeoutSec 120
$hits = $tempo | Where-Object { $_.name -match $kw } | ForEach-Object {
  $pop = if ($_.name -match 'migratiei interne|strain(e|i)? (cunoscute|cu capital)|limb') { "nerelevant (alt sens)" } elseif ($_.name -match '\b(azil|refugi|protectie|apatrid)') { "populatii EGRISS" } elseif ($_.name -match 'imigr|emigr|migr|cetatenie|tara de nastere') { "migranti sau cetatenie (proxy)" } else { "nerelevant (alt sens)" }
  [pscustomobject]@{ data_scanarii = $zi; cod = $_.code; nume = $_.name; clasificare = $pop }
}
$hits | Export-Csv (Join-Path $here "scanner_tempo.csv") -NoTypeInformation -Encoding UTF8
Write-Host ("Tempo: {0} matrice scanate, {1} potriviri de cuvinte-cheie" -f $tempo.Count, @($hits).Count)

# 2. data.gov.ro (CKAN): toate seturile IGI, cu format, licență și data creării
$all = @(); foreach ($s in 0, 100, 200) {
  $r = Invoke-RestMethod "https://data.gov.ro/api/3/action/package_search?fq=organization:inspectoratul-general-pentru-imigrari&rows=100&start=$s" -TimeoutSec 120
  $all += $r.result.results; if ($all.Count -ge $r.result.count) { break } }
$dg = $all | ForEach-Object { [pscustomobject]@{ data_scanarii = $zi; titlu = $_.title; creat = $_.metadata_created; licenta = $_.license_title; formate = (($_.resources | ForEach-Object { $_.format }) -join "/"); descriere_lungime = ("" + $_.notes).Length } }
$dg | Export-Csv (Join-Path $here "scanner_datagov.csv") -NoTypeInformation -Encoding UTF8
Write-Host ("data.gov.ro: {0} seturi IGI" -f $dg.Count)

# 3. Eurostat și UNHCR pentru 31 de țări
if (-not $FaraEurostat) { & (Join-Path $here "colecteaza_ue.ps1") }
