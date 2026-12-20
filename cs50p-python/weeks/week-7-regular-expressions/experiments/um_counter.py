"""
Implement `count(s: str) -> int` to count how many times "um" appears
as a standalone word in a given string.
"""

import re


def main():
    string = input("Text: ")
    result = count(string)
    print(result)


def count(string: str) -> int:
    matches = re.findall(r"\bum\b", string, re.IGNORECASE)
    return len(matches)


if __name__ == "__main__":
    main()
