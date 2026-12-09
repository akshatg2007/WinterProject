from src.config import load_config


def test_baseline_config_loads() -> None:
    config = load_config("baseline")
    assert config["name"] == "baseline"
    assert config["retrieval"]["k"] > 0


import pytest


@pytest.mark.parametrize("name", ["baseline", "fixed_all", "rerank", "bge_small", "bm25", "hybrid"])
def test_chunking_settings_are_valid(name: str) -> None:
    config = load_config(name)
    chunking = config["chunking"]
    assert chunking["strategy"] in {"page", "fixed"}
    assert 0 <= chunking["chunk_overlap"] < chunking["chunk_size"]
    assert chunking["min_chars"] >= 0
    assert isinstance(chunking["prepend_title"], bool)
    assert config["paths"]["chunks"].endswith(".jsonl")
    for folder, override in (chunking.get("overrides") or {}).items():
        assert override.get("strategy", "page") in {"page", "fixed"}, folder


@pytest.mark.parametrize("name", ["baseline", "fixed_all", "rerank", "bge_small", "bm25", "hybrid"])
def test_rerank_settings_are_valid(name: str) -> None:
    rerank = load_config(name)["retrieval"]["rerank"]
    assert isinstance(rerank["enabled"], bool)
    assert rerank["candidates"] >= 1


def test_rerank_config_differs_from_baseline_only_in_rerank() -> None:
    base, exp = load_config("baseline"), load_config("rerank")
    assert exp["retrieval"]["rerank"]["enabled"] and not base["retrieval"]["rerank"]["enabled"]
    exp["retrieval"]["rerank"]["enabled"] = False
    exp["name"] = base["name"]
    assert exp == base  # same chunks, same index: only reranking changes


def test_bge_small_differs_from_fixed_all_only_in_embedding() -> None:
    base, exp = load_config("fixed_all"), load_config("bge_small")
    assert exp["embedding"]["model"] != base["embedding"]["model"]
    assert exp["paths"]["chunks"] == base["paths"]["chunks"]  # same chunks
    assert exp["paths"]["index_dir"] != base["paths"]["index_dir"]  # own index
    for key in ("name", "embedding"):
        exp[key] = base[key]
    exp["paths"]["index_dir"] = base["paths"]["index_dir"]
    assert exp == base


@pytest.mark.parametrize("name", ["bm25", "hybrid"])
def test_keyword_configs_differ_from_fixed_all_only_in_method(name: str) -> None:
    base, exp = load_config("fixed_all"), load_config(name)
    assert exp["retrieval"]["method"] == name and base["retrieval"]["method"] == "vector"
    exp["retrieval"]["method"] = base["retrieval"]["method"]
    exp["name"] = base["name"]
    assert exp == base  # same chunks, same index: only the search method changes


@pytest.mark.parametrize("name", ["baseline", "fixed_all", "rerank", "bge_small", "bm25", "hybrid"])
def test_hybrid_settings_are_valid(name: str) -> None:
    hybrid = load_config(name)["retrieval"]["hybrid"]
    assert hybrid["candidates"] >= max(load_config(name)["evals"]["recall_ks"])
    assert hybrid["rrf_c"] > 0
