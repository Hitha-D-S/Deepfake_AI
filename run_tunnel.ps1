# DeepShield AI - Serveo Tunnel Keep-Alive Loop
$root = "c:\Users\Hitha D S\OneDrive\Attachments\deepfake_ai"
$tunnelUrlFile = "$root\tunnel_url.txt"

# Find ssh path
$sshPath = "C:\Windows\System32\OpenSSH\ssh.exe"
if (-not (Test-Path $sshPath)) {
    $sshPath = "ssh"
}

while ($true) {
    if (Test-Path $tunnelUrlFile) { Remove-Item $tunnelUrlFile -Force -ErrorAction SilentlyContinue }
    
    # Run serveo tunnel using IPv4 127.0.0.1 instead of localhost to avoid IPv6 resolution issues (502 Bad Gateway)
    & $sshPath -o StrictHostKeyChecking=no -o ExitOnForwardFailure=yes -R 80:127.0.0.1:5000 serveo.net > $tunnelUrlFile 2>&1
    
    # Wait before restarting
    Start-Sleep -Seconds 3
}
