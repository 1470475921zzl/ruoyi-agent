from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from app.embedder.client import build_embedder
from app.main import load_settings
from app.api.service import RetrievalService


def load_api_settings() -> dict[str, Any]:
    configured_path = os.environ.get("PATH3_SETTINGS_PATH")
    settings_path = (
        Path(configured_path)
        if configured_path
        else Path(__file__).resolve().parents[2] / "config" / "settings.example.yaml"
    )
    return load_settings(settings_path)


def build_retrieval_service(
    settings: dict[str, Any],
    *,
    embedder: Any | None = None,
) -> RetrievalService:
    return RetrievalService(settings=settings, embedder=embedder or build_embedder(settings))
