from typing import Dict, Any

from meeting_ai.domain.state import State
from meeting_ai.services.llm import get_llm
from meeting_ai.parsers.validators import validate_summary
from meeting_ai.prompts import summary as summary_prompt


def create_summary(state: State) -> Dict[str, Any]:
    """
    Nodo LangGraph: Creador de resumen ejecutivo.

    Lee:
      - participants
      - topics
      - action_items
      - minutes

    Escribe (parche al State):
      - summary
      - confidence["summary"]
      - warnings (si aplica)
    """

    llm = get_llm()

    prompt = summary_prompt.render(
        participants=", ".join(state.get("participants", [])),
        topics="; ".join(state.get("topics", [])),
        action_items=" | ".join(state.get("action_items", [])),
        minutes=state.get("minutes", ""),
    )

    response = llm.invoke(prompt)
    llm_output = response.content.strip()

    summary, warnings, confidence = validate_summary(llm_output)

    patch: Dict[str, Any] = {
        "summary": summary,
        "confidence": {
            **state.get("confidence", {}),
            "summary": confidence,
        },
    }

    if warnings:
        patch["warnings"] = state.get("warnings", []) + warnings

    return patch
