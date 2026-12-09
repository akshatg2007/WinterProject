from evals.build_questions import parse_markdown

MD = r"""# Eval questions
Intro text is ignored.

# PnS

## pns-001 · formula
**Question:** What is $\int_{-\infty}^{\infty} e^{-x^2/2}\,dx$?

**Answer:** $\sqrt{2\pi}$,
which explains the $\frac{1}{\sqrt{2\pi}}$ constant.

**Sources:** pns/PnS_Lecture_8#p10, pns/PnS_Lecture_8#p11

## pns-002
**Question:** How do I run a chi-squared test?
**Answer:** Not in the notes.
**Sources:** none

# OSN
"""


def test_parses_blocks_with_latex_and_multiline_answers() -> None:
    questions, errors = parse_markdown(MD)
    assert errors == []
    first, second = questions
    assert first == {
        "id": "pns-001",
        "question": r"What is $\int_{-\infty}^{\infty} e^{-x^2/2}\,dx$?",
        "expected_answer": "$\\sqrt{2\\pi}$,\nwhich explains the $\\frac{1}{\\sqrt{2\\pi}}$ constant.",
        "source_chunk_ids": ["pns/PnS_Lecture_8#p10", "pns/PnS_Lecture_8#p11"],
        "type": "formula",
    }
    assert second["source_chunk_ids"] == [] and "type" not in second


def test_missing_fields_are_reported() -> None:
    _, errors = parse_markdown("## pns-003\n**Question:** Q?\n")
    assert errors == ["pns-003 (line 1): missing **Answer:**, **Sources:**"]


def test_course_heading_ends_a_question() -> None:
    questions, _ = parse_markdown("## pns-001\n**Question:** Q\n**Answer:** A\n**Sources:** none\n# OSN\nstray text")
    assert questions[0]["source_chunk_ids"] == []
