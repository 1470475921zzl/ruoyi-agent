from pathlib import Path


def test_discover_supported_files_only(tmp_path: Path):
    from app.loader.discovery import discover_knowledge_files

    docs_root = tmp_path / "knowledge-docs"
    docs_root.mkdir()
    (docs_root / "guide.md").write_text("# guide", encoding="utf-8")
    (docs_root / "faq.txt").write_text("faq", encoding="utf-8")
    (docs_root / "manual.pdf").write_text("fake pdf", encoding="utf-8")
    (docs_root / "ignore.docx").write_text("skip", encoding="utf-8")

    discovered = discover_knowledge_files(docs_root)

    assert [item.source_path.as_posix() for item in discovered] == [
        "faq.txt",
        "guide.md",
        "manual.pdf",
    ]
    assert [item.file_type for item in discovered] == ["txt", "md", "pdf"]
