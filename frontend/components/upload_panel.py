import streamlit as st
import io
from backend.api.service import upload_document

def render_upload_panel():
    """
    Elegant inline upload tray within composer.
    """
    st.markdown(
        """
        <div style="padding: 1.5rem; background: rgba(255,255,255,0.02); border-radius: 15px; border: 1px dashed var(--glass-border); margin-bottom: 10px;">
            <div style="font-size: 0.8rem; font-weight: 800; color: var(--accent-gold); text-transform: uppercase; margin-bottom: 10px;">Knowledge Sync</div>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    up_file = st.file_uploader(
        "Upload Source",
        type=["pdf", "docx", "txt"],
        label_visibility="collapsed",
        key="inline_uploader"
    )
    
    if up_file:
        file_io = io.BytesIO(up_file.read())
        file_io.name = up_file.name
        
        try:
            with st.spinner("Syncing intelligence..."):
                upload_document(file_io)
                st.session_state["attached_file_name"] = up_file.name
                st.session_state["current_doc"] = up_file.name
                st.session_state["show_upload_tray"] = False
                st.toast(f"Intelligence synced: {up_file.name}")
                st.rerun()
        except Exception as e:
            st.error(f"Sync failed: {e}")
