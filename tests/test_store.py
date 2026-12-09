"""Tests for the FAISS store (random vectors, no embedding model needed)."""

import numpy as np
import pytest

from src.retrieval.store import build_index, load_index, save_index, search_index


def unit_vectors(n: int, dim: int = 8, seed: int = 0) -> np.ndarray:
    v = np.random.default_rng(seed).normal(size=(n, dim)).astype(np.float32)
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def test_vector_finds_itself_first() -> None:
    vectors = unit_vectors(20)
    index = build_index(vectors)
    hits = search_index(index, vectors[7], k=3)
    assert hits[0][0] == 7
    assert hits[0][1] == pytest.approx(1.0, abs=1e-5)
    assert [s for _, s in hits] == sorted([s for _, s in hits], reverse=True)


def test_k_larger_than_index_returns_everything() -> None:
    index = build_index(unit_vectors(3))
    assert len(search_index(index, unit_vectors(1, seed=1)[0], k=10)) == 3


def test_save_and_load_round_trip(tmp_path) -> None:
    vectors = unit_vectors(5)
    ids = [f"c{i}" for i in range(5)]
    save_index(build_index(vectors), ids, tmp_path / "idx")
    index, loaded_ids = load_index(tmp_path / "idx")
    assert loaded_ids == ids
    assert search_index(index, vectors[2], k=1)[0][0] == 2


def test_save_rejects_mismatched_ids(tmp_path) -> None:
    with pytest.raises(ValueError):
        save_index(build_index(unit_vectors(3)), ["a", "b"], tmp_path)


def test_load_missing_index_explains_how_to_build(tmp_path) -> None:
    with pytest.raises(FileNotFoundError, match="src.retrieval.build"):
        load_index(tmp_path)
