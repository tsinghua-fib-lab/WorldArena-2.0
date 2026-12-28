"""Filesystem defaults shared by the video evaluation entry points."""
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = ROOT / "config/config.yaml"


def load_config(config_path=DEFAULT_CONFIG):
    """Anchor explicit ./ paths at video_quality_ood without rewriting model IDs."""
    with open(config_path, encoding="utf-8") as f:
        config = yaml.safe_load(f)

    def resolve(value):
        if isinstance(value, dict):
            return {key: resolve(item) for key, item in value.items()}
        if isinstance(value, str) and value.startswith("./"):
            return str(ROOT / value)
        return value

    return resolve(config)
