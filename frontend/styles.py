import streamlit as st


def load_css():

    st.markdown("""
<style>

/* App Background */
.stApp{
    background:#f5f3ff;
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background:linear-gradient(
        180deg,
        #512DA8,
        #673AB7
    );
}

/* Sidebar Text */
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label{
    color:white !important;
}

/* Dropdown */
div[data-baseweb="select"]{
    background:white;
    border-radius:10px;
}

/* Dropdown selected text */
div[data-baseweb="select"] span{
    color:black !important;
}

/* Radio buttons */
div[role="radiogroup"] label{
    color:white !important;
}

/* Buttons */
.stButton > button{
    width:100%;
    border:none;
    border-radius:15px;
    background:linear-gradient(90deg,#6C63FF,#8E5CFF);
    color:white;
    font-size:16px;
    font-weight:600;
    padding:10px;
}

.stButton > button:hover{
    transform:scale(1.03);
    transition:0.2s;
}

/* Chat cards */
div[data-testid="stChatMessage"]{

    background:white;

    border-radius:18px;

    padding:15px;

    margin-bottom:10px;

    box-shadow:
    0 5px 15px rgba(0,0,0,.08);

}

/* Progress bar */
.stProgress>div>div{

    background:#FF5C8A;

}

/* Chat Input */
.stChatInput textarea{

    border-radius:18px !important;

}
.stChatInput textarea{
    border-radius:20px !important;
    border:2px solid #7C4DFF !important;
    background:white !important;
}

.stChatInput textarea:focus{
    border-color:#5B3FD4 !important;
}
</style>
""",
    unsafe_allow_html=True)