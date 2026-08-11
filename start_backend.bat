@echo off
title DeepShield Backend Server
color 0A
echo.
echo  ============================================
echo   DeepShield AI - Backend Server
echo  ============================================
echo.
echo  Starting Flask backend on port 5000...
echo  Press Ctrl+C to stop the server.
echo.

set FLASK_DEBUG=0
cd /d "c:\Users\Hitha D S\OneDrive\Attachments\deepfake_ai\backend"
"c:\Users\Hitha D S\OneDrive\Attachments\deepfake_ai\backend\.venv\Scripts\python.exe" run.py

echo.
echo  Server stopped unexpectedly. Press any key to exit.
pause >nul
