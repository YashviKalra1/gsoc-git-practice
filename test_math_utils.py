import pytest

from math_utils import add_numbers, divide_numbers, multiply_numbers, subtract_numbers


def test_add_negative():
    assert add_numbers(-1, -4) == -5


def test_add_positive():
    assert add_numbers(2, 3) == 5


def test_add_floats():
    assert add_numbers(0.1, 0.2) == pytest.approx(0.3)


def test_multiply_basic():
    assert multiply_numbers(3, 4) == 12


def test_multiply_by_zero():
    assert multiply_numbers(10, 0) == 0
    assert multiply_numbers(0, -7) == 0


def test_divide_basic():
    assert divide_numbers(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide_numbers(10, 0)


def test_subtract_numbers():
    assert subtract_numbers(10, 4) == 6
