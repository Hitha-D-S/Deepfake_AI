# DeepShield AI - Service Launcher
$root = "c:\Users\Hitha D S\OneDrive\Attachments\deepfake_ai"

Write-Host ""
Write-Host "=============================================================" -ForegroundColor Cyan
Write-Host " DeepShield AI - Detached Service Launcher" -ForegroundColor Cyan
Write-Host "=============================================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "[1/4] Cleaning up existing sessions..." -ForegroundColor Yellow
$procs = Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like "*run.py*" -or $_.CommandLine -like "*serveo.net*" -or $_.CommandLine -like "*run_tunnel.ps1*" }
foreach ($p in $procs) {
    Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue
}
# Stop any ssh processes that might be running serveo
$sshProcs = Get-Process ssh -ErrorAction SilentlyContinue
foreach ($sp in $sshProcs) {
    Stop-Process -Id $sp.Id -Force -ErrorAction SilentlyContinue
}
Start-Sleep -Seconds 1

Write-Host "[2/4] Fetching local network IP address..." -ForegroundColor Yellow
$localIP = (Get-NetIPAddress -InterfaceAlias "Wi-Fi", "Ethernet" -AddressFamily IPv4 -ErrorAction SilentlyContinue | Where-Object { $_.IPAddress -notlike "127.*" -and $_.IPAddress -notlike "169.254.*" } | Select-Object -First 1).IPAddress
if (-not $localIP) {
    $localIP = (Get-NetIPAddress -AddressFamily IPv4 | Where-Object { $_.IPAddress -notlike "127.*" -and $_.IPAddress -notlike "169.254.*" } | Select-Object -First 1).IPAddress
}
if (-not $localIP) { $localIP = "localhost" }
$localIP = $localIP.Trim()
Write-Host "      Local Network IP: $localIP" -ForegroundColor Green

Write-Host "[3/4] Launching Flask backend (Production mode) in detached background process..." -ForegroundColor Yellow
# Disable FLASK_DEBUG to prevent the file-watcher reloader from restarting the server when users upload files
$backendCmd = 'cmd.exe /c "set FLASK_DEBUG=0 && "' + $root + '\backend\.venv\Scripts\python.exe" "' + $root + '\backend\run.py""'
Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = $backendCmd; CurrentDirectory = "$root\backend" } > $null

# Verify backend starts up using robust TCP socket check
Write-Host "      Verifying backend port 5000 is listening..." -ForegroundColor Yellow
$backendReady = $false
for ($i = 0; $i -lt 15; $i++) {
    Start-Sleep -Seconds 1
    $tcpClient = New-Object System.Net.Sockets.TcpClient
    try {
        $asyncResult = $tcpClient.BeginConnect("127.0.0.1", 5000, $null, $null)
        $wait = $asyncResult.AsyncWaitHandle.WaitOne(1000)
        if ($wait -and $tcpClient.Connected) {
            $backendReady = $true
            $tcpClient.Close()
            break
        }
    } catch {}
    if ($tcpClient) { $tcpClient.Close() }
}

if (-not $backendReady) {
    Write-Host "      Warning: Backend server did not respond on port 5000 yet." -ForegroundColor Red
} else {
    Write-Host "      Backend successfully running on port 5000." -ForegroundColor Green
}

Write-Host "[4/4] Launching public tunnel keep-alive loop..." -ForegroundColor Yellow
$tunnelUrlFile = "$root\tunnel_url.txt"
if (Test-Path $tunnelUrlFile) { Remove-Item $tunnelUrlFile -Force -ErrorAction SilentlyContinue }

$tunnelCmd = 'powershell.exe -NoProfile -ExecutionPolicy Bypass -File "' + $root + '\run_tunnel.ps1"'
Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = $tunnelCmd; CurrentDirectory = $root } > $null

Write-Host "      Waiting for tunnel URL to generate..." -ForegroundColor Yellow
$tunnelUrl = $null
for ($i = 0; $i -lt 15; $i++) {
    Start-Sleep -Seconds 1
    if (Test-Path $tunnelUrlFile) {
        $content = Get-Content $tunnelUrlFile -Raw
        if ($content -match "Forwarding HTTP traffic from\s+(https?://\S+)") {
            $tunnelUrl = $Matches[1].Trim()
            break
        }
    }
}

Write-Host "`n=============================================================" -ForegroundColor Yellow
Write-Host "  DeepShield AI is LIVE and Running in Background!" -ForegroundColor Green
Write-Host "=============================================================" -ForegroundColor Yellow
Write-Host ""
Write-Host " 1. LOCAL ACCESS (This PC only):"
Write-Host "    http://localhost:5000" -ForegroundColor Cyan
Write-Host ""
Write-Host " 2. SAME WIFI / LAN (Other devices on your network):"
Write-Host "    http://$($localIP):5000" -ForegroundColor Cyan
Write-Host ""
if ($tunnelUrl) {
    Write-Host " 3. PUBLIC ACCESS (Anyone, anywhere, on any WiFi):"
    Write-Host "    $($tunnelUrl)" -ForegroundColor Green
    Write-Host ""
    Write-Host "    No password or IP address required! Just click the link." -ForegroundColor Green
} else {
    Write-Host " 3. PUBLIC ACCESS:"
    Write-Host "    Could not auto-retrieve public URL. Please check tunnel_url.txt" -ForegroundColor Red
}
Write-Host ""
Write-Host "=============================================================" -ForegroundColor Yellow
Write-Host " The servers are running in the background."
Write-Host " You can close this window and your IDE (Antigravity)."
Write-Host " The web app will remain accessible."
Write-Host ""
Write-Host " To STOP the servers at any time, run:"
Write-Host " stop_servers.bat" -ForegroundColor Red
Write-Host "=============================================================" -ForegroundColor Yellow

if ($tunnelUrl) {
    Start-Process $tunnelUrl
} else {
    Start-Process "http://localhost:5000"
}
