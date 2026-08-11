@echo off
title DeepShield Tunnel
color 0D
echo.
echo  ============================================
echo   DeepShield AI - Public Internet Tunnel
echo  ============================================
echo.
echo  Starting public tunnel to port 5000...
echo  Your public URL will appear below.
echo  Keep this window open!
echo.

npx -y localtunnel --port 5000

echo.
echo  Tunnel stopped. Press any key to exit.
pause >nul
