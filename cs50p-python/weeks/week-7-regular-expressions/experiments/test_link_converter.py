from link_converter import convert


def test_standard():

    assert (
        convert("[Python](https://python.org)")
        == '<a href="https://python.org">Python</a>'
    )


def test_multiple_links():

    assert (
        convert("Use [A](https://a.com) or [B](http://b.org).")
        == 'Use <a href="https://a.com">A</a> or <a href="http://b.org">B</a>.'
    )


def test_mixed_valid_invalid_links():

    assert (
        convert("Try [A](https://a.com), not [B](ftp://b.com)")
        == 'Try <a href="https://a.com">A</a>, not [B](ftp://b.com)'
    )


def test_missing_protocol():

    assert convert("Visit [Site](example.com)") == "Visit [Site](example.com)"


def test_plain_texts():

    assert convert("Just a normal sentence.") == "Just a normal sentence."


def test_empty_string():

    assert convert("") == ""


def test_edge_case():

    assert (
        convert("[Docs](https://example.com/docs/intro?page=2)")
        == '<a href="https://example.com/docs/intro?page=2">Docs</a>'
    )
