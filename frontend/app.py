import os
import sys
import streamlit as st

# ==========================================
# Project Setup
# ==========================================

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="💕 Luna AI",
    page_icon="💕",
    layout="centered",
)

# ==========================================
# Imports
# ==========================================

from backend.voice import listen, speak
from backend.router import handle_chat

from frontend.styles import load_css
from frontend.sidebar import draw_sidebar
from frontend.title import show_title
from frontend.status import show_status
from frontend.dashboard import show_dashboard
from frontend.chat_ui import display_messages
from frontend.avatar import get_avatar
from frontend.analytics_ui import show_analysis
from frontend.components import (
    assistant_message,
    user_card,
)
from backend.analytics import analyze_message
from frontend.chat_analyzer_ui import show_chat_analyzer

# ==========================================
# Initial Setup
# ==========================================

load_css()

if "messages" not in st.session_state:
    st.session_state.messages = []

mode, language, chat_mode, scenario = draw_sidebar()

show_title()
show_status()
show_dashboard()

if chat_mode == "📊 Chat Analyzer":
    show_chat_analyzer()
    st.stop()

display_messages(st.session_state.messages)

# ==========================================
# TEXT CHAT
# ==========================================

prompt = st.chat_input("💬 Type your message...")

if prompt:

    # Save User Message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    with st.chat_message("user"):
        user_card(prompt)

    # AI Response
    emotion, emoji, response = handle_chat(
        chat_mode,
        prompt,
        mode,
        language,
    )

    avatar = get_avatar(emotion)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response,
            "avatar": avatar,
            "emotion": emotion,
            "emoji": emoji,
        }
    )

    with st.chat_message("assistant"):

        assistant_message(
            text=response,
            avatar=avatar,
            emoji=emoji,
            emotion=emotion,
        )

    # Conversation Analysis
    if chat_mode == "💜 Companion":

        analysis = analyze_message(prompt)

        show_analysis(analysis)

    # Voice Output
    try:
        speak(response)
    except Exception:
        pass

# ==========================================
# VOICE CHAT
# ==========================================

st.divider()

if st.button("🎤 Speak"):

    st.info("Listening...")

    voice_prompt = listen()

    if voice_prompt:

        st.success(f"You said: {voice_prompt}")

        st.session_state.messages.append(
            {
                "role": "user",
                "content": voice_prompt,
            }
        )

        with st.chat_message("user"):
            user_card(voice_prompt)

        emotion, emoji, response = handle_chat(
            chat_mode,
            voice_prompt,
            mode,
            language,
        )

        avatar = get_avatar(emotion)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response,
                "avatar": avatar,
                "emotion": emotion,
                "emoji": emoji,
            }
        )

        with st.chat_message("assistant"):

            assistant_message(
                text=response,
                avatar=avatar,
                emoji=emoji,
                emotion=emotion,
            )

        if chat_mode == "💜 Companion":

            analysis = analyze_message(voice_prompt)

            show_analysis(analysis)

        try:
            speak(response)
        except Exception:
            pass