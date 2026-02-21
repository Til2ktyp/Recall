"""
Recall Project - Projektübersicht & Startleitfaden
Ein Windows-basiertes Screenshot-Automation Tool
"""

print("""
╔════════════════════════════════════════════════════════════╗
║                    RECALL - Übersicht                      ║
║         Windows Screenshot Automation Tool                 ║
╚════════════════════════════════════════════════════════════╝

📁 PROJEKTSTRUKTUR:
═══════════════════════════════════════════════════════════════

ReRecall/
│
├── 🎯 HAUPTPROGRAMM
│   └── recall.py ..................... Das Kernprogramm
│
├── 🚀 LAUNCHER
│   ├── install_and_run.bat ........... 1-Klick Installation (EMPFOHLEN)
│   ├── run.bat ....................... Startet im Hintergrund
│   └── setup.py ...................... Setup-Assistent
│
├── 🛠️ UTILITIES
│   ├── utils.py ...................... Hilfsfunktionen
│   ├── build.py ...................... EXE Builder
│   └── diagnose.py ................... Fehlerdiagnose
│
├── 📚 DOKUMENTATION
│   ├── QUICKSTART.md ................. ⭐ START HIER (5 Min)
│   ├── README.md ..................... Ausführliche Doku
│   ├── CHANGELOG.md .................. Dateiübersicht
│   └── PROJECT_INFO.py ............... Diese Datei
│
└── ⚙️ KONFIGURATION
    ├── requirements.txt .............. Python Dependencies
    └── config.example.json ........... Config Template


🎯 SCHNELLSTART (WÄHLE EINEN WEG):
═══════════════════════════════════════════════════════════════

┌─ Variante 1: SUPER EINFACH (Anfänger) ─────────────────────┐
│  1. Doppel-Klick auf: install_and_run.bat                   │
│  2. Warte auf Installation                                  │
│  3. Programm startet automatisch ✓                          │
└──────────────────────────────────────────────────────────────┘

┌─ Variante 2: Über Python (Entwickler) ─────────────────────┐
│  1. pip install -r requirements.txt                         │
│  2. python recall.py                                        │
│  3. Konfiguriere in GUI                                     │
└──────────────────────────────────────────────────────────────┘

┌─ Variante 3: Mit Setup-Assistent (Empfohlen) ──────────────┐
│  1. python setup.py                                         │
│  2. Folge den Anweisungen                                   │
│  3. Shortcuts & Config werden erstellt                      │
└──────────────────────────────────────────────────────────────┘


📖 WELCHE DATEI SOLL ICH LESEN?
═══════════════════════════════════════════════════════════════

❓ Ich bin absoluter Anfänger
   → Lese: QUICKSTART.md

❓ Ich verstehs Programmieren
   → Lese: README.md

❓ Ich will Fehler fixen
   → Laufe: python diagnose.py

❓ Ich will Wissen wie alles funktioniert
   → Lese: CHANGELOG.md


⚙️ HAUPTFEATURES:
═══════════════════════════════════════════════════════════════

✨ Automatische Screenshots
   • In konfigurierbaren Abständen (Sekunden/Minuten)
   • Von bis zu 3 Monitoren gleichzeitig

🎛️ Flexible Einstellungen
   • Zeitintervall (1-3600 Sekunden oder Minuten)
   • Speicherpfad (beliebiger Ordner)
   • Bildauflösung (Original bis 640x480)
   • Monitor-Auswahl (bis zu 3)
   • UI-Farbe (beliebige Farbe)

🖥️ Windows Integration
   • Systemtray Icon (minimierbar)
   • Autostart möglich
   • Status-Benachrichtigungen
   • Rechts-Klick Kontextmenü

📁 Intelligente Verwaltung
   • Automatisches Umbenennen mit Zeitstempel
   • Ordner-Struktur
   • Speicherplatz-Monitoring
   • Cleanup-Tool für alte Screenshots

💻 Entwickler-Tools
   • Python Script vollständig dokumentiert
   • Windows .exe Erstellung möglich
   • Package-Management
   • Diagnose-Tool


✅ ANFORDERUNGEN:
═══════════════════════════════════════════════════════════════

SYSTEM:
  • Windows 10 oder 11
  • Mindestens 100 MB freier Speiplatz
  • Beliebig viele Monitore

SOFTWARE:
  • Python 3.8+
  • PyQt5 (wird installiert)
  • Pillow (wird installiert)
  • screeninfo (wird installiert)


🚀 NACH DER INSTALLATION:
═══════════════════════════════════════════════════════════════

1️⃣ STARTEN
   • Doppel-Klick auf run.bat
   • Oder: python recall.py
   • Icon erscheint in Systemtray

2️⃣ KONFIGURIEREN
   • Rechtsklick auf Tray-Icon
   • Klick auf "Einstellungen"
   • Stelle Intervall, Pfad, Monitore ein
   • Speichern

3️⃣ FERTIG
   • Screenshots werden regelmäßig erstellt
   • Gesammelnd im Screenshot-Ordner
   • Tray-Benachrichtigungen bei jedem Screenshot


🔧 WICHTIGE KOMMANDOS:
═══════════════════════════════════════════════════════════════

# Installation
python setup.py

# Hauptprogramm starten
python recall.py

# Utilities (Cleanup, Export, etc.)
python utils.py

# Fehlerdiagnose
python diagnose.py

# EXE erstellen (für Windows)
python build.py

# Abhängigkeiten aktualisieren
pip install -r requirements.txt --upgrade


🎓 PROJEKT-ARCH:
═══════════════════════════════════════════════════════════════

MODULAR AUFGEBAUT:

recall.py (Kernlogik)
    ├── RecallApp (Hauptfenster)
    ├── SettingsDialog (Einstellungen UI)
    ├── ScreenshotWorker (Background Thread)
    └── Systemtray Integration

utils.py (Hilfsfunktionen)
    ├── Cleanup (alte Screenshots löschen)
    ├── Export (Screenshots kopieren)
    └── Grid-Erstellung (Thumbnails)

Konfiguration: ~/.recall_config.json
    └── Persistentes Speichern aller Einstellungen


📊 VERWENDETE LIBRARIES:
═══════════════════════════════════════════════════════════════

PyQt5          Desktop GUI Framework
Pillow (PIL)   Image Manipulation
screeninfo     Monitor Detection
screenpixel    Pixel-Operationen


📈 PERFORMANCE & TIPPS:
═══════════════════════════════════════════════════════════════

Für SCHNELLERE SCREENSHOTS:
  • Erhöhe Zeitintervall (10-15 Sekunden statt 5)
  • Nutze kleinere Auflösung (1280x720)
  • Nur 1 Monitor auswählen
  • Speichere auf schneller SSD

Für HÖHERE QUALITÄT:
  • Stelle Original-Auflösung ein
  • Nutze kurzes Intervall (1-2 Sekunden)
  • Mehrere Monitore möglich
  • Mehr Speicher benötigt


🆘 TROUBLESHOOTING SCHNELL-GUIDE:
═══════════════════════════════════════════════════════════════

Problem: "ModuleNotFoundError: No module named 'PyQt5'"
Lösung:  pip install PyQt5

Problem: Keine Screenshots erstellt
Lösung:  1. Überprüfe Speicherpfad
         2. Laufe python diagnose.py
         3. Kontrolle Tray-Benachrichtigungen

Problem: Python nicht gefunden
Lösung:  1. Python neu installieren
         2. Häkchen bei "Add to PATH" setzen
         3. Computer neu starten

Problem: Programm startet nicht
Lösung:  1. python recall.py im Terminal laufen
         2. Fehler ablesen und googeln
         3. Dependencies updaten


🎉 NEXT STEPS:
═══════════════════════════════════════════════════════════════

☐ QUICKSTART.md durchlesen (5 Min)
☐ install_and_run.bat ausführen
☐ Settings konfigurieren
☐ Erste Screenshots überprüfen
☐ Screenshot-Ordner mit Bildern?
☐ Glücklich abschalten! 🎉


📞 SUPPORT:
═══════════════════════════════════════════════════════════════

1. QUICKSTART.md durchsuchen
2. python diagnose.py ausführen
3. Fehlermeldung googeln
4. Code selbst anschauen (ist dokumentiert!)


═══════════════════════════════════════════════════════════════
                    👋 Viel Erfolg! 👋
═══════════════════════════════════════════════════════════════
""")

# Kurzform durchsuchen
if __name__ == "__main__":
    import platform
    import sys
    
    print(f"\n🖥️  SYSTEM-INFO:")
    print(f"   OS: {platform.system()} {platform.release()}")
    print(f"   Python: {sys.version_info.major}.{sys.version_info.minor}")
    print(f"   Pfad: {sys.executable}")
