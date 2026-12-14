import pytest

from cleaner_csv import clean_users


def test_clean_valid_messy_rows(tmp_path):
    input_file = tmp_path / "messy.csv"
    output_file = tmp_path / "cleaned.csv"

    input_file.write_text(
        "name,email\n"
        "  alice smith , Alice.Smith@Example.COM  \n"
        "bob JONES,BOB.JONES@GMAIL.COM\n",
        encoding="utf-8",
    )

    count = clean_users(str(input_file), str(output_file))

    assert count == 2
    assert output_file.read_text(encoding="utf-8") == (
        "name,email\n"
        "Alice Smith,alice.smith@example.com\n"
        "Bob Jones,bob.jones@gmail.com\n"
    )


def test_skips_incomplete_rows(tmp_path):
    input_file = tmp_path / "messy.csv"
    output_file = tmp_path / "cleaned.csv"

    input_file.write_text(
        "name,email\n"
        "  alice smith , Alice.Smith@Example.COM  \n"
        "     rohan, \n"
        "  ,roahnsomriya12345@gmail.com\n"
        "bob JONES,BOB.JONES@GMAIL.COM\n",
        encoding="utf-8",
    )

    count = clean_users(str(input_file), str(output_file))

    assert count == 2
    assert output_file.read_text(encoding="utf-8") == (
        "name,email\n"
        "Alice Smith,alice.smith@example.com\n"
        "Bob Jones,bob.jones@gmail.com\n"
    )


def test_header_only_csv(tmp_path):
    input_file = tmp_path / "messy.csv"
    output_file = tmp_path / "cleaned.csv"

    input_file.write_text("name,email\n")

    count = clean_users(str(input_file), str(output_file))

    assert count == 0
    assert output_file.read_text(encoding="utf-8") == ("name,email\n")


def test_missing_input_file(tmp_path):
    input_file = tmp_path / "missing.csv"
    output_file = tmp_path / "cleaned.csv"

    with pytest.raises(FileNotFoundError):
        clean_users(str(input_file), str(output_file))

    assert not output_file.exists()


def test_invalid_extensions(tmp_path):
    bad_input = tmp_path / "users.txt"
    good_output = tmp_path / "cleaned.csv"

    with pytest.raises(ValueError):
        clean_users(str(bad_input), str(good_output))
    assert not good_output.exists()

    good_input = tmp_path / "users.csv"
    bad_output = tmp_path / "cleaned.txt"

    with pytest.raises(ValueError):
        clean_users(str(good_input), str(bad_output))
    assert not bad_output.exists()
