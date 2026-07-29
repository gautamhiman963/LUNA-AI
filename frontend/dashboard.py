import streamlit as st

from backend import achievements
from backend import xp
from backend.profile import get_profile
from backend.relationship import get_relationship
from backend.statistics import emotion_stats
from backend.achievements import get_achievements
from backend.xp import get_xp


def show_dashboard():
    """
    Display Luna AI dashboard in the sidebar.
    """

    relationship = get_relationship()
    profile = get_profile()
    stats = emotion_stats()
    achievements = get_achievements()
    xp = get_xp()
    st.sidebar.divider()

    st.sidebar.markdown("## 📊 Luna Dashboard")

    # ==========================
    # User Information
    # ==========================

    with st.sidebar.expander("👤 User Profile", expanded=True):

        st.write(f"**Name:** {profile.get('name', 'Not Set')}")
        st.write(f"**College:** {profile.get('college', 'Not Set')}")
        st.write(f"**Goal:** {profile.get('goal', 'Not Set')}")

    # ==========================
    # Relationship
    # ==========================

    with st.sidebar.expander("❤️ Relationship", expanded=True):

        st.metric(
            "Level",
            relationship["level"]
        )

        st.metric(
            "Relationship Score",
            f"{relationship['score']}/100"
        )

        st.progress(
            relationship["score"] / 100
        )

        st.metric(
            "Messages",
            relationship["messages"]
        )

    # ==========================
    # Emotion Statistics
    # ==========================

    with st.sidebar.expander("😊 Emotion Statistics", expanded=False):

        if stats:

            total = sum(stats.values())

            for emotion, count in stats.items():

                percentage = (count / total) * 100

                st.write(
                    f"**{emotion.title()}** ({count})"
                )

                st.progress(
                    percentage / 100
                )

        else:

            st.info("No emotion data yet.")

    st.sidebar.divider()

    st.sidebar.success(
        "✨ Keep chatting to improve your communication skills!"
    )


    st.sidebar.divider()

    with st.sidebar.expander("🏆 Achievements"):

        badge_map = {
            "first_chat": "🥇 First Conversation",
            "fifty_messages": "💬 50 Messages",
            "hundred_messages": "🎉 100 Messages",
            "friend_level": "🤝 Friend Level",
            "best_friend": "❤️ Best Friend",
            "companion": "💜 Companion",
        }

        for key, title in badge_map.items():

            if achievements.get(key):

                st.success(f"✅ {title}")

            else:

                st.write(f"⬜ {title}")


    st.sidebar.divider()
    st.sidebar.subheader("🏆 Level Progress")

    st.sidebar.metric(
        "⭐ Level",
        xp["level"]
    )

    required = xp["level"] * 100

    st.sidebar.progress(
        xp["xp"] / required
    )

    st.sidebar.caption(
        f"{xp['xp']} / {required} XP"
    )