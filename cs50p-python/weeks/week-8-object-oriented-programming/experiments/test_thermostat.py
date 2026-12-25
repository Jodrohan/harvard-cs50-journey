import pytest

from thermostat import Thermostat


def test_init_default():
    t = Thermostat("Bedroom")
    assert t.room == "Bedroom"
    assert t.temp == 22


def test_init_valid():
    t = Thermostat("Kitchen", 10)
    t2 = Thermostat("Bathroom", 35)
    assert t.room == "Kitchen"
    assert t.temp == 10
    assert t2.temp == 35
    assert t2.room == "Bathroom"


def test_init_invalid():

    with pytest.raises(ValueError):
        Thermostat("Bathroom", 36)

    with pytest.raises(ValueError):
        Thermostat("Bedroom", 40)

    with pytest.raises(ValueError):
        Thermostat("Kitchen", 9)

    with pytest.raises(ValueError):
        Thermostat("")

    with pytest.raises(ValueError):
        Thermostat(" ")


def test_str():
    t = Thermostat("Kitchen", 25)
    assert str(t) == "Kitchen: 25C"

    t = Thermostat("Kitchen")
    assert str(t) == "Kitchen: 22C"


def test_adjust():
    t = Thermostat("Kitchen", 30)
    t.adjust(5)
    assert t.temp == 35
    t.adjust(-20)
    assert t.temp == 15


def test_adjust_invalid():
    t = Thermostat("Kitchen", 35)
    with pytest.raises(ValueError):
        t.adjust(10)
    assert t.temp == 35
    with pytest.raises(ValueError):
        t.adjust(-30)
    assert t.temp == 35


def test_is_comfortable():
    t = Thermostat("Kitchen", 18)
    assert t.is_comfortable() is True

    t = Thermostat("Kitchen", 26)
    assert t.is_comfortable() is False

    t = Thermostat("Kitchen", 25)
    assert t.is_comfortable() is True

    t = Thermostat("Kitchen", 17)
    assert t.is_comfortable() is False
