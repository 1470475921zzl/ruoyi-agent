from datetime import datetime
from pathlib import Path

from app.loader.models import SourceDocument


def test_split_document_adds_stable_metadata():
    from app.splitter.chunker import split_document

    source = SourceDocument(
        source_path=Path("nested/guide.md"),
        file_type="md",
        title="guide",
        raw_text="0123456789" * 90,
        updated_at=datetime(2026, 3, 25, 15, 0, 0),
    )

    chunks = split_document(source, chunk_size=600, chunk_overlap=100)

    assert len(chunks) == 2
    assert chunks[0].content == source.raw_text[:600]
    assert chunks[1].content == source.raw_text[500:]

    assert chunks[0].metadata["doc_id"] == chunks[1].metadata["doc_id"]
    assert chunks[0].metadata["source_path"] == "nested/guide.md"
    assert chunks[0].metadata["file_type"] == "md"
    assert chunks[0].metadata["chunk_index"] == 0
    assert chunks[1].metadata["chunk_index"] == 1
    assert chunks[0].metadata["title"] == "guide"
    assert chunks[0].metadata["updated_at"] == "2026-03-25T15:00:00"
