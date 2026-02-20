import streamlit as st

# --------------------------------------------------
# PAGE + GLOBAL STYLE
# --------------------------------------------------

def apply_global_style():
    st.set_page_config(page_title="Finvise AI", page_icon="💳", layout="wide")

    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(180deg,#f8fafc,#eef2f7);
    }

    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2rem;
    }

    h1,h2,h3 {
        color:#0f172a;
        letter-spacing:-0.2px;
    }

    /* Cards */
    .card {
        background:white;
        padding:24px;
        border-radius:16px;
        border:1px solid #e5e7eb;
        box-shadow:0 4px 18px rgba(0,0,0,0.04);
        margin-bottom:18px;
    }

    /* KPI */
    [data-testid="stMetric"] {
        background:white;
        border-radius:12px;
        padding:16px;
        border:1px solid #e5e7eb;
    }

    /* Buttons */
    .stButton>button {
        background:#2563EB;
        color:white;
        border-radius:10px;
        padding:10px 18px;
        border:none;
        font-weight:600;
    }

    .stButton>button:hover {
        background:#1d4ed8;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background:white;
        border-right:1px solid #e5e7eb;
    }

    .step-active {
        font-weight:700;
        color:#2563EB;
    }

    .step-done {
        color:#64748b;
    }

    </style>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

def app_header():
    st.markdown("""
    <div style="margin-bottom:20px">
        <h1>Finvise AI</h1>
        <div style="color:#64748b">Personal Financial Intelligence Platform</div>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

def sidebar():
    with st.sidebar:
        st.markdown("## Finvise AI")
        st.caption("Smart Finance Copilot")

        st.success("● AI Agents Active")
        st.caption("Budget • Savings • Debt Optimizer")

        st.divider()
        st.markdown("### Upload CSV")
        uploaded = st.file_uploader("Upload expense file", type=["csv"])
        return uploaded


# --------------------------------------------------
# CARD WRAPPER
# --------------------------------------------------

def start_card(title, subtitle=None):
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader(title)
    if subtitle:
        st.caption(subtitle)

def end_card():
    st.markdown('</div>', unsafe_allow_html=True)


# --------------------------------------------------
# STEPPER
# --------------------------------------------------

import streamlit.components.v1 as components

def stepper(current):
    steps = ["Profile", "Expenses", "Debts", "Analysis"]

    progress = int(((current - 1) / (len(steps) - 1)) * 100)

    html = f"""
    <style>
    body {{margin:0;font-family:sans-serif;}}

    .step-container{{
        position:relative;
        display:flex;
        align-items:center;
        margin:10px 20px 0 20px;
    }}

    .track{{
        position:absolute;
        top:18px;
        left:0;
        right:0;
        height:6px;
        background:#e5e7eb;
        border-radius:10px;
    }}

    .fill{{
        height:6px;
        width:{progress}%;
        background:#2563EB;
        border-radius:10px;
        transition:width .4s ease;
    }}

    .step{{flex:1;text-align:center;z-index:2}}

    .circle{{
        width:36px;height:36px;border-radius:50%;
        margin:auto;display:flex;align-items:center;justify-content:center;
        font-weight:600;font-size:14px;
    }}

    .done{{background:#2563EB;color:white}}
    .active{{background:white;border:3px solid #2563EB;color:#2563EB;box-shadow:0 0 0 6px rgba(37,99,235,0.15)}}
    .pending{{background:#f1f5f9;color:#94a3b8}}

    .label{{margin-top:8px;font-size:13px;color:#64748b}}
    </style>

    <div class="step-container">
        <div class="track"><div class="fill"></div></div>
    """

    for i, label in enumerate(steps, start=1):
        if i < current:
            cls="done"
        elif i==current:
            cls="active"
        else:
            cls="pending"

        html += f"""
        <div class="step">
            <div class="circle {cls}">{i}</div>
            <div class="label">{label}</div>
        </div>
        """

    html += "</div>"

    components.html(html, height=110)
# --------------------------------------------------
# EMPTY STATE
# --------------------------------------------------

def empty_state():
    st.info("No data available for this section yet.")