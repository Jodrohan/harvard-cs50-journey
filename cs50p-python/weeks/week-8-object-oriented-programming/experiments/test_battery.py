import pytest

from battery import Battery


def test_init_valid():
    b = Battery("Realme", 45)
    assert b.device == "Realme"
    assert b.charge == 45


def test_init_valid_edge_cases():
    b_default = Battery("Oppo")
    assert b_default.charge == 100

    b_empty = Battery("Oppo", 0)
    assert b_empty.charge == 0

    b_full = Battery("Oppo", 100)
    assert b_full.charge == 100


def test_init_invalid():
    with pytest.raises(ValueError):
        Battery("Apple", 101)

    with pytest.raises(ValueError):
        Battery("  ", 56)

    with pytest.raises(ValueError):
        Battery("  ")

    with pytest.raises(ValueError):
        Battery("Apple", -1)


def test_str():
    b3 = Battery("Asus", 50)
    assert str(b3) == "Asus: 50%"
    assert str(Battery("Laptop")) == "Laptop: 100%"


def test_use_valid():
    b4 = Battery("Lenovo", 45)
    b4.use(5)
    assert b4.charge == 40
    b4.use(40)
    assert b4.charge == 0


def test_use_invalid():
    b4 = Battery("Lenovo", 45)
    with pytest.raises(ValueError):
        b4.use(50)
    assert b4.charge == 45
    with pytest.raises(ValueError):
        b4.use(100)
    assert b4.charge == 45
    with pytest.raises(ValueError):
        b4.use(0)
    assert b4.charge == 45
    with pytest.raises(ValueError):
        b4.use(-5)
    assert b4.charge == 45
