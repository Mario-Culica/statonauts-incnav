# Generează narațiunea cu vocea locală Windows „Microsoft Andrei” (ro-RO). Nimic nu pleacă pe internet.
# Intrare: fișier JSON cu o listă de texte. Ieșire: $Out\v000.wav, v001.wav, ...
param([string]$Json, [string]$Out, [double]$Rate = 1.0)
$null = [Windows.Media.SpeechSynthesis.SpeechSynthesizer,Windows.Media.SpeechSynthesis,ContentType=WindowsRuntime]
$null = [Windows.Storage.Streams.DataReader,Windows.Storage.Streams,ContentType=WindowsRuntime]
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Wait-Op($op, [Type]$t) { $task = $asTask.MakeGenericMethod($t).Invoke($null, @($op)); $task.Wait() | Out-Null; $task.Result }
$s = New-Object Windows.Media.SpeechSynthesis.SpeechSynthesizer
$s.Voice = [Windows.Media.SpeechSynthesis.SpeechSynthesizer]::AllVoices | Where-Object { $_.Language -eq 'ro-RO' } | Select-Object -First 1
$s.Options.SpeakingRate = $Rate
New-Item -ItemType Directory -Force $Out | Out-Null
$texts = [IO.File]::ReadAllText($Json, [Text.Encoding]::UTF8) | ConvertFrom-Json
$i = 0
foreach ($t in $texts) {
  $st = Wait-Op ($s.SynthesizeTextToStreamAsync([string]$t)) ([Windows.Media.SpeechSynthesis.SpeechSynthesisStream])
  $r = New-Object Windows.Storage.Streams.DataReader($st.GetInputStreamAt(0))
  $n = Wait-Op ($r.LoadAsync([uint32]$st.Size)) ([uint32])
  $b = New-Object byte[] $n; $r.ReadBytes($b)
  [IO.File]::WriteAllBytes((Join-Path $Out ('v{0:D3}.wav' -f $i)), $b)
  $i++
}
"$i fișiere audio"
