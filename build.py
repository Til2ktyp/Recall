"""
Recall - Windows Executable Builder
Erstellt ein standalone .exe File aus dem Python Script
Benötigt: pyinstaller
"""

import os
import subprocess
import sys
from pathlib import Path

def build_exe():
    """Erstellt .exe Datei mit PyInstaller"""
    
    # Schritt 1: Überprüfe ob PyInstaller installiert ist
    print("🔧 Überprüfe PyInstaller...")
    try:
        import PyInstaller
    except ImportError:
        print("   PyInstaller nicht gefunden, installiere...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
    
    print("✅ PyInstaller vorhanden\n")
    
    # Schritt 2: Erstelle EXE
    print("🏗️  Erstelle Executable...")
    
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",                           # Einzelne EXE Datei
        "--windowed",                          # Keine Konsole
        "--icon=icon.ico",                     # Icon (falls vorhanden)
        "--add-data=config.example.json:.",   # Config miteinbinden
        "--name=Recall",
        "recall.py"
    ]
    
    try:
        result = subprocess.run(cmd, check=True)
        print("✅ EXE erfolgreich erstellt!\n")
        
        exe_path = Path("dist") / "Recall.exe"
        if exe_path.exists():
            print(f"📦 Executable: {exe_path}")
            print(f"📊 Größe: {exe_path.stat().st_size / (1024*1024):.2f} MB")
            return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Fehler beim Erstellen: {e}")
        return False

def create_installer():
    """Erstellt Windows Installer"""
    print("\n🎯 Installer-Erstellung wird vorbereitet...")
    print("   (Benötigt: NSIS - https://nsis.sourceforge.io)")
    
    nsis_template = """
; Recall Installer Script
; Benötigt NSIS mit MUI

!include "MUI2.nsh"

Name "Recall"
OutFile "Recall_Installer.exe"
InstallDir "$PROGRAMFILES\\Recall"

!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES

!insertmacro MUI_LANGUAGE "German"

Section "Recall Installation"
    SetOutPath "$INSTDIR"
    File "dist\\Recall.exe"
    File "requirements.txt"
    File "README.md"
    
    CreateDirectory "$SMPROGRAMS\\Recall"
    CreateShortCut "$SMPROGRAMS\\Recall\\Recall.lnk" "$INSTDIR\\Recall.exe"
    CreateShortCut "$DESKTOP\\Recall.lnk" "$INSTDIR\\Recall.exe"
SectionEnd

Section "Uninstall"
    Delete "$SMPROGRAMS\\Recall\\Recall.lnk"
    Delete "$DESKTOP\\Recall.lnk"
    RMDir "$SMPROGRAMS\\Recall"
    Delete "$INSTDIR\\*.*"
    RMDir "$INSTDIR"
SectionEnd
"""
    
    with open("recall_installer.nsi", "w") as f:
        f.write(nsis_template)
    
    print("   Installer-Skript erstellt: recall_installer.nsi")
    print("   Um den Installer zu bauen:")
    print("   1. Installiere NSIS")
    print("   2. Rechtsklick auf recall_installer.nsi")
    print("   3. 'Compile NSIS Script' wählen")

def main():
    print("=" * 50)
    print("        Recall - Build System")
    print("=" * 50)
    print()
    
    # Build EXE
    success = build_exe()
    
    if success:
        # Frag nach Installer
        response = input("\nInstaller erstellen? (J/N): ").strip().upper()
        if response == 'J':
            create_installer()
    
    print("\n" + "=" * 50)
    print("✅ Build abgeschlossen!")
    print("=" * 50)

if __name__ == '__main__':
    main()
