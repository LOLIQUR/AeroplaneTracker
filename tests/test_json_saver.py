import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.aeroplane import Aeroplane
from src.json_saver import JSONSaver


def test_add_and_get_aeroplane(tmp_path):
    test_file = tmp_path / "test.json"
    saver = JSONSaver(filename=str(test_file))
    a = Aeroplane("abc123abc123abc123abc123", "SU123", "Russia", 30.0, 60.0, 10000.0, 800.0)
    saver.add_aeroplane(a)
    result = saver.get_aeroplanes_by_country("Russia")
    assert len(result) == 1
    assert result[0].icao24 == "abc123abc123abc123abc123"


def test_delete_aeroplane(tmp_path):
    test_file = tmp_path / "test.json"
    saver = JSONSaver(filename=str(test_file))
    a = Aeroplane("abc123abc123abc123abc123", "SU123", "Russia", 30.0, 60.0, 10000.0, 800.0)
    saver.add_aeroplane(a)
    saver.delete_aeroplane(a)
    result = saver.get_aeroplanes_by_country("Russia")
    assert len(result) == 0


def test_clear_all(tmp_path):
    test_file = tmp_path / "test.json"
    saver = JSONSaver(filename=str(test_file))
    a = Aeroplane("abc123abc123abc123abc123", "SU123", "Russia", 30.0, 60.0, 10000.0, 800.0)
    saver.add_aeroplane(a)
    saver.clear_all()
    result = saver.get_aeroplanes_by_country("Russia")
    assert len(result) == 0
