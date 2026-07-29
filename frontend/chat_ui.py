import streamlit as st

from frontend.components import (
    assistant_message,
    user_card,
)


def display_messages(messages):
    """
    Display all chat messages from session history.
    """

    for message in messages:

        role = message.get("role", "assistant")

        with st.chat_message(role):

            if role == "assistant":

                assistant_message(
                    text=message.get("content", ""),
                    avatar=message.get("avatar"),
                    emoji=message.get("emoji", "😊"),
                    emotion=message.get("emotion", "Neutral"),
                )

            else:

                user_card(
                    message.get("content", "")
                )