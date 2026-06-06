import streamlit as st
import os
from backend.api.service import get_uploaded_documents

def render_sidebar():
    """
    Minimalist Premium Sidebar.
    """
    with st.sidebar:
        st.markdown(
            """
            <div style="text-align: center; padding: 2rem 0;">
                <div style="font-size: 3rem; margin-bottom: 10px;">🎓</div>
                <h2 style="font-family: var(--font-heading); font-weight: 800; color: white; letter-spacing: -0.02em;">UniAssist</h2>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        st.divider()

        # NAVIGATION
        pages = [
            {"id": "Chat", "label": "💬 Chat"},
            {"id": "Documents", "label": "📁 Knowledge"},
            {"id": "Memory", "label": "🕐 Activity"},
            {"id": "Analytics", "label": "📊 Insights"}
        ]
        
        if "navigation_tab" not in st.session_state:
            st.session_state["navigation_tab"] = "Chat"
            
        for p in pages:
            is_active = (st.session_state["navigation_tab"] == p["id"])
            if is_active:
                st.markdown(
                    f"""
                    <div style="background: linear-gradient(90deg, var(--accent-glow), transparent); border-left: 3px solid var(--accent-gold); padding: 12px 16px; margin: 5px 0; font-weight: 700; color: white;">
                        {p['label']}
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            else:
                if st.button(p["label"], key=f"nav_btn_{p['id']}", use_container_width=True):
                    st.session_state["navigation_tab"] = p["id"]
                    st.rerun()

        # RECENT DOCS
        st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
        st.markdown("<p style='font-size: 0.7rem; font-weight: 800; color: var(--text-secondary); text-transform: uppercase; letter-spacing: 0.1em; padding-left: 1rem;'>Recent Context</p>", unsafe_allow_html=True)
        
        try:
            docs = get_uploaded_documents()
            for d in docs[-3:]:
                st.markdown(
                    f"""
                    <div style="padding: 8px 16px; font-size: 0.8rem; color: var(--text-secondary); display: flex; align-items: center; gap: 10px;">
                        <div style="width: 6px; height: 6px; background: var(--accent-gold); border-radius: 50%;"></div>
                        <div style="white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">{d['name']}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
        except:
            pass

        # VERSION / STATUS
        st.markdown(
            """
            <div style="position: absolute; bottom: 2rem; left: 1rem; right: 1rem; background: var(--glass-bg); padding: 15px; border-radius: 12px; border: 1px solid var(--glass-border);">
                <div style="display: flex; align-items: center; gap: 8px;">
                    <div style="width: 8px; height: 8px; background: var(--success); border-radius: 50%; box-shadow: 0 0 10px var(--success);"></div>
                    <span style="font-size: 0.75rem; font-weight: 600;">System Optimized</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
