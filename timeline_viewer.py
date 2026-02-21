"""
Recall – Timeline Viewer

- Das Bild‑Anzeige‑Widget (ImageViewer) zoomt immer um den Mittelpunkt des
  Anzeigefensters (die Bildschirm‑Mitte).
- Beim Zoom‑Out (Maus‑Rad‑nach‑unten) wird ein fester Faktor von **0.7**
  verwendet.  Der Zoom‑In‑Faktor bleibt 1.15.
- **Unter 70 % (scale ≤ 0.7) wird das Bild immer zentriert** (Offset = (0,0)).
- Der Cursor‑Zoom wurde entfernt, die weiche Zoom‑Animation (180 ms,
  OutCubic) bleibt erhalten.
- Beim automatischen Nachladen neuer Screenshots bleibt der aktuelle
  Zoom‑/Pan‑Zustand erhalten – das verhindert das „Zurückspringen“ der Ansicht.
"""

import sys
from pathlib import Path
from datetime import datetime, timedelta

from PyQt5.QtCore import (
    Qt,
    QTimer,
    QPoint,
    QPointF,
    QVariantAnimation,
    QEasingCurve,
)
from PyQt5.QtGui import QPixmap, QPainter
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QSlider,
)


# -------------------------------------------------------------------------
#   Bildanzeige – ImageViewer (zentriertes Zoomen, Faktor 0.7 beim Auszoomen)
# -------------------------------------------------------------------------
class ImageViewer(QLabel):
    """
    QLabel‑basiertes Widget, das Screenshots anzeigen kann.

    * Zoom erfolgt immer um den Mittelpunkt des Widgets.
    * Beim Zoom‑Out wird ein Faktor von **0.7** verwendet.
    * Ist der aktuelle Zoom‑Faktor **≤ 0.7**, wird das Bild automatisch zentriert
      (Offset = (0,0)).
    * Drag‑Panning ist nur aktiv, wenn das Bild größer als das Widget ist
      (scale > 0.7).
    * Der aktuelle Zoom‑ und Offset‑Zustand bleibt beim Aufruf von ``set_image``
      erhalten – wichtig, damit beim automatischen Nachladen neuer Screenshots
      die Ansicht nicht zurückspringt.
    """

    def __init__(self) -> None:
        super().__init__()
        self.setAlignment(Qt.AlignCenter)
        self.setStyleSheet(
            "background-color: #0a0a1a; border: 1px solid #333;"
        )

        # Bild und aktueller View‑Zustand
        self._pixmap: QPixmap | None = None
        self._scale: float = 0.67                # aktueller Zoom‑Faktor
        self._anim_scale: float = 1.0           # Zwischenskalierung für Animation
        self._offset: QPointF = QPointF(0, 0)   # Offset relativ zum Widget‑Mitte
        self._center: QPoint = QPoint(self.width() // 2, self.height() // 2)

        # Drag‑Handling
        self._drag_start: QPoint | None = None

        # Zoom‑Animation (wie im Original)
        self.zoom_anim = QVariantAnimation(self)
        self.zoom_anim.setDuration(180)                # ms
        self.zoom_anim.setEasingCurve(QEasingCurve.OutCubic)
        self.zoom_anim.valueChanged.connect(self._on_zoom_anim)

    # -----------------------------------------------------------------
    #   API
    # -----------------------------------------------------------------
    def set_image(self, pixmap: QPixmap, path: str) -> None:
        """Bild setzen, ohne Zoom‑/Pan‑Zustand zurückzusetzen."""
        self._pixmap = pixmap
        # Synchronisiere die Animations‑Skala, damit keine Sprünge entstehen.
        self._anim_scale = self._scale
        self.zoom_anim.stop()
        self.render()

    # -----------------------------------------------------------------
    #   Ereignisse
    # -----------------------------------------------------------------
    def wheelEvent(self, event):
        """Mausrad → Zoom immer um den Widget‑Mitte."""
        if not self._pixmap:
            return

        old_scale = self._scale

        # -----------------------------------------------------------------
        #   Zoom‑Faktor bestimmen:
        #   * nach oben (positiv) → reinzoomen mit Faktor 1.15
        #   * nach unten (negativ) → rauszoomen mit Faktor 0.7
        # -----------------------------------------------------------------
        if event.angleDelta().y() > 0:
            factor = 1.15                     # reinzoomen
        else:
            factor = 0.85                     # rauszoomen (vom Nutzer gewünscht)

        new_scale = max(0.2, min(old_scale * factor, 5.0))

        # -----------------------------------------------------------------
        #   Offset‑Logik:
        #   • bei scale ≤ 0.7 das Bild zentrieren (Offset = 0)
        #   • bei scale > 0.7 Offset proportional zum Skalierungs‑Verhältnis
        #     anpassen, damit das Bild um den Widget‑Mitte bleibt.
        # -----------------------------------------------------------------
        if new_scale <= 0.7:
            self._offset = QPointF(0, 0)
        else:
            scaling = new_scale / old_scale
            self._offset = QPointF(
                self._offset.x() * scaling,
                self._offset.y() * scaling,
            )

        # -----------------------------------------------------------------
        #   Animation starten
        # -----------------------------------------------------------------
        self._scale = new_scale
        self.zoom_anim.stop()
        self.zoom_anim.setStartValue(old_scale)
        self.zoom_anim.setEndValue(new_scale)
        self.zoom_anim.start()

    def _on_zoom_anim(self, value):
        """Slot – wird bei jedem Schritt der Zoom‑Animation aufgerufen."""
        self._anim_scale = value
        self.render(animated=True)

    # --------------------------- Drag ---------------------------------
    def mousePressEvent(self, event):
        """Linksklick → Drag starten (nur bei Zoom > 0.7)."""
        if event.button() == Qt.LeftButton and self._scale > 0.7:
            self._drag_start = event.pos()

    def mouseMoveEvent(self, event):
        if self._drag_start:
            delta = event.pos() - self._drag_start
            # Offset ist ein QPointF → konvertiere Delta zu float
            self._offset += QPointF(delta.x(), delta.y())
            self._drag_start = event.pos()
            self.render()

    def mouseReleaseEvent(self, event):
        self._drag_start = None

    # -----------------------------------------------------------------
    #   Größenänderung → Center neu berechnen
    # -----------------------------------------------------------------
    def resizeEvent(self, event):
        self._center = QPoint(self.width() // 2, self.height() // 2)
        self.render()

    # -----------------------------------------------------------------
    #   Rendering
    # -----------------------------------------------------------------
    def render(self, animated: bool = False) -> None:
        """Bild bzw. Zwischenskalierung auf ein Canvas malen."""
        if not self._pixmap:
            self.setPixmap(QPixmap())
            return

        scale = self._anim_scale if animated else self._scale

        scaled = self._pixmap.scaled(
            self._pixmap.size() * scale,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation,
        )

        canvas = QPixmap(self.size())
        canvas.fill(Qt.transparent)

        painter = QPainter(canvas)

        # Bildposition = Widget‑Mitte + Offset
        x = self._center.x() - scaled.width() // 2 + int(self._offset.x())
        y = self._center.y() - scaled.height() // 2 + int(self._offset.y())
        painter.drawPixmap(x, y, scaled)

        painter.end()
        self.setPixmap(canvas)


# -------------------------------------------------------------------------
#   Timeline‑Viewer (UI bleibt unverändert)
# -------------------------------------------------------------------------
class TimelineViewer(QMainWindow):
    def __init__(self, save_path):
        super().__init__()
        self.save_path = Path(save_path)

        self.current_date = datetime.now()
        self.screenshots = []
        self.current_index = 0
        self.has_loaded = False

        self.init_ui()
        self.load_screenshots()

        # Alle 2 s nach neuen Screenshots im Ordner schauen
        self.refresh_timer = QTimer()
        self.refresh_timer.timeout.connect(self.load_screenshots)
        self.refresh_timer.start(2000)

    # -----------------------------------------------------------------
    #   UI‑Aufbau (unverändert)
    # -----------------------------------------------------------------
    def init_ui(self):
        self.setWindowTitle("Recall - Timeline Viewer")
        self.setGeometry(100, 100, 1400, 900)

        self.setStyleSheet(
            """
            QMainWindow { background-color: #1a1a2e; }
            QLabel { color: white; }
            QPushButton {
                background-color: #0066cc;
                color: white;
                border-radius: 6px;
                padding: 8px 16px;
            }
            """
        )

        main = QWidget()
        layout = QVBoxLayout(main)

        # – Top‑Bar (Uhrzeit) ----------------------------------------
        top = QHBoxLayout()
        self.time_label = QLabel("00:00:00")
        self.time_label.setStyleSheet("font-size: 24px; font-weight: bold;")
        top.addWidget(self.time_label)
        top.addStretch()
        layout.addLayout(top)

        # – Bild‑ und Sidebar -----------------------------------------
        content = QHBoxLayout()

        self.viewer = ImageViewer()
        self.viewer.setMinimumSize(1000, 600)
        content.addWidget(self.viewer, 1)

        sidebar = QVBoxLayout()
        self.app_label = QLabel("App: --")
        self.monitor_label = QLabel("Monitor: --")
        self.detail_time = QLabel("Zeit: --")
        sidebar.addWidget(self.app_label)
        sidebar.addWidget(self.monitor_label)
        sidebar.addWidget(self.detail_time)
        sidebar.addStretch()

        prev_btn = QPushButton("⬅️ Vorher")
        next_btn = QPushButton("Nächstes ➡️")
        prev_btn.clicked.connect(self.show_previous)
        next_btn.clicked.connect(self.show_next)
        sidebar.addWidget(prev_btn)
        sidebar.addWidget(next_btn)

        content.addLayout(sidebar)
        layout.addLayout(content)

        # – Slider ----------------------------------------------------
        self.slider = QSlider(Qt.Horizontal)
        self.slider.sliderMoved.connect(self.on_slider)
        layout.addWidget(self.slider)

        # – Bottom‑Bar (Datum‑Navigation) ------------------------------
        bottom = QHBoxLayout()
        prev_day = QPushButton("◀ Vorheriger Tag")
        next_day = QPushButton("Nächster Tag ▶")
        prev_day.clicked.connect(self.prev_day)
        next_day.clicked.connect(self.next_day)

        self.date_label = QLabel(self.current_date.strftime("%d.%m.%Y"))
        self.date_label.setAlignment(Qt.AlignCenter)
        self.date_label.setStyleSheet("font-size: 16px; font-weight: bold;")

        bottom.addWidget(prev_day)
        bottom.addWidget(self.date_label, 1)
        bottom.addWidget(next_day)
        layout.addLayout(bottom)

        self.setCentralWidget(main)

    # -----------------------------------------------------------------
    #   Screenshot‑Handling
    # -----------------------------------------------------------------
    def load_screenshots(self):
        folder = self.save_path / self.current_date.strftime("%d.%m.%Y")
        self.screenshots = (
            sorted(folder.glob("*.png")) if folder.exists() else []
        )
        self.slider.setMaximum(max(0, len(self.screenshots) - 1))

        if self.screenshots:
            if not self.has_loaded:
                # Beim ersten Laden die neueste Aufnahme anzeigen
                self.current_index = len(self.screenshots) - 1
                self.has_loaded = True
            else:
                # Index beibehalten, aber nicht über die neue Länge hinaus
                self.current_index = min(
                    self.current_index, len(self.screenshots) - 1
                )
            self.show_screenshot()
        else:
            self.viewer.setText("Keine Screenshots")

    def show_screenshot(self):
        if not self.screenshots:
            return

        path = self.screenshots[self.current_index]
        pixmap = QPixmap(str(path))
        self.viewer.set_image(pixmap, str(path))

        parts = path.stem.split("_")
        if len(parts) >= 5:
            t = parts[1]
            app = "_".join(parts[2:-2]).replace("_", " ")
            mon = parts[-1]
            time_fmt = f"{t[0:2]}:{t[2:4]}:{t[4:6]}"
            self.time_label.setText(time_fmt)
            self.app_label.setText(f"App: {app}")
            self.monitor_label.setText(f"Monitor: {mon}")
            self.detail_time.setText(f"Zeit: {time_fmt}")

        # Slider‑Position ohne Signal‑Auslösung setzen
        self.slider.blockSignals(True)
        self.slider.setValue(self.current_index)
        self.slider.blockSignals(False)

    # -----------------------------------------------------------------
    #   Navigation
    # -----------------------------------------------------------------
    def show_previous(self):
        if self.current_index > 0:
            self.current_index -= 1
            self.show_screenshot()

    def show_next(self):
        if self.current_index < len(self.screenshots) - 1:
            self.current_index += 1
            self.show_screenshot()

    def on_slider(self, value):
        self.current_index = value
        self.show_screenshot()

    def prev_day(self):
        self.current_date -= timedelta(days=1)
        self.date_label.setText(self.current_date.strftime("%d.%m.%Y"))
        self.current_index = 0
        self.load_screenshots()

    def next_day(self):
        self.current_date += timedelta(days=1)
        self.date_label.setText(self.current_date.strftime("%d.%m.%Y"))
        self.current_index = 0
        self.load_screenshots()

    # -----------------------------------------------------------------
    #   Aufräumen
    # -----------------------------------------------------------------
    def closeEvent(self, event):
        self.refresh_timer.stop()
        super().closeEvent(event)


# -------------------------------------------------------------------------
#   Programm‑Start
# -------------------------------------------------------------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Pfad zu den Screenshot‑Ordnern (z. B. "Z:/") anpassen
    viewer = TimelineViewer(Path("Z:/"))
    viewer.show()

    sys.exit(app.exec_())
