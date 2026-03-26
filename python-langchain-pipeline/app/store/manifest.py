from __future__ import annotations

import json
from pathlib import Path


def write_manifest(
    output_path: str | Path,
    *,
    ingest_time: str,
    document_count: int,
    chunk_count: int,
    embedding_model: str,
    collection_name: str,
) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(
            {
                "ingest_time": ingest_time,
                "document_count": document_count,
                "chunk_count": chunk_count,
                "embedding_model": embedding_model,
                "collection_name": collection_name,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
