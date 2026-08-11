@echo off
title Stop DeepShield AI Servers
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0stop_servers.ps1"
