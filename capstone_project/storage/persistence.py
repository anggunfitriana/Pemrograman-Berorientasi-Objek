import json
from pathlib import Path
from exceptions.custom_exceptions import DataStorageError

class DataPersistence:
    """Mengatur penyimpanan dan pembacaan data ke file JSON."""

    def __init__(self, filepath: str = "data/app_data.json"):
        self.filepath = Path(filepath)
        self.filepath.parent.mkdir(parents=True, exist_ok=True)

    def save_data(self, data: dict) -> None:
        try:
            with self.filepath.open("w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
        except Exception as e:
            raise DataStorageError(f"Gagal menyimpan data ke {self.filepath}: {e}")

    def load_data(self) -> dict:
        if not self.filepath.exists():
            return {"students": [], "lecturers": [], "courses": [], "enrollments": []}
        try:
            with self.filepath.open("r", encoding="utf-8") as file:
                return json.load(file)
        except Exception as e:
            raise DataStorageError(f"Gagal membaca data dari {self.filepath}: {e}")