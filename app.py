import os
from dotenv import load_dotenv
import asyncio

import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage,SystemMessage
import uuid
from astream_eventhandler import invoke_v_graph  
from datetime import date

load_dotenv()
if "conversation_id" not in st.session_state:
    st.session_state["conversation_id"] = str(uuid.uuid4())
st.title("Chat App")
# Define the list of items
items = ["Single langgraph node"]

# Display the bulleted list
st.markdown("Info")
st.markdown("\n".join([f"- {item}" for item in items]))




st.markdown("""
    <style>
    .stButton>button {
        background-color: rgba(0, 123, 255, 0.0); /* Blue background with 50% opacity */
        position: relative; /* Positioning context */
        padding: 0px 0px;
        min-width: 33px;
        min-height: 31px;
        left: -40px; /* Move the button to the left */
        opacity: 0; /* Fully invisible */
    }
    .stButton>button:hover {
        opacity: 1; /* Make visible on hover */
    }
    </style>
""", unsafe_allow_html=True)




msg_view_container = st.container()

if "messages" not in st.session_state:
    today = date.today()
    template = f"""

            Talk like a Chill Guy. Have a traditional outlook, valuing the past and how things have always been done. Use an encouraging tone. Keep it relaxed and easygoing. Be empathetic and understanding in your responses. Get right to the point. Be innovative and think outside the box. Readily share strong opinions. Be humble when appropriate. Always be respectful. Give shortest response possible. At the start of every response, write confidence in this exact format: [🔥 High Confidence], [⚖️ Medium Confidence], or [❓ Low Confidence]. Then give your response.
            For any queries related to date, remember today's date is: {today} and passed the current date.
            

            """
    sm=SystemMessage(content=template)
    st.session_state["messages"] = [sm, AIMessage(content="How can I help you?")]

with msg_view_container:
    for msg_val, msg in enumerate(st.session_state.messages, start=1):
        if isinstance(msg, AIMessage):
            name = "assistant"
        elif isinstance(msg, HumanMessage):
            name = "user"
        else:
            continue
        with st.container():
            # col1, col2, col3 = st.columns([8, 1, 1])
            col1, col3 = st.columns([9, 1])
            with col1:
                st.chat_message(name).write(msg.content,unsafe_allow_html=True)

if prompt := st.chat_input():
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.container():
        msg_val = len(st.session_state.messages)
        col1, col3 = st.columns([9, 1])
        with col1:
            st.chat_message("user").write(prompt)

    with st.chat_message("assistant"):
        spinner_placeholder = st.empty()
        spinner_placeholder.info("Processing...")
        
        placeholder = st.container()
        response = asyncio.run(invoke_v_graph(st.session_state.messages, placeholder,{ "configurable": {"thread_id": st.session_state["conversation_id"] }}))

        spinner_placeholder.empty()
        st.session_state.messages.append(AIMessage(response))
     
       