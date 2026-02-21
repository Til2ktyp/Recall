@echo off
echo Recall - Windows Screenshot Tool Installer
echo.

:: Überprüfe ob Python installiert ist
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Fehler: Python ist nicht installiert oder nicht im PATH!
    echo Bitte installiere Python von https://www.python.org
    pause
    exit /b 1
)

echo Python gefunden!
echo.
echo Aktualisiere pip...
python -m pip install --upgrade pip

echo.
echo Installiere Dependencies (mit Binary Wheels)...
pip install --only-binary :all: PyQt5 Pillow screeninfo
pip install pywin32

if %errorlevel% neq 0 (
    echo Versuche alternative Installation...
    pip install PyQt5 Pillow screeninfo pywin32
    
    if %errorlevel% neq 0 (
        echo.
        echo Fehler beim Installieren der Dependencies!
        echo Versuche folgendes in PowerShell als Admin:
        echo.
        echo python -m pip install --upgrade pip setuptools wheel
        echo pip install PyQt5 Pillow screeninfo pywin32
        echo.
        pause
        exit /b 1
    )
)

echo.
echo Post-Installation für pywin32...
python -m pip install --upgrade pywin32
python -m pywin32_postinstall -install >nul 2>&1

echo.
echo Installation abgeschlossen!
echo.
echo Starte Recall...
python recall.py

pause
