from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class PromptFile:
    filename: str

    def _read(self) -> str:
        base_dir = Path(__file__).resolve().parent
        path = base_dir / self.filename
        return path.read_text(encoding="utf-8")

    def render(self, **kwargs: Any) -> str:
        """
        Render ultra simple con str.format.
        Tus prompts usan {{notes}} etc; str.format usa {notes}.
        Entonces aquí convertimos {{x}} -> {x} para que funcione.
        """
        raw = self._read()
        # convertir placeholders tipo {{notes}} a {notes}
        template = raw.replace("{{", "{").replace("}}", "}")
        return template.format(**kwargs)
