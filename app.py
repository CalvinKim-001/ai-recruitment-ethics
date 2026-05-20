"""
app.py
------
Main entry point for the AI Recruitment Ethics Dashboard.

A responsible AI recruitment demonstration platform built for
a Business Ethics and CSR university course.

Inspired by the Amazon AI Recruitment Bias case (Reuters, 2018).

Run with: streamlit run app.py
"""

import streamlit as st

# ----------------------------------------------------------------
# Page Configuration — must be the FIRST Streamlit command
# ----------------------------------------------------------------
st.set_page_config(
    page_title="AI Recruitment Ethics Dashboard",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "About": "AI Recruitment Bias & Fairness Demo — Business Ethics & CSR Project",
    }
)

# ----------------------------------------------------------------
# Custom CSS — clean, professional, ethical-governance aesthetic
# ----------------------------------------------------------------
st.markdown("""
<style>
    /* Import fonts */
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap');

    /* Global styles */
    html, body, [class*="css"] {
        font-family: 'IBM Plex Sans', sans-serif;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f1117 0%, #1a1d2e 100%);
    }
    [data-testid="stSidebar"] * {
        color: #e8eaf6 !important;
    }

    /* Main background */
    .main {
        background-color: #f8f9fa;
    }

    /* Metric cards */
    [data-testid="metric-container"] {
        background: white;
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        padding: 16px;
        box-shadow: 0 1px 4px rgba(0,0,0,0.06);
    }

    /* Warning/alert boxes */
    .ethical-note {
        background: #fff8e1;
        border-left: 4px solid #f9a825;
        padding: 12px 16px;
        border-radius: 0 8px 8px 0;
        margin: 12px 0;
        font-size: 0.9rem;
    }

    .bias-alert {
        background: #ffebee;
        border-left: 4px solid #c62828;
        padding: 12px 16px;
        border-radius: 0 8px 8px 0;
        margin: 12px 0;
    }

    .fair-note {
        background: #e8f5e9;
        border-left: 4px solid #2e7d32;
        padding: 12px 16px;
        border-radius: 0 8px 8px 0;
        margin: 12px 0;
    }

    /* Section headers */
    .section-header {
        font-size: 1.4rem;
        font-weight: 600;
        color: #1a237e;
        border-bottom: 2px solid #e8eaf6;
        padding-bottom: 8px;
        margin: 24px 0 16px 0;
    }

    /* Score display */
    .score-card {
        text-align: center;
        padding: 20px;
        border-radius: 12px;
        margin: 8px 0;
    }

    .score-biased {
        background: linear-gradient(135deg, #ffcdd2, #ef9a9a);
        border: 2px solid #c62828;
    }

    .score-fair {
        background: linear-gradient(135deg, #c8e6c9, #a5d6a7);
        border: 2px solid #2e7d32;
    }

    /* Human review badge */
    .human-review-badge {
        background: #283593;
        color: white !important;
        padding: 8px 16px;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.85rem;
        display: inline-block;
        margin: 8px 0;
    }

    /* Navigation pills in sidebar */
    .nav-pill {
        background: rgba(255,255,255,0.1);
        border-radius: 8px;
        padding: 8px 12px;
        margin: 4px 0;
        cursor: pointer;
    }

    /* Table styling */
    .stDataFrame {
        border-radius: 8px;
        overflow: hidden;
    }

    /* Hide default Streamlit footer */
    footer {visibility: hidden;}

    /* Button styling */
    .stButton > button {
        border-radius: 8px;
        font-weight: 500;
        transition: all 0.2s;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------------------
# Initialize session state (persists across page interactions)
# ----------------------------------------------------------------
if "models_trained" not in st.session_state:
    st.session_state.models_trained = False
if "biased_model" not in st.session_state:
    st.session_state.biased_model = None
if "fair_model" not in st.session_state:
    st.session_state.fair_model = None
if "fair_scaler" not in st.session_state:
    st.session_state.fair_scaler = None
if "dataset" not in st.session_state:
    st.session_state.dataset = None
if "audit_entries" not in st.session_state:
    st.session_state.audit_entries = []
if "last_evaluation" not in st.session_state:
    st.session_state.last_evaluation = None

# ----------------------------------------------------------------
# Sidebar navigation
# ----------------------------------------------------------------
st.sidebar.markdown("""
<div style='text-align:center; padding: 20px 0 10px 0;'>
    <div style='font-size: 2.5rem;'>⚖️</div>
    <div style='font-size: 1.1rem; font-weight: 700; letter-spacing: 0.05em;'>
        AI RECRUITMENT<br>ETHICS DASHBOARD
    </div>
    <div style='font-size: 0.7rem; opacity: 0.6; margin-top: 4px;'>
        Business Ethics & CSR Project
    </div>
</div>
<hr style='border-color: rgba(255,255,255,0.15); margin: 12px 0;'>
""", unsafe_allow_html=True)

pages = {
    "🏠 Home & Ethical Background": "home",
    "🔬 Candidate Evaluation": "evaluation",
    "📊 Fairness Audit Dashboard": "fairness",
    "🔄 Model Comparison": "comparison",
    "📋 Audit Log & Governance": "audit",
}

selected_page = st.sidebar.radio(
    "Navigate to:",
    list(pages.keys()),
    label_visibility="collapsed"
)

# Model training status in sidebar
st.sidebar.markdown("---")
if st.session_state.models_trained:
    st.sidebar.success("✅ Models trained and ready")
else:
    st.sidebar.warning("⚙️ Models not yet trained")
    st.sidebar.caption("Visit the Fairness Audit page to initialize models.")

st.sidebar.markdown("""
---
<div style='font-size: 0.72rem; opacity: 0.55; text-align: center; padding-top: 8px;'>
    Inspired by Amazon AI Recruitment<br>Bias Case (Reuters, 2018)<br><br>
    ⚠️ For educational purposes only.<br>
    All data is synthetic.
</div>
""", unsafe_allow_html=True)

# ----------------------------------------------------------------
# Page routing
# ----------------------------------------------------------------
page_key = pages[selected_page]

if page_key == "home":
    from app.pages import page_home
    page_home.render()

elif page_key == "evaluation":
    from app.pages import page_evaluation
    page_evaluation.render()

elif page_key == "fairness":
    from app.pages import page_fairness
    page_fairness.render()

elif page_key == "comparison":
    from app.pages import page_comparison
    page_comparison.render()

elif page_key == "audit":
    from app.pages import page_audit
    page_audit.render()
