from __future__ import annotations

from typing import List, Tuple


def word_count(text: str) -> int:

    if not text:
        return 0
    return len([w for w in text.strip().split() if w])


def validate_participants(
    participants: List[str],
) -> Tuple[List[str], List[str], float]:
    """
    Retorna: (participants_normalized, warnings, confidence_suggestion)
    """
    warnings: List[str] = []

    if not participants:

        return (
            ["Sin identificar"],
            ["No se identificaron participantes claros en el texto."],
            0.15,
        )

    normalized = [p.strip() for p in participants if p and p.strip()]
    if not normalized:
        return (
            ["Sin identificar"],
            ["No se identificaron participantes claros en el texto."],
            0.15,
        )

    seen = set()
    deduped: List[str] = []
    for p in normalized:
        key = p.lower()
        if key not in seen:
            seen.add(key)
            deduped.append(p)

    if len(deduped) == 1 and deduped[0].lower() == "sin identificar":
        warnings.append("Participantes no identificados (ni nombres ni roles).")
        return ["Sin identificar"], warnings, 0.15

    generic = {"equipo", "participantes no especificados", "asistentes", "todos"}
    if all(p.lower() in generic for p in deduped):
        warnings.append(
            "Participantes mencionados de forma ambigua; se usó un genérico."
        )
        return deduped, warnings, 0.35

    return deduped, warnings, 0.75


def validate_topics(topics: List[str]) -> Tuple[List[str], List[str], float]:
    """
    Enforce 3–5 ideal.
    Retorna: (topics_normalized, warnings, confidence_suggestion)
    """
    warnings: List[str] = []
    normalized = [t.strip() for t in topics if t and t.strip()]

    seen = set()
    deduped: List[str] = []
    for t in normalized:
        key = t.lower()
        if key not in seen:
            seen.add(key)
            deduped.append(t)

    if not deduped:
        warnings.append("No se detectaron temas claros en el texto.")
        return [], warnings, 0.25

    if len(deduped) < 3:
        warnings.append(
            "Se detectaron menos de 3 temas; el input puede ser incompleto o ambiguo."
        )
        return deduped, warnings, 0.45

    if len(deduped) > 5:
        warnings.append(
            "Se detectaron más de 5 temas; se recortó a los 5 más relevantes."
        )
        deduped = deduped[:5]

    return deduped, warnings, 0.75


def has_action_signals(notes: str) -> bool:
    """
    Heurística simple para saber si el texto sugiere compromisos.
    (No es NLP perfecto; es suficiente para gates básicos.)
    """
    if not notes:
        return False
    s = notes.lower()
    triggers = [
        "quedamos",
        "acord",
        "comprom",
        "pendiente",
        "tarea",
        "to-do",
        "por hacer",
        "vamos a",
        "se hará",
        "se hara",
        "se hará",
        "se enviará",
        "enviar",
        "revisar",
        "actualizar",
        "entregar",
        "implementar",
        "resolver",
        "responsable",
        "owner",
        "asign",
        "follow up",
        "seguimiento",
    ]
    return any(t in s for t in triggers)


def validate_action_items(
    action_items: List[str], notes: str
) -> Tuple[List[str], List[str], float]:
    """
    Retorna: (action_items_normalized, warnings, confidence_suggestion)
    """
    warnings: List[str] = []
    normalized = [a.strip() for a in action_items if a and a.strip()]

    seen = set()
    deduped: List[str] = []
    for a in normalized:
        key = a.lower()
        if key not in seen:
            seen.add(key)
            deduped.append(a)

    if not deduped:
        if has_action_signals(notes):
            warnings.append(
                "El texto sugiere compromisos, pero no se extrajeron acciones claras."
            )
            return [], warnings, 0.35

        return [], warnings, 0.65

    por_definir_count = sum(
        1 for a in deduped if "responsable: por definir" in a.lower()
    )
    if por_definir_count == len(deduped):
        warnings.append(
            "Se detectaron acciones, pero sin responsables claros (Responsable: Por definir)."
        )
        return deduped, warnings, 0.55

    if por_definir_count > 0:
        warnings.append(
            "Algunas acciones no tienen responsable claro (Responsable: Por definir)."
        )
        return deduped, warnings, 0.65

    return deduped, warnings, 0.75


def validate_minutes(
    minutes: str, max_words: int = 150
) -> Tuple[str, List[str], float]:
    """
    Valida largo; NO reescribe.
    Retorna: (minutes, warnings, confidence_suggestion)
    """
    warnings: List[str] = []
    text = (minutes or "").strip()

    if not text:
        warnings.append("La minuta quedó vacía.")
        return "", warnings, 0.25

    wc = word_count(text)
    if wc > max_words:
        warnings.append(
            f"La minuta excede {max_words} palabras ({wc}). Requiere recorte."
        )
        return text, warnings, 0.45

    return text, warnings, 0.8


def validate_summary(summary: str, max_words: int = 30) -> Tuple[str, List[str], float]:
    """
    Valida largo; NO reescribe.
    Retorna: (summary, warnings, confidence_suggestion)
    """
    warnings: List[str] = []
    text = (summary or "").strip()

    if not text:
        warnings.append("El resumen quedó vacío.")
        return "", warnings, 0.25

    wc = word_count(text)
    if wc > max_words:
        warnings.append(
            f"El resumen excede {max_words} palabras ({wc}). Requiere recorte."
        )
        return text, warnings, 0.45

    return text, warnings, 0.85
