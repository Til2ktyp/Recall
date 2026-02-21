# 📁 Recall Projekt - Dateistruktur & Beschreibungen

## 🎯 Hauptdateien

### `recall.py`
**Das Kern-Programm** - Enthält alle wichtigen Funktionen

```python
# Hauptkomponenten:
- RecallApp          → Hauptfenster & Tray-Integration
- SettingsDialog     → Einstellungsfenster
- ScreenshotWorker   → Background-Thread für Screenshots
```

**Größe:** ~4 KB  
**Abhängigkeiten:** PyQt5, Pillow, screeninfo  
**Startet:** `python recall.py`

---

### `setup.py`
**Installationshilfe** - Automatisierte Erste-Einrichtung

**Features:**
- ✅ Dependencies automatisch installieren
- ✅ Windows Shortcuts erstellen
- ✅ Autostart konfigurieren
- ✅ Erste Konfigurationsdatei erstellen

**Startet:** `python setup.py`

---

### `utils.py`
**Hilfsfunktionen** - Tools für Verwaltung & Wartung

**Funktionen:**
- `cleanup_old_screenshots()` - Alte Bilder löschen
- `get_storage_info()` - Speicherplatz-Info
- `create_screenshot_grid()` - Thumbnail-Grid erstellen
- `export_to_folder()` - Screenshots exportieren

**Startet:** `python utils.py`

---

### `build.py`
**Build-System** - Erstellt Windows .exe Datei

**Funktionen:**
- PyInstaller Integration
- EXE Erstellung
- Windows Installer Vorbereitung

**Startet:** `python build.py`

---

## 🔧 Konfigurationsdateien

### `requirements.txt`
**Python Package Liste** - Alle Abhängigkeiten

```
PyQt5==5.15.9
Pillow==10.0.1
screeninfo==0.8.1
screenpixel==0.0.6
```

**Installation:** `pip install -r requirements.txt`

---

### `config.example.json`
**Beispiel-Konfiguration** - Template für Settings

```json
{
  "interval_value": 5,
  "interval_unit": "seconds",
  "save_path": "C:\\Users\\...\\Recall_Screenshots",
  "resolution": "Original",
  "monitors": [0],
  "bg_color": "#1a1a2e"
}
```

**Speicherort:** `~/.recall_config.json` (wird automatisch erstellt)

---

## 🖥️ Batch/Shell Dateien

### `install_and_run.bat` ⭐ WICHTIGE
**1-Klick Installation für Windows**

```batch
@echo off
pip install -r requirements.txt
python recall.py
```

- ✅ Einfest für Anfänger
- ✅ Dependencies werden automatisch installiert
- ✅ Fehlermeldungen angezeigt

---

### `run.bat`
**Startet Recall im Hintergrund**

- Lädt die App ohne sichtbares Fenster
- Ideal für Autostart
- Schneller Start

**Verwendung:** `run.bat` oder Shortcut

---

## 📚 Dokumentationsdateien

### `README.md`
**Ausführliche Dokumentation**

Enthält:
- 📖 Feature-Übersicht
- 🔧 Installation (3 Varianten)
- ⚙️ Konfiguration
- 🐛 Troubleshooting
- 📋 FAQ

**Länge:** ~300 Zeilen

---

### `QUICKSTART.md` ⭐ START HIER
**Schnelle Einstiegsanleitung**

Du bist Anfänger? **Lies diese Datei zuerst!**

Enthält:
- ⚡ 5-Minuten Installation
- 🎯 Erste Konfiguration
- 🆘 Häufige Probleme
- ✅ Checkliste

**Länge:** ~200 Zeilen

---

### `CHANGELOG.md` (Diese Datei)
**Entwicklungs-Historie**

```
- Versionierung
- Neue Features
- Bug-Fixes
- Breaking Changes
```

---

## 📊 Verzeichnis-Struktur (Nach Installation)

```
ReRecall/
├── recall.py                    # 🎯 Hauptprogramm
├── setup.py                     # Setup-Assistent
├── utils.py                     # Utilities
├── build.py                     # EXE Builder
│
├── requirements.txt             # Python Packages
├── config.example.json          # Config Template
│
├── README.md                    # Ausführliche Doku
├── QUICKSTART.md                # Schnellstart
├── CHANGELOG.md                 # Diese Datei
│
├── install_and_run.bat          # 1-Klick Installer
├── run.bat                      # Background Starter
│
└── [dist/]                      # (Nach Build)
    └── Recall.exe               # Windows Executable
```

---

## 🚀 START-ANLEITUNG FÜR VERSCHIEDENE NUTZER

