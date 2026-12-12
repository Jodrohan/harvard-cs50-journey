"""
Test Cases to pass (in test_validator.py):
1. "dev_01" -> True (valid standard)
2. "john" -> True (exact minimum length: 4)
3. "python_coder_01" -> True (exact maximum length: 15)
4. "abc" -> False (too short)
5. "this_is_too_long" -> False (too long: 16 chars)
6. "1coder" -> False (starts with a digit)
7. "_coder" -> False (starts with an underscore)
8. "coder_" -> False (ends with an underscore)
9. "code__dev" -> False (consecutive underscores)
10. "code@dev" -> False (invalid symbol)
11. "" -> False (empty string)

"""

from validator import is_valid_username


def test_valid_usernames():
    assert is_valid_username("dev_01") is True
    assert is_valid_username("john") is True
    assert is_valid_username("python_coder_01") is True


def test_invalid_usernames():
    assert is_valid_username("abc") is False
    assert is_valid_username("this_is_too_long") is False


def test_invalid_character():
    assert is_valid_username("1coder") is False
    assert is_valid_username("code@dev") is False


def test_invalid_underscores():
    assert is_valid_username("_Coder") is False
    assert is_valid_username("coder_") is False
    assert is_valid_username("code__dev") is False


def test_empty_string():
    assert is_valid_username("") is False
