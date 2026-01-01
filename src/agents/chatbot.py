"""LangGraph chatbot agent definition."""
from langgraph.graph import START, StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

from src.models.state import GraphsState
from src.config.settings import get_llm


def agent(state: GraphsState):
    """Process messages through the LLM and return response."""
    messages = state["messages"]
    llm = get_llm()
    response = llm.invoke(messages)
    return response


def build_graph() -> StateGraph:
    """Build and return the LangGraph state graph."""
    graph = StateGraph(GraphsState)
    graph.add_node("agent", agent)
    graph.add_edge(START, "agent")
    graph.add_edge("agent", END)
    return graph


def create_runnable():
    """Create a compiled graph with memory checkpointer."""
    graph = build_graph()
    memory = MemorySaver()
    return graph.compile(checkpointer=memory)


# Compiled graph instance for use throughout the application
graph_runnable = create_runnable()


def draw_graph(output_path: str = "./graph.png"):
    """Draw the graph to a PNG file."""
    graph_obj = graph_runnable.get_graph()
    graph_obj.draw_png(output_file_path=output_path)


if __name__ == "__main__":
    draw_graph()