### 👶 **Absolute Anfänger**
1. Lese `QUICKSTART.md`
2. Doppel-Klick `install_and_run.bat`
3. Fertig!

### 👨‍💻 **Python Entwickler**
1. `pip install -r requirements.txt`
2. `python recall.py`
3. Konfiguriere in GUI

### 🛠️ **Advanced User**
1. Editiere `recall.py` nach Belieben
2. Passe `config.example.json` an
3. Erstelle EXE mit `python build.py`

### 🔧 **Maintenance & Cleanup**
1. Nutze `python utils.py`
2. Alte Screenshots automatisch löschen
3. Storage-Info anzeigen

---

## 📦 Welche Datei für was?

| Aktion | Datei | Befehl |
|--------|-------|--------|
| **Erste Installation** | `install_and_run.bat` | Doppel-Klick |
| **Python starten** | `recall.py` | `python recall.py` |
| **Setup-Assistent** | `setup.py` | `python setup.py` |
| **Utilities/Cleanup** | `utils.py` | `python utils.py` |
| **EXE erstellen** | `build.py` | `python build.py` |
| **Hilfe lesen** | `QUICKSTART.md` | 👈 START HERE |
| **Vollen Überblick** | `README.md` | Für Details |

---

## 🔄 Workflow Beispiele

### Beispiel 1: Erste Installation
```
1. Doppel-Klick: install_and_run.bat
   ↓
2. Warte auf Installation
   ↓
3. Programm startet automatisch
   ↓
4. Rechtsklick auf Tray-Icon → Einstellungen
   ↓
5. Configure & Speichern
   ↓
✅ Fertig - Screenshots laufen!
```

### Beispiel 2: Cleanup nach 1 Monat
```
1. python utils.py
   ↓
2. Wähle "Alte Screenshots löschen"
   ↓
3. Gebe Tage an (z.B. 7)
   ↓
4. ✅ Screenshots älter als 7 Tage gelöscht
```

### Beispiel 3: In EXE konvertieren
```
1. pip install pyinstaller
   ↓
2. python build.py
   ↓
3. Wähle "EXE erstellen"
   ↓
4. ✅ dist/Recall.exe ist ready
```

---

## 🎓 Programmier-Hinweise

### Was passiert beim Start?

```
python recall.py
    ↓
RecallApp.__init__()
    ├─ load_config()          → .recall_config.json laden
    ├─ init_ui()              → GUI Window erstellen
    ├─ init_tray()            → Systemtray Icon
    └─ start_worker()         → Background Thread
         ↓
     ScreenshotWorker.run()
         └─ Alle X Sekunden/Minuten:
            ├─ Nimmt Screenshot(s)
            ├─ Ändert Größe wenn nötig
            ├─ Speichert als PNG
            └─ Benachrichtigung
```

### Settings-Flow

```
Benutzer öffnet Einstellungen
    ↓
SettingsDialog.init_ui()      → UI aus config laden
    ↓
Benutzer ändert Werte
    ↓
Klick "Speichern"
    ↓
save_settings()               → config.json Update
    ↓
recall.py neulädt Config      → Worker neu starten
    ↓
✅ Neue Einstellungen aktiv
```

---

## 📈 Dateigrößen

| Datei | Größe | Typ |
|-------|-------|-----|
| `recall.py` | ~4 KB | Python |
| `setup.py` | ~2 KB | Python |
| `utils.py` | ~3 KB | Python |
| `build.py` | ~2 KB | Python |
| `requirements.txt` | <1 KB | Text |
| `README.md` | ~10 KB | Markdown |
| `QUICKSTART.md` | ~8 KB | Markdown |
| **Gesamt** | **~33 KB** | (ohne Dependencies) |

Dependencies (nach Installation):
- PyQt5: ~100 MB
- Pillow: ~30 MB
- screeninfo: ~1 MB
- **Total:** ~150 MB

---

## ✅ Checkliste für Entwickler

- [ ] Python 3.8+ installiert
- [ ] Git Repo geklont/heruntergeladen
- [ ] `cd ReRecall`
- [ ] `pip install -r requirements.txt`
- [ ] `python recall.py` testet
- [ ] Änderungen machen
- [ ] Getestet
- [ ] Push/Commit

---

## 🔗 Externe Ressourcen

- **PyQt5:** https://www.riverbankcomputing.com/software/pyqt/
- **Pillow:** https://python-pillow.org/
- **screeninfo:** https://github.com/rr-/screeninfo
- **Python:** https://www.python.org/

---

**Zuletzt aktualisiert:** 2024  
**Version:** 1.0  
**Entwickler:** AI Assistant
