param(
  [Parameter(Mandatory=$true)][string]$Jtl,
  [string]$Out = "timeline.csv",
  [int]$Bucket = 10
)
# Doc .jtl theo tung dong, gop thanh moi $Bucket giay mot dong.
# Xu ly dung dong loi: truong failureMessage co dau ngoac kep va xuong dong ben trong.
$sr = [System.IO.StreamReader]::new((Resolve-Path $Jtl).Path)
$h = $sr.ReadLine().Split(',')
$iTs  = [array]::IndexOf($h,'timeStamp')
$iEl  = [array]::IndexOf($h,'elapsed')
$iOk  = [array]::IndexOf($h,'success')
$iThr = [array]::IndexOf($h,'allThreads')
if (($iTs,$iEl,$iOk,$iThr) -contains -1) { throw "Thieu cot trong header: $($h -join ',')" }
$splitter = ',(?=(?:[^"]*"[^"]*")*[^"]*$)'
$b = @{}; $t0 = $null
while (($line = $sr.ReadLine()) -ne $null) {
  if ($line.IndexOf('"') -ge 0) {
    # dong co ngoac kep: noi cac dong tiep theo cho den khi so dau " chan
    while ((($line.Length - $line.Replace('"','').Length) % 2) -eq 1) {
      $next = $sr.ReadLine()
      if ($null -eq $next) { break }
      $line = $line + "`n" + $next
    }
    $f = [regex]::Split($line, $splitter)
  } else {
    $f = $line.Split(',')
  }
  if ($f.Length -le $iThr) { continue }
  $ts = [int64]$f[$iTs]
  if ($null -eq $t0) { $t0 = $ts }
  $k = [int]([math]::Floor(($ts - $t0) / 1000 / $Bucket) * $Bucket)
  if (-not $b.ContainsKey($k)) {
    $b[$k] = @{ n=0; sum=0L; err=0; thr=0L; max=0; h=[System.Collections.Generic.Dictionary[int,int]]::new() }
  }
  $x = $b[$k]; $e = [int]$f[$iEl]
  $x.n++; $x.sum += $e; $x.thr += [int]$f[$iThr]
  if ($f[$iOk] -ne 'true') { $x.err++ }
  if ($e -gt $x.max) { $x.max = $e }
  if ($x.h.ContainsKey($e)) { $x.h[$e]++ } else { $x.h[$e] = 1 }
}
$sr.Close()
function Pct($x, $p) {
  $need = [math]::Ceiling($x.n * $p); $c = 0
  foreach ($v in ($x.h.Keys | Sort-Object)) { $c += $x.h[$v]; if ($c -ge $need) { return $v } }
}
$rows = foreach ($k in ($b.Keys | Sort-Object)) {
  $x = $b[$k]
  [pscustomobject]@{
    sec = $k; samples = $x.n; rps = [math]::Round($x.n / $Bucket, 1)
    avg_ms = [math]::Round($x.sum / $x.n, 1); p95_ms = Pct $x 0.95; p99_ms = Pct $x 0.99
    max_ms = $x.max; errors = $x.err; avg_threads = [math]::Round($x.thr / $x.n)
  }
}
$rows | Export-Csv $Out -NoTypeInformation
"Xong: $Out ($($rows.Count) dong, tong loi = $(($rows | Measure-Object errors -Sum).Sum))"
