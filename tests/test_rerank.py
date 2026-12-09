"""Tests for rerank() with a fake cross-encoder (no model download)."""

from src.retrieval.rerank import rerank


class FakeCrossEncoder:
    """Scores a pair by how many times the query word appears in the text."""

    def predict(self, pairs: list[tuple[str, str]]) -> list[float]:
        return [float(text.count(query)) for query, text in pairs]


def chunk(cid: str, text: str, score: float) -> dict:
    return {"id": cid, "text": text, "score": score}


def test_reorders_by_cross_encoder_score_and_keeps_dense_score() -> None:
    chunks = [chunk("a", "fault", 0.9), chunk("b", "fault fault fault", 0.5), chunk("c", "x", 0.8)]
    results = rerank(FakeCrossEncoder(), "fault", chunks, k=2)
    assert [r["id"] for r in results] == ["b", "a"]
    assert results[0]["score"] == 3.0 and results[0]["dense_score"] == 0.5


def test_empty_candidates() -> None:
    assert rerank(FakeCrossEncoder(), "q", [], k=5) == []
