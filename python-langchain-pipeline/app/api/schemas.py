from __future__ import annotations

from pydantic import BaseModel


class RetrievalSearchRequest(BaseModel):
    query: str
    top_k: int | None = None


class RetrievalSearchResult(BaseModel):
    content: str
    source_path: str
    chunk_index: int
    score: float | None
    title: str
    doc_id: str


class RetrievalSearchResponse(BaseModel):
    query: str
    results: list[RetrievalSearchResult]
