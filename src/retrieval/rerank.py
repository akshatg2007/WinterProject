"""Reranking: re-score (query, chunk) pairs with a cross-encoder and reorder.

A bi-encoder (the embedding model) turns the query and each chunk into vectors
separately, so it compares compressed summaries. A cross-encoder reads the query and
the chunk together and outputs one relevance score, which is more accurate but too slow
to run on every chunk. So: dense search picks a few candidates, the cross-encoder
orders them.
"""

from typing import Any

from sentence_transformers import CrossEncoder


def load_reranker(name: str) -> CrossEncoder:
    """Load the cross-encoder (downloaded the first time, then cached)."""
    return CrossEncoder(name)


def rerank(
    model: CrossEncoder, query: str, chunks: list[dict[str, Any]], k: int
) -> list[dict[str, Any]]:
    """Return the top-k chunks by cross-encoder score, best first.

    Each result keeps its dense score as "dense_score" and gets the new "score".
    """
    if not chunks:
        return []
    scores = model.predict([(query, c["text"]) for c in chunks])
    rescored = [
        {**c, "dense_score": c["score"], "score": float(s)} for c, s in zip(chunks, scores)
    ]
    rescored.sort(key=lambda c: c["score"], reverse=True)
    return rescored[:k]
