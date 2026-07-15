import streamlit as st

def display_messages(messages):

    for msg in messages:

        with st.chat_message(msg["role"]):

            if msg["role"] == "assistant":

                if "avatar" in msg:
                    st.image(msg["avatar"], width=180)

                if "emoji" in msg:
                    st.markdown(
                        f"### {msg['emoji']} {msg['emotion'].title()}"
                    )

            st.write(msg["content"])