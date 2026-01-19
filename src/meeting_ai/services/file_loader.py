from __future__ import annotations

from pathlib import Path


def read_text_file(file_path: str) -> str:
    """
    Lee .txt/.md en utf-8 (con fallback a latin-1).
    Retorna string limpio.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    try:
        return path.read_text(encoding="utf-8").strip()
    except UnicodeDecodeError:
        return path.read_text(encoding="latin-1").strip()
