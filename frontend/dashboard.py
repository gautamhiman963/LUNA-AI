import streamlit as st
from backend.relationship import get_relationship
from backend.profile import get_profile
from backend.statistics import emotion_stats


def show_dashboard():

    relationship = get_relationship()
    profile = get_profile()
    stats = emotion_stats()

    st.sidebar.divider()
    st.sidebar.subheader("📊 Dashboard")

    st.sidebar.metric(
        "❤️ Relationship",
        relationship["level"]
    )

    st.sidebar.metric(
        "⭐ Score",
        relationship["score"]
    )

    st.sidebar.metric(
        "💬 Messages",
        relationship["messages"]
    )

    st.sidebar.metric(
        "👤 Name",
        profile.get("name", "-")
    )

    st.sidebar.metric(
        "🎯 Goal",
        profile.get("goal", "-")
    )

    # Emotion Statistics
    st.sidebar.subheader("😊 Emotion Summary")

    if stats:

        for emotion, count in stats.items():
            st.sidebar.write(f"{emotion.title()} : {count}")

    else:

        st.sidebar.write("No emotion data yet.")