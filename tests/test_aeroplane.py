import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.aeroplane import Aeroplane


def test_aeroplane_creation():
    a = Aeroplane("abc123abc123abc123abc123", "SU123", "Russia", 30.0, 60.0, 10000.0, 800.0)
    assert a.icao24 == "abc123abc123abc123abc123"
    assert a.callsign == "SU123"
    assert a.altitude == 10000.0


def test_aeroplane_validation_error():
    try:
        Aeroplane("a", "SU123", "Russia", 30.0, 60.0, 10000.0, 800.0)
    except ValueError:
        pass
    else:
        assert False, "Expected ValueError"


def test_aeroplane_comparison():
    a1 = Aeroplane("aaaa", "1", "R", 0, 0, 1000, 500)
    a2 = Aeroplane("bbbb", "2", "R", 0, 0, 2000, 500)
    assert a1 < a2
    assert a2 > a1
