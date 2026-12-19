# Standalone fresh calculation with a single engine. No historical logs needed.
param(
 [Parameter(Mandatory)][string]$OutFile,
 [ValidateRange(134,153)][int]$First=134,
 [ValidateRange(134,153)][int]$Last=153,
 [ValidateRange(0,127)][int]$PartFrom=0,
 [ValidateRange(0,127)][int]$PartTo=127,
 [ValidateSet('Shift','Focus','Focus16','Graph')][string]$Engine='Focus',
 [string]$Until=[DateTimeOffset]::UtcNow.AddDays(21).ToString('o')
)
$ErrorActionPreference='Stop'
if ($Last -lt $First -or $PartTo -lt $PartFrom) {throw 'Empty range'}
if ($First -ne $Last -and ($PartFrom -ne 0 -or $PartTo -ne 127)) {throw 'For a subset of parts specify a single span'}
if ($PartFrom -gt 0 -and ($First -lt 149 -or ($First -eq 149 -and $PartFrom -gt 31))) {throw 'First part out of range'}
$stop=[DateTimeOffset]::Parse($Until)
if ($stop -le [DateTimeOffset]::UtcNow) {throw 'Deadline passed'}
$path=$ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($OutFile)
if (Test-Path -LiteralPath $path) {throw 'Please use a new output file'}
$src=switch($Engine) {
    'Shift'   {'../oeis-round4/17-Ruler.cs'}
    'Focus'   {'01-Fast.cs'}
    'Focus16' {'16-01-Fast.cs'}
    'Graph'   {'23-01-Fast.cs'}
}
$file=Join-Path $PSScriptRoot $src
(Get-Process -Id $PID).PriorityClass='BelowNormal'
Add-Type -LiteralPath $file -CompilerOptions '/optimize+'
$solver=if($Engine -eq 'Shift'){[RulerShift]}else{[RulerFocus]}
[IO.File]::Open($path,[IO.FileMode]::CreateNew).Dispose()
"engine=$Engine sha256=$((Get-FileHash -LiteralPath $file).Hash)" | Add-Content -LiteralPath $path -Encoding utf8
foreach ($L in $First..$Last) {
    $parts=if ($L -lt 149){1}elseif($L -eq 149){32}else{128}
    for ($p=$PartFrom; $p -lt $parts -and $p -le $PartTo; $p++) {
        if ([DateTimeOffset]::UtcNow -ge $stop) {throw 'Deadline reached'}
        $status=$solver::Segment(18,134,$L,$p,$parts,4000000000000,$Until,$path)
        if ($status -ne 'EXCLUDED') {throw "Inspect $path at L=$L part=$p/$parts status=$status"}
    }
}
