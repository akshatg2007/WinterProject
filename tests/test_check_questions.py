from evals.check_questions import check_questions, summarize

CHUNKS = {"pns/PnS_Lecture_8#p16", "pns/PnS_Lecture_7#p62", "osn/Lecture_3#p4"}


def q(id_: str, sources: list[str], **extra) -> dict:
    return {"id": id_, "question": "Q?", "expected_answer": "A.", "source_chunk_ids": sources, **extra}


def test_valid_questions_pass() -> None:
    questions = [q("q001", ["pns/PnS_Lecture_8#p16"]), q("q002", [])]
    assert check_questions(questions, CHUNKS) == []


def test_duplicate_ids_are_reported() -> None:
    errors = check_questions([q("q001", []), q("q001", [])], CHUNKS)
    assert any("q001" in e and "2 times" in e for e in errors)


def test_missing_and_empty_fields_are_reported() -> None:
    errors = check_questions([{"id": "q001", "question": " ", "source_chunk_ids": []}], CHUNKS)
    assert any("missing field 'expected_answer'" in e for e in errors)
    assert any("'question' is empty" in e for e in errors)


def test_unknown_chunk_ids_are_reported() -> None:
    errors = check_questions([q("q001", ["pns/PnS_Lecture_8#p99"])], CHUNKS)
    assert errors == ["q001: 'pns/PnS_Lecture_8#p99' is not a page any chunk covers"]


def test_chunk_check_is_skipped_without_a_chunks_file() -> None:
    assert check_questions([q("q001", ["pns/PnS_Lecture_8#p99"])], None) == []


def test_summary_counts_courses_lectures_and_types() -> None:
    questions = [
        q("q001", ["pns/PnS_Lecture_8#p16", "pns/PnS_Lecture_8#p15"], type="formula"),
        q("q002", ["osn/Lecture_3#p4"], type="definition"),
        q("q003", [], type="unanswerable"),
    ]
    summary = summarize(questions)
    assert "3 questions (1 unanswerable, 1 with more than one source chunk)" in summary
    assert "osn 1, pns 1" in summary
    assert "pns/PnS_Lecture_8: 1" in summary


def test_page_labels_match_chunks_from_any_strategy() -> None:
    from evals.check_questions import known_labels

    chunks = [
        {"id": "pns/PnS_Lecture_8#c0007", "source": "pns/PnS_Lecture_8", "page": 15, "pages": [15, 16]},
        {"id": "pns/PnS_Lecture_7#p62", "source": "pns/PnS_Lecture_7", "page": 62},
    ]
    labels = known_labels(chunks)
    assert check_questions([q("q001", ["pns/PnS_Lecture_8#p16", "pns/PnS_Lecture_7#p62"])], labels) == []
    assert check_questions([q("q002", ["pns/PnS_Lecture_8#p17"])], labels) != []
