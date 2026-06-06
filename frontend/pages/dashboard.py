import streamlit as st
from frontend.components.chat_area import render_chat_area

def render_dashboard_page():
    """
    Renders the main Chat interface with a clean container.
    """
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    render_chat_area()
    st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    render_dashboard_page()
