from __future__ import annotations
from typing import List


def parse_delimited_list(text: str, delimiter: str) -> List[str]:
    """
    Convierte un string delimitado en una lista limpia.
    - Recorta espacios
    - Elimina vacíos
    - Elimina duplicados manteniendo orden
    - No hace 'validación semántica' (eso va en validators.py)
    """

    if not text:
        return []

    parts = [p.strip() for p in text.split(delimiter)]
    parts = [p for p in parts if p]

    seen = set()
    cleaned: List[str] = []
    for p in parts:
        if p not in seen:
            seen.add(p)
            cleaned.append(p)

    return cleaned

def parse_participants(llm_output: str) -> List[str]:
    out = (llm_output or "").strip()
    if not out:
        return []
    
    if out.lower() == "sin identificar":
        return ["Sin identificar"]
    return parse_delimited_list(out, ",")


def parse_topics(llm_output: str) -> List[str]:
    out = (llm_output or "").strip()
    if not out:
        return []
    return parse_delimited_list(out, ";")


def parse_action_items(llm_output: str) -> List[str]:
    out = (llm_output or "").strip()
    if not out:
        return []
    
    if out.lower() == "sin acciones":
        return []
    return parse_delimited_list(out, "|")