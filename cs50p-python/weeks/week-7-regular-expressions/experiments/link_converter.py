"""
Markdown Link Converter (link_converter.py)

Write a program that prompts the user for a string of Markdown text and
prints it with all valid Markdown links converted into HTML anchor tags.

Example:
    Input:  Check out [Python](https://python.org) and [Docs](http://docs.python.org).
    Output: Check out <a href="https://python.org">Python</a> and <a href="http://docs.python.org">Docs</a>.

Requirements:
    - Implement main() and convert(text: str) -> str.
    - Only convert links whose URL uses http:// or https://.
    - Leave all other text and invalid links untouched.
    - Write your own pytest suite in test_link_converter.py for whatever edge cases you think matter.
"""

import re


def main():
    text = input("Enter text: ")
    result = convert(text)
    print(result)


def convert(text: str) -> str:
    pattern = r"\[([^\]]+)\]\((https?://[^\s)]+)\)"
    replacement = r'<a href="\2">\1</a>'
    return re.sub(pattern, replacement, text)


if __name__ == "__main__":
    main()
