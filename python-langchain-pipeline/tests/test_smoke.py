from pathlib import Path


def test_load_settings_example():
    from app.main import load_settings

    settings_path = Path(__file__).resolve().parents[1] / "config" / "settings.example.yaml"

    settings = load_settings(settings_path)

    assert settings["knowledge_docs_dir"] == "../knowledge-docs"
    assert settings["embedding"]["model"] == "gemini-embedding-001"
    assert settings["embedding"]["base_url"] == "https://generativelanguage.googleapis.com/v1beta/openai/"
