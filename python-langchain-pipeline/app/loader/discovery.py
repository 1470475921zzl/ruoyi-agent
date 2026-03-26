from __future__ import annotations

from pathlib import Path

from app.loader.models import SourceDocument

SUPPORTED_EXTENSIONS = {".md", ".txt", ".pdf"}


def discover_knowledge_files(docs_root: str | Path) -> list[SourceDocument]:
    root = Path(docs_root)
    discovered: list[SourceDocument] = []

    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue
        discovered.append(
            SourceDocument(
                source_path=path.relative_to(root),
                file_type=path.suffix.lower().lstrip("."),
                title=path.stem,
            )
        )

    return discovered
