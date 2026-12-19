"""
IPv4 Address Validator
Goal:
    Validate whether a string is a properly formatted IPv4 address using
    regular expressions.

Function to implement:
    validate_ipv4(ip: str) -> bool

Requirements:
    1. Must consist of exactly 4 numeric octets separated by single dots:
       `#.#.#.#` (e.g., `192.168.1.1`).
    2. Each octet must be an integer from 0 to 255 inclusive.
    3. Leading zeros are NOT allowed (e.g., `01.2.3.4` and `192.168.00.1`
       are invalid, while `0.0.0.0` is valid).
    4. The entire string must be the IPv4 address—no extra text, spaces,
       or missing/extra octets (e.g., `" 1.2.3.4 "` or `"1.2.3"` -> False).
    5. Return `True` if valid, `False` otherwise.

CLI (`main()`):
    - Prompt the user for an IPv4 address.
    - Call `validate_ipv4(ip)` and print `"Valid"` or `"Invalid"`.

Test cases to cover in `test_ip_validator.py`:
    1. Valid standard and boundary IPs (`0.0.0.0`, `127.0.0.1`, `255.255.255.255`).
    2. Out-of-range octets (`256.0.0.1`, `192.168.1.999`, `1.2.3.-1`).
    3. Wrong octet counts (`192.168.1`, `1.2.3.4.5`, `""`).
    4. Non-numeric input (`cat`, `192.168.a.1`, `1..2.3`).
    5. Leading zeros (`01.2.3.4`, `192.168.001.1`) and extra text/spaces
       (`" 127.0.0.1"`, `"IP: 127.0.0.1"`).
"""

import re


def main():
    ip = input("Enter address: ")
    if validate_ipv4(ip):
        print("Valid")
    else:
        print("Invalid")


def validate_ipv4(ip: str) -> bool:
    match = re.search(r"^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$", ip)
    if not match:
        return False
    for octet in match.groups():
        if len(octet) > 1 and octet[0] == "0":
            return False
        octet = int(octet)
        if not 0 <= octet <= 255:
            return False
    return True


if __name__ == "__main__":
    main()
