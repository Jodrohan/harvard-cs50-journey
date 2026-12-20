"""
Pytest test suite for `count(s: str) -> int` in `um_counter.py`.
"""

from um_counter import count


def test_standalone():
    assert count("um") == 1
    assert count("um um") == 2


def test_case_insensitivity():
    assert count("UM um Um uM") == 4


def test_spacing_punctions():
    assert count("UM,Um    uM is the best um in the world and um, is-um") == 6


def test_substrings():
    assert count("umbrella is the um best uminit") == 1
    assert count("yummy") == 0
    assert count("album") == 0


def test_edge_cases():
    assert count("") == 0
    assert count("123um") == 0
    assert count("is this a cat there owwwwwww wow") == 0
