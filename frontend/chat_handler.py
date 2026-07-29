import streamlit as st

from backend.analytics import analyze_message
from backend.router import handle_chat
from backend.voice import speak

from frontend.analytics_ui import show_analysis
from frontend.avatar import get_avatar
from frontend.components import assistant_message


def handle_text_chat(
    prompt,
    mode,
    language,
    chat_mode,
):
    """
    Handle text conversation with Luna AI.
    """

    # ----------------------------------
    # Generate AI Response
    # ----------------------------------

    emotion, emoji, response = handle_chat(
        chat_mode,
        prompt,
        mode,
        language,
    )

    avatar = get_avatar(emotion)

    # ----------------------------------
    # Save Assistant Message
    # ----------------------------------

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response,
            "avatar": avatar,
            "emotion": emotion,
            "emoji": emoji,
        }
    )

    # ----------------------------------
    # Display Assistant Message
    # ----------------------------------

    with st.chat_message("assistant"):

        assistant_message(
            text=response,
            avatar=avatar,
            emoji=emoji,
            emotion=emotion,
        )

    # ----------------------------------
    # Conversation Analysis
    # ----------------------------------

    if chat_mode == "💜 Companion":

        analysis = analyze_message(prompt)

        show_analysis(analysis)

    # ----------------------------------
    # Voice Output
    # ----------------------------------

    try:

        speak(response)

    except Exception:

        pass