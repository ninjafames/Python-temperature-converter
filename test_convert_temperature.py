import math
import os
import sys

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from gui import convert_temperature


def approx_equal(a: float, b: float, tolerance: float = 1e-6) -> bool:
    return math.isclose(a, b, abs_tol=tolerance)


def test_celsius_to_fahrenheit():
    assert approx_equal(convert_temperature(0, "C", "F"), 32.0)
    assert approx_equal(convert_temperature(100, "C", "F"), 212.0)


def test_fahrenheit_to_celsius():
    assert approx_equal(convert_temperature(32, "F", "C"), 0.0)
    assert approx_equal(convert_temperature(212, "F", "C"), 100.0)


def test_celsius_to_kelvin_and_back():
    assert approx_equal(convert_temperature(0, "C", "K"), 273.15)
    assert approx_equal(convert_temperature(273.15, "K", "C"), 0.0)


def test_celsius_to_rankine_and_back():
    assert approx_equal(convert_temperature(0, "C", "R"), 491.67)
    assert approx_equal(convert_temperature(491.67, "R", "C"), 0.0)


if __name__ == "__main__":
    test_celsius_to_fahrenheit()
    test_fahrenheit_to_celsius()
    test_celsius_to_kelvin_and_back()
    test_celsius_to_rankine_and_back()
    print("All tests passed.")