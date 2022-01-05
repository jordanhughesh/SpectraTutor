"""Core helpers for Aurora Logbook."""

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import List

@dataclass
class SparkEntry:
    """Represents a quick idea or reflection."""
    title: str
    body: str
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.utcnow)


class SparkShelf:
    """Simple in-memory shelf to track sparks before exporting."""

    def __init__(self) -> None:
        self._entries: List[SparkEntry] = []

    def add_entry(self, entry: SparkEntry) -> None:
        """Add a spark to the shelf."""
        self._entries.append(entry)

    def list_titles(self) -> List[str]:
        """Return the titles of stored sparks."""
        return [entry.title for entry in self._entries]

    def export_snapshot(self, path: Path) -> Path:
        """Write a minimal snapshot file with entry summaries."""
        content = "\n".join(
            f"{entry.created_at.isoformat()} - {entry.title}"
            for entry in self._entries
        )
        path.write_text(content)
        return path
