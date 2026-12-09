from src.ingest.extract import remove_boilerplate


def test_removes_xodo_watermark_line() -> None:
    text = "Continuous random variables\nf(x) := lim\n4 / 26\nMade with Xodo PDF Reader and Editor"
    assert remove_boilerplate(text) == "Continuous random variables\nf(x) := lim\n4 / 26"


def test_keeps_lines_that_only_mention_xodo() -> None:
    text = "We used Xodo to annotate this slide."
    assert remove_boilerplate(text) == text


def test_transcription_overrides_raw_file_with_differently_formatted_name(tmp_path) -> None:
    from src.ingest.extract import extract_all

    raw = tmp_path / "raw" / "PnS"
    raw.mkdir(parents=True)
    (raw / "PnS Lecture 12.txt").write_text("empty text layer")
    transcribed = tmp_path / "transcribed" / "pns"
    transcribed.mkdir(parents=True)
    (transcribed / "PnS_Lecture_12.md").write_text("[page 1]\nfull transcription")
    out = tmp_path / "processed"

    extract_all([tmp_path / "raw", tmp_path / "transcribed"], out)

    outputs = list(out.rglob("*.txt"))
    assert outputs == [out / "PnS" / "PnS Lecture 12.txt"]
    assert "full transcription" in outputs[0].read_text()
