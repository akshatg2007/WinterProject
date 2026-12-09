"""Reciprocal Rank Fusion (RRF): merge several rankings into one.

Dense scores (cosine) and BM25 scores live on different scales, so adding them needs
tuning. RRF ignores the scores and uses only ranks:

    RRF(d) = sum over rankings r that contain d of 1 / (c + rank_r(d))

rank is 1-based and c (default 60, from the original paper) damps the top ranks, so a
chunk ranked well by both lists beats one ranked first by only one.
"""

from collections.abc import Hashable, Sequence

DEFAULT_C = 60


def reciprocal_rank_fusion(
    rankings: Sequence[Sequence[Hashable]], c: int = DEFAULT_C
) -> list[tuple[Hashable, float]]:
    """Fuse rankings (each a list of ids, best first) into [(id, rrf_score)], best first.

    Ties keep the order in which ids were first seen (first ranking first).
    """
    scores: dict[Hashable, float] = {}
    for ranking in rankings:
        for rank, item in enumerate(ranking, start=1):
            scores[item] = scores.get(item, 0.0) + 1.0 / (c + rank)
    return sorted(scores.items(), key=lambda pair: pair[1], reverse=True)
