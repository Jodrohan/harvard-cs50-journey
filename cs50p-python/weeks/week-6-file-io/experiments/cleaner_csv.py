"""
CSV Data Cleaner (cleaner_csv.py)

Goal:
Write a function `clean_users(input_path, output_path)` that reads a messy CSV
file of users (`name,email`), cleans the data, writes the cleaned rows to a new
CSV file, and returns the number of valid rows written.

Constraints:
- Both `input_path` and `output_path` must end with ".csv". Otherwise, raise a
  ValueError (check this before opening any files).
- If `input_path` does not exist, raise a FileNotFoundError.
- Use Python's built-in `csv` module (`csv.DictReader` and `csv.DictWriter`)
  with `with` context managers and `newline=""`.
- For each row:
  - Strip leading/trailing whitespace from both `name` and `email`.
  - Skip the row if either `name` or `email` is empty after stripping.
  - Convert `name` to Title Case (e.g., "  alice smith " -> "Alice Smith").
  - Convert `email` to lowercase (e.g., " Alice@Example.COM " -> "alice@example.com").
- Always write the header row (`name,email`) to `output_path`, even if there
  are 0 valid rows.
- Return the integer count of valid rows written.

Test Cases to pass (in test_cleaner_csv.py using pytest's tmp_path fixture):
1. Messy CSV with 2 valid rows (extra spaces, mixed casing) -> writes cleaned
   CSV with header + 2 formatted rows, returns 2
2. CSV containing rows with a blank name or blank email -> skips incomplete
   rows, writes only valid rows, returns exact valid count
3. CSV with only the header row (`name,email\n`) -> writes only the header row
   to `output_path`, returns 0
4. Valid extension but missing input file (`missing.csv`) -> raises
   FileNotFoundError
5. Invalid extension on either input or output (`users.txt`) -> raises ValueError
"""

import csv


def main():
    input_path = input("Enter input path: ")
    output_path = input("Enter output path: ")

    try:
        result = clean_users(input_path, output_path)
        print(result)
    except ValueError:
        print("Error: File must end with .csv.")
    except FileNotFoundError:
        print("Error: Input path doesn't exists.")


def clean_users(input_path, output_path):
    if not input_path.endswith(".csv") or not output_path.endswith(".csv"):
        raise ValueError
    counter = 0
    with (
        open(input_path, "r", encoding="utf-8", newline="") as infile,
        open(output_path, "w", encoding="utf-8", newline="") as outfile,
    ):
        reader = csv.DictReader(infile)
        writer = csv.DictWriter(outfile, fieldnames=["name", "email"])
        writer.writeheader()
        for row in reader:
            name = row["name"].strip()
            email = row["email"].strip()
            if not name or not email:
                continue

            name = name.title()
            email = email.lower()
            writer.writerow({"name": name, "email": email})
            counter += 1
    return counter


if __name__ == "__main__":
    main()
