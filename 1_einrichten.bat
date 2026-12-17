@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo === Stimmklon: Einrichtung (einmalig) ===
echo.
py -3.11 --version >nul 2>&1
if errorlevel 1 (
  echo Python 3.11 wurde nicht gefunden.
  echo Bitte installieren: https://www.python.org/downloads/release/python-3119/
  echo  ^(Windows installer 64-bit, Haken bei "Add python.exe to PATH" setzen^)
  echo Alternativ in der Eingabeaufforderung:  winget install Python.Python.3.11
  pause
  exit /b 1
)
if not exist venv (
  echo Erstelle virtuelle Umgebung ...
  py -3.11 -m venv venv
)
call venv\Scripts\activate.bat
python -m pip install --upgrade pip
echo Installiere PyTorch ^(CPU-Version^) ...
pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu
echo Installiere Chatterbox ...
pip install chatterbox-tts
echo.
echo Fertig. Starte jetzt "2_starten.bat".
echo Beim ersten Start wird das Sprachmodell ^(ca. 3 GB^) heruntergeladen.
pause
