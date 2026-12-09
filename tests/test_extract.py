from src.ingest.extract import remove_boilerplate


def test_removes_xodo_watermark_line() -> None:
    text = "Continuous random variables\nf(x) := lim\n4 / 26\nMade with Xodo PDF Reader and Editor"
    assert remove_boilerplate(text) == "Continuous random variables\nf(x) := lim\n4 / 26"


def test_keeps_lines_that_only_mention_xodo() -> None:
    text = "We used Xodo to annotate this slide."
    assert remove_boilerplate(text) == text
