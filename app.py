import random
import streamlit as st

st.set_page_config(
    page_title="Forever, Kiran ♡",
    page_icon="💖",
    layout="wide"
)

# ------------------------- CUSTOM CSS -------------------------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400;1,500&family=Great+Vibes&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: linear-gradient(180deg, #fff0f6 0%, #ffe3ee 50%, #fff7fb 100%);
    color: #4a1d33;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif;
    color: #a3205a;
}

/* ---------- Floating hearts ---------- */
.hearts {
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    pointer-events: none;
    overflow: hidden;
    z-index: 0;
}
.hearts span {
    position: absolute;
    bottom: -40px;
    color: #ff7eb3;
    opacity: 0.55;
    animation: floatUp linear infinite;
}
.hearts span:nth-child(1)  { left: 5%;  font-size: 22px; animation-duration: 14s; animation-delay: 0s; }
.hearts span:nth-child(2)  { left: 15%; font-size: 30px; animation-duration: 18s; animation-delay: 3s; }
.hearts span:nth-child(3)  { left: 28%; font-size: 18px; animation-duration: 12s; animation-delay: 6s; }
.hearts span:nth-child(4)  { left: 40%; font-size: 26px; animation-duration: 16s; animation-delay: 1s; }
.hearts span:nth-child(5)  { left: 55%; font-size: 20px; animation-duration: 15s; animation-delay: 4s; }
.hearts span:nth-child(6)  { left: 68%; font-size: 32px; animation-duration: 19s; animation-delay: 2s; }
.hearts span:nth-child(7)  { left: 80%; font-size: 24px; animation-duration: 13s; animation-delay: 7s; }
.hearts span:nth-child(8)  { left: 92%; font-size: 28px; animation-duration: 17s; animation-delay: 5s; }

@keyframes floatUp {
    0%   { transform: translateY(0) rotate(0deg); opacity: 0; }
    10%  { opacity: 0.6; }
    100% { transform: translateY(-110vh) rotate(25deg); opacity: 0; }
}

/* ---------- Hero ---------- */
.hero {
    background: linear-gradient(135deg, #ff6fa5 0%, #e83e8c 55%, #c2185b 100%);
    color: white;
    padding: 70px 25px;
    border-radius: 28px;
    text-align: center;
    box-shadow: 0 18px 45px rgba(232, 62, 140, 0.35);
    position: relative;
    z-index: 1;
}
.hero .script {
    font-family: 'Great Vibes', cursive;
    font-size: 30px;
    color: #ffe3ee;
    margin-bottom: 4px;
}
.hero h1 {
    color: white;
    font-size: 56px;
    margin: 0 0 10px 0;
}
.hero p {
    color: #ffeaf3;
    font-size: 18px;
    max-width: 650px;
    margin: 0 auto;
}
.slogan {
    margin-top: 28px;
    font-size: 15px;
    letter-spacing: 3px;
    text-transform: uppercase;
    font-weight: 600;
    color: #fff;
}
.slogan span {
    display: inline-block;
    margin: 6px 6px;
    padding: 8px 18px;
    border: 1px solid rgba(255, 255, 255, 0.6);
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.15);
}

/* ---------- Sections ---------- */
.section-heading {
    text-align: center;
    margin: 45px 0 20px 0;
    position: relative;
    z-index: 1;
}
.section-heading h2 {
    margin: 4px 0;
}
.eyebrow {
    color: #d6478a;
    font-size: 12px;
    letter-spacing: 3px;
    text-transform: uppercase;
    font-weight: 600;
}
.ornament {
    color: #ff6fa5;
    text-align: center;
    font-size: 25px;
    position: relative;
    z-index: 1;
}

/* ---------- Cards ---------- */
.intro-card, .memory-card, .pillar-card {
    background: #ffffff;
    color: #4a1d33;
    padding: 26px;
    border-radius: 20px;
    margin-bottom: 18px;
    border: 1px solid #ffc2da;
    box-shadow: 0 8px 24px rgba(232, 62, 140, 0.12);
    position: relative;
    z-index: 1;
}
.pillar-card {
    text-align: center;
    min-height: 230px;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}
