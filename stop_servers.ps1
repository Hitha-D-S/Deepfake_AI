# DeepShield AI - Service Stopper
$root = "c:\Users\Hitha D S\OneDrive\Attachments\deepfake_ai"

Write-Host ""
Write-Host "=============================================================" -ForegroundColor Red
Write-Host " DeepShield AI - Stopping Background Services" -ForegroundColor Red
Write-Host "=============================================================" -ForegroundColor Red
Write-Host ""

Write-Host "Searching and stopping active backend & tunnel processes..." -ForegroundColor Yellow

$procs = Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like "*run.py*" -or $_.CommandLine -like "*serveo.net*" -or $_.CommandLine -like "*run_tunnel.ps1*" }
$count = 0
foreach ($p in $procs) {
    Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue
    $count++
}

# Stop any ssh processes that might be running serveo
$sshProcs = Get-Process ssh -ErrorAction SilentlyContinue
foreach ($sp in $sshProcs) {
    Stop-Process -Id $sp.Id -Force -ErrorAction SilentlyContinue
    $count++
}

if (Test-Path "$root\tunnel_url.txt") {
    Remove-Item "$root\tunnel_url.txt" -Force -ErrorAction SilentlyContinue
}

Write-Host "Stopped $count processes." -ForegroundColor Green
Write-Host "DeepShield AI servers have been shut down." -ForegroundColor Green
Write-Host "=============================================================" -ForegroundColor Red
Start-Sleep -Seconds 2
