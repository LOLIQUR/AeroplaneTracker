from abc import ABC, abstractmethod
from typing import List

from src.aeroplane import Aeroplane


class AbstractSaver(ABC):
    """Абстрактный класс для сохранения и загрузки данных о самолётах."""

    @abstractmethod
    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Добавляет информацию о самолёте в хранилище."""
        pass

    @abstractmethod
    def get_aeroplanes_by_country(self, country: str) -> List[Aeroplane]:
        """Возвращает самолёты по стране регистрации."""
        pass

    @abstractmethod
    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Удаляет информацию о самолёте из хранилища."""
        pass

    @abstractmethod
    def clear_all(self) -> None:
        """Очищает хранилище."""
        pass
