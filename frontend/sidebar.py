import streamlit as st

from backend.relationship import get_relationship
from backend.profile import get_profile


def draw_sidebar():

    relationship = get_relationship()
    profile = get_profile()

    st.sidebar.markdown(
        """
# 💜 Luna AI
### AI Companion & Coach
---
"""
    )

    st.sidebar.subheader("⚙️ AI Settings")

    mode = st.sidebar.selectbox(
        "💕 Personality",
        [
            "💕 Caring Girl",
            "👭 Best Friend",
            "❤️ Crush",
            "🧠 Therapist",
            "💼 Relationship Coach"
        ]
    )

    language = st.sidebar.selectbox(
        "🌍 Language",
        [
            "English",
            "Hindi"
        ]
    )

    scenario = st.sidebar.selectbox(
        "🎭 Practice Scenario",
        [
            "College Classmate",
            "Best Friend",
            "Coworker",
            "First Date",
            "Job Interview",
            "Teacher"
        ]
    )

    st.sidebar.divider()

    chat_mode = st.sidebar.radio(
        "🤖 AI Mode",
        [
            "💜 Companion",
            "💬 Conversation Coach",
            "📝 Message Review",
            "🎭 Practice Chat",
            "📊 Chat Analyzer"
        ]
    )

    st.sidebar.divider()

    st.sidebar.subheader("❤️ Relationship")

    st.sidebar.progress(
        relationship.get("score", 0) / 100
    )

    st.sidebar.write(
        f"**Level:** {relationship.get('level','Stranger')}"
    )

    st.sidebar.write(
        f"⭐ Score: {relationship.get('score',0)}"
    )

    st.sidebar.write(
        f"💬 Messages: {relationship.get('messages',0)}"
    )

    st.sidebar.divider()

    st.sidebar.subheader("👤 Profile")

    st.sidebar.write(
        f"**Name:** {profile.get('name','-')}"
    )

    st.sidebar.write(
        f"**Goal:** {profile.get('goal','-')}"
    )


    return mode, language, chat_mode, scenario