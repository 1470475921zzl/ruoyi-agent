from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from langchain_openai import OpenAIEmbeddings
from openai import OpenAI


@dataclass(repr=False)
class OpenAICompatibleEmbedder:
    model: str
    base_url: str
    _api_key: str = field(repr=False)
    _client: OpenAIEmbeddings = field(repr=False)

    def safe_config(self) -> dict[str, str]:
        return {
            "base_url": self.base_url,
            "model": self.model,
            "api_key": "***masked***",
        }

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        return self._client.embed_documents(texts)

    def __repr__(self) -> str:
        return (
            "OpenAICompatibleEmbedder("
            f"model={self.model!r}, base_url={self.base_url!r}, api_key='***masked***'"
            ")"
        )


@dataclass(repr=False)
class GoogleAiStudioEmbedder:
    model: str
    base_url: str
    _api_key: str = field(repr=False)
    _client: OpenAI = field(repr=False)

    def safe_config(self) -> dict[str, str]:
        return {
            "base_url": self.base_url,
            "model": self.model,
            "api_key": "***masked***",
        }

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        response = self._client.embeddings.create(model=self.model, input=texts)
        return [item.embedding for item in response.data]

    def __repr__(self) -> str:
        return (
            "GoogleAiStudioEmbedder("
            f"model={self.model!r}, base_url={self.base_url!r}, api_key='***masked***'"
            ")"
        )


def build_embedder(settings: dict[str, Any]) -> OpenAICompatibleEmbedder | GoogleAiStudioEmbedder:
    embedding_settings = settings["embedding"]
    base_url = embedding_settings["base_url"]

    if "generativelanguage.googleapis.com" in base_url:
        client = OpenAI(
            api_key=embedding_settings["api_key"],
            base_url=base_url,
        )
        return GoogleAiStudioEmbedder(
            model=embedding_settings["model"],
            base_url=base_url,
            _api_key=embedding_settings["api_key"],
            _client=client,
        )

    client = OpenAIEmbeddings(
        model=embedding_settings["model"],
        api_key=embedding_settings["api_key"],
        base_url=base_url,
    )
    return OpenAICompatibleEmbedder(
        model=embedding_settings["model"],
        base_url=base_url,
        _api_key=embedding_settings["api_key"],
        _client=client,
    )
