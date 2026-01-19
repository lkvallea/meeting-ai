from __future__ import annotations

from pathlib import Path
from typing import Optional
import openai


def transcribe_media(file_path: str, language: str = "es") -> str:
    """
    Transcribe audio/video usando Whisper.
    Retorna texto plano.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"No existe el archivo: {file_path}")

    client = openai.OpenAI()

    with path.open("rb") as media:
        transcript = client.audio.transcriptions.create(
            model="whisper-1",
            file=media,
            language=language,
            response_format="text",
        )

    return transcript.strip()
