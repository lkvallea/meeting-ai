from typing import Dict, Any

from meeting_ai.domain.state import State
from meeting_ai.services.llm import get_llm
from meeting_ai.parsers.validators import validate_minutes
from meeting_ai.prompts import minutes as minutes_prompt


def generate_minutes(state: State) -> Dict[str, Any]:
    """
    Nodo LangGraph: Generador de minuta formal.

    Lee:
      - participants
      - topics
      - action_items
      - notes (solo como contexto)

    Escribe (parche al State):
      - minutes
      - confidence["minutes"]
      - warnings (si aplica)
    """

    llm = get_llm()

    # 1️⃣ Construir prompt con datos estructurados
    prompt = minutes_prompt.render(
        participants=", ".join(state.get("participants", [])),
        topics="; ".join(state.get("topics", [])),
        action_items=" | ".join(state.get("action_items", [])),
        notes=state.get("notes", ""),
    )

    # 2️⃣ Llamar al LLM
    response = llm.invoke(prompt)
    llm_output = response.content.strip()

    # 3️⃣ Validar minuta (largo, vacío)
    minutes, warnings, confidence = validate_minutes(llm_output)

    # 4️⃣ Construir parche del State
    patch: Dict[str, Any] = {
        "minutes": minutes,
        "confidence": {
            **state.get("confidence", {}),
            "minutes": confidence,
        },
    }

    if warnings:
        patch["warnings"] = state.get("warnings", []) + warnings

    return patch
