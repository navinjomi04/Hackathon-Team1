import streamlit as st
from backend.api.service import get_uploaded_documents

def render_documents_page():
    """
    Notion-style Knowledge Gallery.
    """
    st.markdown(
        """
        <div style="margin-bottom: 40px;">
            <h1 style="font-family: var(--font-heading); font-size: 3rem; font-weight: 800; margin-bottom: 8px;">Knowledge Base</h1>
            <p style="color: var(--text-secondary); font-size: 1.1rem;">Manage institutional memory and administrative documentation.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    docs = get_uploaded_documents()

    # Search Bar (Glass)
    search_q = st.text_input("Search knowledge...", placeholder="Find policies, schedules, tables...", label_visibility="collapsed")
    
    st.markdown("<div style='height: 30px;'></div>", unsafe_allow_html=True)

    if not docs:
        st.markdown(
            """
            <div class="uni-card" style="text-align: center; padding: 60px;">
                <div style="font-size: 4rem; margin-bottom: 20px; opacity: 0.5;">📂</div>
                <h3 style="color: var(--text-primary);">No documents found</h3>
                <p style="color: var(--text-secondary);">Upload PDFs or TXT files in the Chat area to begin building your knowledge base.</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        # Gallery Grid
        cols = st.columns(3)
        for i, doc in enumerate(docs):
            with cols[i % 3]:
                st.markdown(
                    f"""
                    <div class="uni-card" style="height: 100%; display: flex; flex-direction: column; justify-content: space-between;">
                        <div>
                            <div style="font-size: 2rem; margin-bottom: 16px;">📄</div>
                            <h4 style="margin: 0; color: white; font-weight: 700; font-size: 1.1rem; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">{doc['name']}</h4>
                            <div style="font-size: 0.75rem; color: var(--accent-gold); font-weight: 800; text-transform: uppercase; margin: 8px 0;">{doc.get('chunks', 0)} Chunks Indexed</div>
                            <p style="font-size: 0.85rem; color: var(--text-secondary); line-height: 1.5; margin-top: 12px;">
                                {doc.get('summary', 'Analyzing document context...')[:120]}...
                            </p>
                        </div>
                        <div style="margin-top: 20px; padding-top: 16px; border-top: 1px solid var(--glass-border); display: flex; justify-content: space-between; align-items: center;">
                            <span style="font-size: 0.7rem; color: var(--text-secondary);">Just now</span>
                            <div style="display: flex; gap: 8px;">
                                <div style="color: var(--accent-gold); cursor: pointer; font-size: 0.8rem; font-weight: 700;">OPEN</div>
                                <div style="color: #EF4444; cursor: pointer; font-size: 0.8rem; font-weight: 700;">DELETE</div>
                            </div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                if st.button("Query Document", key=f"query_{doc['name']}", use_container_width=True):
                    st.session_state["current_doc"] = doc['name']
                    st.session_state["navigation_tab"] = "Chat"
                    st.rerun()

if __name__ == "__main__":
    render_documents_page()
