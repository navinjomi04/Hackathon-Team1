import streamlit as st
import time
from backend.api.service import ask_question, get_uploaded_documents, get_agent_inspector
from frontend.components.upload_panel import render_upload_panel

def render_chat_area():
    """
    Renders the premium conversational AI experience.
    """
    # 1. State Initializations
    if "messages" not in st.session_state:
        st.session_state["messages"] = []
    if "show_upload_tray" not in st.session_state:
        st.session_state["show_upload_tray"] = False
    if "attached_file_name" not in st.session_state:
        st.session_state["attached_file_name"] = None
    if "current_doc" not in st.session_state:
        st.session_state["current_doc"] = None

    # Sync docs from backend
    all_docs_raw = get_uploaded_documents()
    all_docs = [d['name'] for d in all_docs_raw]
    if all_docs and st.session_state["current_doc"] not in all_docs:
        st.session_state["current_doc"] = all_docs[0]

    # 2. Hero Section
    if not st.session_state["messages"]:
        st.markdown(
            """
            <div class="hero-container">
                <div style="font-size: 5rem; margin-bottom: 1rem; animation: pulse 3s infinite;">🎓</div>
                <h1 class="hero-title">UniAssist</h1>
                <p style="color: var(--text-secondary); font-size: 1.3rem;">AI-Powered University Intelligence Platform</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Suggestions
        cols = st.columns(3)
        prompts = ["What are the hostel timings?", "Explain fee structure", "Admission criteria"]
        for i, p in enumerate(prompts):
            with cols[i]:
                if st.button(p, key=f"p_{i}", use_container_width=True):
                    st.session_state["messages"].append({"role": "user", "content": p})
                    st.session_state["awaiting_response"] = True
                    st.rerun()

    # 3. Message Thread
    for msg in st.session_state["messages"]:
        if msg["role"] == "user":
            st.markdown(
                f"""
                <div style="display: flex; justify-content: flex-end; margin-bottom: 2rem;">
                    <div class="chat-bubble-user">{msg['content']}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            # AI Response
            ans_parts = msg['content'].split("---")
            main_ans = ans_parts[0].strip()
            
            inspector = msg.get("inspector", {})
            confidence = inspector.get("confidence", 94)
            source = st.session_state.get("current_doc", "Internal Knowledge")
            
            st.markdown(
                f"""
                <div style="display: flex; justify-content: flex-start; margin-bottom: 2rem; gap: 15px;">
                    <div class="chat-bubble-ai">
                        <div class="ai-header">
                            <span style="font-size: 1.2rem;">🎓</span> UniAssist Intelligence
                        </div>
                        <div style="color: white; line-height: 1.7;">{main_ans}</div>
                        <div class="ai-meta">
                            <span>🎯 Confidence: {confidence}%</span>
                            <span>📄 Source: {source}</span>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

    # 4. Handle Response Generation
    if st.session_state.get("awaiting_response", False):
        last_q = st.session_state["messages"][-1]["content"]
        
        # Skeleton / Indicator
        st.markdown(
            """
            <div style="display: flex; justify-content: flex-start; margin-bottom: 2rem;">
                <div class="chat-bubble-ai" style="width: 100px; display: flex; justify-content: center; gap: 5px;">
                    <div class="typing-dot" style="animation-delay: 0s"></div>
                    <div class="typing-dot" style="animation-delay: 0.2s"></div>
                    <div class="typing-dot" style="animation-delay: 0.4s"></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        try:
            res = ask_question(last_q, doc_name=st.session_state["current_doc"])
            insp = get_agent_inspector()
            st.session_state["messages"].append({
                "role": "assistant",
                "content": res,
                "inspector": insp
            })
        except Exception as e:
            st.error(f"System Error: {e}")
            
        st.session_state["awaiting_response"] = False
        st.rerun()

    # 5. Fixed Bottom Composer Area
    st.markdown("<div style='height: 180px;'></div>", unsafe_allow_html=True)
    
    # Outer Fixed Container
    # Note: Streamlit doesn't support fixed positioning naturally, 
    # but we can use st.container with a custom class.
    with st.container():
        st.markdown('<div class="fixed-composer">', unsafe_allow_html=True)
        
        # Attachment Tray
        if st.session_state["show_upload_tray"]:
            render_upload_panel()
            
        # Active attachment chip
        if st.session_state["attached_file_name"]:
            st.markdown(
                f"""
                <div class="doc-pill">
                    📄 {st.session_state['attached_file_name']} 
                    <span style="cursor: pointer; font-weight: 800; margin-left: 5px;" onclick="document.getElementById('clear_attachment_btn').click();">✕</span>
                </div>
                """,
                unsafe_allow_html=True
            )
            if st.button("✕", key="clear_attachment_btn", help="Clear file"):
                st.session_state["attached_file_name"] = None
                st.rerun()

        # Input Row
        c_at, c_in, c_sd = st.columns([0.8, 10, 1])
        with c_at:
            if st.button("📎", key="composer_attach", help="Attach document"):
                st.session_state["show_upload_tray"] = not st.session_state["show_upload_tray"]
                st.rerun()
        with c_in:
            user_input = st.text_input("Message UniAssist...", placeholder="Message UniAssist...", label_visibility="collapsed", key="chat_input_box")
        with c_sd:
            if st.button("➤", key="composer_send"):
                if user_input.strip():
                    st.session_state["messages"].append({"role": "user", "content": user_input})
                    st.session_state["awaiting_response"] = True
                    st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
