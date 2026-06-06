import streamlit as st

def render_agent_inspector(inspector_data):
    """
    Renders diagnostic agent data inside a collapsible panel.
    Displays metrics like intent classification, chunks, memory usage,
    and a visual flowchart of reasoning steps.
    """
    if not inspector_data:
        return

    # Render a collapsible panel (expanded by default)
    with st.expander("🔍 Agent Inferences & Reasoning Logs", expanded=True):
        
        # Display main metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(
                f"""
                <div style="text-align: center;">
                    <div style="font-size: 0.8rem; color: #718096; font-weight: bold; text-transform: uppercase;">Classified Intent</div>
                    <div style="font-size: 0.95rem; font-weight: 700; color: #0A1931; margin-top: 4px;">{inspector_data.get('intent', 'Query')}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
            
        with col2:
            dept = inspector_data.get('department', 'General')
            st.markdown(
                f"""
                <div style="text-align: center;">
                    <div style="font-size: 0.8rem; color: #718096; font-weight: bold; text-transform: uppercase;">Department Tag</div>
                    <span class="badge" style="background-color: #E2E8F0; color: #0A1931; margin-top: 6px; font-weight: 700;">{dept}</span>
                </div>
                """,
                unsafe_allow_html=True
            )
            
        with col3:
            memory = "Yes" if inspector_data.get('memory_used', True) else "No"
            st.markdown(
                f"""
                <div style="text-align: center;">
                    <div style="font-size: 0.8rem; color: #718096; font-weight: bold; text-transform: uppercase;">Memory Active</div>
                    <div style="font-size: 0.95rem; font-weight: 700; color: #10B981; margin-top: 4px;">{memory}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
            
        with col4:
            chunks = inspector_data.get('chunks_retrieved', 0)
            confidence = inspector_data.get('confidence', 0)
            st.markdown(
                f"""
                <div style="text-align: center;">
                    <div style="font-size: 0.8rem; color: #718096; font-weight: bold; text-transform: uppercase;">Retrieve Chunks</div>
                    <div style="font-size: 0.95rem; font-weight: 700; color: #0A1931; margin-top: 4px;">{chunks} (Conf: {confidence}%)</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("<br/>", unsafe_allow_html=True)
        st.markdown("<strong style='font-size: 0.9rem; color: #0A1931;'>Agent Execution Pipeline:</strong>", unsafe_allow_html=True)
        
        # Build flow chart HTML dynamically
        reasoning_steps = inspector_data.get('reasoning', [])
        
        flow_html = '<div class="agent-step-container">'
        for idx, step in enumerate(reasoning_steps):
            flow_html += f"""
            <div class="agent-step">
                <div class="agent-step-num">{idx + 1}</div>
                <div class="agent-step-text">{step}</div>
            </div>
            """
            # Add arrows between steps, but not after the last step
            if idx < len(reasoning_steps) - 1:
                flow_html += '<div class="agent-step-arrow">↓</div>'
                
        flow_html += '</div>'
        
        st.markdown(flow_html, unsafe_allow_html=True)
