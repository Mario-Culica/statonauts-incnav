# Descarca un tabel Eurostat (JSON-stat 2.0) si il transforma in randuri plate (o celula = un rand).
# Folosire:  . .\eurostat.ps1 ;  Get-Eurostat "migr_asytpsm" "geo=RO&citizen=TOTAL&sex=T&age=TOTAL"
function Get-Eurostat {
  param([string]$Table, [string]$Query)
  $url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/$Table`?$Query&format=JSON&lang=EN"
  $j = Invoke-RestMethod $url -TimeoutSec 120
  $ids = @($j.id); $size = @($j.size)
  # pentru fiecare dimensiune: lista de coduri ordonata dupa pozitie
  $codes = @{}
  foreach ($d in $ids) {
    $idx = $j.dimension.$d.category.index
    $codes[$d] = @($idx.PSObject.Properties | Sort-Object { [int]$_.Value } | ForEach-Object { $_.Name })
  }
  $rows = New-Object System.Collections.Generic.List[object]
  foreach ($p in $j.value.PSObject.Properties) {
    $k = [int]$p.Name; $row = [ordered]@{}
    for ($i = $ids.Count - 1; $i -ge 0; $i--) {
      $n = [int]$size[$i]; $row[$ids[$i]] = $codes[$ids[$i]][$k % $n]; $k = [math]::Floor($k / $n)
    }
    $row["value"] = [double]$p.Value
    $row["updated"] = $j.updated
    $rows.Add([pscustomobject]$row)
  }
  return $rows
}
