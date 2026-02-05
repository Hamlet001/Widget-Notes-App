from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLabel, QSlider, QComboBox, QPushButton, QHBoxLayout
from PyQt6.QtCore import Qt

class SettingsDialog(QDialog):
    def __init__(self, settings_manager, parent=None):
        super().__init__(parent)
        self.settings = settings_manager
        self.setWindowTitle("Settings")
        self.resize(300, 200)
        
        layout = QVBoxLayout(self)
        
        layout.addWidget(QLabel("Opacity:"))
        self.opacity_slider = QSlider(Qt.Orientation.Horizontal)
        self.opacity_slider.setRange(20, 100)
        self.opacity_slider.setValue(int(self.settings.get("opacity", 0.9) * 100))
        self.opacity_slider.valueChanged.connect(self.on_opacity_change)
        layout.addWidget(self.opacity_slider)
        
        layout.addWidget(QLabel("Theme:"))
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["light", "dark", "custom"])
        self.theme_combo.setCurrentText(self.settings.get("theme", "light"))
        self.theme_combo.currentTextChanged.connect(self.on_theme_change)
        layout.addWidget(self.theme_combo)
        
        btn_layout = QHBoxLayout()
        self.btn_close = QPushButton("Close")
        self.btn_close.clicked.connect(self.accept)
        btn_layout.addWidget(self.btn_close)
        layout.addLayout(btn_layout)

    def on_opacity_change(self, value):
        opacity = value / 100.0
        self.settings.set("opacity", opacity)

    def on_theme_change(self, text):
        self.settings.set("theme", text)
