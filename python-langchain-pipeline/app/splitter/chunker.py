from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from typing import Any

from app.loader.models import SourceDocument


@dataclass(slots=True)
class ChunkedDocument:
    content: str
    metadata: dict[str, Any]


def split_document(
    source: SourceDocument,
    chunk_size: int = 600,
    chunk_overlap: int = 100,
) -> list[ChunkedDocument]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be between 0 and chunk_size")

    doc_id = sha256(source.source_path.as_posix().encode("utf-8")).hexdigest()[:16]
    step = chunk_size - chunk_overlap
    chunks: list[ChunkedDocument] = []

    for chunk_index, start in enumerate(range(0, len(source.raw_text), step)):
        content = source.raw_text[start : start + chunk_size]
        if not content:
            continue
        chunks.append(
            ChunkedDocument(
                content=content,
                metadata={
                    "doc_id": doc_id,
                    "source_path": source.source_path.as_posix(),
                    "file_type": source.file_type,
                    "chunk_index": chunk_index,
                    "title": source.title,
                    "updated_at": source.updated_at.isoformat() if source.updated_at else None,
                },
            )
        )

    return chunks
