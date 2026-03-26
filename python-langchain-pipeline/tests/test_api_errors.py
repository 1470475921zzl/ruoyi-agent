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


class BrokenEmbedder(FakeEmbedder):
    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        raise RuntimeError("upstream embedding failed")


def test_retrieval_search_rejects_blank_query(tmp_path: Path):
    from app.api.server import create_app
    from app.ingest import run_ingest

    docs_root = tmp_path / "knowledge-docs"
    docs_root.mkdir()
    (docs_root / "guide.md").write_text("# Guide\nUser management entry path", encoding="utf-8")

    output_dir = tmp_path / "output"
    settings = {
        "knowledge_docs_dir": str(docs_root),
        "chroma_persist_dir": str(output_dir / "chroma"),
        "chunk_size": 600,
        "chunk_overlap": 100,
        "top_k": 2,
        "api": {"enabled": True, "host": "127.0.0.1", "port": 9001},
        "embedding": {"model": "fake-embedding-model", "base_url": "https://api.example.com/v1", "api_key": "unused"},
    }

    run_ingest(settings, FakeEmbedder(), output_dir=output_dir)
    client = TestClient(create_app(settings=settings, embedder=FakeEmbedder()))

    response = client.post("/api/retrieval/search", json={"query": "   "})

    assert response.status_code == 400


def test_retrieval_search_returns_503_when_index_missing(tmp_path: Path):
    from app.api.server import create_app

    docs_root = tmp_path / "knowledge-docs"
    docs_root.mkdir()

    settings = {
        "knowledge_docs_dir": str(docs_root),
        "chroma_persist_dir": str(tmp_path / "missing-output" / "chroma"),
        "chunk_size": 600,
        "chunk_overlap": 100,
        "top_k": 2,
        "api": {"enabled": True, "host": "127.0.0.1", "port": 9001},
        "embedding": {"model": "fake-embedding-model", "base_url": "https://api.example.com/v1", "api_key": "unused"},
    }

    client = TestClient(create_app(settings=settings, embedder=FakeEmbedder()))

    response = client.post("/api/retrieval/search", json={"query": "Where is user management?"})

    assert response.status_code == 503


def test_retrieval_search_returns_502_when_embedder_fails(tmp_path: Path):
    from app.api.server import create_app
    from app.ingest import run_ingest

    docs_root = tmp_path / "knowledge-docs"
    docs_root.mkdir()
    (docs_root / "guide.md").write_text("# Guide\nUser management entry path", encoding="utf-8")

    output_dir = tmp_path / "output"
    settings = {
        "knowledge_docs_dir": str(docs_root),
        "chroma_persist_dir": str(output_dir / "chroma"),
        "chunk_size": 600,
        "chunk_overlap": 100,
        "top_k": 2,
        "api": {"enabled": True, "host": "127.0.0.1", "port": 9001},
        "embedding": {"model": "fake-embedding-model", "base_url": "https://api.example.com/v1", "api_key": "unused"},
    }

    run_ingest(settings, FakeEmbedder(), output_dir=output_dir)
    client = TestClient(create_app(settings=settings, embedder=BrokenEmbedder()))

    response = client.post("/api/retrieval/search", json={"query": "Where is user management?"})

    assert response.status_code == 502
