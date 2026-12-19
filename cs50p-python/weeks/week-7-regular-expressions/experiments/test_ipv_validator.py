"""
Test cases to cover in `test_ip_validator.py`:
    1. Valid standard and boundary IPs (`0.0.0.0`, `127.0.0.1`, `255.255.255.255`).
    2. Out-of-range octets (`256.0.0.1`, `192.168.1.999`, `1.2.3.-1`).
    3. Wrong octet counts (`192.168.1`, `1.2.3.4.5`, `""`).
    4. Non-numeric input (`cat`, `192.168.a.1`, `1..2.3`).
    5. Leading zeros (`01.2.3.4`, `192.168.001.1`) and extra text/spaces
       (`" 127.0.0.1"`, `"IP: 127.0.0.1"`).
"""

from ipv_validator import validate_ipv4


def test_standard_ips():
    assert validate_ipv4("0.0.0.0") is True
    assert validate_ipv4("127.0.0.1") is True
    assert validate_ipv4("255.255.255.255") is True


def test_out_of_range_ips():
    assert validate_ipv4("255.255.255.256") is False
    assert validate_ipv4("0.-1.295.255") is False


def test_wrong_octet_counts():
    assert validate_ipv4("255.255.255") is False
    assert validate_ipv4("255.0") is False


def test_non_numeric_input():
    assert validate_ipv4("cat") is False
    assert validate_ipv4("hello_world.cat.fog.0") is False


def test_leading_zeros():
    assert validate_ipv4("255.255.255.055") is False
    assert validate_ipv4("0.001.21.1") is False
