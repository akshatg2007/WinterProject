"""Tests for the retrieval eval loop, with a fake retriever (no model or index)."""

import pytest

from evals.run_evals import run_retrieval_evals


def chunk(source: str, page: int) -> dict:
    return {"id": f"{source}#p{page}", "text": "x" * 100, "source": source, "page": page,
            "pages": [page], "score": 0.5}


class FakeRetriever:
    """Returns a fixed result list per question text."""

    def __init__(self, results: dict[str, list[dict]]) -> None:
        self.results = results
        self.calls: list[tuple[str, int]] = []

    def search(self, query: str, k: int | None = None) -> list[dict]:
        self.calls.append((query, k))
        return self.results[query][:k]


QUESTIONS = [
    {"id": "pns-001", "question": "q1", "source_chunk_ids": ["pns/L1#p2"], "type": "definition"},
    {"id": "osn-001", "question": "q2", "source_chunk_ids": ["osn/L5#p9"], "type": "concept"},
    {"id": "osn-002", "question": "q3", "source_chunk_ids": [], "type": "unanswerable"},
]

RESULTS = {
    "q1": [chunk("pns/L1", 2), chunk("pns/L1", 3)],  # hit at rank 1
    "q2": [chunk("osn/L5", 1), chunk("osn/L5", 8)],  # miss
}


def test_metrics_and_records() -> None:
    retriever = FakeRetriever(RESULTS)
    metrics, records = run_retrieval_evals(retriever, QUESTIONS, ks=[1, 5])

    assert metrics["n_questions"] == 2  # unanswerable skipped
    assert metrics["recall@1"] == pytest.approx(0.5)
    assert metrics["mrr"] == pytest.approx(0.5)
    assert metrics["by_course"]["pns"]["recall@1"] == 1.0
    assert metrics["by_course"]["osn"]["recall@5"] == 0.0
    assert [r["rank"] for r in records] == [1, None]
    assert retriever.calls == [("q1", 5), ("q2", 5)]  # retrieves max(ks) once
    assert metrics["avg_chars@1"] == 100
    assert metrics["avg_chars@5"] == 200  # each fake result list has two chunks


def test_retrieved_entry_keeps_hybrid_ranks_only_when_present() -> None:
    from evals.run_evals import retrieved_entry

    plain = {"id": "a", "text": "abcd", "score": 0.123456}
    assert retrieved_entry(plain) == {"id": "a", "score": 0.1235, "chars": 4}
    hybrid = {**plain, "vector_rank": 3, "bm25_rank": None}
    assert retrieved_entry(hybrid) == {"id": "a", "score": 0.1235, "chars": 4, "vector_rank": 3, "bm25_rank": None}
