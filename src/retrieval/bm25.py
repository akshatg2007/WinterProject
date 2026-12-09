"""Keyword search with BM25.

Dense search compares meanings, so it can blur exact terms: "TLB" and "page table" end
up close together. BM25 scores a chunk by the query words it actually contains,
weighted by how rare each word is in the collection (IDF), with diminishing returns for
repeats and a penalty for long chunks:

    score(q, d) = sum over words w in q of
                  IDF(w) * f(w, d) * (k1 + 1) / (f(w, d) + k1 * (1 - b + b * |d| / avgdl))

f(w, d) is how often w appears in chunk d, |d| the chunk's length in words and avgdl
the average length. rank_bm25's defaults are k1 = 1.5 and b = 0.75.
"""

import re

import numpy as np
from rank_bm25 import BM25Okapi

TOKEN_PATTERN = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> list[str]:
    """Lowercase words and numbers; punctuation and LaTeX symbols are dropped."""
    return TOKEN_PATTERN.findall(text.lower())


class BM25Index:
    """BM25 over a fixed list of texts; rows are positions in that list."""

    def __init__(self, texts: list[str]) -> None:
        if not texts:
            raise ValueError("BM25Index needs at least one text")
        self.bm25 = BM25Okapi([tokenize(t) for t in texts])

    def search(self, query: str, k: int) -> list[tuple[int, float]]:
        """Top-k (row, score), best first. Rows with score 0 (no shared words) are left out."""
        tokens = tokenize(query)
        if not tokens or k <= 0:
            return []
        scores = self.bm25.get_scores(tokens)
        top = np.argsort(-scores, kind="stable")[:k]
        return [(int(row), float(scores[row])) for row in top if scores[row] > 0]
