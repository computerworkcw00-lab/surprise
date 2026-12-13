
import streamlit as st

st.set_page_config(
    page_title="Forever, Kiran ♡",
    page_icon="♡",
    layout="wide"
)

# ------------------------- CUSTOM CSS -------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background: #fffaf5;
        color: #38242c;
    }

    h1, h2, h3 {
        font-family: 'Playfair Display', serif;
        color: #552238;
    }

    .hero {
        background: linear-gradient(135deg, #351321, #552238);
        color: white;
        padding: 65px 25px;
        border-radius: 22px;
        text-align: center;
    }

    .hero h1 {
        color: white;
        font-size: 52px;
    }

    .hero p {
        color: #f3dce2;
        font-size: 18px;
    }

    .section-heading {
        margin: 30px 0;
    }

    .intro-card, .memory-card {
        background: #f3dce2;
        color: #38242c;
        padding: 25px;
        border-radius: 16px;
        margin-bottom: 18px;
    }

    .eyebrow {
        color: #9a6378;
        font-size: 12px;
        letter-spacing: 2px;
        text-transform: uppercase;
    }

    .ornament {
        color: #b58a54;
        text-align: center;
        font-size: 25px;
    }

    .footer {
        text-align: center;
        padding: 35px 10px;
        color: #725d65;
        font-size: 12px;
        letter-spacing: 1px;
    }

    .footer-heart {
        font-size: 30px;
        color: #9a6378;
    }
    </style>
    """,
    unsafe_allow_html=True
)
