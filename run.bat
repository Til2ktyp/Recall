@echo off
:: Starte Recall im Hintergrund ohne Fenster

REM Überprüfe ob Python installiert ist
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo Fehler: Python ist nicht installiert!
    pause
    exit /b 1
)

REM Starte das Programm mit invisibly
start pythonw recall.py

REM Minimiere das Fenster (optional)
timeout /t 2 /nobreak
