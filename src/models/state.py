"""State definitions for LangGraph."""
from typing import Annotated, TypedDict
from langgraph.graph.message import AnyMessage, add_messages


class GraphsState(TypedDict):
    """State schema for the chatbot graph."""

    messages: Annotated[list[AnyMessage], add_messages]
