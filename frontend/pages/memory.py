import streamlit as st
from backend.api.service import get_memory_timeline

def render_memory_page():
    """
    Linear-style Activity Feed.
    """
    st.markdown(
        """
        <div style="margin-bottom: 40px;">
            <h1 style="font-family: var(--font-heading); font-size: 3rem; font-weight: 800; margin-bottom: 8px;">Activity Feed</h1>
            <p style="color: var(--text-secondary); font-size: 1.1rem;">A chronological audit of platform interactions and intelligence updates.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    timeline = get_memory_timeline()

    if not timeline:
        st.markdown(
            """
            <div class="uni-card" style="text-align: center; padding: 60px;">
                <div style="font-size: 4rem; margin-bottom: 20px; opacity: 0.5;">🕐</div>
                <h3 style="color: var(--text-primary);">Silence in the system</h3>
                <p style="color: var(--text-secondary);">Your interaction history will appear here once you start chatting with UniAssist.</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        for i, item in enumerate(timeline):
            # Determine type for color coding
            is_query = "Q:" in item['event']
            accent_color = "var(--accent-gold)" if is_query else "var(--text-secondary)"
            icon = "💬" if is_query else "⚙️"
            
            st.markdown(
                f"""
                <div class="uni-card" style="margin-bottom: 16px; border-left: 4px solid {accent_color}; padding: 20px 30px; display: flex; align-items: flex-start; gap: 24px;">
                    <div style="font-size: 1.5rem; background: var(--glass-bg); padding: 12px; border-radius: 12px; border: 1px solid var(--glass-border);">{icon}</div>
                    <div style="flex-grow: 1;">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                            <span style="font-size: 0.75rem; font-weight: 800; color: {accent_color}; text-transform: uppercase; letter-spacing: 0.05em;">{ "User Query" if is_query else "System Event" }</span>
                            <span style="font-size: 0.8rem; color: var(--text-secondary);">{item['timestamp']}</span>
                        </div>
                        <p style="font-size: 1rem; color: white; line-height: 1.5; margin: 0;">{item['event']}</p>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

if __name__ == "__main__":
    render_memory_page()
