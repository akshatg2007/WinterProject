"""Retriever.search for each method, with the model and FAISS index replaced by fakes."""

from typing import Any

import pytest

from src.retrieval import search as search_module
from src.retrieval.bm25 import BM25Index
from src.retrieval.search import Retriever

CHUNKS = [
    {"id": "c0", "text": "process scheduling round robin"},
    {"id": "c1", "text": "tlb translation lookaside buffer"},
    {"id": "c2", "text": "page table entries"},
]


def make_retriever(method: str, dense_rows: list[int], monkeypatch: Any) -> Retriever:
    """A Retriever whose dense search always returns dense_rows, in that order."""
    monkeypatch.setattr(search_module, "embed_texts", lambda model, texts: [None])
    monkeypatch.setattr(
        search_module, "search_index",
        lambda index, vector, k: [(row, 1.0 - 0.1 * i) for i, row in enumerate(dense_rows[:k])],
    )
    r = Retriever.__new__(Retriever)
    r.method, r.default_k, r.query_prefix = method, 2, ""
    r.model = r.index = None
    r.chunk_ids = [c["id"] for c in CHUNKS]
    r.chunks = {c["id"]: c for c in CHUNKS}
    r.hybrid_candidates, r.rrf_c = 50, 60
    r.bm25 = BM25Index([c["text"] for c in CHUNKS]) if method != "vector" else None
    r.reranker, r.rerank_candidates = None, 0
    return r


def test_vector(monkeypatch: Any) -> None:
    r = make_retriever("vector", [2, 0, 1], monkeypatch)
    assert [c["id"] for c in r.search("anything")] == ["c2", "c0"]


def test_bm25(monkeypatch: Any) -> None:
    r = make_retriever("bm25", [2, 0, 1], monkeypatch)
    assert [c["id"] for c in r.search("what is a tlb", k=3)] == ["c1"]


def test_hybrid_fuses_and_records_ranks(monkeypatch: Any) -> None:
    # Dense ranks c2, c1, c0; BM25 only matches c1. c1 is 2nd + 1st, so it wins.
    r = make_retriever("hybrid", [2, 1, 0], monkeypatch)
    results = r.search("tlb", k=3)
    assert [c["id"] for c in results] == ["c1", "c2", "c0"]
    assert results[0]["vector_rank"] == 2 and results[0]["bm25_rank"] == 1
    assert results[1]["vector_rank"] == 1 and results[1]["bm25_rank"] is None
    assert results[0]["score"] == pytest.approx(1 / 62 + 1 / 61)


def test_unknown_method_rejected() -> None:
    with pytest.raises(ValueError, match="Unknown retrieval method"):
        Retriever({"retrieval": {"method": "magic", "k": 5}, "embedding": {}})
