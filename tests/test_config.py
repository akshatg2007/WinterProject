from src.config import load_config


def test_baseline_config_loads() -> None:
    config = load_config("baseline")
    assert config["name"] == "baseline"
    assert config["retrieval"]["k"] > 0


def test_baseline_chunking_settings_are_valid() -> None:
    config = load_config("baseline")
    chunking = config["chunking"]
    assert chunking["strategy"] in {"page", "fixed"}
    assert 0 <= chunking["chunk_overlap"] < chunking["chunk_size"]
    assert chunking["min_chars"] >= 0
    assert isinstance(chunking["prepend_title"], bool)
    assert config["paths"]["chunks"].endswith(".jsonl")
