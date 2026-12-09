from src.config import load_config


def test_baseline_config_loads() -> None:
    config = load_config("baseline")
    assert config["name"] == "baseline"
    assert config["retrieval"]["k"] > 0
