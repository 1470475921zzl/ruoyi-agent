import json
from pathlib import Path

from app.splitter.chunker import ChunkedDocument


def test_chroma_store_and_manifest(tmp_path: Path):
    from app.store.chroma_store import ChromaStore
    from app.store.manifest import write_manifest

    store = ChromaStore(tmp_path / "chroma", "path3_test_collection")
    chunks = [
        ChunkedDocument(
            content="user management guide",
            metadata={
                "doc_id": "doc-1",
                "source_path": "guide.md",
                "file_type": "md",
                "chunk_index": 0,
                "title": "guide",
                "updated_at": "2026-03-25T15:00:00",
            },
        ),
        ChunkedDocument(
            content="system role guide",
            metadata={
                "doc_id": "doc-2",
                "source_path": "roles.md",
                "file_type": "md",
                "chunk_index": 0,
                "title": "roles",
                "updated_at": "2026-03-25T15:10:00",
            },
        ),
    ]
    embeddings = [[1.0, 0.0], [0.0, 1.0]]

    store.reset_collection()
    store.upsert_documents(chunks, embeddings)

    results = store.similarity_search([1.0, 0.0], top_k=1)

    assert len(results) == 1
    assert results[0].metadata["source_path"] == "guide.md"
    assert results[0].content == "user management guide"

    manifest_path = tmp_path / "index_manifest.json"
    write_manifest(
        manifest_path,
        ingest_time="2026-03-25T15:30:00",
        document_count=2,
        chunk_count=2,
        embedding_model="text-embedding-3-small",
        collection_name="path3_test_collection",
    )

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["chunk_count"] == 2
    assert manifest["collection_name"] == "path3_test_collection"
