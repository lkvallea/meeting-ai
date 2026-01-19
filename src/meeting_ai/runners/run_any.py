from __future__ import annotations

from pathlib import Path

from meeting_ai.domain.state import State
from meeting_ai.services.file_loader import read_text_file
from meeting_ai.services.transcription import transcribe_media
from meeting_ai.workflows.graph import build_graph
from meeting_ai.outputs.writer import write_outputs
from meeting_ai.outputs.progress import Progress


MEDIA_EXT = {".mp4", ".mov", ".mp3", ".wav", ".m4a", ".webm", ".mkv"}
TEXT_EXT = {".txt", ".md"}


def run_any(file_path: str, out_dir: str = "out") -> State:
    """
    Procesa un archivo de entrada (media o texto),
    ejecuta el pipeline de IA y guarda los outputs.
    """

    progress = Progress()
    # Pasos aproximados:
    # 1 detect input
    # 2 load/transcribe
    # 3 run pipeline
    # 4 write outputs
    progress.start(total_steps=4)

    path = Path(file_path)
    ext = path.suffix.lower()

    progress.step("Detecting input type")

    if ext in TEXT_EXT:
        progress.step("Reading text file")
        notes = read_text_file(file_path)

        initial: State = {
            "notes": notes,
            "source_type": "text",
            "raw_transcript": None,
            "participants": [],
            "topics": [],
            "action_items": [],
            "minutes": "",
            "summary": "",
            "confidence": {},
            "warnings": [],
        }
        basename = path.stem

    elif ext in MEDIA_EXT:
        progress.step("Transcribing media (this may take a while)")
        transcript = transcribe_media(file_path, language="es")

        initial: State = {
            "notes": transcript,
            "source_type": "media",
            "raw_transcript": transcript,
            "participants": [],
            "topics": [],
            "action_items": [],
            "minutes": "",
            "summary": "",
            "confidence": {},
            "warnings": [],
        }
        basename = path.stem

    else:
        progress.done()
        raise ValueError(f"Unsupported file type: {ext}")

    progress.step("Running AI pipeline")
    graph = build_graph()
    result = graph.invoke(initial)

    progress.step("Writing outputs")
    write_outputs(result, out_dir=out_dir, basename=basename)

    progress.done()
    return result
