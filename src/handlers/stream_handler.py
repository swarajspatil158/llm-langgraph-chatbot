"""Async stream handler for LangGraph events."""
from typing import Any
from src.agents.chatbot import graph_runnable


async def invoke_graph_stream(
    messages: list,
    placeholder: Any,
    config: dict,
) -> str:
    """
    Stream events from the graph and update the UI placeholder.

    Args:
        messages: List of chat messages to process.
        placeholder: Streamlit placeholder for displaying streaming output.
        config: Configuration dict with thread_id for conversation tracking.

    Returns:
        The complete response text after streaming.
    """
    st_input = {"messages": messages}
    container = placeholder
    token_placeholder = container.empty()
    final_text = ""

    async for event in graph_runnable.astream_events(
        st_input, version="v2", config=config
    ):
        kind = event["event"]

        if kind == "on_chat_model_stream":
            addition = event["data"]["chunk"].content
            final_text += addition
            if addition:
                token_placeholder.write(final_text, unsafe_allow_html=True)

    return final_text
