import streamlit as st
from datetime import date

# ==========================================================
# FOREVER, KIRAN — photo-free romantic anniversary website
# ==========================================================

st.set_page_config(
    page_title="Forever, Kiran",
    page_icon="♡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -------------------------- THEME --------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&family=Playfair+Display:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&display=swap');

    :root {
        --wine: #552238;
        --wine-deep: #351321;
        --rose: #a64d68;
        --rose-soft: #f3dce2;
        --cream: #fffaf5;
        --paper: #fffdfb;
        --ink: #38242c;
        --muted: #725d65;
        --gold: #b58a54;
        --line: #ead9d6;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background:
          radial-gradient(ellipse at 10% 5%, rgba(220,164,177,.22), transparent 35%),
          radial-gradient(ellipse at 90% 18%, rgba(181,138,84,.13), transparent 30%),
          linear-gradient(145deg, #fffaf5 0%, #f9edf0 52%, #fff8f1 100%);
        color: var(--ink);
    }

    [data-testid="stHeader"] { background: rgba(255,250,245,.86); }
    [data-testid="stToolbar"] { right: 1rem; }

    /* Explicit text contrast: no pale text on pale backgrounds */
    .stApp, .stApp p, .stApp label, .stApp li,
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    [data-testid="stCaptionContainer"] {
        color: var(--ink) !important;
    }

    h1, h2, h3, h4 {
        font-family: 'Playfair Display', serif !important;
        color: var(--wine) !important;
        letter-spacing: .01em;
    }

    .hero {
        position: relative;
        overflow: hidden;
        text-align: center;
        padding: 58px 22px 48px;
        margin: 12px 0 28px;
        border-radius: 28px;
        color: #fffaf5;
        background:
          radial-gradient(circle at 15% 20%, rgba(255,255,255,.12), transparent 25%),
          radial-gradient(circle at 85% 80%, rgba(210,161,119,.18), transparent 25%),
          linear-gradient(135deg, #351321 0%, #633047 54%, #8d4c62 100%);
        box-shadow: 0 18px 48px rgba(67, 28, 45, .18);
        border: 1px solid rgba(255,255,255,.18);
    }

    .hero:before, .hero:after {
        content: "✦";
        position: absolute;
        color: rgba(255,228,195,.65);
        font-size: 28px;
    }
    .hero:before { top: 24px; left: 8%; }
    .hero:after { bottom: 24px; right: 9%; }

    .hero-kicker {
        color: #f4d9d0 !important;
        text-transform: uppercase;
        letter-spacing: .28em;
        font-size: 11px;
        font-weight: 600;
    }

    .hero-title {
    
