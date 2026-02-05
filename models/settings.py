import json
import os
from pathlib import Path

class SettingsManager:
    _instance = None
    
    DEFAULT_SETTINGS = {
        "theme": "light",
        "opacity": 0.9,
        "always_on_top": True,
        "font_family": "Segoe UI",
        "font_size": 14,
        "notes": [] 
    }

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(SettingsManager, cls).__new__(cls)
            cls._instance.config_dir = Path(os.getenv('APPDATA')) / "WidgetNotes"
            cls._instance.config_file = cls._instance.config_dir / "config.json"
            cls._instance.config = cls._instance.DEFAULT_SETTINGS.copy()
            cls._instance.load()
        return cls._instance

    def load(self):
        if not self.config_dir.exists():
            self.config_dir.mkdir(parents=True, exist_ok=True)
            
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.config.update(data)
            except Exception as e:
                print(f"Error loading settings: {e}")

    def save(self):
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=4)
        except Exception as e:
            print(f"Error saving settings: {e}")

    def get(self, key, default=None):
        return self.config.get(key, default)

    def set(self, key, value):
        self.config[key] = value
        self.save()
