import pytest

from lab8.function import average


def test_average_positive():
    assert average([2, 4, 6]) == 4


def test_average_negative():
    assert average([-2, -4, -6]) == -4


def test_average_single():
    assert average([5]) == 5


def test_average_fractional():
    assert average([1, 2]) == 1.5


def test_average_empty():
    with pytest.raises(ValueError):
        average([])
