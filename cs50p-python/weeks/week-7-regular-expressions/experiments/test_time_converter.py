"""Unit tests for the 12-hour to 24-hour time converter."""

import pytest

from time_converter import convert_time


def test_standard():
    assert convert_time("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert_time("9 AM to 5 PM") == "09:00 to 17:00"


def test_mixed_minutes():
    assert convert_time("9 AM to 5:30 PM") == "09:00 to 17:30"
    assert convert_time("9:45 AM to 8 PM") == "09:45 to 20:00"


def test_overnight():
    assert convert_time("10 PM to 8 AM") == "22:00 to 08:00"


def test_edge():
    assert convert_time("12 AM to 12 PM") == "00:00 to 12:00"
    assert convert_time("12 PM to 12 AM") == "12:00 to 00:00"


def test_out_of_range():
    with pytest.raises(ValueError):
        convert_time("13:00 PM to 5:00 PM")
    with pytest.raises(ValueError):
        convert_time("0 AM to 5 PM")
    with pytest.raises(ValueError):
        convert_time("9:60 AM to 5:00 PM")


def test_bad_formatting():
    with pytest.raises(ValueError):
        convert_time("12 PM - 12 AM")
    with pytest.raises(ValueError):
        convert_time("9:0 AM to 5:00 PM")
    with pytest.raises(ValueError):
        convert_time("cat")
    with pytest.raises(ValueError):
        convert_time(" 9 AM to 5 PM")
