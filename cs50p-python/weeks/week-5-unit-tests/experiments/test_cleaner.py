from cleaner import extract_repo_name


def test_standard_github_url():
    """The Happy Path: Tests a perfect, standard GitHub URL."""
    url = "https://github.com/Jodrohan/jodrohan-dotfiles"
    assert extract_repo_name(url) == "Jodrohan/jodrohan-dotfiles"


def test_trailing_slash_edge_case():
    """The Typo: Tests if the function handles a trailing slash."""
    url = "https://github.com/astral-sh/ruff/"
    assert extract_repo_name(url) == "astral-sh/ruff"


def test_deep_link_vulnerability():
    """The AI Poison: Tests if it accidentally grabs nested folder paths."""
    url = "https://github.com/astral-sh/ruff/tree/main/docs"
    assert extract_repo_name(url) == "astral-sh/ruff"


def test_missing_protocol():
    """The Lazy User: Tests if it works without https://"""
    url = "github.com/torvalds/linux"
    assert extract_repo_name(url) == "torvalds/linux"
