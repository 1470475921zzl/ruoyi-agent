from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


@dataclass(slots=True)
class SourceDocument:
    source_path: Path
    file_type: str
    title: str
    raw_text: str = ""
    updated_at: datetime | None = None
