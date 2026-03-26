from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


def load_settings(settings_path: str | Path) -> dict[str, Any]:
    with Path(settings_path).open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def main() -> None:
    settings = load_settings(Path(__file__).resolve().parents[1] / "config" / "settings.example.yaml")
    print(f"Loaded settings for model: {settings['embedding']['model']}")
