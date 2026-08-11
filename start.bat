@echo off
title DeepShield AI
setlocal enabledelayedexpansion

:: Extract local network IP
set LOCAL_IP=localhost
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /i "ipv4"') do (
    set val=%%a
    set val=!val:~1!
    for /f "tokens=1" %%b in ("!val!") do set LOCAL_IP=%%b
)

:: Fetch public IP address for localtunnel bypass password
set PUBLIC_IP=Loading...
for /f "delims=" %%p in ('backend\.venv\Scripts\python.exe -c "import urllib.request; print(urllib.request.urlopen('https://api.ipify.org').read().decode())" 2^>nul') do (
    set PUBLIC_IP=%%p
)

echo.
echo  =========================================
echo   DeepShield AI - Starting Servers...
echo  =========================================
echo.

:: Build frontend production bundle
echo [1/3] Building React frontend (optimized production bundle)...
cd /d %~dp0frontend
call npm install --silent
call npm run build
cd /d %~dp0

timeout /t 2 /nobreak >nul

:: Start backend
echo [2/3] Starting Flask backend (serving API + Frontend) on port 5000...
start "DeepShield Backend" cmd /k "cd /d %~dp0backend && (if exist .venv\Scripts\activate.bat (.venv\Scripts\activate.bat) else (python -m venv .venv && .venv\Scripts\activate.bat)) && pip install -r requirements.txt -q && python run.py"

timeout /t 5 /nobreak >nul

:: Start localtunnel
echo [3/3] Starting public internet tunnel on port 5000...
start "DeepShield Internet Tunnel" cmd /k "npx localtunnel --port 5000"

echo.
echo  =============================================================
echo   DeepShield AI is ready for use!
echo  =============================================================
echo.
echo  1. Local Access Link (on this computer):
echo     http://localhost:5000
echo.
echo  2. Network Sharing Link (for other devices on same Wi-Fi):
echo     http://%LOCAL_IP%:5000
echo.
echo  3. Public Internet Link (for anyone, anywhere in the world):
echo     Check the newly opened "DeepShield Internet Tunnel" window!
echo     It will display your public URL (e.g. https://xxx.loca.lt)
echo.
echo     Note: When opening the link for the first time, click
echo     "Click here to submit your public IP" and enter this password:
echo     %PUBLIC_IP%
echo.
echo  =============================================================
echo.
echo  Opening browser at http://localhost:5000...
timeout /t 6 /nobreak >nul
start http://localhost:5000
