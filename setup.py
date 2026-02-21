"""
Recall - Auto-Installer und Setup Script
Installiert Dependencies und erstellt Windows Shortcuts
"""

import os
import sys
import json
import subprocess
from pathlib import Path
import shutil

def install_dependencies():
    """Installiert Python Dependencies mit Fallback"""
    print("🔧 Installiere Dependencies...")
    
    # Upgrade pip first
    print("   → Aktualisiere pip...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip", "setuptools", "wheel"], 
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except:
        pass
    
    # Versuche Binary Installation (kein Build)
    packages = ["PyQt5", "Pillow", "screeninfo"]
    
    for package in packages:
        print(f"   → Installiere {package}...")
        
        # Versuche Binary Installation
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "--only-binary", ":all:", package],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            print(f"      ✅ {package} erfolgreich installiert")
        except subprocess.CalledProcessError:
            # Fallback: Normale Installation
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install", package],
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                print(f"      ✅ {package} erfolgreich installiert (Standard-Modus)")
            except subprocess.CalledProcessError as e:
                print(f"      ❌ Fehler beim Installieren von {package}!")
                print(f"         Fehlermeldung: {str(e)}")
                return False
    
    print("✅ Alls Dependencies installiert!\n")
    return True

def create_shortcut():
    """Erstellt Windows Shortcut"""
    try:
        import win32com.client
        shell = win32com.client.Dispatch("WScript.Shell")
        
        # Startmenü Shortcut
        startup_folder = Path.home() / "AppData/Roaming/Microsoft/Windows/Start Menu/Programs"
        shortcut_path = startup_folder / "Recall.lnk"
        
        shortcut = shell.CreateShortCut(str(shortcut_path))
        shortcut.TargetPath = str(Path.cwd() / "run.bat")
        shortcut.WorkingDirectory = str(Path.cwd())
        shortcut.IconLocation = "C:\\Windows\\System32\\notepad.exe"  # Standard Icon
        shortcut.save()
        
        print(f"✅ Shortcut erstellt: {shortcut_path}")
        return True
    except ImportError:
        print("⚠️  win32com nicht installiert - Shortcut wird übersprungen")
        return False
    except Exception as e:
        print(f"⚠️  Fehler beim Erstellen des Shortcuts: {e}")
        return False

def setup_autostart():
    """Optional: Enabled Autostart bei Boot"""
    response = input("\nSoll Recall automatisch beim Windows-Start starten? (J/N): ").strip().upper()
    
    if response == 'J':
        try:
            startup_folder = Path.home() / "AppData/Roaming/Microsoft/Windows/Start Menu/Programs/Startup"
            script_path = Path.cwd() / "run.bat"
            link_path = startup_folder / "Recall.lnk"
            
            import win32com.client
            shell = win32com.client.Dispatch("WScript.Shell")
            shortcut = shell.CreateShortCut(str(link_path))
            shortcut.TargetPath = str(script_path)
            shortcut.WorkingDirectory = str(Path.cwd())
            shortcut.save()
            
            print(f"✅ Autostart aktiviert!")
        except:
            print("❌ Autostart konnte nicht aktiviert werden")
    
    return True

def create_first_config():
    """Erstellt erste Konfigurationsdatei"""
    config_path = Path.home() / '.recall_config.json'
    
    if not config_path.exists():
        default_config = {
            "interval_value": 5,
            "interval_unit": "seconds",
            "save_path": str(Path.home() / 'Recall_Screenshots'),
            "resolution": "Original",
            "monitors": [0],
            "bg_color": "#1a1a2e"
        }
        
        with open(config_path, 'w') as f:
            json.dump(default_config, f, indent=2)
        
        print(f"✅ Standard-Konfiguration erstellt: {config_path}\n")
    else:
        print(f"ℹ️  Konfiguration existiert bereits: {config_path}\n")

def main():
    """Hauptfunktion"""
    print("=" * 50)
    print("        Recall - Installation")
    print("=" * 50)
    print()
    
    # Schritt 1: Dependencies
    if not install_dependencies():
        print("Installation abgebrochen!")
        return False
    
    # Schritt 2: Konfiguration
    create_first_config()
    
    # Schritt 3: Shortcuts
    print("📌 Erstelle Windows Shortcuts...")
    create_shortcut()
    
    # Schritt 4: Autostart (optional)
    setup_autostart()
    
    print("\n" + "=" * 50)
    print("✅ Installation abgeschlossen!")
    print("=" * 50)
    print("\nStarte Recall jetzt?\n")
    
    response = input("Recall starten? (J/N): ").strip().upper()
    if response == 'J':
        print("\nStarte Recall...")
        subprocess.Popen([sys.executable, 'recall.py'])
    
    return True

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"\n❌ Fehler: {e}")
        input("\nDrücke Enter zum Beenden...")
