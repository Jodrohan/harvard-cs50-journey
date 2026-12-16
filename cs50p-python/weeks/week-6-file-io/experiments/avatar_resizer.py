"""
Avatar Resizer (Week 6 - Question 3)

Goal:
    Resize and center-crop a user's image into a uniform avatar without
    stretching or distorting the aspect ratio.
"""

import os

from PIL import Image, ImageOps


def main():
    input_path = input("Enter input: ").strip()
    output_path = input("Enter output: ").strip()

    try:
        result = resize_avatar(input_path, output_path)
    except (ValueError, FileNotFoundError) as e:
        print(f"Error: {e}")
    else:
        print(f"Avatar saved successfully at size {result}")


def resize_avatar(input_path, output_path, size=(300, 300)):
    valid_extensions = {".jpg", ".jpeg", ".png"}

    _, input_ext = os.path.splitext(input_path)
    _, output_ext = os.path.splitext(output_path)
    input_ext = input_ext.lower()
    output_ext = output_ext.lower()

    if input_ext not in valid_extensions or output_ext not in valid_extensions:
        raise ValueError("Unsupported file extension. Use .jpg, .jpeg, or .png.")

    if input_ext != output_ext:
        raise ValueError("Input and output files must have the same extension.")

    if not isinstance(size, tuple) or len(size) != 2:
        raise ValueError("Size must be a (width, height) tuple.")

    width, height = size
    if (
        not isinstance(width, int)
        or not isinstance(height, int)
        or width <= 0
        or height <= 0
    ):
        raise ValueError("Width and height must be positive integers.")

    with Image.open(input_path) as img:
        resized = ImageOps.fit(img, size)
        resized.save(output_path)
        return resized.size


if __name__ == "__main__":
    main()
