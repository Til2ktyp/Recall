"""
Recall - Screenshot Finder & Suche Tool
Sucht Screenshots nach App-Namen
"""

import os
from pathlib import Path
from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, 
    QListWidget, QListWidgetItem, QLabel, QMessageBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap, QIcon
import re


class ScreenshotFinder(QDialog):
    """Dialog zum Suchen von Screenshots nach App-Namen"""
    
    def __init__(self, save_path, parent=None):
        super().__init__(parent)
        self.save_path = Path(save_path)
        self.init_ui()
        self.setWindowTitle("Recall - Screenshot Suche")
        self.setGeometry(100, 100, 700, 600)
    
    def init_ui(self):
        """Erstellt die UI"""
        layout = QVBoxLayout()
        
        # Suchleiste
        search_layout = QHBoxLayout()
        search_layout.addWidget(QLabel("App-Namen suchen:"))
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("z.B. VS Code, Chrome, Notepad...")
        self.search_input.textChanged.connect(self.search_screenshots)
        search_layout.addWidget(self.search_input)
        layout.addLayout(search_layout)
        
        # Ergebnisliste
        self.results_list = QListWidget()
        layout.addWidget(self.results_list)
        
        # Buttons
        button_layout = QHBoxLayout()
        open_btn = QPushButton("Öffnen")
        open_btn.clicked.connect(self.open_screenshot)
        delete_btn = QPushButton("Löschen")
        delete_btn.clicked.connect(self.delete_screenshot)
        button_layout.addStretch()
        button_layout.addWidget(open_btn)
        button_layout.addWidget(delete_btn)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def search_screenshots(self):
        """Sucht Screenshots nach App-Namen"""
        self.results_list.clear()
        search_term = self.search_input.text().lower()
        
        if not search_term:
            return
        
        try:
            # Durchsuche alle Datum-Ordner
            for date_folder in self.save_path.iterdir():
                if date_folder.is_dir():
                    for screenshot in date_folder.glob("*.png"):
                        if search_term in screenshot.name.lower():
                            # Extrahiere App-Namen aus Dateiname
                            # Format: screenshot_TIME_APPNAME_monitor_X.png
                            parts = screenshot.name.split('_')
                            if len(parts) >= 4:
                                app_name = '_'.join(parts[2:-2])
                                item_text = f"[{date_folder.name}] {app_name} - {screenshot.name}"
                            else:
                                item_text = f"[{date_folder.name}] {screenshot.name}"
                            
                            item = QListWidgetItem(item_text)
                            item.setData(Qt.UserRole, str(screenshot))
                            self.results_list.addItem(item)
        except Exception as e:
            QMessageBox.warning(self, "Fehler", f"Fehler beim Suchen: {e}")
    
    def open_screenshot(self):
        """Öffnet den Screenshot"""
        current_item = self.results_list.currentItem()
        if current_item:
            filepath = current_item.data(Qt.UserRole)
            try:
                os.startfile(filepath)
            except Exception as e:
                QMessageBox.warning(self, "Fehler", f"Fehler beim Öffnen: {e}")
    
    def delete_screenshot(self):
        """Löscht den Screenshot"""
        current_item = self.results_list.currentItem()
        if current_item:
            filepath = Path(current_item.data(Qt.UserRole))
            reply = QMessageBox.question(self, "Löschen", f"Wirklich löschen? {filepath.name}")
            if reply == QMessageBox.Yes:
                try:
                    filepath.unlink()
                    self.search_screenshots()  # Refresh
                except Exception as e:
                    QMessageBox.warning(self, "Fehler", f"Fehler beim Löschen: {e}")
