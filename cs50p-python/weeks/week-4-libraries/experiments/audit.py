"""
audit.py (Repository Security Auditor)

Mission:
Build a CLI tool that queries the GitHub API to extract specific metrics about a
repository, calculates an arbitrary "Impact Score", and formats the output.

Requirements:
1. Command-Line Argument: Accept a repository string via `sys.argv` (e.g., `astral-sh/ruff`).
   - Validate the input. If missing, exit with an error.
   - If too many arguments are provided, exit with an error.

2. Network Request & Error Handling (Weaknesses 1 & 2):
   - Use `requests.get()` to hit: https://api.github.com/repos/{target_repo}
   - Call `.raise_for_status()` to catch 404/500 errors.
   - Wrap the network call in a `try/except requests.RequestException` block. If the
     network drops, exit gracefully with the exact error string (just like we did earlier).

3. Nested JSON Parsing (Weakness 3):
   The GitHub API will return a massive dictionary. You must extract three specific values:
   - The repository name: data["name"]
   - The owner's username: data["owner"]["login"] (This is a nested dictionary!)
   - The size (in KB): data["size"]
   - The star count: data["stargazers_count"]

4. Output Formatting (Weakness 4):
   - Calculate a "Repo Impact Score" using this exact formula:
     (stargazers_count * size) / 3.14159
   - Print a final summary string that formats your new Impact Score float to have
     comma separators for the thousands, and exactly 4 decimal places.

Target Output Example:
$ python audit.py astral-sh/ruff
Auditing astral-sh/ruff...
Owner: astral-sh
Repository: ruff
Impact Score: 245,612,891.3314
"""

import sys

import requests


def main():
    try:
        target_repo = sys.argv[1]
    except IndexError:
        sys.exit("Error: No data provided.")

    length = len(sys.argv)
    if length > 2:
        sys.exit("Error: Too much data provided.")
    try:
        response = requests.get(f"https://api.github.com/repos/{target_repo}")
        response.raise_for_status()
    except requests.RequestException:
        sys.exit("Error: Network error")

    data = response.json()
    name = data["name"]
    owner = data["owner"]["login"]
    size = data["size"]
    stars = data["stargazers_count"]

    impact_score = (stars * size) / 3.14159

    print(f"Auditing {owner}/{name}...")
    print(f"Owner: {owner}")
    print(f"Repository: {name}")
    print(f"Impact Score: {impact_score:,.4f}")


if __name__ == "__main__":
    main()
