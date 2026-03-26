def test_build_embedder_masks_api_key():
    from app.embedder.client import build_embedder

    embedder = build_embedder(
        {
            "embedding": {
                "base_url": "https://api.example.com/v1",
                "api_key": "super-secret-key",
                "model": "text-embedding-3-small",
            }
        }
    )

    assert embedder.model == "text-embedding-3-small"
    assert embedder.base_url == "https://api.example.com/v1"
    assert embedder.safe_config()["api_key"] == "***masked***"
    assert "super-secret-key" not in repr(embedder)


def test_google_ai_studio_embedder_uses_openai_client(monkeypatch):
    import app.embedder.client as client_module

    captured = {}

    class FakeEmbeddingsApi:
        def create(self, *, model, input):
            captured["model"] = model
            captured["input"] = input
            return type(
                "Resp",
                (),
                {"data": [type("Item", (), {"embedding": [0.1, 0.2]})()]},
            )()

    class FakeOpenAIClient:
        def __init__(self, *, api_key, base_url):
            captured["api_key"] = api_key
            captured["base_url"] = base_url
            self.embeddings = FakeEmbeddingsApi()

    class UnexpectedLangChainEmbeddings:
        def __init__(self, *args, **kwargs):
            raise AssertionError("langchain embedder should not be used for Google AI Studio")

    monkeypatch.setattr(client_module, "OpenAI", FakeOpenAIClient)
    monkeypatch.setattr(client_module, "OpenAIEmbeddings", UnexpectedLangChainEmbeddings)

    embedder = client_module.build_embedder(
        {
            "embedding": {
                "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
                "api_key": "google-secret",
                "model": "gemini-embedding-001",
            }
        }
    )

    vectors = embedder.embed_texts(["hello"])

    assert captured["base_url"] == "https://generativelanguage.googleapis.com/v1beta/openai/"
    assert captured["model"] == "gemini-embedding-001"
    assert captured["input"] == ["hello"]
    assert vectors == [[0.1, 0.2]]
