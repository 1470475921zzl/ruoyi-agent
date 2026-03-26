import json
from pathlib import Path


class FakeEmbedder:
    model = "fake-embedding-model"
    base_url = "https://api.example.com/v1"

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        return [[float(len(text)), float(index)] for index, text in enumerate(texts)]


def test_run_ingest_writes_manifest_and_vectors(tmp_path: Path):
    from app.ingest import run_ingest

    docs_root = tmp_path / "knowledge-docs"
    docs_root.mkdir()
    (docs_root / "guide.md").write_text("# Guide\nUser management lives here.", encoding="utf-8")
    (docs_root / "faq.txt").write_text("How to find user management", encoding="utf-8")

    output_dir = tmp_path / "output"
    settings = {
        "knowledge_docs_dir": str(docs_root),
        "chroma_persist_dir": str(output_dir / "chroma"),
        "chunk_size": 600,
        "chunk_overlap": 100,
        "top_k": 5,
        "embedding": {
            "model": "fake-embedding-model",
            "base_url": "https://api.example.com/v1",
            "api_key": "unused",
        },
    }

    result = run_ingest(settings, FakeEmbedder(), output_dir=output_dir)

    manifest_path = output_dir / "index_manifest.json"
    assert manifest_path.exists()
    assert result["document_count"] == 2
    assert result["chunk_count"] == 2

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["embedding_model"] == "fake-embedding-model"
    assert manifest["collection_name"] == "ruoyi_aiagent_path3_phase1"
