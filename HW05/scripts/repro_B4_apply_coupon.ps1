# Tai hien loi B4: ma SAVE10 (giam 10%) tren don 500000 tra discount_amount am.
# Yeu cau: server dang chay o localhost:3000 va da seed user perf001 (scripts\seed_users.ps1).
$base = "http://localhost:3000"
$login = Invoke-RestMethod -Method Post -Uri "$base/api/login" -ContentType 'application/json' `
  -Body '{"email":"perf001@eshop.com","password":"Perf1234!"}'
$body = @{ code = 'SAVE10'; total_amount = 500000; user_id = $login.user.id } | ConvertTo-Json
Write-Host "REQUEST  POST /api/apply-coupon  $body"
$r = Invoke-RestMethod -Method Post -Uri "$base/api/apply-coupon" -ContentType 'application/json' `
  -Headers @{ Authorization = "Bearer $($login.token)" } -Body $body
Write-Host "RESPONSE"
$r | ConvertTo-Json
Write-Host ""
Write-Host "KY VONG (SRS FR-09): discount_amount = 500000 x 10 / 100 = 50000 ; final_amount = 450000"
Write-Host "THUC TE            : discount_amount = $($r.discount_amount) ; final_amount = $($r.final_amount)"
