# Acordul dintre doi codori pe nota 0–3 (kappa Cohen simplu și ponderat pătratic).
# Folosire: powershell -ExecutionPolicy Bypass -File .\cod\kappa.ps1 -A .\cod\codare_echipa_RO_2026.csv -B .\cod\fisa_recodare_completata.csv
param([Parameter(Mandatory)][string]$A, [Parameter(Mandatory)][string]$B, [string]$Col = "nota")
$rowsA = Import-Csv $A; $rowsB = Import-Csv $B
$pairs = foreach ($r in $rowsA) { $o = $rowsB | Where-Object { $_.statistica -eq $r.statistica } | Select-Object -First 1
  if ($o -and "$($o.$Col)" -ne "") { [pscustomobject]@{ s = $r.statistica; x = [int]$r.$Col; y = [int]$o.$Col } } }
$n = @($pairs).Count; if ($n -eq 0) { Write-Host "Nicio pereche comună."; exit 1 }
$k = 4; $obs = New-Object 'double[,]' $k, $k
foreach ($p in $pairs) { $obs[$p.x, $p.y] += 1 }
$ra = 0..3 | ForEach-Object { $i = $_; (0..3 | ForEach-Object { $obs[$i, $_] } | Measure-Object -Sum).Sum }
$cb = 0..3 | ForEach-Object { $j = $_; (0..3 | ForEach-Object { $obs[$_, $j] } | Measure-Object -Sum).Sum }
$po = (0..3 | ForEach-Object { $obs[$_, $_] } | Measure-Object -Sum).Sum / $n
$pe = (0..3 | ForEach-Object { $ra[$_] * $cb[$_] } | Measure-Object -Sum).Sum / ($n * $n)
$kappa = if ($pe -lt 1) { ($po - $pe) / (1 - $pe) } else { 1 }
$num = 0; $den = 0
foreach ($i in 0..3) { foreach ($j in 0..3) { $w = [math]::Pow($i - $j, 2) / 9; $num += $w * $obs[$i, $j]; $den += $w * $ra[$i] * $cb[$j] / $n } }
$kw = if ($den -gt 0) { 1 - $num / $den } else { 1 }
"Perechi: {0}; acord exact: {1:P0}; kappa Cohen: {2:N2}; kappa ponderat pătratic: {3:N2}" -f $n, $po, $kappa, $kw
"Dezacorduri:"; $pairs | Where-Object { $_.x -ne $_.y } | Format-Table s, x, y -AutoSize
