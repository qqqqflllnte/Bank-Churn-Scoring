import json
import os

class SettingManager:
    def __init__(self):
        self.file_path = "config/settings.json"

        self.default_settings = {
            "frequency": 0.40,
            "periodicity": 0.35,
            "regularity": 0.25,
            "target_txns": 4.00,
            "high_risk": 60.00,
            "medium_risk": 35.00
        }

    def load_settings(self):
        if os.path.exists(self.file_path):
            with open(self.file_path, "r", encoding="utf-8") as f:
                return json.load(f)

        return self.default_settings.copy()

    def save(self, data):
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def reset(self):
        default = self.default_settings.copy()
        self.save(default)
        return default
                