import pytest
from project import add, divide, sqrt, sine, log10


def test_add():
    assert add(5, 3) == 8.0
    assert add(-5, 5) == 0.0
    assert add(10, 20) == 30.0
    assert add(2.5, 3.5) == 6.0
    assert add(0, 0) == 0.0


def test_divide():
    assert divide(10, 2) == 5.0
    assert divide(15, 3) == 5.0
    assert divide(7, 2) == 3.5
    assert divide(0, 5) == 0.0
    assert divide(100, 4) == 25.0


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(5, 0)


def test_sqrt():
    assert sqrt(4) == 2.0
    assert sqrt(9) == 3.0
    assert sqrt(16) == 4.0
    assert sqrt(0) == 0.0
    assert sqrt(25) == 5.0


def test_sqrt_negative():
    with pytest.raises(ValueError):
        sqrt(-5)


def test_sine():
    assert round(sine(0), 2) == 0.0
    assert round(sine(30), 2) == 0.5
    assert round(sine(45), 2) == 0.71
    assert round(sine(90), 2) == 1.0


def test_log10():
    assert log10(1) == 0.0
    assert log10(10) == 1.0
    assert log10(100) == 2.0
    assert log10(1000) == 3.0


def test_log10_invalid():
    with pytest.raises(ValueError):
        log10(0)
    with pytest.raises(ValueError):
        log10(-5)
