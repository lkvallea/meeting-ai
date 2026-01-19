import os
from functools import lru_cache

from langchain_openai import ChatOpenAI


@lru_cache(maxsize=1)
def get_llm() -> ChatOpenAI:
    """
    LLM singleton (cacheado) para no recrearlo en cada nodo.
    Usa OPENAI_API_KEY desde variables de entorno.
    """
    
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("Falta OPENAI_API_KEY en el entorno. Define tu variable o usa un .env loader.")

    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    temperature = float(os.getenv("OPENAI_TEMPERATURE", "0.3"))

    return ChatOpenAI(
        model=model,
        temperature=temperature,
    )
