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
    assert outputs == [out / "PnS" / "PnS_Lecture_12.txt"]
    assert "full transcription" in outputs[0].read_text()


def test_leftover_outputs_with_other_naming_are_removed(tmp_path) -> None:
    from src.ingest.extract import extract_all

    raw = tmp_path / "raw" / "pns"
    raw.mkdir(parents=True)
    (raw / "PnS Lecture 1.txt").write_text("lecture one")
    out = tmp_path / "processed"
    (out / "pns").mkdir(parents=True)
    (out / "pns" / "PnS Lecture 1.txt").write_text("stale copy")
    (out / "pns" / "PnS_Lecture_10.txt").write_text("a different lecture")

    extract_all([tmp_path / "raw"], out)

    names = sorted(p.name for p in (out / "pns").iterdir())
    assert names == ["PnS_Lecture_1.txt", "PnS_Lecture_10.txt"]


def test_empty_page_count_finds_pages_without_text() -> None:
    from src.ingest.extract import empty_page_count

    text = "[page 1]\nProcesses and threads share an address space.\n\n[page 2]\n\n[page 3]\n4 / 26"
    assert empty_page_count(text) == (2, 3)
