"""Load experiment configs from configs/<name>.yaml."""

from pathlib import Path
from typing import Any

import yaml

CONFIG_DIR = Path(__file__).resolve().parent.parent / "configs"


def load_config(name: str) -> dict[str, Any]:
    """Return the config dict for configs/<name>.yaml."""
    path = CONFIG_DIR / f"{name}.yaml"
    if not path.exists():
        available = sorted(p.stem for p in CONFIG_DIR.glob("*.yaml"))
        raise FileNotFoundError(f"No config '{name}'. Available: {available}")
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)
