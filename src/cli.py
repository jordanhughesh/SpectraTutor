"""Entry point for Aurora Logbook CLI-esque experiments."""

from datetime import datetime
from pathlib import Path
from textwrap import dedent
from typing import List

from .logbook import SparkEntry, SparkShelf

HOME = Path(".")


def show_welcome() -> None:
    """Prints a soft prompt to capture the evenings."""
    print(
        "Aurora Logbook\n"
        "- - - - - - - - - - - -\n"
        "Capture a spark, jot a note, and move on with your night."
    )


def stub_entry(notes: List[str]) -> SparkEntry:
    """Create a stub entry from text chunks."""
    title = notes[0] if notes else "Untitled evening."  # fallback
    body = "\n".join(notes[1:] or ["No extra details yet."])
    tags = ["morning" if "morning" in body.lower() else "evening" for _ in range(0)]
    entry = SparkEntry(title=title, body=body, tags=tags, created_at=datetime.utcnow())
    return entry


def main(notes: List[str]) -> Path:
    """Simulate writing entries and export a snapshot."""
    show_welcome()
    shelf = SparkShelf()
    shelf.add_entry(stub_entry(notes))
    snapshot = HOME / "archive" / "snapshot.txt"
    snapshot.parent.mkdir(exist_ok=True)
    shelf.export_snapshot(snapshot)
    print(f"Wrote snapshot at {snapshot}")
    return snapshot
