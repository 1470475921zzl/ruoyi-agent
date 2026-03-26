from __future__ import annotations

import argparse
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from app.embedder.client import build_embedder
from app.loader.discovery import discover_knowledge_files
from app.loader.file_loader import load_document
from app.main import load_settings
from app.splitter.chunker import split_document
from app.store.chroma_store import ChromaStore
from app.store.manifest import write_manifest


def run_ingest(
    settings: dict[str, Any],
    embedder: Any,
    *,
    output_dir: str | Path | None = None,
) -> dict[str, Any]:
    docs_root = Path(settings["knowledge_docs_dir"])
    persist_dir = Path(settings["chroma_persist_dir"])
    manifest_root = Path(output_dir) if output_dir is not None else persist_dir.parent
    collection_name = "ruoyi_aiagent_path3_phase1"

    discovered = discover_knowledge_files(docs_root)
    loaded = [load_document(docs_root / item.source_path, docs_root) for item in discovered]

    chunks = []
    for document in loaded:
        chunks.extend(
            split_document(
                document,
                chunk_size=settings["chunk_size"],
                chunk_overlap=settings["chunk_overlap"],
            )
        )

    embeddings = embedder.embed_texts([chunk.content for chunk in chunks])
    store = ChromaStore(persist_dir, collection_name)
    store.reset_collection()
    store.upsert_documents(chunks, embeddings)

    manifest_path = manifest_root / "index_manifest.json"
    write_manifest(
        manifest_path,
        ingest_time=datetime.now(UTC).replace(microsecond=0).isoformat(),
        document_count=len(loaded),
        chunk_count=len(chunks),
        embedding_model=getattr(embedder, "model", settings["embedding"]["model"]),
        collection_name=collection_name,
    )

    return {
        "document_count": len(loaded),
        "chunk_count": len(chunks),
        "manifest_path": str(manifest_path),
        "collection_name": collection_name,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the offline ingest pipeline.")
    parser.add_argument("--settings", required=True, help="Path to the YAML settings file.")
    args = parser.parse_args()

    settings = load_settings(args.settings)
    result = run_ingest(settings, build_embedder(settings))
    print(
        f"Ingested {result['document_count']} documents into {result['collection_name']} "
        f"and wrote manifest to {result['manifest_path']}"
    )


if __name__ == "__main__":
    main()
