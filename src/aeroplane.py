class Aeroplane:
    """Класс для представления самолёта с валидацией и сравнением."""

    def __init__(
        self,
        icao24: str,
        callsign: str,
        origin_country: str,
        longitude: float,
        latitude: float,
        altitude: float,
        velocity: float,
    ):
        """
        Инициализация самолёта.
        """
        self.icao24 = icao24
        self.callsign = callsign
        self.origin_country = origin_country
        self.longitude = longitude
        self.latitude = latitude
        self.altitude = altitude
        self.velocity = velocity
        self._validate()

    def _validate(self):
        """Валидация атрибутов."""
        if not isinstance(self.icao24, str) or len(self.icao24) < 4:
            raise ValueError("ICAO24 должен быть строкой длиной 24 символа")
        if not isinstance(self.callsign, str):
            raise ValueError("Позывной должен быть строкой")
        if not isinstance(self.origin_country, str):
            raise ValueError("Страна регистрации должна быть строкой")
        if not isinstance(self.longitude, (int, float)) or not (-180 <= self.longitude <= 180):
            raise ValueError("Долгота должна быть числом от -180 до 180")
        if not isinstance(self.latitude, (int, float)) or not (-90 <= self.latitude <= 90):
            raise ValueError("Широта должна быть числом от -90 до 90")
        if not isinstance(self.altitude, (int, float)) or self.altitude < 0:
            raise ValueError("Высота должна быть неотрицательным числом")
        if not isinstance(self.velocity, (int, float)) or self.velocity < 0:
            raise ValueError("Скорость должна быть неотрицательным числом")

    def __lt__(self, other):
        """Сравнение самолётов по высоте (меньше)."""
        if not isinstance(other, Aeroplane):
            raise TypeError("Можно сравнивать только объекты Aeroplane")
        return self.altitude < other.altitude

    def __gt__(self, other):
        """Сравнение самолётов по высоте (больше)."""
        return other < self

    def __le__(self, other):
        return self.altitude <= other.altitude

    def __ge__(self, other):
        return self.altitude >= other.altitude

    def __eq__(self, other):
        if not isinstance(other, Aeroplane):
            return False
        return self.icao24 == other.icao24

    def __repr__(self):
        return (
            f"Aeroplane(icao24={self.icao24}, callsign={self.callsign}, "
            f"origin_country={self.origin_country}, altitude={self.altitude}, "
            f"velocity={self.velocity})"
        )
