"""
Recall - Screenshot Automation Tool für Windows
Ein Python-basiertes Tool zum automatischen Erstellen von Screenshots mit UI für Einstellungen
"""

import sys
import json
import os
import threading
import time
from datetime import datetime
from pathlib import Path
from PIL import ImageGrab
import screeninfo

try:
    import win32gui
except ImportError:
    win32gui = None

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QSystemTrayIcon, QMenu, QDialog, 
    QVBoxLayout, QHBoxLayout, QLabel, QSpinBox, QComboBox, QColorDialog,
    QPushButton, QLineEdit, QCheckBox, QFileDialog, QMessageBox, QTabWidget,
    QWidget, QScrollArea
)
from PyQt5.QtGui import QIcon, QColor, QPixmap, QFont
from PyQt5.QtCore import Qt, pyqtSignal, QThread, QTimer, QSize
from PyQt5.QtWidgets import QCheckBox


class ScreenshotWorker(QThread):
    """Worker Thread für Screenshots im Hintergrund"""
    screenshot_taken = pyqtSignal(str)
    error_occurred = pyqtSignal(str)
    
    def __init__(self, config):
        super().__init__()
        self.config = config
        self.running = True
        self.daemon = True
        
    def run(self):
        """Nimmt regelmäßig Screenshots"""
        while self.running:
            try:
                # Berechne das Intervall in Sekunden
                if self.config['interval_unit'] == 'seconds':
                    interval = self.config['interval_value']
                else:  # minutes
                    interval = self.config['interval_value'] * 60
                
                time.sleep(interval)
                
                if not self.running:
                    break
                
                self.take_screenshots()
            except Exception as e:
                self.error_occurred.emit(f"Fehler beim Screenshot: {str(e)}")
    
    def take_screenshots(self):
        """Nimmt Screenshots von ausgewählten Monitoren"""
        try:
            monitors = self.get_monitors()
            selected_monitors = self.config['monitors']
            
            # Get active app name
            app_name = self.get_active_app()
            
            # Erstelle Datum Verzeichnis
            date_folder = datetime.now().strftime("%d.%m.%Y")
            timestamp = datetime.now().strftime("%H%M%S")
            
            base_save_dir = Path(self.config['save_path'])
            save_dir = base_save_dir / date_folder
            save_dir.mkdir(parents=True, exist_ok=True)
            
            screenshot_files = []
            
            for monitor_idx in selected_monitors:
                if monitor_idx < len(monitors):
                    monitor = monitors[monitor_idx]
                    
                    try:
                        # Erstelle Screenshot von diesem Monitor
                        # Make sure bbox is correct: (left, top, right, bottom)
                        screenshot = ImageGrab.grab(bbox=monitor, all_screens=False)
                        
                        # Ändere Größe wenn nötig
                        resolution = self.config.get('resolution', 'Original')
                        if resolution and resolution != 'Original':
                            try:
                                width, height = map(int, resolution.split('x'))
                                screenshot = screenshot.resize((width, height))
                            except (ValueError, AttributeError):
                                pass  # Nutze Original Größe bei Fehler
                        
                        # Speichere Bild
                        filename = f"screenshot_{timestamp}_{app_name}_monitor_{monitor_idx + 1}.png"
                        filepath = save_dir / filename
                        screenshot.save(filepath)
                        screenshot_files.append(str(filepath))
                    except Exception as e:
                        print(f"Fehler bei Monitor {monitor_idx + 1}: {e}")
                        self.error_occurred.emit(f"Fehler bei Monitor {monitor_idx + 1}: {str(e)}")
            
            if screenshot_files:
                if self.config.get('show_notifications', False):
                    pass  # Keine Benachrichtigung bei Erfolg
        except Exception as e:
            self.error_occurred.emit(f"Fehler beim Screenshot erstellen: {str(e)}")
    
    def get_active_app(self):
        """Gibt den Namen der aktiven Anwendung zurück"""
        try:
            if win32gui:
                hwnd = win32gui.GetForegroundWindow()
                window_text = win32gui.GetWindowText(hwnd)
                
                # Extrahiere den App-Namen
                if window_text:
                    # Entferne lange Pfade
                    app_name = window_text.split(' - ')[-1]  # z.B. "Datei.txt - VS Code" -> "VS Code"
                    app_name = app_name.split('—')[-1]  # Alternative
                    app_name = app_name.strip()
                    
                    # Verkürze auf 30 Zeichen
                    app_name = app_name[:30].replace(' ', '_').replace('/', '_').replace('\\', '_').replace(':', '')
                    app_name = app_name.replace('__', '_').replace('__', '_')  # Doppelunterstriche
                    
                    return app_name if app_name else 'Unknown'
                else:
                    # Versuche über Prozessname
                    try:
                        import psutil
                        pid = win32gui.GetWindowThreadProcessId(hwnd)[1]
                        return psutil.Process(pid).name().replace('.exe', '').replace('.', '_')
                    except:
                        return 'Unknown'
            else:
                return 'Unknown'
        except Exception as e:
            print(f"Error getting app name: {e}")
            return 'Unknown'
    
    def get_monitors(self):
        """Gibt Liste der Monitore zurück"""
        try:
            from screeninfo import get_monitors
            monitors = [(m.x, m.y, m.x + m.width, m.y + m.height) for m in get_monitors()]
            return monitors
        except:
            # Fallback auf Haupt-Monitor
            return [(0, 0, 1920, 1080)]
    
    def stop(self):
        """Stoppt den Worker"""
        self.running = False


