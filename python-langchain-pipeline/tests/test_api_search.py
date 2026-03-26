from pathlib import Path

from fastapi.testclient import TestClient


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


def test_retrieval_search_returns_top_k_result_shape(tmp_path: Path):
    from app.api.server import create_app
    from app.ingest import run_ingest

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
        "api": {
            "enabled": True,
            "host": "127.0.0.1",
            "port": 9001,
        },
        "embedding": {
            "model": "fake-embedding-model",
            "base_url": "https://api.example.com/v1",
            "api_key": "unused",
        },
    }

    run_ingest(settings, FakeEmbedder(), output_dir=output_dir)
    app = create_app(settings=settings, embedder=FakeEmbedder())
    client = TestClient(app)

    response = client.post("/api/retrieval/search", json={"query": "Where is user management?", "top_k": 1})

    assert response.status_code == 200
    payload = response.json()
    assert payload["query"] == "Where is user management?"
    assert len(payload["results"]) == 1
    assert payload["results"][0]["source_path"] == "guide.md"
    assert payload["results"][0]["chunk_index"] == 0
    assert "score" in payload["results"][0]
    assert len(payload["results"][0]["doc_id"]) == 16
