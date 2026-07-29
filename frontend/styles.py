import streamlit as st

from frontend.theme import *


def load_css():
    """
    Load custom CSS for Luna AI.
    """

    st.markdown(
        f"""
<style>

/* ==========================================
   App
========================================== */

.stApp {{
    background: #F5F3FF;
    color: {TEXT};
}}

/* ==========================================
   Sidebar
========================================== */

section[data-testid="stSidebar"] {{

    background: linear-gradient(
        180deg,
        {PRIMARY},
        #5B3FD4
    );

    border-right: none;

}}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] h4,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {{

    color: white !important;

}}

/* ==========================================
   Selectbox
========================================== */

div[data-baseweb="select"] {{

    background: white;

    border-radius: 12px;

}}

div[data-baseweb="select"] span {{

    color: black !important;

}}

/* ==========================================
   Radio Buttons
========================================== */

div[role="radiogroup"] label {{

    color: white !important;

}}

/* ==========================================
   Buttons
========================================== */

.stButton > button {{

    width: 100%;

    border: none;

    border-radius: {CARD_RADIUS};

    background: linear-gradient(
        90deg,
        {PRIMARY},
        #9B6DFF
    );

    color: white;

    font-size: 16px;

    font-weight: 600;

    padding: 12px;

    transition: 0.25s;

}}

.stButton > button:hover {{

    transform: translateY(-2px);

    box-shadow: 0 8px 20px rgba(124,77,255,.25);

}}

/* ==========================================
   Chat Cards
========================================== */

div[data-testid="stChatMessage"] {{

    background: white;

    border-radius: {CARD_RADIUS};

    padding: {CARD_PADDING};

    margin-bottom: 12px;

    box-shadow: {CARD_SHADOW};

}}

/* ==========================================
   Chat Input
========================================== */

.stChatInput textarea {{

    border-radius: 20px !important;

    border: 2px solid {PRIMARY} !important;

    background: white !important;

    color: black !important;

}}

.stChatInput textarea:focus {{

    border-color: #5B3FD4 !important;

    box-shadow: 0 0 10px rgba(124,77,255,.25);

}}

/* ==========================================
   Progress Bars
========================================== */

.stProgress > div > div {{

    background: {PRIMARY};

}}

/* ==========================================
   Metric Cards
========================================== */

div[data-testid="metric-container"] {{

    background: white;

    padding: 12px;

    border-radius: 16px;

    box-shadow: {CARD_SHADOW};

}}

/* ==========================================
   Smooth Animations
========================================== */

div[data-testid="stChatMessage"] {{

    animation: fadeUp .3s ease;

}}

@keyframes fadeUp {{

    from {{

        opacity:0;

        transform:translateY(15px);

    }}

    to {{

        opacity:1;

        transform:translateY(0);

    }}

}}

</style>
""",
        unsafe_allow_html=True,
    )