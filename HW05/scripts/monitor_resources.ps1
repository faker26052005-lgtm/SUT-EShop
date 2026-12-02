# Ghi tai nguyen cua Node va JMeter (java) + toan may moi $Interval giay ra file CSV.
# Chay trong mot cua so PowerShell rieng, bat TRUOC khi chay JMeter, dung bang Ctrl+C sau khi test xong.
# CPU duoc chuan hoa theo tong so luong logic (giong cot CPU cua Task Manager): 5% ~ 1 nhan tren may 20 luong.
param(
  [string]$Out = "resources.csv",
  [int]$Interval = 10
)
$cores = [Environment]::ProcessorCount
"time,elapsed_s,node_ram_mb,node_cpu_pct,java_ram_mb,java_cpu_pct,sys_cpu_pct,sys_ram_pct" | Set-Content $Out -Encoding ascii

function Get-Snap([string]$name) {
  $p = @(Get-Process -Name $name -ErrorAction SilentlyContinue)
  if ($p.Count -eq 0) { return [pscustomobject]@{ ram = 0.0; cpu = 0.0 } }
  $ram = ($p | Measure-Object -Property WorkingSet64 -Sum).Sum / 1MB
  $cpu = 0.0
  foreach ($x in $p) { try { $cpu += $x.TotalProcessorTime.TotalSeconds } catch {} }
  [pscustomobject]@{ ram = $ram; cpu = $cpu }
}

$t0 = Get-Date; $lastT = $t0
$lastNode = (Get-Snap 'node').cpu
$lastJava = (Get-Snap 'java').cpu
Write-Host "Dang ghi $Out moi $Interval giay ($cores luong logic). Nhan Ctrl+C de dung."
while ($true) {
  Start-Sleep -Seconds $Interval
  $now = Get-Date; $dt = ($now - $lastT).TotalSeconds; $lastT = $now
  $n = Get-Snap 'node'; $j = Get-Snap 'java'
  $nCpu = [math]::Max(0.0, ($n.cpu - $lastNode) / $dt / $cores * 100); $lastNode = $n.cpu
  $jCpu = [math]::Max(0.0, ($j.cpu - $lastJava) / $dt / $cores * 100); $lastJava = $j.cpu
  $sysCpu = (Get-CimInstance Win32_PerfFormattedData_PerfOS_Processor -Filter "Name='_Total'").PercentProcessorTime
  $os = Get-CimInstance Win32_OperatingSystem
  $sysRam = (1 - $os.FreePhysicalMemory / $os.TotalVisibleMemorySize) * 100
  $line = [string]::Format([cultureinfo]::InvariantCulture, '{0},{1},{2:F1},{3:F1},{4:F1},{5:F1},{6},{7:F1}',
    $now.ToString('HH:mm:ss'), [int]($now - $t0).TotalSeconds, $n.ram, $nCpu, $j.ram, $jCpu, $sysCpu, $sysRam)
  Add-Content $Out $line -Encoding ascii
  Write-Host $line
}
