"""
Write a Python function named extract_repo_name(url) that takes a raw GitHub URL and returns strictly the "owner/repo" string.

Constraints:
- Use only standard Python string methods (like .split() and list indexing).
- Do NOT use the `re` (regex) library.
- If the URL does not contain "github.com/", return the original string untouched.

Test Cases to pass:
1. "https://github.com/Jodrohan/jodrohan-dotfiles" -> "Jodrohan/jodrohan-dotfiles"
2. "github.com/torvalds/linux" -> "torvalds/linux"
3. "https://github.com/astral-sh/ruff/" -> "astral-sh/ruff"
4. "https://github.com/astral-sh/ruff/tree/main/docs" -> "astral-sh/ruff"
"""


def main():
    url = input("Url: ")
    result = extract_repo_name(url)
    print(f"owner/repo: {result}")


def extract_repo_name(url):

    if "github.com/" not in url:
        return url

    path = url.split("github.com/")[1]
    chunks = path.split("/")

    if len(chunks) >= 2 and chunks[0] and chunks[1]:
        return f"{chunks[0]}/{chunks[1]}"

    return path


if __name__ == "__main__":
    main()
