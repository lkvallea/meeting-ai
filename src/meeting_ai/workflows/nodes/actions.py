from typing import Dict, Any

from meeting_ai.domain.state import State
from meeting_ai.services.llm import get_llm
from meeting_ai.parsers.delimiters import parse_action_items
from meeting_ai.parsers.validators import validate_action_items
from meeting_ai.prompts import actions as actions_prompt


def extract_actions(state: State) -> Dict[str, Any]:
    """
    Nodo LangGraph: Extractor de acciones.

    Lee:
      - notes
      - participants
      - topics

    Escribe (parche al State):
      - action_items
      - confidence["actions"]
      - warnings (si aplica)
    """

    llm = get_llm()

    prompt = actions_prompt.render(notes=state["notes"])

    response = llm.invoke(prompt)
    llm_output = response.content.strip()

    parsed_actions = parse_action_items(llm_output)

    action_items, warnings, confidence = validate_action_items(
        parsed_actions,
        notes=state["notes"],
    )

    patch: Dict[str, Any] = {
        "action_items": action_items,
        "confidence": {
            **state.get("confidence", {}),
            "actions": confidence,
        },
    }

    if warnings:
        patch["warnings"] = state.get("warnings", []) + warnings

    return patch
