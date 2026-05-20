from abc import ABC, abstractmethod
from typing import Any, Dict, List


class AbstractAPI(ABC):
    """Абстрактный класс для работы с внешними API."""

    @abstractmethod
    def get_country_bounds(self, country_name: str) -> List[float]:
        """Получает границы страны (bounding box) через API."""
        pass

    @abstractmethod
    def get_aeroplanes_in_bounds(self, bounds: List[float]) -> List[Dict[str, Any]]:
        """Получает список самолётов в заданных координатах."""
        pass
