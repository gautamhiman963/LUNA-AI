import streamlit as st
import os

def assistant_message(text, avatar=None, emoji="😊", emotion="Neutral"):

    if avatar and os.path.exists(avatar):
        st.image(avatar, width=150)

    st.markdown(f"### {emoji} {emotion.title()}")

    st.markdown(
        f"""
        <div style="
            background:white;
            padding:18px;
            border-radius:18px;
            box-shadow:0 4px 10px rgba(0,0,0,.08);
            border-left:5px solid #7C4DFF;
        ">
            <p style="font-size:17px;color:#333;">
                {text}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

def assistant_card(text):
    st.markdown(
        f"""
        <div style="
            background: white;
            border-radius: 18px;
            padding: 18px;
            margin: 10px 0;
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            border-left: 5px solid #7C4DFF;
        ">
            <h4 style="margin:0;color:#6C4DFF;">💜 Luna AI</h4>
            <p style="font-size:17px;margin-top:10px;color:#333;">
                {text}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def user_card(text):
    st.markdown(
        f"""
        <div style="
            background:#EEF2FF;
            border-radius:18px;
            padding:18px;
            margin:10px 0;
            border-left:5px solid #3B82F6;
        ">
            <h4 style="margin:0;color:#2563EB;">😊 You</h4>
            <p style="font-size:17px;margin-top:10px;color:#333;">
                {text}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )