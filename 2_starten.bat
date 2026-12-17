@echo off
chcp 65001 >nul
title Stimmklon - by Anton Pfaller
cd /d "%~dp0"
echo.
echo  ============================================================
echo.
echo     S T I M M K L O N   -   Text zu Sprache (offline)
echo.
echo     entwickelt von Anton Pfaller
echo.
echo  ============================================================
echo.
if not exist venv (
  echo Bitte zuerst "1_einrichten.bat" ausfuehren.
  pause
  exit /b 1
)
echo  Starte Programm ... ^(Modell wird geladen, bitte Fenster offen lassen^)
echo.
call venv\Scripts\activate.bat
python stimmklon.py
if errorlevel 1 pause
