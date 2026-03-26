from pathlib import Path


class FakeEmbedder:
    model = "fake-embedding-model"
    base_url = "https://api.example.com/v1"

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        vectors: list[list[float]] = []
        for text in texts:
            normalized = text.lower()
            if "user" in normalized:
                vectors.append([1.0, 0.0])
            else:
                vectors.append([0.0, 1.0])
        return vectors


def test_query_demo_returns_top_k_with_source_metadata(tmp_path: Path):
    from app.ingest import run_ingest
    from app.query_demo.run_query import query_top_k

    docs_root = tmp_path / "knowledge-docs"
    docs_root.mkdir()
    (docs_root / "guide.md").write_text("# Guide\nUser management entry path", encoding="utf-8")
    (docs_root / "roles.txt").write_text("Role permission matrix", encoding="utf-8")

    output_dir = tmp_path / "output"
    settings = {
        "knowledge_docs_dir": str(docs_root),
        "chroma_persist_dir": str(output_dir / "chroma"),
        "chunk_size": 600,
        "chunk_overlap": 100,
        "top_k": 2,
        "embedding": {
            "model": "fake-embedding-model",
            "base_url": "https://api.example.com/v1",
            "api_key": "unused",
        },
    }

    run_ingest(settings, FakeEmbedder(), output_dir=output_dir)
    results = query_top_k(settings, FakeEmbedder(), "Where is user management?", top_k=1)

    assert len(results) == 1
    assert results[0]["source_path"] == "guide.md"
    assert results[0]["chunk_index"] == 0
    assert "user management" in results[0]["content"].lower()
