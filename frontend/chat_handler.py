import os
import streamlit as st

from backend.router import handle_chat
from backend.analytics import analyze_message

from frontend.avatar import get_avatar
from frontend.analytics_ui import show_analysis

from backend.voice import speak
from frontend.components import assistant_message


def handle_text_chat(prompt, mode, language, chat_mode):

    emotion, emoji, response = handle_chat(
        chat_mode,
        prompt,
        mode,
        language
    )

    avatar = get_avatar(emotion)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response,
            "avatar": avatar,
            "emotion": emotion,
            "emoji": emoji
        }
    )

    with st.chat_message("assistant"):

        if os.path.exists(avatar):
            st.image(avatar, width=180)

        st.markdown(
            f"### {emoji} {emotion.title()}"
        )

        assistant_message(response)

    try:
        speak(response)
    except:
        pass

    if chat_mode == "💜 Companion":

        analysis = analyze_message(prompt)

        show_analysis(analysis)