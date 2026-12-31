"""Load repository configuration."""

from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]


def load_competition_config(root: Path = REPO_ROOT) -> dict[str, Any]:
    """Return the parsed configs/competition.yaml."""
    with open(root / "configs" / "competition.yaml", encoding="utf-8") as handle:
        return yaml.safe_load(handle)
