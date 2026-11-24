# Colecteaza stratul international (Eurostat + UNHCR) pentru 31 de tari UE/SEE si anii 2022-2026.
# Rezultat: cod/strat_international.json (folosit de pagina) + cod/strat_international.csv
param([string]$Out = (Join-Path $PSScriptRoot "strat_international"))
. (Join-Path $PSScriptRoot "eurostat.ps1")
$geos = "AT BE BG CY CZ DE DK EE EL ES FI FR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK IS LI NO CH".Split(" ")
$g = ($geos | ForEach-Object { "geo=$_" }) -join "&"
# element din cos -> tabel Eurostat, filtre, frecventa
$tables = [ordered]@{
  bpi_stoc   = @("migr_resvalid",   "citizen=TOTAL&duration=TOTAL&reason=RFG&reason=SPROT", "A")
  decizii    = @("migr_asydcfstq",  "citizen=TOTAL&sex=T&age=TOTAL&decision=TOTAL", "Q")
  naturalizari = @("migr_acq",      "citizen=TOTAL&sex=T&age=TOTAL&agedef=COMPLET", "A")
  cereri     = @("migr_asyappctzm", "citizen=TOTAL&sex=T&age=TOTAL&applicant=FRST", "M")
  asteptare  = @("migr_asypenctzm", "citizen=TOTAL&sex=T&age=TOTAL", "M")
  minori     = @("migr_asyunaa",    "citizen=TOTAL&sex=T&age=TOTAL", "A")
  pt_stoc    = @("migr_asytpsm",    "citizen=TOTAL&sex=T&age=TOTAL", "M")
  pt_noi     = @("migr_asytpfm",    "citizen=TOTAL&sex=T&age=TOTAL", "M")
  apatrizi   = @("migr_pop1ctz",    "citizen=STLS&sex=T&age=TOTAL", "A")
  apatrizi_sa = @("migr_asyappctzm","citizen=STLS&sex=T&age=TOTAL&applicant=FRST", "M")
}
$res = @{}; foreach ($c in $geos) { $res[$c] = [ordered]@{} }
foreach ($k in $tables.Keys) {
  $t = $tables[$k]
  Write-Host "$k <- $($t[0])"
  $rows = Get-Eurostat $t[0] "$($t[1])&$g&sinceTimePeriod=2022"
  foreach ($c in $geos) {
    $cr = @($rows | Where-Object { $_.geo -eq $c } | Sort-Object time)
    $cov = [ordered]@{}
    foreach ($y in 2022..2026) { $cov["$y"] = @($cr | Where-Object { $_.time -like "$y*" } | Select-Object -ExpandProperty time -Unique).Count }
    $last = $cr | Select-Object -Last 1
    $res[$c][$k] = [ordered]@{ t = $t[0]; f = $t[2]; latest = $(if ($last) { $last.time } else { $null }); v = $(if ($last) { $last.value } else { $null }); cov = $cov }
  }
}
# UNHCR: refugiati si apatrizi, 2025 (coa_iso)
$iso = @{AT="AUT";BE="BEL";BG="BGR";CY="CYP";CZ="CZE";DE="DEU";DK="DNK";EE="EST";EL="GRC";ES="ESP";FI="FIN";FR="FRA";HR="HRV";HU="HUN";IE="IRL";IT="ITA";LT="LTU";LU="LUX";LV="LVA";MT="MLT";NL="NLD";PL="POL";PT="PRT";RO="ROU";SE="SWE";SI="SVN";SK="SVK";IS="ISL";LI="LIE";NO="NOR";CH="CHE"}
$u = Invoke-RestMethod "https://api.unhcr.org/population/v1/population/?limit=1000&yearFrom=2025&yearTo=2025&coa_all=true" -TimeoutSec 120
foreach ($c in $geos) {
  $it = $u.items | Where-Object { $_.coa_iso -eq $iso[$c] } | Select-Object -First 1
  $res[$c]["unhcr"] = [ordered]@{ refugees = $(if ($it) { $it.refugees } else { $null }); stateless = $(if ($it) { $it.stateless } else { $null }) }
}
$json = $res | ConvertTo-Json -Depth 6 -Compress
[IO.File]::WriteAllText("$Out.json", $json, (New-Object Text.UTF8Encoding($false)))
$flat = foreach ($c in $geos) { foreach ($k in $tables.Keys) { $e = $res[$c][$k]; [pscustomobject]@{ geo=$c; element=$k; tabel=$e.t; frecventa=$e.f; ultima_perioada=$e.latest; valoare=$e.v; p2022=$e.cov["2022"]; p2023=$e.cov["2023"]; p2024=$e.cov["2024"]; p2025=$e.cov["2025"]; p2026=$e.cov["2026"] } } }
$flat | Export-Csv "$Out.csv" -NoTypeInformation -Encoding UTF8
"ok: $((Get-Item "$Out.json").Length) bytes"
