from main import shajees
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Shajees Assistant",
    page_icon="shajees.png",
    layout="centered",
    # initial_sidebar_state="collapsed"
)

# Custom background color and styling using HTML/CSS
st.markdown("""
    <style>
    body {
        background-color: #000000;
    }
    .header {
        text-align: center;
        font-size: 2.3rem;
        font-weight: bold;
        color: #d63384;
    }
    .footer {
        margin-top: 2rem;
        text-align: center;
        color: #999;
        font-size: 0.85rem;
    }
    </style>
""", unsafe_allow_html=True)

# App header
st.markdown('<div class="header">🌸Shajees🌸 Assistant</div>', unsafe_allow_html=True)
# st.markdown("Ask anything about Shajeeah")

# Chat input and response
user = st.chat_input("Ask about shajeeah ...")

if user:
    st.info(f"💁🏻‍♀️ {user}")
    result = shajees(user)
    st.write(f"{result}")

# Optional footer
st.markdown('<div class="footer">Made with ❤️ by Areeb</div>', unsafe_allow_html=True)