class SettingsDialog(QDialog):
    """Dialog für Einstellungen"""
    
    def __init__(self, config_path, parent=None):
        super().__init__(parent)
        self.config_path = config_path
        self.config = self.load_config()
        self.init_ui()
        self.setWindowTitle("Recall - Einstellungen")
        self.setGeometry(100, 100, 600, 500)
    
    def init_ui(self):
        """Erstellt die UI"""
        layout = QVBoxLayout()
        
        # Tabs für verschiedene Einstellungen
        tabs = QTabWidget()
        
        # Tab 1: Screenshot-Einstellungen
        screenshot_tab = QWidget()
        screenshot_layout = QVBoxLayout()
        
        # Zeitintervall
        interval_layout = QHBoxLayout()
        interval_layout.addWidget(QLabel("Zeitintervall:"))
        self.interval_spinbox = QSpinBox()
        self.interval_spinbox.setValue(self.config.get('interval_value', 5))
        self.interval_spinbox.setMinimum(1)
        self.interval_spinbox.setMaximum(3600)
        interval_layout.addWidget(self.interval_spinbox)
        
        self.interval_combo = QComboBox()
        self.interval_combo.addItems(["Sekunden", "Minuten"])
        if self.config.get('interval_unit') == 'minutes':
            self.interval_combo.setCurrentText("Minuten")
        interval_layout.addWidget(self.interval_combo)
        screenshot_layout.addLayout(interval_layout)
        
        # Speicherpfad
        path_layout = QHBoxLayout()
        path_layout.addWidget(QLabel("Speicherpfad:"))
        self.path_input = QLineEdit()
        self.path_input.setText(self.config.get('save_path', str(Path.home() / 'Recall_Screenshots')))
        path_layout.addWidget(self.path_input)
        
        browse_btn = QPushButton("Durchsuchen...")
        browse_btn.clicked.connect(self.browse_folder)
        path_layout.addWidget(browse_btn)
        screenshot_layout.addLayout(path_layout)
        
        # Bildauflösung
        resolution_layout = QHBoxLayout()
        resolution_layout.addWidget(QLabel("Bildauflösung:"))
        self.resolution_combo = QComboBox()
        resolutions = ["Original", "1920x1080", "1280x720", "800x600", "640x480"]
        self.resolution_combo.addItems(resolutions)
        current_res = self.config.get('resolution', 'Original')
        if current_res in resolutions:
            self.resolution_combo.setCurrentText(current_res)
        resolution_layout.addWidget(self.resolution_combo)
        screenshot_layout.addLayout(resolution_layout)
        
        # Benachrichtigungen aktivieren
        notifications_layout = QHBoxLayout()
        self.notifications_checkbox = QCheckBox("Nur Fehler-Benachrichtigungen")
        self.notifications_checkbox.setChecked(self.config.get('show_notifications', False))
        notifications_layout.addWidget(self.notifications_checkbox)
        notifications_layout.addStretch()
        screenshot_layout.addLayout(notifications_layout)
        
        screenshot_layout.addStretch()
        screenshot_tab.setLayout(screenshot_layout)
        tabs.addTab(screenshot_tab, "Screenshot")
        
        # Tab 2: Display-Einstellungen
        display_tab = QWidget()
        display_layout = QVBoxLayout()
        
        display_layout.addWidget(QLabel("Monitore (max. 3):"))
        
        self.monitor_checkboxes = []
        try:
            from screeninfo import get_monitors
            monitors = get_monitors()
            for i, monitor in enumerate(monitors[:3]):
                checkbox = QCheckBox(f"Monitor {i + 1} ({monitor.width}x{monitor.height})")
                checkbox.setChecked(i in self.config.get('monitors', [0]))
                self.monitor_checkboxes.append(checkbox)
                display_layout.addWidget(checkbox)
        except:
            checkbox = QCheckBox("Monitor 1 (Standard)")
            checkbox.setChecked(True)
            self.monitor_checkboxes.append(checkbox)
            display_layout.addWidget(checkbox)
        
        # Hintergrundfarbe (für zukünftige Nutzung)
        color_layout = QHBoxLayout()
        color_layout.addWidget(QLabel("Button-Farbe:"))
        self.color_btn = QPushButton()
        color_hex = self.config.get('button_color', '#0066cc')
        self.current_color = QColor(color_hex)
        self.update_color_btn()
        self.color_btn.clicked.connect(self.choose_color)
        color_layout.addWidget(self.color_btn)
        color_layout.addStretch()
        display_layout.addLayout(color_layout)
        
        # Hintergrundfarbe UI
        bg_layout = QHBoxLayout()
        bg_layout.addWidget(QLabel("Hintergrundfarbe:"))
        self.bg_color_btn = QPushButton()
        bg_hex = self.config.get('bg_color', '#1a1a2e')
        self.current_bg_color = QColor(bg_hex)
        self.update_bg_color_btn()
        self.bg_color_btn.clicked.connect(self.choose_bg_color)
        bg_layout.addWidget(self.bg_color_btn)
        bg_layout.addStretch()
        display_layout.addLayout(bg_layout)
        
        display_layout.addStretch()
        display_tab.setLayout(display_layout)
        tabs.addTab(display_tab, "Display")
        
        layout.addWidget(tabs)
        
        # Buttons
        button_layout = QHBoxLayout()
        save_btn = QPushButton("Speichern")
        save_btn.clicked.connect(self.save_settings)
        cancel_btn = QPushButton("Abbrechen")
        cancel_btn.clicked.connect(self.reject)
        
        button_layout.addStretch()
        button_layout.addWidget(save_btn)
        button_layout.addWidget(cancel_btn)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def browse_folder(self):
        """Wählt einen Ordner"""
        folder = QFileDialog.getExistingDirectory(self, "Speicherpfad auswählen")
        if folder:
            self.path_input.setText(folder)
    
    def choose_color(self):
        """Wählt eine Farbe für Buttons"""
        color = QColorDialog.getColor(self.current_color, self, "Button-Farbe auswählen")
        if color.isValid():
            self.current_color = color
            self.update_color_btn()
    
    def choose_bg_color(self):
        """Wählt eine Hintergrund-Farbe"""
        color = QColorDialog.getColor(self.current_bg_color, self, "Hintergrundfarbe auswählen")
        if color.isValid():
            self.current_bg_color = color
            self.update_bg_color_btn()
    
    def update_color_btn(self):
        """Aktualisiert den Button-Farb-Button"""
        pixmap = QPixmap(30, 30)
        pixmap.fill(self.current_color)
        self.color_btn.setIcon(QIcon(pixmap))
        self.color_btn.setIconSize(QSize(30, 30))
    
    def update_bg_color_btn(self):
        """Aktualisiert den Hintergrund-Farb-Button"""
        pixmap = QPixmap(30, 30)
        pixmap.fill(self.current_bg_color)
        self.bg_color_btn.setIcon(QIcon(pixmap))
        self.bg_color_btn.setIconSize(QSize(30, 30))
    
    def load_config(self):
        """Lädt Konfiguration"""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                return json.load(f)
        return self.get_default_config()
    
    @staticmethod
    def get_default_config():
        """Gibt Standard-Konfiguration zurück"""
        return {
            'interval_value': 5,
            'interval_unit': 'seconds',
            'save_path': str(Path.home() / 'Recall_Screenshots'),
            'resolution': 'Original',
            'monitors': [0],
            'bg_color': '#1a1a2e',
            'button_color': '#0066cc',
            'show_notifications': False
        }
    
    def save_settings(self):
        """Speichert Einstellungen"""
        self.config['interval_value'] = self.interval_spinbox.value()
        self.config['interval_unit'] = 'minutes' if self.interval_combo.currentText() == "Minuten" else 'seconds'
        self.config['save_path'] = self.path_input.text()
        self.config['resolution'] = self.resolution_combo.currentText()
        self.config['monitors'] = [i for i, cb in enumerate(self.monitor_checkboxes) if cb.isChecked()]
        self.config['bg_color'] = self.current_bg_color.name()
        self.config['button_color'] = self.current_color.name()
        self.config['show_notifications'] = self.notifications_checkbox.isChecked()
        
        if not self.config['monitors']:
            QMessageBox.warning(self, "Fehler", "Wähle mindestens einen Monitor aus!")
            return
        
        with open(self.config_path, 'w') as f:
            json.dump(self.config, f, indent=2)
        
        QMessageBox.information(self, "Erfolg", "Einstellungen gespeichert!")
        self.accept()


