from __future__ import annotations

import argparse
from typing import Any

from app.embedder.client import build_embedder
from app.main import load_settings
from app.store.chroma_store import ChromaStore


def query_top_k(
    settings: dict[str, Any],
    embedder: Any,
    question: str,
    *,
    top_k: int | None = None,
) -> list[dict[str, Any]]:
    store = ChromaStore(settings["chroma_persist_dir"], "ruoyi_aiagent_path3_phase1")
    query_embedding = embedder.embed_texts([question])[0]
    results = store.similarity_search(query_embedding, top_k or settings["top_k"])

    return [
        {
            "content": result.content,
            "source_path": result.metadata["source_path"],
            "chunk_index": result.metadata["chunk_index"],
            "distance": result.distance,
        }
        for result in results
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Query the local Chroma index.")
    parser.add_argument("--settings", required=True, help="Path to the YAML settings file.")
    parser.add_argument("--top-k", type=int, default=None, help="Override top-k results.")
    parser.add_argument("question", help="Question to query against the local index.")
    args = parser.parse_args()

    settings = load_settings(args.settings)
    results = query_top_k(settings, build_embedder(settings), args.question, top_k=args.top_k)

    for index, result in enumerate(results, start=1):
        print(f"[{index}] {result['source_path']}#{result['chunk_index']} distance={result['distance']}")
        print(result["content"])
        print()


if __name__ == "__main__":
    main()
