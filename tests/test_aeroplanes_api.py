import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.aeroplanes_api import AeroplanesAPI


def test_get_country_bounds():
    api = AeroplanesAPI()
    bounds = api.get_country_bounds("Russia")
    assert isinstance(bounds, list)
    assert len(bounds) == 4
    assert all(isinstance(x, float) for x in bounds)


def test_get_country_bounds_not_found():
    api = AeroplanesAPI()
    try:
        api.get_country_bounds("NonexistentCountryXYZ")
    except ConnectionError:
        pass
    else:
        assert False, "Expected ConnectionError"
