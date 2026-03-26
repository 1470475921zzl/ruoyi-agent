from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import chromadb

from app.splitter.chunker import ChunkedDocument


@dataclass(slots=True)
class SearchResult:
    content: str
    metadata: dict[str, Any]
    distance: float | None = None


class ChromaStore:
    def __init__(self, persist_directory: str | Path, collection_name: str) -> None:
        self.persist_directory = Path(persist_directory)
        self.persist_directory.mkdir(parents=True, exist_ok=True)
        self.collection_name = collection_name
        self._client = chromadb.PersistentClient(path=str(self.persist_directory))
        self._collection = self._client.get_or_create_collection(name=self.collection_name)

    def reset_collection(self) -> None:
        try:
            self._client.delete_collection(self.collection_name)
        except Exception:
            pass
        self._collection = self._client.get_or_create_collection(name=self.collection_name)

    def upsert_documents(self, chunks: list[ChunkedDocument], embeddings: list[list[float]]) -> None:
        ids = [
            f"{chunk.metadata['doc_id']}:{chunk.metadata['chunk_index']}"
            for chunk in chunks
        ]
        self._collection.upsert(
            ids=ids,
            documents=[chunk.content for chunk in chunks],
            metadatas=[chunk.metadata for chunk in chunks],
            embeddings=embeddings,
        )

    def similarity_search(self, query_embedding: list[float], top_k: int) -> list[SearchResult]:
        result = self._collection.query(query_embeddings=[query_embedding], n_results=top_k)
        documents = result.get("documents", [[]])[0]
        metadatas = result.get("metadatas", [[]])[0]
        distances = result.get("distances", [[]])[0]

        return [
            SearchResult(content=document, metadata=metadata, distance=distance)
            for document, metadata, distance in zip(documents, metadatas, distances)
        ]
