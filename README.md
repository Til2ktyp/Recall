# Recall - Windows Screenshot Automation Tool

Ein Python-basiertes Tool zum automatischen Erstellen und Speichern von Screenshots mit GUI-Einstellungen. Inspiriert vom Microsoft Recall Feature.

## Features

✨ **Automatische Screenshots**
- Erstellt regelmäßig Screenshots in einem konfigurierbaren Intervall (Sekunden oder Minuten)
- Läuft im Hintergrund der Windows Menüleiste

🎛️ **Konfigurierbare Einstellungen**
- **Zeitintervall**: Stelle ein, wie oft Screenshots gemacht werden sollen (1-3600 Sekunden oder Minuten)
- **Speicherort**: Wähle den Pfad, wo Screenshots gespeichert werden
- **Bildauflösung**: Original, 1920x1080, 1280x720, 800x600, oder 640x480
- **Monitor-Auswahl**: Wähle bis zu 3 Monitore aus, die screenshottet werden sollen
- **Hintergrundfarbe**: Personalisiere die UI-Farbe

🖥️ **Multi-Monitor Support**
- Unterstützte bis zu 3 Monitore gleichzeitig
- Snapshots werden pro Monitor mit eindeutigen Namen gekennzeichnet

📁 **Organisiert speichern**
- Screenshots werden mit Zeitstempel gespeichert: `screenshot_YYYYMMDD_HHMMSS_monitor_X.png`
- Automatisch erstellte Ordner beim Speichern

🔔 **Systemtray Integration**
- Minimierbar in die Windows Menüleiste
- Benachrichtigungen bei jedem Screenshot
- Schneller Zugriff auf Einstellungen über Tray-Menü

## Installation

### Voraussetzungen
- Python 3.8 oder höher
- Windows 10/11

### Schritt 1: Dependencies installieren

```bash
pip install -r requirements.txt
```

Bei Problemen mit Pillow auf 64-bit Windows:
```bash
pip install --upgrade Pillow
```

### Schritt 2: Script ausführen

```bash
python recall.py
```

Das Programm startet und minimiert sich automatisch in die Systemtray.

## Verwendung

### Erstes Start
1. Starte `python recall.py`
2. Das Fenster öffnet sich kurz - rechtsklick auf das Tray-Icon
3. Klicke auf "Einstellungen"

### Einstellungen konfigurieren

**Screenshot Tab:**
- Stelle das Zeitintervall ein (z.B. 5 Sekunden oder 1 Minute)
- Wechsel die Einheit über das Dropdown (Sekunden/Minuten)
- Wähle den Speicherpfad
- Wähle die Bildauflösung

**Display Tab:**
- Aktiviere die Monitore, die screenshottet werden sollen (max. 3)
- Wähle eine Farbe für die Benutzeroberfläche

### Tray-Menü
- **Doppel-Klick** auf das Icon: Fenster anzeigen
- **Rechts-Klick**: Menü öffnen
  - "Anzeigen": Fenster anzeigen
  - "Einstellungen": Einstellungsschalter öffnen
  - "Beenden": Programm schließen

## Konfigurationsdatei

Die Einstellungen werden in einer JSON-Datei gespeichert:
```
~/.recall_config.json
```

Beispiel:
```json
{
  "interval_value": 5,
  "interval_unit": "seconds",
  "save_path": "C:\\Users\\Username\\Recall_Screenshots",
  "resolution": "Original",
  "monitors": [0, 1],
  "bg_color": "#1a1a2e"
}
```

## Troubleshooting

### Screenshots werden nicht erstellt
- Überprüfe den Speicherpfad (muss schreibbar sein)
- Schaue in der Tray-Benachrichtigung nach Fehlern
- Versuche einen einfacheren Pfad (z.B. `C:\Screenshots`)

### Pillow-Fehler
```bash
pip install --upgrade Pillow
pip install Pillow --no-cache-dir
```

### Monitor wird nicht erkannt
- Versuche das Programm neu zu starten
- Überprüfe die Monitoreinstellungen in Windows
- Verwende standardmäßig Model 1

## Dateistruktur

```
ReRecall/
├── recall.py              # Hauptprogramm
├── requirements.txt       # Python Dependencies
└── README.md             # Diese Datei
```

## Zukünftige Features

- 🔍 Bildsuche in gespeicherten Screenshots
- 📊 Dashboard mit Screenshot-Statistiken
- 🎬 Video-Erstellung aus Screenshots
- 🔐 Verschlüsslung von sensiblen Screenshots
- ⚙️ Erweiterte Filter und Verarbeitung

## Lizenz

MIT License - Frei verwendbar für private und kommerzielle Projekte

## Support

Bei Fragen oder Problemen:
1. Überprüfe die Logs in der Tray-Benachrichtigung
2. Versuche, das Programm neu zu starten
3. Überprüfe die Berechtigungen für den Speicherpfad