.pillar-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 16px 32px rgba(232, 62, 140, 0.25);
}
.pillar-card .icon {
    font-size: 40px;
}
.pillar-card h3 {
    margin: 10px 0 8px 0;
    font-size: 22px;
}
.pillar-card p {
    font-size: 14px;
    color: #6b3a52;
    line-height: 1.6;
}
.memory-card {
    background: linear-gradient(135deg, #ffe3ee, #ffd0e3);
}
.memory-card h3 {
    margin-top: 0;
}

/* ---------- Quotes ---------- */
.quote-box {
    background: linear-gradient(135deg, #fff, #ffe9f2);
    border-left: 6px solid #e83e8c;
    border-radius: 18px;
    padding: 30px 35px;
    margin: 12px 0 20px 0;
    box-shadow: 0 8px 24px rgba(232, 62, 140, 0.15);
    position: relative;
    z-index: 1;
}
.quote-box .q {
    font-family: 'Playfair Display', serif;
    font-style: italic;
    font-size: 24px;
    color: #8c1c52;
    line-height: 1.6;
}
.quote-box .by {
    margin-top: 12px;
    color: #d6478a;
    font-size: 13px;
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* ---------- Love letter ---------- */
.letter {
    background: #fffafc;
    border: 1px dashed #ff8fbb;
    border-radius: 20px;
    padding: 35px;
    font-family: 'Playfair Display', serif;
    font-size: 18px;
    line-height: 1.9;
    color: #5a2340;
    position: relative;
    z-index: 1;
}
.letter .sign {
    font-family: 'Great Vibes', cursive;
    font-size: 34px;
    color: #c2185b;
    margin-top: 18px;
}

/* ---------- Buttons ---------- */
div.stButton > button {
    background: linear-gradient(135deg, #ff6fa5, #e83e8c);
    color: white;
    border: none;
    border-radius: 999px;
    padding: 10px 28px;
    font-weight: 600;
    box-shadow: 0 6px 16px rgba(232, 62, 140, 0.35);
}
div.stButton > button:hover {
    background: linear-gradient(135deg, #e83e8c, #c2185b);
    color: white;
}

/* ---------- Footer ---------- */
.footer {
    text-align: center;
    padding: 40px 10px 20px 10px;
    color: #a3205a;
    font-size: 13px;
    letter-spacing: 2px;
    position: relative;
    z-index: 1;
}
.footer-heart {
    font-size: 36px;
    color: #e83e8c;
    animation: beat 1.4s infinite;
}
@keyframes beat {
    0%, 100% { transform: scale(1); }
    50%      { transform: scale(1.25); }
}
</style>

<div class="hearts">
    <span>♥</span><span>♡</span><span>♥</span><span>♡</span>
    <span>♥</span><span>♡</span><span>♥</span><span>♡</span>
</div>
""",
    unsafe_allow_html=True
)

# ------------------------- DATA -------------------------
QUOTES = [
    "With you, every ordinary day feels like a love story I never want to end.",
    "Love is not just the words we say, it is the way we choose each other, every single day.",
    "You are my calm, my home, and my favorite place to be.",
    "In your eyes, I found a love that feels like forever.",
    "To love you is easy. To understand you is my joy. To stay beside you is my promise.",
    "Your heart is the only place where I never feel lost.",
    "Loyalty is my love, spoken in a language that never fades.",
    "Respect is how love shows it will last, and with you, it always will.",
    "If I had to choose again, I would still choose you, in every lifetime.",
    "Together, we are not two halves but two whole hearts, beating as one.",
    "You make my heart feel safe, my soul feel seen, and my life feel complete.",
    "Every sunrise is sweeter because I get to share it with you.",
]

PILLARS = [
    ("💖", "Love",
     "A love that is gentle, deep and true. It grows softer and stronger with every passing day."),
    ("🤝", "Mutual Understanding",
     "Listening with the heart, speaking with kindness, and holding each other through every mood and moment."),
    ("🛡️", "Loyalty",
     "Choosing each other in good times and hard times, with a promise that never wavers."),
    ("🌹", "Respect",
     "Honoring who you are, your dreams, your voice and your space. Real love always begins here."),
]

# ------------------------- HERO -------------------------
st.markdown(
    """
<div class="hero">
    <div class="script">with all my heart</div>
    <h1>Forever, Kiran ♡</h1>
    <p>A little corner of the world made only for you, filled with the love, care and promises I hold closest to my heart.</p>
    <div class="slogan">
        <span>Love</span><span>Mutual Understanding</span><span>Loyalty</span><span>Respect</span>
    </div>
</div>
""",
    unsafe_allow_html=True
)

st.markdown('<div class="ornament">♡ ✦ ♡</div>', unsafe_allow_html=True)

# ------------------------- INTRO -------------------------
st.markdown(
    """
<div class="section-heading">
    <div class="eyebrow">Our Story</div>
    <h2>Where Our Hearts Meet</h2>
</div>
""",
    unsafe_allow_html=True
)

st.markdown(
    """
<div class="intro-card">
    <h3>Dear Kiran,</h3>
    <p>
        Some people walk into your life and quietly turn it into something beautiful.
        You are that person for me. Everything here is built on four simple promises:
        to love you honestly, to understand you deeply, to stay loyal always,
        and to respect you in every way.
    </p>
</div>
""",
    unsafe_allow_html=True
)

# ------------------------- PILLARS -------------------------
st.markdown(
    """
<div class="section-heading">
    <div class="eyebrow">Our Foundation</div>
    <h2>The Four Promises of Our Love</h2>
</div>
""",
    unsafe_allow_html=True
)

cols = st.columns(4)
for col, (icon, title, text) in zip(cols, PILLARS):
    with col:
        st.markdown(
            f"""
<div class="pillar-card">
    <div class="icon">{icon}</div>
    <h3>{title}</h3>
    <p>{text}</p>
</div>
""",
            unsafe_allow_html=True
        )

st.markdown('<div class="ornament">♡ ✦ ♡</div>', unsafe_allow_html=True)

# ------------------------- QUOTES -------------------------
st.markdown(
    """
<div class="section-heading">
    <div class="eyebrow">Words From My Heart</div>
    <h2>Romantic Whispers</h2>
</div>
""",
    unsafe_allow_html=True
)

if "quote" not in st.session_state:
    st.session_state.quote = random.choice(QUOTES)

left, mid, right = st.columns([1, 3, 1])
with mid:
    st.markdown(
        f"""
<div class="quote-box">
    <div class="q">“{st.session_state.quote}”</div>
    <div class="by">— For Kiran, with love</div>
</div>
""",
        unsafe_allow_html=True
    )
    if st.button("💌 Another love note"):
        options = [q for q in QUOTES if q != st.session_state.quote]
        st.session_state.quote = random.choice(options)
        st.rerun()

# ------------------------- MEMORIES -------------------------
st.markdown(
    """
<div class="section-heading">
    <div class="eyebrow">Little Moments</div>
    <h2>Memories I Treasure</h2>
</div>
""",
    unsafe_allow_html=True
)

m1, m2, m3 = st.columns(3)
with m1:
    st.markdown(
        """
<div class="memory-card">
    <h3>✨ Your Smile</h3>
    <p>The simplest thing in the world, yet it can turn my hardest day into the softest one.</p>
</div>
""",
        unsafe_allow_html=True
    )
with m2:
    st.markdown(
        """
<div class="memory-card">
    <h3>🌙 Our Conversations</h3>
    <p>Late talks, little laughs and quiet silences, each one a place where I feel closest to you.</p>
</div>
""",
        unsafe_allow_html=True
    )
with m3:
    st.markdown(
        """
<div class="memory-card">
    <h3>🌸 Your Kindness</h3>
    <p>The gentle way you care for the world is the reason I fall for you again and again.</p>
</div>
""",
        unsafe_allow_html=True
    )

# ------------------------- LOVE LETTER -------------------------
st.markdown(
    """
<div class="section-heading">
    <div class="eyebrow">A Letter For You</div>
    <h2>My Promise to You</h2>
</div>
""",
    unsafe_allow_html=True
)

st.markdown(
    """
<div class="letter">
    My dearest Kiran,<br><br>
    I promise to love you without conditions, to listen to understand and not only to reply,
    to stay loyal when life gets loud, and to respect you as the beautiful soul you are.
    Whatever tomorrow brings, I want to face it holding your hand.<br><br>
    You are my today, my tomorrow and my always.
    <div class="sign">Forever yours</div>
</div>
""",
    unsafe_allow_html=True
)

# ------------------------- FOOTER -------------------------
st.markdown(
    """
<div class="footer">
    <div class="footer-heart">♥</div>
    LOVE &nbsp;•&nbsp; MUTUAL UNDERSTANDING &nbsp;•&nbsp; LOYALTY &nbsp;•&nbsp; RESPECT
    <br><br>
    Made with love, for Kiran. Forever.
</div>
""",
    unsafe_allow_html=True
)

