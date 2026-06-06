import streamlit as st
import pandas as pd
import numpy as np
from backend.api.service import get_uploaded_documents

def render_analytics_page():
    """
    Vercel-quality Insights Dashboard.
    """
    st.markdown(
        """
        <div style="margin-bottom: 40px;">
            <h1 style="font-family: var(--font-heading); font-size: 3rem; font-weight: 800; margin-bottom: 8px;">Intelligence Insights</h1>
            <p style="color: var(--text-secondary); font-size: 1.1rem;">Performance metrics and administrative query analytics.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    docs = get_uploaded_documents()

    # Row 1: KPI Cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(
            """
            <div class="uni-card" style="text-align: center;">
                <div style="font-size: 0.7rem; font-weight: 800; color: var(--text-secondary); text-transform: uppercase; letter-spacing: 0.1em;">Total Queries</div>
                <div style="font-size: 2.5rem; font-weight: 800; color: white; margin: 10px 0;">1,429</div>
                <div style="font-size: 0.8rem; color: var(--success-green); font-weight: 700;">↑ 12.5%</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col2:
        st.markdown(
            f"""
            <div class="uni-card" style="text-align: center;">
                <div style="font-size: 0.7rem; font-weight: 800; color: var(--text-secondary); text-transform: uppercase; letter-spacing: 0.1em;">Knowledge base</div>
                <div style="font-size: 2.5rem; font-weight: 800; color: white; margin: 10px 0;">{len(docs)}</div>
                <div style="font-size: 0.8rem; color: var(--accent-gold); font-weight: 700;">Active Docs</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class="uni-card" style="text-align: center;">
                <div style="font-size: 0.7rem; font-weight: 800; color: var(--text-secondary); text-transform: uppercase; letter-spacing: 0.1em;">Avg Confidence</div>
                <div style="font-size: 2.5rem; font-weight: 800; color: white; margin: 10px 0;">94%</div>
                <div style="font-size: 0.8rem; color: var(--success-green); font-weight: 700;">↑ 2.1%</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:
        st.markdown(
            """
            <div class="uni-card" style="text-align: center;">
                <div style="font-size: 0.7rem; font-weight: 800; color: var(--text-secondary); text-transform: uppercase; letter-spacing: 0.1em;">System Latency</div>
                <div style="font-size: 2.5rem; font-weight: 800; color: white; margin: 10px 0;">240ms</div>
                <div style="font-size: 0.8rem; color: var(--success-green); font-weight: 700;">Optimized</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)

    # Row 2: Charts
    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown("<h3 style='font-family: var(--font-heading); margin-bottom: 20px;'>Query Distribution</h3>", unsafe_allow_html=True)
        # Mock chart data
        category_data = pd.DataFrame({
            'Category': ['Exams', 'Fees', 'Hostel', 'Admissions', 'Regulations'],
            'Volume': [450, 320, 280, 210, 169]
        }).set_index('Category')
        st.bar_chart(category_data, color="#C9A84C")

    with col_right:
        st.markdown("<h3 style='font-family: var(--font-heading); margin-bottom: 20px;'>Confidence Stability</h3>", unsafe_allow_html=True)
        # Mock trend data
        dates = pd.date_range(start='2026-05-01', periods=10)
        conf_values = [91, 92, 90, 93, 94, 93, 95, 94, 96, 94]
        trend_data = pd.DataFrame({'Date': dates, 'Score': conf_values}).set_index('Date')
        st.line_chart(trend_data, color="#C9A84C")

    st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)

    # Row 3: Usage Timeline
    st.markdown("<h3 style='font-family: var(--font-heading); margin-bottom: 20px;'>System Load Timeline</h3>", unsafe_allow_html=True)
    load_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=['Queries', 'Tokens', 'Context']
    )
    st.area_chart(load_data, color=["#C9A84C", "#0A1931", "#1E293B"])

if __name__ == "__main__":
    render_analytics_page()