class RecallApp(QMainWindow):
    """Hauptanwendung"""
    
    def __init__(self):
        super().__init__()
        self.config_path = Path.home() / '.recall_config.json'
        self.load_config()
        self.init_ui()
        self.init_tray()
        self.start_worker()
    
    def load_config(self):
        """Lädt Konfiguration"""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                self.config = json.load(f)
        else:
            self.config = SettingsDialog.get_default_config()
            self.save_config()
    
    def save_config(self):
        """Speichert Konfiguration"""
        with open(self.config_path, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def init_ui(self):
        """Erstellt die UI"""
        self.setWindowTitle("Recall")
        self.setGeometry(100, 100, 600, 450)
        
        bg_color = self.config.get('bg_color', '#1a1a2e')
        button_color = self.config.get('button_color', '#0066cc')
        
        # Dunklere Button-Farbe für Hover
        from PIL import ImageColor
        try:
            r, g, b = ImageColor.getrgb(button_color)
            hover_color = f"rgb({max(0, r-30)}, {max(0, g-30)}, {max(0, b-30)})"
            press_color = f"rgb({max(0, r-50)}, {max(0, g-50)}, {max(0, b-50)})"
        except:
            hover_color = "#0052a3"
            press_color = "#003d7a"
        
        self.setStyleSheet(f"""
            QMainWindow {{ background-color: {bg_color}; }}
            QLabel {{ color: white; }}
            QLineEdit {{ background-color: #2a2a3e; color: white; border: 1px solid #444; padding: 5px; }}
            QPushButton {{ 
                background-color: {button_color}; 
                color: white; 
                border: none; 
                border-radius: 6px; 
                padding: 10px 20px;
                font-size: 14px;
            }}
            QPushButton:hover {{ background-color: {hover_color}; }}
            QPushButton:pressed {{ background-color: {press_color}; }}
            QComboBox {{ background-color: #2a2a3e; color: white; border: 1px solid #444; }}
            QComboBox::drop-down {{ border: none; }}
        """)
        
        # Hauptwidget
        main_widget = QWidget()
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Header
        header = QLabel("Recall")
        header.setStyleSheet("font-size: 32px; font-weight: bold; color: white;")
        layout.addWidget(header)
        
        # Status
        status_text = f"Screenshots werden alle {self.config['interval_value']} "
        status_text += 'Minuten' if self.config['interval_unit'] == 'minutes' else 'Sekunden'
        status_text += " erstellt"
        
        status_label = QLabel(status_text)
        status_label.setStyleSheet("color: #00ff00; font-size: 13px;")
        layout.addWidget(status_label)
        
        # Monitor Info
        monitors_str = ", ".join([f"Monitor {i+1}" for i in self.config.get('monitors', [0])])
        monitor_label = QLabel(f"Aktive Monitore: {monitors_str}")
        monitor_label.setStyleSheet("color: #00ff00; font-size: 13px;")
        layout.addWidget(monitor_label)
        
        # Pfad Info
        path_display = Path(self.config.get('save_path', '')).name
        if not path_display:
            path_display = self.config.get('save_path', '')
        path_label = QLabel(f"Speicherpfad: {path_display}")
        path_label.setStyleSheet("color: #888888; font-size: 12px;")
        layout.addWidget(path_label)
        
        # Datum-Ordner Info
        date_folder = datetime.now().strftime("%d.%m.%Y")
        date_label = QLabel(f"Heute Ordner: {date_folder}")
        date_label.setStyleSheet("color: #888888; font-size: 12px;")
        layout.addWidget(date_label)
        
        layout.addSpacing(10)
        
        # Buttons Layout
        buttons_layout = QHBoxLayout()
        
        # Großer Einstellungsknopf
        settings_btn = QPushButton("⚙️ Einstellungen")
        settings_btn.setMinimumHeight(70)
        font = QFont()
        font.setPointSize(14)
        settings_btn.setFont(font)
        settings_btn.clicked.connect(self.open_settings)
        buttons_layout.addWidget(settings_btn)
        
        # Suche Button
        search_btn = QPushButton("🔍 Suche")
        search_btn.setMinimumHeight(70)
        search_btn.setFont(font)
        search_btn.clicked.connect(self.open_search)
        buttons_layout.addWidget(search_btn)
        
        layout.addLayout(buttons_layout)
        
        layout.addStretch()
        main_widget.setLayout(layout)
        self.setCentralWidget(main_widget)
    
    def init_tray(self):
        """Erstellt Systemtray-Icon"""
        self.tray = QSystemTrayIcon(self)
        self.tray.setIcon(self.style().standardIcon(self.style().SP_MediaPlay))
        
        menu = QMenu()
        show_action = menu.addAction("Anzeigen")
        show_action.triggered.connect(self.show_window)
        
        settings_action = menu.addAction("Einstellungen")
        settings_action.triggered.connect(self.open_settings)
        
        timeline_action = menu.addAction("Timeline Viewer")
        timeline_action.triggered.connect(self.open_timeline_viewer)
        
        menu.addSeparator()
        quit_action = menu.addAction("Beenden")
        quit_action.triggered.connect(self.quit_app)
        
        self.tray.setContextMenu(menu)
        self.tray.show()
        
        self.tray.activated.connect(self.tray_activated)
    
    def tray_activated(self, reason):
        """Tray-Icon Click"""
        if reason == QSystemTrayIcon.DoubleClick:
            self.show_window()
    
    def show_window(self):
        """Zeigt Fenster"""
        self.showNormal()
        self.activateWindow()
    
    def open_settings(self):
        """Öffnet Einstellungen"""
        dialog = SettingsDialog(str(self.config_path), self)
        if dialog.exec_():
            self.load_config()
            self.stop_worker()
            self.start_worker()
    
    def open_search(self):
        """Öffnet Screenshot-Suche"""
        try:
            from screenshot_finder import ScreenshotFinder
            search_dialog = ScreenshotFinder(self.config['save_path'], self)
            search_dialog.exec_()
        except ImportError:
            # Fallback wenn screenshot_finder nicht vorhanden
            save_path = self.config['save_path']
            os.startfile(save_path)
        except Exception as e:
            QMessageBox.warning(self, "Fehler", f"Fehler beim Öffnen der Suche: {e}")
    
    def open_timeline_viewer(self):
        """Opens the Timeline Viewer"""
        try:
            os.system("python D:\\Coding\\ReRecall\\timeline_viewer.py")
        except Exception as e:
            QMessageBox.warning(self, "Fehler", f"Fehler beim Öffnen des Timeline Viewers: {e}")
    
    def start_worker(self):
        """Startet Screenshot-Worker"""
        self.worker = ScreenshotWorker(self.config)
        self.worker.screenshot_taken.connect(self.on_screenshot_taken)
        self.worker.error_occurred.connect(self.on_error)
        self.worker.start()
    
    def stop_worker(self):
        """Stoppt Screenshot-Worker"""
        if hasattr(self, 'worker'):
            self.worker.stop()
            self.worker.wait()
    
    def on_screenshot_taken(self, message):
        """Screenshot erstellt"""
        self.tray.showMessage("Recall", message, msecs=2000)
    
    def on_error(self, error_msg):
        """Fehler aufgetreten"""
        self.tray.showMessage("Recall - Fehler", error_msg, QSystemTrayIcon.Warning, msecs=3000)
    
    def closeEvent(self, event):
        """Fenster geschlossen"""
        if self.tray.isVisible():
            self.hide()
            event.ignore()
        else:
            event.accept()
    
    def quit_app(self):
        """Schließt Anwendung"""
        self.stop_worker()
        QApplication.quit()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    recall = RecallApp()
    recall.show()
    sys.exit(app.exec_())
