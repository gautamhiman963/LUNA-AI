import streamlit as st
from backend.relationship import get_relationship


def show_status():

    relationship = get_relationship()

    st.sidebar.markdown(f"""
    <div style="
        background:white;
        border-radius:12px;
        padding:15px;
        color:black;
        box-shadow:0 2px 10px rgba(0,0,0,.15);
    ">
        <h3>❤️ Relationship</h3>

        <h2>{relationship["level"]}</h2>

        <p>Score: {relationship["score"]}/100</p>
    </div>
    """,
    unsafe_allow_html=True)