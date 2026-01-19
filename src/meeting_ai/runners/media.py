from __future__ import annotations

from typing import Optional

from meeting_ai.domain.state import State
from meeting_ai.services.transcription import transcribe_media
from meeting_ai.workflows.graph import build_graph
from meeting_ai.outputs.writer import write_outputs


def run_media(file_path: str, language: str = "es") -> State:
    """
    Corre el pipeline completo a partir de un archivo multimedia (video/audio).
    Retorna el State final.
    """
    transcript = transcribe_media(file_path, language=language)

    initial_state: State = {
        # Input
        "notes": transcript,  # texto de trabajo (por ahora igual al transcript)
        "source_type": "media",
        "raw_transcript": transcript,  # guardamos crudo para auditoría/debug
        # Extracted data
        "participants": [],
        "topics": [],
        "action_items": [],
        # Generated outputs
        "minutes": "",
        "summary": "",
        # Meta
        "confidence": {},
        "warnings": [],
    }

    graph = build_graph()
    result = graph.invoke(initial_state)
    write_outputs(result, out_dir="out", basename="video_demo")
    return result


def print_result(result: State) -> None:
    print("\n=== PARTICIPANTS ===")
    print(result.get("participants", []))

    print("\n=== TOPICS ===")
    print(result.get("topics", []))

    print("\n=== ACTION ITEMS ===")
    print(result.get("action_items", []))

    print("\n=== MINUTES ===")
    print(result.get("minutes", ""))

    print("\n=== SUMMARY ===")
    print(result.get("summary", ""))

    print("\n=== CONFIDENCE ===")
    print(result.get("confidence", {}))

    print("\n=== WARNINGS ===")
    for w in result.get("warnings", []):
        print(f"- {w}")
