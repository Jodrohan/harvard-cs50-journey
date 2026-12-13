"""
Test Cases to pass (in test_auditor.py using pytest's tmp_path fixture):
1. Standard ".env" file with 3 valid "KEY=VALUE" lines -> returns 3
2. ".conf" file mixed with blank lines, whitespace-only lines, and "# comments"
   (including indented "   # comment") -> ignores them, returns exact valid count
3. Line with extra spaces ("  PORT = 8080  ") and "=" inside the value
   ("TOKEN=abc=123=") -> both count as valid
4. Malformed lines ("NO_EQUALS", "EMPTY_VAL=", "=NO_KEY") -> ignored (returns 0)
5. Empty ".env" file -> returns 0
6. Valid extension but missing file ("missing.env") -> raises FileNotFoundError
7. Invalid extension ("notes.txt", "app.py") -> raises ValueError
"""

import pytest

from auditor import audit_config


def test_standard_env(tmp_path):

    config_file = tmp_path / "app.env"
    config_file.write_text("HOST=localhost\nPORT=8080\nDEBUG=True\n")

    assert audit_config(str(config_file)) == 3


def test_malformed_lines(tmp_path):

    config_file = tmp_path / "app.env"
    config_file.write_text("NO_EQUALS\nEMPTY_VAL=\n=NO_KEY\n")

    assert audit_config(str(config_file)) == 0


def test_conf_with_comments_and_blanks(tmp_path):
    config_file = tmp_path / "server.conf"
    config_file.write_text(
        "# Top comment\nHOST=localhost\n\n   \n   # Indented comment\nPORT=8080\n"
    )
    assert audit_config(str(config_file)) == 2


def test_invalid_extensions():

    with pytest.raises(ValueError):
        audit_config("notes.txt")
    with pytest.raises(ValueError):
        audit_config("app.py")


def test_missing_file(tmp_path):
    missing_file = tmp_path / "missing.env"
    with pytest.raises(FileNotFoundError):
        audit_config(str(missing_file))


def test_spaces_and_multiple_equals(tmp_path):

    config_file = tmp_path / "spaces.env"
    config_file.write_text("  PORT = 8080  \nTOKEN=abc=123=\n")
    assert audit_config(str(config_file)) == 2


def test_empty_file(tmp_path):
    config_file = tmp_path / "empty.env"
    config_file.write_text("")
    assert audit_config(str(config_file)) == 0
