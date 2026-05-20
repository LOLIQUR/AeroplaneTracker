import json
import os
from typing import List

from src.abstract_saver import AbstractSaver
from src.aeroplane import Aeroplane


class JSONSaver(AbstractSaver):
    """Сохраняет информацию о самолётах в JSON-файл."""

    def __init__(self, filename: str = "data/aeroplanes.json"):
        self.filename = filename
        os.makedirs(os.path.dirname(self.filename), exist_ok=True)
        if not os.path.exists(self.filename):
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump([], f)

    def _load_data(self) -> List[dict]:
        with open(self.filename, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save_data(self, data: List[dict]) -> None:
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        data = self._load_data()
        data.append(aeroplane.__dict__)
        self._save_data(data)

    def get_aeroplanes_by_country(self, country: str) -> List[Aeroplane]:
        data = self._load_data()
        result = []
        for item in data:
            if item.get("origin_country") == country:
                result.append(Aeroplane(**item))
        return result

    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        data = self._load_data()
        new_data = [item for item in data if item.get("icao24") != aeroplane.icao24]
        self._save_data(new_data)

    def clear_all(self) -> None:
        self._save_data([])
