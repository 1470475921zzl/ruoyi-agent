from __future__ import annotations

from typing import Any

from fastapi import FastAPI

from app.api.dependencies import build_retrieval_service, load_api_settings
from app.api.routes import router as retrieval_router


def create_app(
    *,
    settings: dict[str, Any] | None = None,
    embedder: Any | None = None,
) -> FastAPI:
    app_settings = settings or load_api_settings()
    app = FastAPI(title="RuoYi AI Agent Retrieval API")
    app.state.settings = app_settings
    app.state.startup_error = None
    try:
        app.state.retrieval_service = build_retrieval_service(app_settings, embedder=embedder)
    except Exception as exc:
        app.state.retrieval_service = None
        app.state.startup_error = exc
    app.include_router(retrieval_router)
    return app
