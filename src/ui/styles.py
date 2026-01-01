"""Custom CSS styles for the Streamlit UI."""
import streamlit as st

BUTTON_STYLES = """
<style>
.stButton>button {
    background-color: rgba(0, 123, 255, 0.0);
    position: relative;
    padding: 0px 0px;
    min-width: 33px;
    min-height: 31px;
    left: -40px;
    opacity: 0;
}
.stButton>button:hover {
    opacity: 1;
}
</style>
"""


def apply_custom_styles():
    """Apply custom CSS styles to the Streamlit app."""
    st.markdown(BUTTON_STYLES, unsafe_allow_html=True)
