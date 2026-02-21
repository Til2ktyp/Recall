"""
Recall Utilities - Hilfsfunktionen für das Recall Programm
Enthält Tools für Cleanup, Bildverwaltung, etc.
"""

import os
import json
from pathlib import Path
from datetime import datetime, timedelta
from PIL import Image
import shutil

class RecallManager:
    """Manager für Recall Screenshots und Einstellungen"""
    
    def __init__(self, config_path=None):
        self.config_path = config_path or Path.home() / '.recall_config.json'
        self.config = self.load_config()
    
    def load_config(self):
        """Lädt Konfiguration"""
        if self.config_path.exists():
            with open(self.config_path, 'r') as f:
                return json.load(f)
        return {}
    
    def save_config(self, config):
        """Speichert Konfiguration"""
        with open(self.config_path, 'w') as f:
            json.dump(config, f, indent=2)
        self.config = config
    
    def cleanup_old_screenshots(self, days=7):
        """Löscht Screenshots älter als X Tage"""
        save_path = Path(self.config.get('save_path', str(Path.home() / 'Recall_Screenshots')))
        
        if not save_path.exists():
            return f"Pfad nicht gefunden: {save_path}"
        
        cutoff_date = datetime.now() - timedelta(days=days)
        deleted_count = 0
        
        for file in save_path.glob('screenshot_*.png'):
            if file.stat().st_mtime < cutoff_date.timestamp():
                file.unlink()
                deleted_count += 1
        
        return f"✅ {deleted_count} alte Screenshots gelöscht (älter als {days} Tage)"
    
    def get_storage_info(self):
        """Gibt Speicher-Informationen"""
        save_path = Path(self.config.get('save_path', str(Path.home() / 'Recall_Screenshots')))
        
        if not save_path.exists():
            return {"error": "Pfad existiert nicht"}
        
        total_size = 0
        file_count = 0
        
        for file in save_path.glob('screenshot_*.png'):
            total_size += file.stat().st_size
            file_count += 1
        
        size_mb = total_size / (1024 * 1024)
        
        return {
            "total_files": file_count,
            "total_size_mb": round(size_mb, 2),
            "path": str(save_path)
        }
    
    def create_screenshot_grid(self, output_path='recall_grid.png', grid_size=(4, 4)):
        """Erstellt ein Grid aus den letzten Screenshots"""
        save_path = Path(self.config.get('save_path', str(Path.home() / 'Recall_Screenshots')))
        
        if not save_path.exists():
            return "Pfad nicht gefunden"
        
        files = sorted(save_path.glob('screenshot_*.png'), key=lambda x: x.stat().st_mtime, reverse=True)
        files = files[:grid_size[0] * grid_size[1]]
        
        if not files:
            return "Keine Screenshots gefunden"
        
        # Berechne Grid-Größe
        thumb_width, thumb_height = 320, 200
        grid_width = grid_size[0] * thumb_width
        grid_height = grid_size[1] * thumb_height
        
        # Erstelle Grid
        grid = Image.new('RGB', (grid_width, grid_height), color='white')
        
        for idx, file in enumerate(files):
            row = idx // grid_size[0]
            col = idx % grid_size[0]
            
            try:
                img = Image.open(file)
                img.thumbnail((thumb_width, thumb_height))
                
                x = col * thumb_width
                y = row * thumb_height
                grid.paste(img, (x, y))
            except Exception as e:
                print(f"Fehler bei {file}: {e}")
        
        grid.save(output_path)
        return f"✅ Grid erstellt: {output_path}"
    
    def export_to_folder(self, destination, date_start=None, date_end=None):
        """Exportiert Screenshots in einen anderen Ordner"""
        source_path = Path(self.config.get('save_path', str(Path.home() / 'Recall_Screenshots')))
        dest_path = Path(destination)
        
        dest_path.mkdir(parents=True, exist_ok=True)
        
        exported = 0
        for file in source_path.glob('screenshot_*.png'):
            try:
                shutil.copy2(file, dest_path / file.name)
                exported += 1
            except Exception as e:
                print(f"Fehler beim Kopieren {file}: {e}")
        
        return f"✅ {exported} Screenshots exportiert nach {destination}"


def main():
    """Beispiel Nutzung"""
    manager = RecallManager()
    
    print("=" * 50)
    print("Recall Manager - Utilities")
    print("=" * 50)
    print()
    
    # Speicher-Info
    info = manager.get_storage_info()
    print("📊 Speicher-Information:")
    print(f"   Dateien: {info.get('total_files', 0)}")
    print(f"   Größe: {info.get('total_size_mb', 0)} MB")
    print(f"   Pfad: {info.get('path', 'N/A')}")
    print()
    
    # Cleanup Option
    response = input("Alte Screenshots löschen? (J/N): ").strip().upper()
    if response == 'J':
        days = input("Älter als wieviele Tage? (Standard: 7): ").strip()
        days = int(days) if days.isdigit() else 7
        result = manager.cleanup_old_screenshots(days)
        print(result)
        print()
    
    # Grid erstellen
    response = input("Screenshot-Grid erstellen? (J/N): ").strip().upper()
    if response == 'J':
        result = manager.create_screenshot_grid()
        print(result)


if __name__ == '__main__':
    main()
