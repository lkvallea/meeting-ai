from langgraph.graph import StateGraph, START, END

from meeting_ai.domain.state import State
from meeting_ai.workflows.nodes.participants import extract_participants
from meeting_ai.workflows.nodes.topics import identify_topics
from meeting_ai.workflows.nodes.actions import extract_actions
from meeting_ai.workflows.nodes.minutes import generate_minutes
from meeting_ai.workflows.nodes.summary import create_summary


def build_graph():
    """
    Crea y compila el grafo de procesamiento de reuniones.
    Retorna el graph compilado listo para invocar.
    """
    graph = StateGraph(State)

    # Registrar nodos
    graph.add_node("extract_participants", extract_participants)
    graph.add_node("identify_topics", identify_topics)
    graph.add_node("extract_actions", extract_actions)
    graph.add_node("generate_minutes", generate_minutes)
    graph.add_node("create_summary", create_summary)

    # Conectar flujo
    graph.add_edge(START, "extract_participants")
    graph.add_edge("extract_participants", "identify_topics")
    graph.add_edge("identify_topics", "extract_actions")
    graph.add_edge("extract_actions", "generate_minutes")
    graph.add_edge("generate_minutes", "create_summary")
    graph.add_edge("create_summary", END)

    return graph.compile()
