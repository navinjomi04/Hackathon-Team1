import streamlit as st
import sys
import os

# Ensure the root of the project is in python path to resolve 'backend' imports easily
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Set Streamlit Page Configuration
st.set_page_config(
    page_title="UniAssist — University Administration AI",
    page_icon="🎓",
    layout="wide"
)

# Read and inject custom CSS stylesheet globally
css_path = os.path.join(os.path.dirname(__file__), "styles", "custom.css")
if os.path.exists(css_path):
    with open(css_path, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Import sidebar components and routing modules
from frontend.components.sidebar import render_sidebar
from frontend.pages.dashboard import render_dashboard_page
from frontend.pages.documents import render_documents_page
from frontend.pages.memory import render_memory_page
from frontend.pages.analytics import render_analytics_page

# Render global sidebar (updates page selection inside session state)
render_sidebar()

# Page Routing Mechanism based on Sidebar Navigation clicks
active_tab = st.session_state.get("navigation_tab", "Chat")

if active_tab == "Chat":
    render_dashboard_page()
elif active_tab == "Documents":
    render_documents_page()
elif active_tab == "Memory":
    render_memory_page()
elif active_tab == "Analytics":
    render_analytics_page()
