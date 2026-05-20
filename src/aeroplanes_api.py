from typing import Any, Dict, List

import requests

from src.abstract_api import AbstractAPI


class AeroplanesAPI(AbstractAPI):
    """Класс для работы с API OpenSky и REST Countries."""

    def get_country_bounds(self, country_name: str) -> List[float]:
        """Получает примерный bounding box страны через REST Countries API."""
        url = f"https://restcountries.com/v3.1/name/{country_name}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            if not data:
                raise ValueError(f"Страна '{country_name}' не найдена")

            latlng = data[0].get("latlng")
            if not latlng or len(latlng) < 2:
                raise ValueError(f"Не удалось получить координаты для '{country_name}'")

            lat, lon = latlng[0], latlng[1]
            # Примерный bounding box: широта ±5°, долгота ±10°
            return [lat - 5, lat + 5, lon - 10, lon + 10]
        except requests.RequestException as e:
            raise ConnectionError(f"Ошибка при запросе к REST Countries: {e}")

    def get_aeroplanes_in_bounds(self, bounds: List[float]) -> List[Dict[str, Any]]:
        """Получает список самолётов в заданных границах через OpenSky API."""
        url = "https://opensky-network.org/api/states/all"
        params = {
            "lamin": bounds[0],  # южная широта
            "lamax": bounds[1],  # северная широта
            "lomin": bounds[2],  # западная долгота
            "lomax": bounds[3],  # восточная долгота
        }
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            states = data.get("states", [])
            if not states:
                return []
            result = []
            for state in states:
                aeroplane = {
                    "icao24": state[0],
                    "callsign": state[1].strip() if state[1] else "",
                    "origin_country": state[2],
                    "longitude": state[5],
                    "latitude": state[6],
                    "altitude": state[7] if state[7] is not None else 0.0,
                    "velocity": state[9] if state[9] is not None else 0.0,
                }
                result.append(aeroplane)
            return result
        except requests.RequestException as e:
            raise ConnectionError(f"Ошибка при запросе к OpenSky: {e}")
