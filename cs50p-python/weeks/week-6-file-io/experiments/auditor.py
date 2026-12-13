"""
The Config Auditor

Write a Python function named audit_config(filepath) that takes a file path
string, reads the configuration file, and returns the integer count of valid
KEY=VALUE entries.

Constraints:
- filepath must end with ".env" or ".conf". Otherwise, raise a ValueError
  (check this before trying to open the file).
- If the file does not exist, raise a FileNotFoundError.
- Open and read the file safely using a `with` context manager.
- Ignore blank lines (empty lines or lines with only spaces/tabs).
- Ignore comment lines (lines that start with "#" after stripping leading whitespace).
- A line is a valid entry only if it contains "=" AND has both a non-empty key
  before the first "=" and a non-empty value after the first "=" (after stripping
  whitespace on each side).
- Ignore malformed lines (e.g., missing "=", "KEY=", or "=VALUE") without crashing.
- Return 0 for an empty file or a file containing only blanks/comments/malformed lines.

"""


def main():
    filepath = input("Filepath: ")
    try:
        result = audit_config(filepath)
        print(result)
    except ValueError:
        print("Error: File must end with .env or .conf.")
    except FileNotFoundError:
        print("Error: File does not exist.")


def audit_config(filepath):
    if not filepath.endswith((".env", ".conf")):
        raise ValueError("Unsupported file extension")

    count = 0

    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()

            # Skip blank lines and comments
            if not clean_line or clean_line.startswith("#"):
                continue

            # Skip lines without an "="
            if "=" not in clean_line:
                continue

            # Split on the FIRST "=" only
            key, value = clean_line.split("=", 1)

            # Count only if both sides have real text
            if key.strip() and value.strip():
                count += 1

    return count


if __name__ == "__main__":
    main()
