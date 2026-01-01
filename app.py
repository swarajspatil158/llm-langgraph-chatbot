"""Streamlit Chat Application - Main Entry Point."""
import asyncio
import uuid

import streamlit as st
from langchain_core.messages import AIMessage, SystemMessage

from src.prompts import get_system_prompt
from src.handlers import invoke_graph_stream
from src.ui import apply_custom_styles, render_chat_history, render_info_section


def init_session_state():
    """Initialize Streamlit session state variables."""
    if "conversation_id" not in st.session_state:
        st.session_state["conversation_id"] = str(uuid.uuid4())

    if "messages" not in st.session_state:
        system_msg = SystemMessage(content=get_system_prompt())
        st.session_state["messages"] = [
            system_msg,
            AIMessage(content="How can I help you?"),
        ]


def main():
    """Main application entry point."""
    st.title("Chat App")

    # Initialize session state
    init_session_state()

    # Apply custom styles
    apply_custom_styles()

    # Render info section
    render_info_section(["Single langgraph node"])

    # Create message view container
    msg_view_container = st.container()

    # Render chat history
    render_chat_history(st.session_state.messages, msg_view_container)

    # Handle user input
    if prompt := st.chat_input():
        from langchain_core.messages import HumanMessage

        st.session_state.messages.append(HumanMessage(content=prompt))

        with st.container():
            col1, col2 = st.columns([9, 1])
            with col1:
                st.chat_message("user").write(prompt)

        with st.chat_message("assistant"):
            spinner_placeholder = st.empty()
            spinner_placeholder.info("Processing...")

            placeholder = st.container()
            config = {"configurable": {"thread_id": st.session_state["conversation_id"]}}

            response = asyncio.run(
                invoke_graph_stream(st.session_state.messages, placeholder, config)
            )

            spinner_placeholder.empty()
            st.session_state.messages.append(AIMessage(content=response))


if __name__ == "__main__":
    main()
