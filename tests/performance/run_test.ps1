param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("Load", "Stress", "Spike", "Endurance")]
    [string]$Scenario,

    [string]$JMeterBin = "jmeter"
)

$ErrorActionPreference = "Stop"
$PerfDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$PlansDir = Join-Path $PerfDir "plans"
$ResultsDir = Join-Path $PerfDir "results"

New-Item -ItemType Directory -Path $ResultsDir -Force | Out-Null

$JmxFile = Get-ChildItem -Path $PlansDir -Filter "23120183_${Scenario}_*.jmx" | Select-Object -First 1
if (-not $JmxFile) {
    throw "Test plan not found for scenario: $Scenario"
}

$Timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
$JtlPath = Join-Path $ResultsDir "23120183_${Scenario}_${Timestamp}.jtl"
$HtmlDir = Join-Path $ResultsDir "23120183_${Scenario}_${Timestamp}_html"

Write-Host "Running $Scenario test: $($JmxFile.Name)"
Write-Host "Output JTL: $JtlPath"
Write-Host "Output HTML: $HtmlDir"

Push-Location $PlansDir
try {
    & $JMeterBin -n -t $JmxFile.FullName -l $JtlPath -e -o $HtmlDir
} finally {
    Pop-Location
}
