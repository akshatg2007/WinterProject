"""Tests for evals/metrics.py. These fail until you implement the metrics."""

import pytest

from evals.metrics import first_hit_rank, is_hit, mrr, recall_at_k


def chunk(source: str, pages: list[int]) -> dict:
    return {"id": f"{source}#x", "text": "", "source": source, "page": pages[0], "pages": pages}


# --- is_hit ---------------------------------------------------------------

def test_hit_when_page_is_covered() -> None:
    assert is_hit(chunk("pns/L6", [11]), "pns/L6#p11")


def test_hit_when_page_is_inside_a_multi_page_chunk() -> None:
    assert is_hit(chunk("osn/book/OSTEP_18", [4, 5, 6]), "osn/book/OSTEP_18#p5")


def test_miss_on_other_page() -> None:
    assert not is_hit(chunk("pns/L6", [12]), "pns/L6#p11")


def test_miss_on_other_source_with_same_page() -> None:
    assert not is_hit(chunk("pns/L7", [11]), "pns/L6#p11")


def test_miss_when_source_is_only_a_prefix() -> None:
    # "pns/L1" must not match chunks of "pns/L10"
    assert not is_hit(chunk("pns/L10", [3]), "pns/L1#p3")


def test_page_number_is_compared_as_a_number() -> None:
    assert not is_hit(chunk("pns/L6", [1]), "pns/L6#p11")


# --- first_hit_rank -------------------------------------------------------

RETRIEVED = [chunk("a", [1]), chunk("b", [2]), chunk("c", [3])]


def test_rank_is_one_based() -> None:
    assert first_hit_rank(RETRIEVED, ["a#p1"]) == 1
    assert first_hit_rank(RETRIEVED, ["c#p3"]) == 3


def test_rank_uses_first_hit_among_several_labels() -> None:
    assert first_hit_rank(RETRIEVED, ["c#p3", "b#p2"]) == 2


def test_rank_is_none_when_nothing_hits() -> None:
    assert first_hit_rank(RETRIEVED, ["z#p9"]) is None


def test_rank_is_none_for_empty_retrieval() -> None:
    assert first_hit_rank([], ["a#p1"]) is None


# --- recall_at_k and mrr --------------------------------------------------

RANKS = [1, 3, None, 2]  # four questions


@pytest.mark.parametrize("k, expected", [(1, 0.25), (2, 0.5), (3, 0.75), (10, 0.75)])
def test_recall_at_k(k: int, expected: float) -> None:
    assert recall_at_k(RANKS, k) == pytest.approx(expected)


def test_mrr() -> None:
    # (1/1 + 1/3 + 0 + 1/2) / 4
    assert mrr(RANKS) == pytest.approx((1 + 1 / 3 + 0 + 1 / 2) / 4)


def test_empty_inputs_give_zero() -> None:
    assert recall_at_k([], 5) == 0.0
    assert mrr([]) == 0.0
