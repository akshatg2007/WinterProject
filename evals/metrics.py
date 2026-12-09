"""Eval metrics: recall@k and MRR (LLM-as-judge scoring comes later).

A question's labels are page labels "<source>#p<page>". A retrieved chunk is a hit if it
comes from that source and covers that page, so the same labels work for every chunking
strategy.
"""

from typing import Any


def parse_label(label: str) -> tuple[str, int]:
    """Split "<source>#p<page>" into (source, page). Splits on the last "#p"."""
    source, sep, page = label.rpartition("#p")
    if not sep or not page.isdigit():
        raise ValueError(f"Not a page label: {label!r}")
    return source, int(page)


def is_hit(chunk: dict[str, Any], label: str) -> bool:
    """True if chunk comes from the label's source and covers the label's page."""
    source, page = parse_label(label)
    return chunk["source"] == source and page in chunk["pages"]


def first_hit_rank(retrieved: list[dict[str, Any]], labels: list[str]) -> int | None:
    """1-based rank of the first retrieved chunk that hits any label, or None if none does."""
    for rank, chunk in enumerate(retrieved, start=1):
        if any(is_hit(chunk, label) for label in labels):
            return rank
    return None


def recall_at_k(ranks: list[int | None], k: int) -> float:
    """Fraction of questions whose first hit is at rank <= k (None counts as a miss)."""
    if not ranks:
        return 0.0
    return sum(1 for r in ranks if r is not None and r <= k) / len(ranks)


def mrr(ranks: list[int | None]) -> float:
    """Mean reciprocal rank: mean of 1/rank, where a miss (None) contributes 0."""
    if not ranks:
        return 0.0
    return sum(1 / r for r in ranks if r is not None) / len(ranks)
