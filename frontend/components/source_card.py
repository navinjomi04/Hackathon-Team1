import streamlit as st

def render_source_cards(sources, confidence):
    """
    Renders compact inline source citations and a progress bar representing confidence.
    Designed to embed at the bottom of the AI chat bubbles.
    """
    if not sources:
        return
        
    # Take primary source
    primary_source = sources[0]
    file_name = primary_source.get("file", "Unknown Document")
    page_num = primary_source.get("page", "N/A")
    section = primary_source.get("section", "General")
    
    # Render citation + confidence progress bar
    st.markdown(
        f"""
        <div class="inline-citation">
            📌 Source: &nbsp;<strong>{file_name}</strong> &nbsp;·&nbsp; Page {page_num} &nbsp;({section})
        </div>
        <div class="confidence-container">
            <span style="font-weight: 600;">CONFIDENCE:</span>
            <div class="confidence-bar-track">
                <div class="confidence-bar-fill" style="width: {confidence}%;"></div>
            </div>
            <span>{confidence}%</span>
        </div>
        """,
        unsafe_allow_html=True
    )
