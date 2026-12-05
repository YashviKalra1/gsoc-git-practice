from math_utils import add_numbers
def test_add_positive():
     assert add_numbers(2, 3) == 5
def test_add_negative():
    assert add_numbers(-1, -4) == -5
