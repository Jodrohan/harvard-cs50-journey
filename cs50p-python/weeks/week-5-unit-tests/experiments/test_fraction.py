import pytest

from fraction import parse_fraction


def test_standard_paths():
    assert parse_fraction("3 / 4") == 75
    assert parse_fraction("1 / 4") == 25


def test_value_errors():
    with pytest.raises(ValueError):
        parse_fraction("cat / dog")
        parse_fraction("5 / 4")


def test_zero_division_errors():
    with pytest.raises(ZeroDivisionError):
        parse_fraction("4 / 0")
