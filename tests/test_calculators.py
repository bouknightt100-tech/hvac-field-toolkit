import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from hvac_field_toolkit import calculators as calc


def test_superheat():
    assert calc.superheat(58, 45) == 13


def test_subcooling():
    assert calc.subcooling(105, 95) == 10


def test_temperature_split():
    assert calc.temperature_split(75, 55) == 20


def test_ohms_law_volts_amps():
    r = calc.ohms_law(volts=240, amps=10)
    assert r["ohms"] == 24
    assert r["watts"] == 2400


def test_ohms_law_requires_two_values():
    try:
        calc.ohms_law(volts=240)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")


def test_sensible_heat():
    assert calc.sensible_heat(1000, 20) == 21600


def test_total_heat():
    assert calc.total_heat(1000, 6) == 27000
