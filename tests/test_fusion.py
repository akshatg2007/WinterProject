import pytest

from src.retrieval.fusion import reciprocal_rank_fusion


def test_item_ranked_well_by_both_beats_item_first_in_one() -> None:
    fused = reciprocal_rank_fusion([["a", "b", "c"], ["d", "b", "a"]], c=60)
    assert [item for item, _ in fused][0] in {"a", "b"}
    scores = dict(fused)
    assert scores["b"] == pytest.approx(2 / 62)
    assert scores["a"] == pytest.approx(1 / 61 + 1 / 63)
    assert scores["a"] > scores["b"] > scores["d"]


def test_single_ranking_keeps_its_order() -> None:
    assert [i for i, _ in reciprocal_rank_fusion([[3, 1, 2]])] == [3, 1, 2]


def test_ties_keep_first_seen_order() -> None:
    fused = reciprocal_rank_fusion([["x"], ["y"]])
    assert [i for i, _ in fused] == ["x", "y"]


def test_empty_rankings() -> None:
    assert reciprocal_rank_fusion([]) == []
    assert reciprocal_rank_fusion([[], []]) == []
