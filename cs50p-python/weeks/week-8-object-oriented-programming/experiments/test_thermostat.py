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
