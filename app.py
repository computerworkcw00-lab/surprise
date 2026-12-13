import streamlit as st
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="Forever, Kiran ❤️",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Poppins:wght@300;400;500&display=swap');

    .stApp {
        background: linear-gradient(135deg, #fff7f7 0%, #fce8ee 55%, #fff1f4 100%);
    }

    h1, h2, h3 {
        font-family: 'Playfair Display', serif !important;
        color: #873c55;
    }

    p, label, [data-testid="stMarkdownContainer"] {
        font-family: 'Poppins', sans-serif;
    }

    .hero {
        text-align: center;
        padding: 55px 12px 30px 12px;
    }

    .hero h1 {
        font-family: 'Playfair Display', serif;
        font-size: clamp(42px, 8vw, 76px);
        line-height: 1.1;
        color: #a34462;
        margin: 12px 0;
    }

    .hero p {
        color: #805968;
        font-size: 17px;
    }

    .heart {
        font-size: 52px;
        animation: heartbeat 1.5s ease-in-out infinite;
    }

    @keyframes heartbeat {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.13); }
    }

    .message-card {
        background: rgba(255, 255, 255, 0.82);
        border: 1px solid #f3cbd6;
        border-radius: 20px;
        padding: 26px;
        text-align: center;
        margin: 18px 0 28px 0;
        box-shadow: 0 8px 25px rgba(120, 50, 70, 0.08);
    }

    .message-card p {
        color: #72515d;
        line-height: 1.9;
    }

    .small-note {
        color: #956d7b;
        text-align: center;
        font-size: 13px;
        padding: 22px 0 10px 0;
    }

    div.stButton > button {
        border: 1px solid #e9b9c8;
        border-radius: 14px;
        min-height: 48px;
        color: #873c55;
        background: rgba(255,255,255,0.8);
    }

    div.stButton > button:hover {
        border-color: #c66c89;
        color: #873c55;
        background: #fff;
    }

    @media (max-width: 640px) {
        .hero { padding-top: 30px; }
        .message-card { padding: 20px 16px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------
# SIMPLE PAGE STATE
# --------------------------------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"


def go_to(page_name: str) -> None:
    st.session_state.page = page_name


# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <div class="heart">❤️</div>
        <h1>Forever, Kiran</h1>
        <p><em>One year of us. A lifetime to go.</em></p>
        <p>A little universe created just for you.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------
nav1, nav2, nav3, nav4 = st.columns(4)
with nav1:
    if st.button("🏡 Home", use_container_width=True):
        go_to("home")
with nav2:
    if st.button("📖 Our Story", use_container_width=True):
        go_to("story")
with nav3:
    if st.button("📸 Memory Vault", use_container_width=True):
        go_to("memories")
with nav4:
    if st.button("💌 Letter", use_container_width=True):
        go_to("letter")

# --------------------------------------------------
# PAGE CONTENT
# --------------------------------------------------
if st.session_state.page == "home":
    st.markdown(
        """
        <div class="message-card">
            <h2>Dear Kiran,</h2>
            <p>
                This little website is not just a collection of photographs
                or memories. It is a small reflection of something much
                bigger: us.
            </p>
            <p>
                Love, respect, mutual understanding and loyalty are the
                values I want to carry with us, always.
            </p>
            <h3>Here's to our forever. ❤️</h3>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.subheader("Explore our little world")
    st.write(
        "This is the beginning. We'll add your real photographs, important "
        "dates, memories and the Groq-powered love assistant in the next steps."
    )

elif st.session_state.page == "story":
    st.title("Our Story 📖")
    st.write(
        "Every meaningful story is made of little moments. Add your milestones "
        "here as we build the timeline."
    )
    st.info("The interactive relationship timeline will be added in the next development step.")

elif st.session_state.page == "memories":
    st.title("Our Memory Vault 📸")
    st.write("A place for photographs and the stories behind them.")
    st.info("We'll add your photo gallery and personal captions in the next step.")

elif st.session_state.page == "letter":
    st.title("A Letter for You 💌")
    st.write("A letter written especially for Kiran.")
    st.markdown(
        """
        > My dear Kiran,
        >
        > One year is a collection of moments, lessons and memories.
        > What I hope we keep choosing, every day, is love, respect,
        > understanding and loyalty.
        >
        > Thank you for being part of this journey. Here's to everything
        > still waiting for us.
        >
        > With love. ❤️
        """
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown(
    """
    <div class="small-note">
        Made with ❤️, especially for Kiran.<br>
        Love · Respect · Understanding · Loyalty
    </div>
    """,
    unsafe_allow_html=True,
)
