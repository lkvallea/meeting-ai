from typing import Dict, Any

from meeting_ai.domain.state import State
from meeting_ai.services.llm import get_llm
from meeting_ai.parsers.delimiters import parse_topics
from meeting_ai.parsers.validators import validate_topics
from meeting_ai.prompts import topics as topics_prompt


def identify_topics(state: State) -> Dict[str, Any]:
    """
    Nodo LangGraph: Analizador de temas.

    Lee:
      - notes
      - participants (opcional, solo contexto)

    Escribe (parche al State):
      - topics
      - confidence["topics"]
      - warnings (si aplica)
    """

    llm = get_llm()

    prompt = topics_prompt.render(notes=state["notes"])

    response = llm.invoke(prompt)
    llm_output = response.content.strip()

    parsed_topics = parse_topics(llm_output)

    topics, warnings, confidence = validate_topics(parsed_topics)

    patch: Dict[str, Any] = {
        "topics": topics,
        "confidence": {
            **state.get("confidence", {}),
            "topics": confidence,
        },
    }

    if warnings:
        patch["warnings"] = state.get("warnings", []) + warnings

    return patch
