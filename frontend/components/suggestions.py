import streamlit as st

def render_suggestions(suggestions_list):
    """
    Renders starter query chips using custom styled button wrappers.
    Clicking any suggestion triggers state pre-fill and forces a rerun.
    """
    if not suggestions_list:
        return
        
    # CSS wrapper for styling native streamlit buttons inside this component
    st.markdown(
        """
        <style>
        .starter-chip-container div[data-testid="stButton"] button {
            background-color: #FFFFFF !important;
            color: #0A1931 !important;
            border: 1.5px solid #0A1931 !important;
            border-radius: 20px !important;
            padding: 6px 16px !important;
            font-size: 0.85rem !important;
            font-weight: 500 !important;
            transition: all 0.2s ease !important;
            white-space: normal !important;
            height: auto !important;
            min-height: 38px !important;
        }
        .starter-chip-container div[data-testid="stButton"] button:hover {
            background-color: #C9A84C !important;
            color: #0A1931 !important;
            border-color: #C9A84C !important;
            box-shadow: 0 4px 6px rgba(201, 168, 76, 0.15) !important;
            transform: translateY(-1px) !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    
    st.markdown("<div class='starter-chip-container'>", unsafe_allow_html=True)
    
    # We display these as a list of chips in columns
    cols = st.columns(len(suggestions_list))
    for idx, question in enumerate(suggestions_list):
        with cols[idx]:
            if st.button(f"✨ {question}", key=f"starter_sug_{idx}", use_container_width=True):
                st.session_state["suggestion_clicked"] = question
                st.rerun()
                
    st.markdown("</div>", unsafe_allow_html=True)
