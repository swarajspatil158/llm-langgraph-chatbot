"""Reusable UI components for the Streamlit app."""
import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage


def render_chat_history(messages: list, container):
    """
    Render chat history in the given container.

    Args:
        messages: List of chat messages (AIMessage, HumanMessage, etc.).
        container: Streamlit container to render messages in.
    """
    with container:
        for msg in messages:
            if isinstance(msg, AIMessage):
                role = "assistant"
            elif isinstance(msg, HumanMessage):
                role = "user"
            else:
                continue

            with st.container():
                col1, col2 = st.columns([9, 1])
                with col1:
                    st.chat_message(role).write(msg.content, unsafe_allow_html=True)


def render_chat_input(messages: list, container):
    """
    Render user input and return the prompt if provided.

    Args:
        messages: List of chat messages to append new message to.
        container: Streamlit container for displaying the user message.

    Returns:
        The user's input prompt, or None if no input.
    """
    prompt = st.chat_input()

    if prompt:
        messages.append(HumanMessage(content=prompt))
        with container:
            col1, col2 = st.columns([9, 1])
            with col1:
                st.chat_message("user").write(prompt)

    return prompt


def render_info_section(items: list):
    """
    Render an info section with a bulleted list.

    Args:
        items: List of items to display as bullet points.
    """
    st.markdown("Info")
    st.markdown("\n".join([f"- {item}" for item in items]))
