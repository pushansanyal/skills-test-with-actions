import sys
import os

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))
from calculations import area_of_circle, get_nth_fibonacci  # noqa: E402


def test_area_of_circle_positive_radius():
    assert abs(area_of_circle(1) - 3.14159) < 1e-5


def test_area_of_circle_zero_radius():
    assert area_of_circle(0) == 0


def test_get_nth_fibonacci_zero():
    assert get_nth_fibonacci(0) == 0


def test_get_nth_fibonacci_one():
    assert get_nth_fibonacci(1) == 1


def test_get_nth_fibonacci_ten():
    assert get_nth_fibonacci(10) == 55


def test_area_of_circle_negative_radius():
    with pytest.raises(ValueError):
        area_of_circle(-1)


def test_get_nth_fibonacci_negative():
    with pytest.raises(ValueError):
        get_nth_fibonacci(-1)
