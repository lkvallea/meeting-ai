from typing import TypedDict, List, Dict, Optional, Literal


class State(TypedDict):
    notes: str
    source_type: Literal["media", "text"]
    raw_transcript: Optional[str]
    participants: List[str]
    topics: List[str]
    action_items: List[str]
    minutes: str
    summary: str
    confidence: Dict[str, float]
    warnings: List[str]
