import streamlit as st

def show_title():

    st.markdown(
        """
<div style="
background: linear-gradient(135deg,#5B3FD4,#8E5CFF);
padding:30px;
border-radius:20px;
text-align:center;
color:white;
box-shadow:0 8px 20px rgba(0,0,0,.25);
margin-bottom:25px;
">

<h1 style="
margin:0;
font-size:52px;
font-weight:800;
">
💜 Luna AI
</h1>

<p style="
margin-top:12px;
font-size:22px;
color:white;
">
Your AI Companion & Communication Coach
</p>

<p style="
margin-top:8px;
font-size:16px;
color:#eeeeee;
">
❤️ Chat • 🧠 Coach • 🎭 Practice • 📊 Analytics
</p>

</div>
""",
        unsafe_allow_html=True
    )