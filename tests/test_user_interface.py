import os
import sys
from unittest.mock import patch

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.aeroplane import Aeroplane
from src.user_interface import user_interaction


def test_user_interaction_exit(monkeypatch):
    responses = ["5"]
    monkeypatch.setattr("builtins.input", lambda _: responses.pop(0))
    user_interaction()


def test_get_aeroplanes_by_country(monkeypatch, capsys):
    responses = ["1", "Russia", "5"]
    monkeypatch.setattr("builtins.input", lambda _: responses.pop(0))

    with patch("src.user_interface.AeroplanesAPI") as MockAPI:
        mock_api = MockAPI.return_value
        mock_api.get_country_bounds.return_value = [55, 65, 90, 110]
        mock_api.get_aeroplanes_in_bounds.return_value = [
            {
                "icao24": "abc123abc123abc123abc123",
                "callsign": "SU123",
                "origin_country": "Russia",
                "longitude": 100,
                "latitude": 60,
                "altitude": 10000,
                "velocity": 800,
            }
        ]

        user_interaction()
        captured = capsys.readouterr()
        assert "Найдено и сохранено 1 самолётов" in captured.out


def test_top_n_aeroplanes(monkeypatch, capsys):
    responses = ["2", "1", "5"]
    monkeypatch.setattr("builtins.input", lambda _: responses.pop(0))

    with patch("src.user_interface.JSONSaver") as MockSaver:
        mock_saver = MockSaver.return_value
        mock_saver.get_all = lambda: [
            Aeroplane("aaaa", "SU1", "Russia", 0, 0, 10000, 800),
            Aeroplane("bbbb", "SU2", "USA", 0, 0, 20000, 900),
        ]
        mock_saver._load_data = lambda: [
            {
                "icao24": "aaaa",
                "callsign": "SU1",
                "origin_country": "Russia",
                "longitude": 0,
                "latitude": 0,
                "altitude": 10000,
                "velocity": 800,
            },
            {
                "icao24": "bbbb",
                "callsign": "SU2",
                "origin_country": "USA",
                "longitude": 0,
                "latitude": 0,
                "altitude": 20000,
                "velocity": 900,
            },
        ]

        user_interaction()
        captured = capsys.readouterr()
        assert "Топ 1 самолётов по высоте" in captured.out or "SU2" in captured.out


def test_filter_by_country(monkeypatch, capsys):
    responses = ["3", "Russia", "5"]
    monkeypatch.setattr("builtins.input", lambda _: responses.pop(0))

    with patch("src.user_interface.JSONSaver"):
        user_interaction()
        captured = capsys.readouterr()
        assert "Самолёты с регистрацией в 'Russia'" in captured.out


def test_clear_all(monkeypatch, capsys):
    responses = ["4", "5"]
    monkeypatch.setattr("builtins.input", lambda _: responses.pop(0))

    with patch("src.user_interface.JSONSaver"):
        user_interaction()
        captured = capsys.readouterr()
        assert "Все данные очищены" in captured.out
