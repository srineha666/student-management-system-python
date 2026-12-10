import json
from pathlib import Path
from typing import List
from src.models import Student


class StorageHandler:
    """Handles persistent JSON file storage for student records."""

    def __init__(self, filepath: str = "data/students.json"):
        self.filepath = Path(filepath)
        self._ensure_storage_exists()

    def _ensure_storage_exists(self) -> None:
        self.filepath.parent.mkdir(parents=True, exist_ok=True)
        if not self.filepath.exists():
            self.save_all([])

    def load_all(self) -> List[Student]:
        try:
            with open(self.filepath, "r", encoding="utf-8") as file:
                raw_data = json.load(file)
                return [Student.from_dict(item) for item in raw_data]
        except (json.JSONDecodeError, KeyError, ValueError):
            return []

    def save_all(self, students: List[Student]) -> None:
        with open(self.filepath, "w", encoding="utf-8") as file:
            json.dump([s.to_dict() for s in students], file, indent=4)
