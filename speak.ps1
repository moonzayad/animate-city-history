param([string]$Folder)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Speech
$doc=Get-Content -LiteralPath (Join-Path $Folder 'plan.json') -Raw -Encoding UTF8|ConvertFrom-Json
$s=New-Object System.Speech.Synthesis.SpeechSynthesizer
$s.SelectVoiceByHints([System.Speech.Synthesis.VoiceGender]::Male,[System.Speech.Synthesis.VoiceAge]::Adult,0,[Globalization.CultureInfo]::GetCultureInfo('en-US'))
$s.Rate=-1
$i=0
foreach($scene in $doc.scenes){
 foreach($line in $scene.lines){
 $s.SetOutputToWaveFile((Join-Path $Folder "line$i.wav"))
 $s.Speak([string]$line)
 $s.SetOutputToNull()
 $i++
 }
}
$s.Voice.Name
$s.Dispose()
