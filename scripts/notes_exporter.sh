#!/usr/bin/env bash

# Quick helper to bundle the latest notes into a single snapshot.
set -euo pipefail

ARCHIVE_DIR="archive"
OUT_FILE="$ARCHIVE_DIR/notes_bundle.txt"

mkdir -p "$ARCHIVE_DIR"
cat logs/evenings.md docs/vision.md docs/notes.md 2>/dev/null || true
