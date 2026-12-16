import pytest
from PIL import Image

from avatar_resizer import resize_avatar


def test_resize_default_size(tmp_path):
    input_file = tmp_path / "photo.png"
    output_file = tmp_path / "image.png"

    Image.new("RGB", (800, 400), color="blue").save(input_file)
    result = resize_avatar(str(input_file), str(output_file))

    assert result == (300, 300)
    assert output_file.exists()
    with Image.open(output_file) as img:
        assert img.size == (300, 300)


def test_resize_custom_size_case_insensitivity(tmp_path):
    input_file = tmp_path / "PHOTO.PNG"
    output_file = tmp_path / "image.png"

    Image.new("RGB", (800, 400), color="blue").save(input_file)
    result = resize_avatar(str(input_file), str(output_file), size=(128, 128))

    assert result == (128, 128)
    assert output_file.exists()
    with Image.open(output_file) as img:
        assert img.size == (128, 128)


def test_missing_input_file(tmp_path):
    input_file = tmp_path / "missing.png"
    output_file = tmp_path / "image.png"

    with pytest.raises(FileNotFoundError):
        resize_avatar(str(input_file), str(output_file))

    assert not output_file.exists()


def test_unsupported_extensions(tmp_path):
    input_file = tmp_path / "PHOTO.PDF"
    output_file = tmp_path / "image.PDF"

    with pytest.raises(ValueError):
        resize_avatar(str(input_file), str(output_file))

    assert not output_file.exists()


def test_mismatched_extensions(tmp_path):
    input_file = tmp_path / "PHOTO.png"
    output_file = tmp_path / "image.jpg"

    with pytest.raises(ValueError):
        resize_avatar(str(input_file), str(output_file))

    assert not output_file.exists()


def test_invalid_size(tmp_path):
    input_file = tmp_path / "photo.png"
    output_file = tmp_path / "image.png"

    with pytest.raises(ValueError):
        resize_avatar(str(input_file), str(output_file), size=(0, 300))
    assert not output_file.exists()

    with pytest.raises(ValueError):
        resize_avatar(str(input_file), str(output_file), size=(-50, 100))
    assert not output_file.exists()
