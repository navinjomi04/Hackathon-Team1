import streamlit as st

def render_memory_timeline(timeline_events):
    """
    Renders a scrolling vertical timeline of university context events.
    Displays action nodes, timestamps, and target badges in HTML format.
    """
    if not timeline_events:
        st.info("No memory timeline entries recorded yet.")
        return

    st.markdown("<h3 style='font-size: 1.1rem; color: #0A1931; font-weight: 700; margin-bottom: 12px;'>🕒 Session Interaction History</h3>", unsafe_allow_html=True)

    # Wrap the timeline HTML elements inside a scroll container
    html_content = """
    <div class="timeline-scroll-container">
        <div class="timeline-track">
    """
    
    # Render from newest to oldest for better tracking
    for event in reversed(timeline_events):
        timestamp = event.get("time", "00:00")
        action = event.get("action", "Event")
        
        html_content += f"""
        <div class="timeline-node">
            <div class="timeline-node-time">{timestamp}</div>
            <div class="timeline-node-action">{action}</div>
        """
        
        if action == "Uploaded":
            doc_name = event.get("document", "Unknown Document")
            html_content += f"""
            <div class="timeline-node-desc">Ingested file into database index.</div>
            <span class="timeline-node-badge">📄 {doc_name}</span>
            """
        elif action == "Asked":
            query_text = event.get("query", "No query provided")
            html_content += f"""
            <div class="timeline-node-desc">Queried: "<em>{query_text}</em>"</div>
            <span class="timeline-node-badge" style="background-color: #FEF3C7; color: #92400E;">💬 Query</span>
            """
            
        html_content += "</div>"
        
    html_content += """
        </div>
    </div>
    """
    
    st.markdown(html_content, unsafe_allow_html=True)
