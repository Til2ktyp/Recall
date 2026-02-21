"""
Recall - Diagnose & Fehlersuche Tool
Hilft bei der Identifizierung von Problemen
"""

import sys
import os
from pathlib import Path
import json
import subprocess
from datetime import datetime

class RecallDiagnostics:
    """Diagnose-Tool für Recall"""
    
    def __init__(self):
        self.config_path = Path.home() / '.recall_config.json'
        self.issues = []
        self.warnings = []
        self.info_items = []
    
    def run_all_checks(self):
        """Führt alle Checks durch"""
        print("=" * 60)
        print("        Recall - Diagnose Tool")
        print("=" * 60)
        print()
        
        self.check_python_version()
        self.check_dependencies()
        self.check_config()
        self.check_storage()
        self.check_monitors()
        self.check_permissions()
        self.check_tray_support()
        
        self.print_results()
    
    def check_python_version(self):
        """Überprüft Python Version"""
        version = sys.version_info
        version_str = f"{version.major}.{version.minor}.{version.micro}"
        
        print(f"🐍 Python Version: {version_str}")
        
        if version.major < 3 or (version.major == 3 and version.minor < 8):
            self.issues.append(f"⚠️ Python {version_str} ist zu alt - 3.8+ benötigt")
        else:
            self.info_items.append(f"✅ Python {version_str} - OK")
        print()
    
    def check_dependencies(self):
        """Überprüft ob alle Pakete installiert sind"""
        print("📦 Dependencies:")
        
        packages = {
            'PyQt5': 'PyQt5 (GUI Framework)',
            'PIL': 'Pillow (Image Library)',
            'screeninfo': 'screeninfo (Monitor Detection)',
        }
        
        missing = []
        
        for package, display_name in packages.items():
            try:
                __import__(package)
                print(f"   ✅ {display_name}")
                self.info_items.append(f"✅ {display_name} installiert")
            except ImportError:
                print(f"   ❌ {display_name}")
                missing.append(display_name)
                self.issues.append(f"❌ {display_name} nicht installiert")
        
        if missing:
            print(f"\n   💡 Tipp: pip install -r requirements.txt")
        
        print()
    
    def check_config(self):
        """Überprüft Konfigurationsdatei"""
        print("⚙️ Konfiguration:")
        
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r') as f:
                    config = json.load(f)
                
                print(f"   ✅ Config gefunden: {self.config_path}")
                
                # Überprüfe Vollständigkeit
                required_keys = ['interval_value', 'save_path', 'resolution', 'monitors']
                missing_keys = [k for k in required_keys if k not in config]
                
                if missing_keys:
                    self.warnings.append(f"⚠️ Config Keys fehlen: {', '.join(missing_keys)}")
                    print(f"   ⚠️ Fehlende Keys: {', '.join(missing_keys)}")
                else:
                    print(f"   ✅ Config ist vollständig")
                    self.info_items.append("✅ Konfigurationsdatei OK")
                
                # Überprüfe Werte
                self._check_config_values(config)
            
            except json.JSONDecodeError:
                self.issues.append("❌ Config JSON Parse Fehler")
                print(f"   ❌ Config kann nicht gelesen werden (Invalid JSON)")
        else:
            self.warnings.append("⚠️ Config Datei nicht gefunden - wird automatisch erstellt")
            print(f"   ℹ️ Config gibt es noch nicht (wird beim Start erstellt)")
        
        print()
    
    def _check_config_values(self, config):
        """Überprüft Config Werte"""
        # Interval
        interval = config.get('interval_value')
        if interval and interval < 1:
            self.warnings.append(f"⚠️ Interval ist {interval} - mindestens 1 benötigt")
        
        # Save Path
        save_path = Path(config.get('save_path', ''))
        if save_path and not save_path.parent.exists():
            self.warnings.append(f"⚠️ Save Path Eltern-Ordner existiert nicht: {save_path.parent}")
        
        # Monitors
        monitors = config.get('monitors', [])
        if not monitors:
            self.issues.append("❌ Keine Monitore ausgewählt!")
        elif len(monitors) > 3:
            self.warnings.append(f"⚠️ {len(monitors)} Monitore ausgewählt (max 3 empfohlen)")
    
    def check_storage(self):
        """Überprüft Speicherplatz"""
        print("💾 Speicher:")
        
        try:
            config = {}
            if self.config_path.exists():
                with open(self.config_path, 'r') as f:
                    config = json.load(f)
            
            save_path = Path(config.get('save_path', str(Path.home() / 'Recall_Screenshots')))
            
            if save_path.exists():
                # Berechne Größe
                total_size = sum(f.stat().st_size for f in save_path.glob('screenshot_*.png'))
                size_mb = total_size / (1024 * 1024)
                file_count = len(list(save_path.glob('screenshot_*.png')))
                
                print(f"   📁 Screenshots Ordner: {save_path}")
                print(f"   📊 Dateien: {file_count}")
                print(f"   📈 Größe: {size_mb:.2f} MB")
                
                if size_mb > 5000:
                    self.warnings.append(f"⚠️ Screenshot Ordner ist {size_mb:.2f} MB groß")
                else:
                    self.info_items.append(f"✅ Screenshot Speicher OK ({size_mb:.2f} MB)")
            else:
                print(f"   ℹ️ Screenshots Ordner noch nicht erstellt")
        except Exception as e:
            self.warnings.append(f"⚠️ Fehler beim Überprüfen Speicher: {e}")
        
        print()
    
    def check_monitors(self):
        """Überprüft Monitore"""
        print("🖥️ Monitore:")
        
        try:
            from screeninfo import get_monitors
            monitors = list(get_monitors())
            
            print(f"   Erkannte Monitore: {len(monitors)}")
            for i, monitor in enumerate(monitors):
                print(f"      #{i}: {monitor.width}x{monitor.height} @ ({monitor.x},{monitor.y})")
            
            if len(monitors) == 0:
                self.issues.append("❌ Keine Monitore erkannt!")
            else:
                self.info_items.append(f"✅ {len(monitors)} Monitor(e) erkannt")
        except ImportError:
            self.issues.append("❌ screeninfo Modul nicht verfügbar")
        except Exception as e:
            self.warnings.append(f"⚠️ Fehler beim Monitor-Check: {e}")
        
        print()
    
    def check_permissions(self):
        """Überprüft Dateiberechtigungen"""
        print("🔐 Berechtigungen:")
        
        # Home Verzeichnis
        home = Path.home()
        if os.access(home, os.W_OK):
            print(f"   ✅ Schreibzugriff auf {home}")
            self.info_items.append("✅ Home-Verzeichnis schreibbar")
        else:
            self.issues.append(f"❌ Kein Schreibzugriff auf {home}")
            print(f"   ❌ Kein Schreibzugriff auf {home}")
        
        # Temp Directory
        temp_dir = Path(os.environ.get('TEMP', '/tmp'))
        if temp_dir.exists() and os.access(temp_dir, os.W_OK):
            print(f"   ✅ Zugriff auf Temp-Verzeichnis")
        else:
            self.warnings.append("⚠️ Kein Zugriff auf Temp-Verzeichnis")
        
        print()
    
    def check_tray_support(self):
        """Überprüft Systemtray Support"""
        print("🔔 Systemtray:")
        
        if sys.platform == 'win32':
            print(f"   ✅ Windows erkannt")
            self.info_items.append("✅ Systemtray sollte funktionieren")
        else:
            self.issues.append(f"❌ OS ist {sys.platform} - nur Windows unterstützt!")
        
        print()
    
    def print_results(self):
        """Zeigt Ergebnisse"""
        print("=" * 60)
        print("        DIAGNOSE ERGEBNISSE")
        print("=" * 60)
        print()
        
        if self.issues:
            print("❌ KRITISCHE FEHLER:")
            for issue in self.issues:
                print(f"   {issue}")
            print()
        
        if self.warnings:
            print("⚠️ WARNUNGEN:")
            for warning in self.warnings:
                print(f"   {warning}")
            print()
        
        if self.info_items:
            print("✅ OK:")
            for item in self.info_items:
                print(f"   {item}")
            print()
        
        # Gesamtstatus
        print("=" * 60)
        if self.issues:
            print("🔴 STATUS: Fehler gefunden - siehe oben")
            print("\n💡 EMPFOHLENE AKTIONEN:")
            
            if any("Python" in issue for issue in self.issues):
                print("   1. Aktualisiere Python auf 3.8+ von https://www.python.org")
            
            if any("installiert" in issue for issue in self.issues):
                print("   2. Installiere Dependencies: pip install -r requirements.txt")
            
            if any("Windows" in issue for issue in self.issues):
                print("   3. Recall wird nur auf Windows unterstützt")
        
        elif self.warnings:
            print("🟡 STATUS: Mit Warnungen laufen")
            print("   Recall sollte funktionieren, aber überprüfe obige Warnungen")
        
        else:
            print("🟢 STATUS: Alles OK!")
            print("   Recall sollte ohne Probleme laufen")
        
        print("=" * 60)


def main():
    """Hauptfunktion"""
    diag = RecallDiagnostics()
    diag.run_all_checks()
    
    print("\n💾 Diagnose gespeichert als: recall_diagnose.log")
    
    # Speichere auch in Datei
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("recall_diagnose.log", "w") as f:
        f.write(f"Recall Diagnose Report\n")
        f.write(f"Erstellt: {timestamp}\n")
        f.write(f"Python: {sys.version}\n")
        f.write(f"OS: {sys.platform}\n")
        f.write("\n" + str(diag.__dict__))


if __name__ == '__main__':
    main()
