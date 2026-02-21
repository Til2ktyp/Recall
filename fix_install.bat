@echo off
REM Recall - Automatische Fix für Pillow Installation Fehler
REM Führt aus: elevated Administrator Befehle

echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║  Recall - Pillow Installation Fix                      ║
echo ║  Dieser Script behebt Installationsfehler              ║
echo ╚════════════════════════════════════════════════════════╝
echo.

REM Überprüfe Admin-Rechte
>nul 2>&1 "%SYSTEMROOT%\system32\cacls.exe" "%SYSTEMROOT%\system32\config\system"

if '%errorlevel%' NEQ '0' (
    echo ⚠️ Dieser Script benötigt Administrator-Rechte!
    echo.
    echo Bitte starten Sie PowerShell als Administrator und führen aus:
    echo.
    echo    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
    echo    python -m pip install --upgrade pip setuptools wheel
    echo    pip install PyQt5 Pillow screeninfo
    echo.
    pause
    goto end
)

echo ✅ Administrator-Rechte bestätigt!
echo.

REM Schritt 1: Python Version
echo 🐍 Überprüfe Python...
python --version
if %errorlevel% neq 0 (
    echo ❌ Python nicht gefunden!
    echo Installiere Python von https://www.python.org
    pause
    goto end
)
echo.

REM Schritt 2: Upgrade pip, setuptools, wheel
echo 🔧 Aktualisiere pip und Build-Tools...
python -m pip install --upgrade pip setuptools wheel
if %errorlevel% neq 0 (
    echo ⚠️ Fehler beim Upgraden - aber versuche weiterzumachen...
)
echo.

REM Schritt 3: Installiere Binary Wheels (kein Build nötig)
echo 📦 Installiere PyQt5 (Binary)...
pip install --only-binary :all: PyQt5
if %errorlevel% neq 0 (
    echo ⚠️ PyQt5 Binary fehlgeschlagen - versuche ohne Binary Flag:
    pip install PyQt5
)
echo.

echo 📦 Installiere Pillow (Binary)...
pip install --only-binary :all: Pillow
if %errorlevel% neq 0 (
    echo ⚠️ Pillow Binary fehlgeschlagen - versuche neueste Version:
    pip install --upgrade Pillow
)
echo.

echo 📦 Installiere screeninfo...
pip install screeninfo
echo.

REM Schritt 4: Verifizierung
echo ✅ Verifiziere Installation...
python -c "import PyQt5; print('✓ PyQt5 OK')"
python -c "import PIL; print('✓ Pillow OK')"
python -c "import screeninfo; print('✓ screeninfo OK')"
echo.

if %errorlevel% equ 0 (
    echo.
    echo ╔════════════════════════════════════════════════════════╗
    echo ║        ✅ Installation erfolgreich!                     ║
    echo ╚════════════════════════════════════════════════════════╝
    echo.
    echo Starte Recall...
    python recall.py
) else (
    echo.
    echo ❌ Einige Fehler sind aufgetreten.
    echo Versuche manuell:
    echo.
    echo 1. pip install --upgrade pip
    echo 2. pip install PyQt5
    echo 3. pip install Pillow
    echo 4. pip install screeninfo
    echo.
)

:end
pause
