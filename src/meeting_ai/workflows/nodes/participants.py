from typing import Dict, Any

from meeting_ai.domain.state import State
from meeting_ai.services.llm import get_llm
from meeting_ai.parsers.delimiters import parse_participants
from meeting_ai.parsers.validators import validate_participants
from meeting_ai.prompts import participants as participants_prompt


def extract_participants(state: State) -> Dict[str, Any]:
    """
    Nodo LangGraph: Extractor de participantes.

    Lee:
      - notes
      - source_type

    Escribe (parche al State):
      - participants
      - confidence["participants"]
      - warnings (si aplica)
    """

    llm = get_llm()

    prompt = participants_prompt.render(notes=state["notes"])

    response = llm.invoke(prompt)
    llm_output = response.content.strip()

    parsed_participants = parse_participants(llm_output)

    participants, warnings, confidence = validate_participants(parsed_participants)

    patch: Dict[str, Any] = {
        "participants": participants,
        "confidence": {
            **state.get("confidence", {}),
            "participants": confidence,
        },
    }

    if warnings:
        patch["warnings"] = state.get("warnings", []) + warnings

    return patch
