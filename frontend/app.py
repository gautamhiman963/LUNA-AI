import streamlit as st
import os
import sys

# -------------------------------
# Project Path
# -------------------------------
PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

sys.path.insert(0, PROJECT_ROOT)



# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(
    page_title="💕 Luna AI",
    page_icon="💕",
    layout="centered"
)

from backend.voice import listen, speak
from frontend.avatar import get_avatar
from frontend.sidebar import draw_sidebar
from frontend.styles import load_css
from backend.chatbot import chat_with_gfgpt
from frontend.title import show_title
from frontend.chat_ui import display_messages
from frontend.status import show_status
from frontend.chat_handler import handle_text_chat
from frontend.dashboard import show_dashboard
from frontend.components import user_card
load_css()

# -------------------------------
# Chat History
# -------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []
mode, language, chat_mode, scenario = draw_sidebar()
show_title()
show_status()
show_dashboard()
display_messages(st.session_state.messages)

# =====================================================
# TEXT CHAT
# =====================================================

prompt = st.chat_input("Type your message...")

if prompt:

    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    

    with st.chat_message("user"):
        user_card(prompt)


    

    handle_text_chat(
        prompt,
        mode,
        language,
        chat_mode
    )

# =====================================================
# VOICE CHAT
# =====================================================

st.divider()

if st.button("🎤 Speak"):

    st.info("Listening...")

    prompt = listen()

    if prompt:

        st.success(f"You said: {prompt}")

        emotion, emoji, response = chat_with_gfgpt(prompt,mode,language)

        avatar = get_avatar(emotion)
        print("Response:", response)
        st.write(response)
        st.write("AI Response:", response)
        print("AI Response:", repr(response))
        try:
            speak(response)
        except Exception as e:
            st.warning(f"Voice error: {e}")
        
        with st.chat_message("assistant"):

            if os.path.exists(avatar):
                st.image(
                    avatar,
                    width=200
                )

            st.markdown(f"### {emoji} {emotion.title()}")

            st.write(response)

        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response,
                "avatar": avatar
            }
        )


