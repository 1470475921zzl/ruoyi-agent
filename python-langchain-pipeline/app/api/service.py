from __future__ import annotations

from pathlib import Path
from typing import Any

from app.store.chroma_store import ChromaStore


class RetrievalServiceError(Exception):
    """Base class for retrieval-service specific failures."""


class RetrievalProviderError(RetrievalServiceError):
    """Raised when embedding generation fails for a query."""


class RetrievalStoreNotReadyError(RetrievalServiceError):
    """Raised when the local Chroma index is not available."""


class RetrievalService:
    def __init__(self, settings: dict[str, Any], embedder: Any) -> None:
        self._settings = settings
        self._embedder = embedder
        persist_dir = Path(settings["chroma_persist_dir"])
        if not persist_dir.exists():
            raise RetrievalStoreNotReadyError(
                f"Chroma persist directory does not exist: {persist_dir}"
            )
        self._store = ChromaStore(persist_dir, "ruoyi_aiagent_path3_phase1")

    def search(self, query: str, *, top_k: int | None = None) -> list[dict[str, Any]]:
        normalized_query = query.strip()
        if not normalized_query:
            raise ValueError("query must not be blank")

        try:
            query_embedding = self._embedder.embed_texts([normalized_query])[0]
        except Exception as exc:
            raise RetrievalProviderError("query embedding failed") from exc

        try:
            results = self._store.similarity_search(query_embedding, top_k or self._settings["top_k"])
        except Exception as exc:
            raise RetrievalStoreNotReadyError("similarity search failed") from exc

        return [
            {
                "content": result.content,
                "source_path": result.metadata["source_path"],
                "chunk_index": result.metadata["chunk_index"],
                "score": self._distance_to_score(result.distance),
                "title": result.metadata["title"],
                "doc_id": result.metadata["doc_id"],
            }
            for result in results
        ]

    @staticmethod
    def _distance_to_score(distance: float | None) -> float | None:
        if distance is None:
            return None
        return round(1.0 / (1.0 + distance), 6)
