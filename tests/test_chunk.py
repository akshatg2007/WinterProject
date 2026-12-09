"""Contract tests for src/ingest/chunk.py.

They are skipped while the chunker raises NotImplementedError, and run once you
implement it. They test the behaviour, not the method: rewrite any test whose
assumption (id format, marker handling) you decide to change, but keep it
deliberate, because the eval labels depend on chunk ids.
"""

import json
import re
from pathlib import Path

import pytest

from src.ingest.chunk import chunk_all, chunk_document

REQUIRED_KEYS = {"id", "text", "source", "page"}
TRANSCRIBED = Path(__file__).resolve().parent.parent / "data" / "transcribed" / "pns"

DOC = """[page 1]
Conditional pmf
- p_{X|Y}(x|y) := P(X = x, Y = y) / P(Y = y)

[page 2]
Independence
- X and Y are independent when p_{X,Y}(x, y) = p_X(x) p_Y(y).

[page 3]

[page 4]
Sums of random variables
- Z = X + Y has pmf p_Z(z) = sum_x p_X(x) p_Y(z - x)."""

PAGE = {"strategy": "page", "chunk_size": 500, "chunk_overlap": 50, "min_chars": 0, "prepend_title": False}
FIXED = {**PAGE, "strategy": "fixed", "chunk_size": 80, "chunk_overlap": 20}


def run_chunk(text: str, source: str, chunking: dict) -> list[dict]:
    try:
        return chunk_document(text, source, chunking)
    except NotImplementedError:
        pytest.skip("chunk_document is not implemented yet")


# --- Every strategy -------------------------------------------------------

@pytest.mark.parametrize("chunking", [PAGE, FIXED], ids=["page", "fixed"])
def test_chunks_have_required_fields(chunking: dict) -> None:
    chunks = run_chunk(DOC, "pns/PnS_Lecture_12", chunking)
    assert chunks
    for chunk in chunks:
        assert REQUIRED_KEYS <= chunk.keys()
        assert chunk["source"] == "pns/PnS_Lecture_12"
        assert isinstance(chunk["page"], int)
        assert chunk["text"].strip()


@pytest.mark.parametrize("chunking", [PAGE, FIXED], ids=["page", "fixed"])
def test_ids_are_unique_and_stable(chunking: dict) -> None:
    first = [c["id"] for c in run_chunk(DOC, "pns/PnS_Lecture_12", chunking)]
    second = [c["id"] for c in run_chunk(DOC, "pns/PnS_Lecture_12", chunking)]
    assert len(set(first)) == len(first)
    assert first == second


@pytest.mark.parametrize("chunking", [PAGE, FIXED], ids=["page", "fixed"])
def test_ids_differ_between_files(chunking: dict) -> None:
    a = {c["id"] for c in run_chunk(DOC, "pns/PnS_Lecture_12", chunking)}
    b = {c["id"] for c in run_chunk(DOC, "osn/Lecture_12", chunking)}
    assert not a & b


@pytest.mark.parametrize("chunking", [PAGE, FIXED], ids=["page", "fixed"])
def test_page_markers_are_not_in_chunk_text(chunking: dict) -> None:
    for chunk in run_chunk(DOC, "pns/PnS_Lecture_12", chunking):
        assert not re.search(r"\[(page|slide) \d+\]", chunk["text"])


def test_min_chars_drops_short_chunks() -> None:
    chunks = run_chunk(DOC, "pns/PnS_Lecture_12", {**PAGE, "min_chars": 70})
    assert all(len(c["text"]) >= 70 for c in chunks)


# --- strategy: page ------------------------------------------------------

def test_page_strategy_makes_one_chunk_per_non_empty_page() -> None:
    chunks = run_chunk(DOC, "pns/PnS_Lecture_12", PAGE)
    assert [c["page"] for c in chunks] == [1, 2, 4]  # page 3 is empty


def test_page_strategy_id_format() -> None:
    # Suggested format; change this test if you pick another one.
    chunks = run_chunk(DOC, "pns/PnS_Lecture_12", PAGE)
    assert chunks[0]["id"] == "pns/PnS_Lecture_12#p1"


def test_page_strategy_on_a_real_transcription() -> None:
    text = (TRANSCRIBED / "PnS_Lecture_8.md").read_text(encoding="utf-8")
    chunks = run_chunk(text, "pns/PnS_Lecture_8", PAGE)
    assert len(chunks) == 68
    assert any("Bayesian Optimization" in c["text"] for c in chunks if c["page"] == 21)


# --- strategy: fixed -----------------------------------------------------

def test_fixed_strategy_respects_chunk_size() -> None:
    chunks = run_chunk(DOC, "pns/PnS_Lecture_12", FIXED)
    assert all(len(c["text"]) <= FIXED["chunk_size"] for c in chunks)


def test_fixed_strategy_keeps_all_content() -> None:
    chunks = run_chunk(DOC, "pns/PnS_Lecture_12", FIXED)
    joined = " ".join(c["text"] for c in chunks)
    # Each phrase is shorter than chunk_overlap, so it fits whole in at least one chunk.
    for phrase in ["Conditional pmf", "independent", "Sums of random"]:
        assert phrase in joined


# --- chunk_all -----------------------------------------------------------

def test_chunk_all_writes_jsonl_for_every_file(tmp_path: Path) -> None:
    processed = tmp_path / "processed"
    (processed / "pns").mkdir(parents=True)
    (processed / "pns" / "PnS_Lecture_12.txt").write_text(DOC, encoding="utf-8")
    (processed / "osn").mkdir()
    (processed / "osn" / "Lecture_1.txt").write_text("[page 1]\nProcesses and threads", encoding="utf-8")
    out = tmp_path / "chunks.jsonl"

    try:
        count = chunk_all(processed, out, PAGE)
    except NotImplementedError:
        pytest.skip("chunk_all is not implemented yet")

    records = [json.loads(line) for line in out.read_text(encoding="utf-8").splitlines()]
    assert count == len(records) == 4
    assert {r["source"] for r in records} == {"pns/PnS_Lecture_12", "osn/Lecture_1"}


# --- Details of this implementation ---------------------------------------

def test_text_before_the_first_marker_is_dropped() -> None:
    chunks = run_chunk("# PnS Lecture 8\n\nNote: header\n\n" + DOC, "pns/PnS_Lecture_8", PAGE)
    assert all("header" not in c["text"] for c in chunks)


def test_document_without_markers_is_one_page() -> None:
    chunks = run_chunk("Some plain notes\nwith two lines", "notes/todo", PAGE)
    assert [(c["page"], c["text"]) for c in chunks] == [(1, "Some plain notes\nwith two lines")]


def test_prepend_title_adds_source_and_slide_title() -> None:
    chunks = run_chunk(DOC, "pns/PnS_Lecture_12", {**PAGE, "prepend_title": True})
    assert chunks[0]["text"].startswith("pns/PnS_Lecture_12 | Conditional pmf\n")


def test_fixed_chunks_record_the_page_they_start_on() -> None:
    chunks = run_chunk(DOC, "pns/PnS_Lecture_12", FIXED)
    assert chunks[0]["page"] == 1
    assert chunks[-1]["page"] == 4


def test_unknown_strategy_is_rejected() -> None:
    with pytest.raises(ValueError):
        chunk_document(DOC, "pns/PnS_Lecture_12", {**PAGE, "strategy": "sentences"})
