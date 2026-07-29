import html
import os

import streamlit as st

from frontend.theme import *


def assistant_message(
    text,
    avatar=None,
    emoji="😊",
    emotion="Neutral",
):
    """
    Display Luna AI message.
    """

    safe_text = html.escape(str(text))

    if avatar and os.path.exists(avatar):
        st.image(
            avatar,
            width=AVATAR_WIDTH
        )

    st.markdown(
        f"### {emoji} {emotion.title()}"
    )

    st.markdown(
        f"""
<div style="
background:{BACKGROUND};
padding:{CARD_PADDING};
border-radius:{CARD_RADIUS};
box-shadow:{CARD_SHADOW};
border-left:5px solid {PRIMARY};
margin:{CARD_MARGIN};
">

<p style="
font-size:{TEXT_SIZE};
color:{TEXT};
line-height:{LINE_HEIGHT};
margin:0;
">

{safe_text}

</p>

</div>
""",
        unsafe_allow_html=True,
    )


def user_card(text):
    """
    Display user message.
    """

    safe_text = html.escape(str(text))

    st.markdown(
        f"""
<div style="
background:{USER_BACKGROUND};
padding:{CARD_PADDING};
border-radius:{CARD_RADIUS};
margin:{CARD_MARGIN};
border-left:5px solid {SECONDARY};
">

<h4 style="
margin:0;
color:{SECONDARY};
">

😊 You

</h4>

<p style="
font-size:{TEXT_SIZE};
color:{TEXT};
line-height:{LINE_HEIGHT};
margin-top:10px;
">

{safe_text}

</p>

</div>
""",
        unsafe_allow_html=True,
    )