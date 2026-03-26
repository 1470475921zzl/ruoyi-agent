from __future__ import annotations

from datetime import datetime
from pathlib import Path

from pypdf import PdfReader

from app.loader.models import SourceDocument


def load_document(file_path: str | Path, docs_root: str | Path) -> SourceDocument:
    path = Path(file_path)
    root = Path(docs_root)
    file_type = path.suffix.lower().lstrip(".")

    if file_type in {"md", "txt"}:
        raw_text = path.read_text(encoding="utf-8")
    elif file_type == "pdf":
        reader = PdfReader(str(path))
        raw_text = "\n".join(page.extract_text() or "" for page in reader.pages).strip()
    else:
        raise ValueError(f"Unsupported file type: {path.suffix}")

    return SourceDocument(
        source_path=path.resolve().relative_to(root.resolve()),
        file_type=file_type,
        title=path.stem,
        raw_text=raw_text,
        updated_at=datetime.fromtimestamp(path.stat().st_mtime),
    )
