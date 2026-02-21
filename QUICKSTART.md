# 🚀 Recall - Schnellstart Anleitung

## ⚡ TL;DR - Schnelle Installation (5 Minuten)

### Option 1: Automatische Installation (Empfohlen)

1. Navigiere in den `ReRecall` Ordner
2. Doppel-Klick auf `install_and_run.bat`
3. Warte bis die Installation abgeschlossen ist
4. Programm startet automatisch

### Option 2: Manuelle Installation

```bash
# 1. Öffne PowerShell/CMD im ReRecall Verzeichnis
cd C:\Pfad\zum\ReRecall

# 2. Installiere Dependencies
pip install -r requirements.txt

# 3. Starte Programm
python recall.py
```

---

## 📋 Voraussetzungen

- ✅ **Windows 10 oder 11** (für Systemtray Integration)
- ✅ **Python 3.8+** (Download: https://www.python.org/downloads/)
- ✅ **Mindestens 100 MB freier Speicherplatz**

### Python Installation überprüfen

```bash
python --version
```

Falls "python is not recognized", füge Python zum PATH hinzu:
- Windows Suche: "Umgebungsvariablen"
- "Umgebungsvariablen bearbeiten" → "Neu"
- Wähle Python Installationspfad

---

## 🎯 Erste Schritte nach Installation

### 1. Fenster schließen → Auto-Minimieren
Das Fenster minimiert sich automatisch in die **Systemtray** (Fensterleiste unten rechts)

### 2. Einstellungen öffnen
- **Rechtsklick** auf das Recall-Icon in der Systemtray
- Klick auf "Einstellungen"

### 3. Grundlegende Konfiguration

#### Screenshot-Tab:
```
Zeitintervall:    5 Sekunden / 1 Minute
Speicherpfad:     C:\Users\[Dein Name]\Recall_Screenshots
Bildauflösung:    Original (1920x1080 empfohlen)
```

#### Display-Tab:
```
Monitor 1:   ☑️ (aktiviert)
Monitor 2:   ☐ (optional)
Farbe:       Beliebig
```

### 4. Einstellungen speichern
Klick "Speichern" → Benachrichtigung

### 5. Fertig!
Screenshots werden ab jetzt regelmäßig erstellt 📸

---

## 🛠️ Häufige Probleme & Lösungen

### ❌ "Python is not recognized"

**Lösung:**
1. Installiere Python neu von https://www.python.org
2. **WICHTIG**: Häkchen bei "Add Python to PATH" 
3. Starte den Computer neu
4. Versuche erneut

### ❌ "No module named 'PyQt5'"

**Lösung:**
```bash
pip install --upgrade pip
pip install PyQt5 pillow screeninfo
```

### ❌ Screenshots werden nicht erstellt

**Überprüfe:**
1. Ist der Speicherpfad zugriffsbar? (Keine geschützten Ordner wie C:\Windows)
2. Genug freier Speicherplatz?
3. Überprüfe Benachrichtigungen in der Systemtray auf Fehler

**Schnelltest:**
```bash
# In Python Console
from PIL import ImageGrab
img = ImageGrab.grab()
img.save("test.png")
```

### ❌ Programm startet nicht

**Versuche:**
```bash
# Mit Fehlerbeschreibung
python recall.py

# Oder
python -m recall
```

---

## 📁 Dateierklärung

```
ReRecall/
├── recall.py               # Hauptprogramm (Kernlogik)
├── setup.py               # Setup & Installation
├── requirements.txt        # Benötigte Python Pakete
├── install_and_run.bat    # 1-Klick Installer für Windows
├── run.bat                # Starter für Systemtray
├── QUICKSTART.md          # Diese Datei
└── README.md              # Ausführliche Dokumentation
```

---

## ⚙️ Erweiterte Konfiguration

### Manuelle Config-Datei Bearbeitung

Die Einstellungen werden in gespeichert:
```
C:\Users\[Dein Name]\.recall_config.json
```

Beispiel-Bearbeitung:
```json
{
  "interval_value": 10,        // 10 statt 5
  "interval_unit": "minutes",  // Minuten statt Sekunden
  "save_path": "D:\\Screenshots",  // Anderes Laufwerk
  "resolution": "1280x720",    // Kleinere Auflösung für schneller
  "monitors": [0, 1],          // Zwei Monitore
  "bg_color": "#2a3f5f"        // Dunkelblau UI
}
```

**Nach Änderungen:** Programm neu starten

---

## 📊 Performance Tipps

> Wenn Programm langsam ist:

1. **Zeitintervall erhöhen**: 10 oder 15 Sekunden statt 5
2. **Auflösung reduzieren**: 1280x720 statt Original
3. **Nur 1 Monitor**: Nutze nur Haupt-Monitor
4. **SSD nutzen**: Speicher auf schnellem Laufwerk (C:\ statt externes Laufwerk)

---

## 🔐 Datenschutz & Sicherheit

⚠️ **Wichtig zu wissen:**

- Screenshots enthalten **sensible Daten** (Passwörter, Chats, etc.)
- Sind lokal auf deinem Computer gespeichert
- Niemand außer dir kann sie sehen
- **Lösche regelmäßig alte Screenshots** wenn du dir um Speicherplatz sorgst

**Speicherpfad sichern:**
- Benutze einen privaten Ordner
- Regelmäßige Backups
- Passwort-geschützter Ordner möglich (Windows Encrypting)

---

## 🔧 Windows Auto-Startup

Wenn du möchtest dass Recall beim Hochfahren startet:

### Option 1: Über Setup
```bash
python setup.py
# Wähle "J" bei "Autostart aktivieren"
```

### Option 2: Manuell
1. Windows Taste + R
2. `shell:startup` eingeben
3. `run.bat` dort rein-kopieren

---

## 📞 Support & Hilfe

Falls noch Fragen:

1. **Überprüfe README.md** für erweiterte Informationen
2. **Kontrolliere Tray-Benachrichtigungen** auf Fehler
3. **Schau ins Command-Fenster** wenn Fehler auftauchen
4. **Programm neu starten** - löst viele Probleme

---

## ✅ Checkliste nach Installation

- [ ] Python installiert und PATH konfiguriert
- [ ] Dependencies installiert (`pip install -r requirements.txt`)
- [ ] `python recall.py` läuft ohne Fehler
- [ ] Icon erscheint in Systemtray
- [ ] Einstellungen konfiguriert
- [ ] Screenshots werden erstellt
- [ ] Ordner wird korrekt gefüllt

---

## 🎉 Fertig!

Du nutzt jetzt Recall - genießen Sie!

**Happy Screenshot-ing!** 📸✨
