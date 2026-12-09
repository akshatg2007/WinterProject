"""Eval metrics: recall@k, MRR, and LLM-as-judge scoring.

YOU WRITE THIS (core piece). tests/test_metrics.py says what each function must do:
run `pytest tests/test_metrics.py` until it passes.
"""

from typing import Any


def is_hit(chunk: dict[str, Any], label: str) -> bool:
    """True if chunk covers the page a label points to.

    Labels look like "<source>#p<page>", e.g. "pns/PnS_Lecture_6#p11". A chunk is a hit
    if its "source" equals <source> and <page> is in its "pages" list. Careful: a source
    name can itself contain "#p", so split on the LAST "#p".
    """
    raise NotImplementedError


def first_hit_rank(retrieved: list[dict[str, Any]], labels: list[str]) -> int | None:
    """1-based rank of the first retrieved chunk that hits any label, or None if none does."""
    raise NotImplementedError


def recall_at_k(ranks: list[int | None], k: int) -> float:
    """Fraction of questions whose first hit is at rank <= k (None counts as a miss).

    ranks has one entry per answerable question. Return 0.0 for an empty list.
    """
    raise NotImplementedError


def mrr(ranks: list[int | None]) -> float:
    """Mean of 1/rank over questions, where a miss (None) contributes 0. 0.0 if empty."""
    raise NotImplementedError
