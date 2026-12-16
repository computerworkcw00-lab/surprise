import random
from datetime import date
import streamlit as st

st.set_page_config(
    page_title="Forever, Kiran ♡",
    page_icon="💖",
    layout="wide",
)

# Use fragments (if available) so shuffling a quote doesn't reset the active tab
_fragment = getattr(st, "fragment", None) or getattr(st, "experimental_fragment", None)
if _fragment is None:
    def _fragment(f):
        return f

# ------------------------- CUSTOM CSS -------------------------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600&family=Great+Vibes&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* hide streamlit chrome */
#MainMenu, footer, header[data-testid="stHeader"] { visibility: hidden; height: 0; }
.block-container { padding-top: 1.5rem; max-width: 1150px; }

.stApp {
    background:
        radial-gradient(circle at 12% 8%, rgba(255, 182, 213, 0.55) 0%, transparent 40%),
        radial-gradient(circle at 88% 20%, rgba(255, 214, 232, 0.8) 0%, transparent 38%),
        radial-gradient(circle at 50% 100%, rgba(244, 143, 177, 0.35) 0%, transparent 45%),
        linear-gradient(180deg, #fff3f8 0%, #ffe6f0 55%, #fff8fb 100%);
    color: #4a1d33;
}

h1, h2, h3, h4 {
    font-family: 'Cormorant Garamond', serif;
    color: #9c1c55;
}

/* ---------- Floating hearts & petals ---------- */
.hearts {
    position: fixed; inset: 0;
    pointer-events: none; overflow: hidden; z-index: 0;
}
.hearts span {
    position: absolute; bottom: -50px;
    color: #ff7eb3; opacity: 0.5;
    animation: floatUp linear infinite;
}
.hearts span:nth-child(1)  { left: 4%;  font-size: 22px; animation-duration: 15s; animation-delay: 0s; }
.hearts span:nth-child(2)  { left: 13%; font-size: 32px; animation-duration: 19s; animation-delay: 3s; }
.hearts span:nth-child(3)  { left: 24%; font-size: 18px; animation-duration: 13s; animation-delay: 6s; }
.hearts span:nth-child(4)  { left: 36%; font-size: 26px; animation-duration: 17s; animation-delay: 1s; }
.hearts span:nth-child(5)  { left: 48%; font-size: 20px; animation-duration: 16s; animation-delay: 4s; }
.hearts span:nth-child(6)  { left: 60%; font-size: 34px; animation-duration: 20s; animation-delay: 2s; }
.hearts span:nth-child(7)  { left: 72%; font-size: 24px; animation-duration: 14s; animation-delay: 7s; }
.hearts span:nth-child(8)  { left: 83%; font-size: 28px; animation-duration: 18s; animation-delay: 5s; }
.hearts span:nth-child(9)  { left: 92%; font-size: 20px; animation-duration: 15s; animation-delay: 8s; }
.hearts span:nth-child(10) { left: 30%; font-size: 16px; animation-duration: 21s; animation-delay: 10s; }
@keyframes floatUp {
    0%   { transform: translateY(0) rotate(0deg) translateX(0); opacity: 0; }
    10%  { opacity: 0.6; }
    50%  { transform: translateY(-55vh) rotate(15deg) translateX(18px); }
    100% { transform: translateY(-115vh) rotate(-20deg) translateX(-12px); opacity: 0; }
}

/* ---------- Hero ---------- */
.hero {
    background:
        radial-gradient(circle at 20% 20%, rgba(255,255,255,0.22) 0%, transparent 35%),
        radial-gradient(circle at 85% 80%, rgba(255,255,255,0.15) 0%, transparent 40%),
        linear-gradient(135deg, #ff7fb0 0%, #e83e8c 50%, #b3124f 100%);
    color: white;
    padding: 75px 25px 65px 25px;
    border-radius: 32px;
    text-align: center;
    box-shadow: 0 22px 55px rgba(200, 30, 100, 0.35);
    position: relative; z-index: 1;
    overflow: hidden;
}
.hero::before, .hero::after {
    content: "♥";
    position: absolute; color: rgba(255,255,255,0.12);
}
.hero::before { font-size: 170px; top: -35px; left: 22px; transform: rotate(-14deg); }
.hero::after  { font-size: 130px; bottom: -30px; right: 28px; transform: rotate(16deg); }
.hero .script {
    font-family: 'Great Vibes', cursive;
    font-size: 36px; color: #ffe3ee; margin-bottom: 0;
}
.hero h1 {
    color: white;
    font-family: 'Cormorant Garamond', serif;
    font-weight: 600; font-style: italic;
    font-size: 78px; line-height: 1.05;
    margin: 0 0 14px 0;
    text-shadow: 0 4px 24px rgba(120, 0, 50, 0.3);
}
.hero p {
    color: #fff0f6; font-size: 18px; line-height: 1.7;
    max-width: 640px; margin: 0 auto;
}
.chips { margin-top: 26px; }
.chips span {
    display: inline-block; margin: 5px;
    padding: 8px 20px;
    border: 1px solid rgba(255,255,255,0.6);
    border-radius: 999px;
    background: rgba(255,255,255,0.16);
    font-size: 14px; font-weight: 500;
    backdrop-filter: blur(4px);
}

/* ---------- Tabs ---------- */
div[data-baseweb="tab-list"] {
    gap: 8px;
    background: rgba(255,255,255,0.7);
    backdrop-filter: blur(8px);
    padding: 10px 12px;
    border-radius: 999px;
    border: 1px solid #ffc2da;
    box-shadow: 0 10px 28px rgba(232, 62, 140, 0.15);
    margin: 28px 0 8px 0;
    justify-content: center;
    flex-wrap: wrap;
    position: relative; z-index: 2;
}
button[data-baseweb="tab"] {
    background: transparent;
    border-radius: 999px;
    padding: 10px 22px;
    height: auto;
    font-family: 'DM Sans', sans-serif;
    font-weight: 600; font-size: 15px;
    color: #a3205a;
    transition: all 0.25s ease;
}
button[data-baseweb="tab"]:hover {
    background: #ffe0ed; color: #c2185b;
}
button[data-baseweb="tab"][aria-selected="true"] {
    background: linear-gradient(135deg, #ff6fa5, #d81b73);
    color: #ffffff;
    box-shadow: 0 6px 16px rgba(216, 27, 115, 0.4);
}
div[data-baseweb="tab-highlight"], div[data-baseweb="tab-border"] { display: none; }

/* ---------- Section headings ---------- */
.section-heading {
    text-align: center; margin: 34px 0 18px 0;
    position: relative; z-index: 1;
}
.section-heading .script {
    font-family: 'Great Vibes', cursive;
    font-size: 30px; color: #d6478a; line-height: 1;
}
.section-heading h2 {
    font-size: 44px; margin: 2px 0 0 0; font-weight: 600;
}
.ornament {
    color: #ff6fa5; text-align: center;
    font-size: 22px; letter-spacing: 8px;
    margin: 10px 0; position: relative; z-index: 1;
}

/* ---------- Cards ---------- */
.card {
    background: rgba(255,255,255,0.88);
    color: #4a1d33;
    padding: 28px;
    border-radius: 24px;
    margin-bottom: 18px;
    border: 1px solid #ffc2da;
    box-shadow: 0 10px 28px rgba(232, 62, 140, 0.12);
    position: relative; z-index: 1;
    line-height: 1.75;
}
.card h3 { margin-top: 0; font-size: 28px; }
.card p  { font-size: 16px; color: #5d2c44; margin-bottom: 0; }

.overview-card {
    text-align: center;
    min-height: 235px;
    background: linear-gradient(160deg, #ffffff 0%, #ffeaf3 100%);
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}
.overview-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 18px 36px rgba(232, 62, 140, 0.25);
}
.overview-card .icon { font-size: 44px; }
.overview-card h3 { margin: 8px 0 6px 0; font-size: 26px; }
.overview-card p  { font-size: 14.5px; }

.hint {
    text-align: center; color: #b04a7c;
    font-style: italic; font-size: 15px;
    margin-top: 6px; position: relative; z-index: 1;
}

/* ---------- Pillar page hero ---------- */
.pillar-hero {
    text-align: center;
    padding: 46px 28px 38px 28px;
    border-radius: 30px;
    background: linear-gradient(145deg, #fff 0%, #ffe3ee 100%);
    border: 1px solid #ffb6d3;
    box-shadow: 0 16px 40px rgba(232, 62, 140, 0.18);
    position: relative; z-index: 1; overflow: hidden;
}
.pillar-hero .big-icon {
    font-size: 64px;
    display: inline-block;
    animation: beat 2.2s infinite;
}
.pillar-hero .script {
    font-family: 'Great Vibes', cursive;
    font-size: 32px; color: #d6478a; margin-top: 4px;
}
.pillar-hero h2 {
    font-size: 54px; font-style: italic; margin: 0 0 10px 0;
}
.pillar-hero p {
    max-width: 680px; margin: 0 auto;
    font-size: 17px; line-height: 1.85; color: #5d2c44;
}

.point-card {
    background: #ffffff;
    border: 1px solid #ffc2da;
    border-top: 5px solid #e83e8c;
    border-radius: 20px;
    padding: 22px;
    min-height: 175px;
    box-shadow: 0 8px 22px rgba(232, 62, 140, 0.12);
    position: relative; z-index: 1;
    margin-bottom: 14px;
}
.point-card .emoji { font-size: 28px; }
.point-card h4 { margin: 6px 0 6px 0; font-size: 22px; }
.point-card p  { margin: 0; font-size: 14.5px; line-height: 1.7; color: #6b3a52; }

/* ---------- Quotes ---------- */
.quote-box {
    background: linear-gradient(135deg, #ffffff, #ffe9f2);
    border-radius: 26px;
    padding: 42px 46px 34px 46px;
    margin: 10px 0 14px 0;
    box-shadow: 0 14px 36px rgba(232, 62, 140, 0.2);
    border: 1px solid #ffc2da;
    position: relative; z-index: 1;
    text-align: center;
}
.quote-box::before {
    content: "“";
    position: absolute; top: -8px; left: 24px;
    font-family: 'Cormorant Garamond', serif;
    font-size: 120px; color: #ff9cc2; line-height: 1;
}
.quote-box .q {
    font-family: 'Cormorant Garamond', serif;
    font-style: italic; font-weight: 500;
    font-size: 30px; line-height: 1.5; color: #8c1c52;
}
.quote-box .by {
    margin-top: 16px;
    font-family: 'Great Vibes', cursive;
    font-size: 24px; color: #d6478a;
}

.mini-quote {
    background: rgba(255,255,255,0.85);
    border-left: 4px solid #ff6fa5;
    border-radius: 14px;
    padding: 16px 20px;
    margin-bottom: 12px;
    font-family: 'Cormorant Garamond', serif;
    font-style: italic; font-size: 19px; line-height: 1.55;
    color: #7a1f4a;
    box-shadow: 0 5px 14px rgba(232, 62, 140, 0.1);
    position: relative; z-index: 1;
}

/* ---------- Promise ---------- */
.promise {
    text-align: center;
    background: linear-gradient(135deg, #ff7fb0, #d81b73);
    color: #fff;
    border-radius: 24px;
    padding: 30px 28px;
    margin-top: 22px;
    box-shadow: 0 14px 34px rgba(216, 27, 115, 0.3);
    position: relative; z-index: 1;
}
.promise .label {
    font-family: 'Great Vibes', cursive;
    font-size: 30px; color: #ffe3ee;
}
.promise p {
    font-family: 'Cormorant Garamond', serif;
    font-size: 25px; line-height: 1.55;
    margin: 4px auto 0 auto; max-width: 700px;
    font-style: italic; color: #fff;
}

/* ---------- Love letter ---------- */
.letter {
    background:
        repeating-linear-gradient(180deg, transparent 0, transparent 37px, rgba(255,143,187,0.18) 38px),
        #fffafc;
    border: 1px solid #ffb6d3;
    border-radius: 8px 28px 28px 28px;
    padding: 44px 48px;
    font-family: 'Cormorant Garamond', serif;
    font-size: 23px; line-height: 38px;
    color: #5a2340;
    max-width: 780px; margin: 0 auto;
    box-shadow: 0 18px 44px rgba(232, 62, 140, 0.2);
    position: relative; z-index: 1;
}
.letter .sign {
    font-family: 'Great Vibes', cursive;
    font-size: 40px; color: #c2185b;
    margin-top: 14px; text-align: right;
}

/* ---------- Buttons ---------- */
div.stButton > button {
    background: linear-gradient(135deg, #ff6fa5, #e83e8c);
    color: white; border: none;
    border-radius: 999px;
    padding: 11px 30px;
    font-weight: 600; font-size: 15px;
    box-shadow: 0 8px 20px rgba(232, 62, 140, 0.35);
    transition: all 0.25s ease;
}
div.stButton > button:hover {
    background: linear-gradient(135deg, #e83e8c, #b3124f);
    color: white; transform: translateY(-2px);
    box-shadow: 0 12px 26px rgba(232, 62, 140, 0.45);
}
div.stButton > button:focus-visible { outline: 3px solid #ffd0e3; }
div.stButton { text-align: center; }

/* ---------- Footer ---------- */
.footer {
    text-align: center; padding: 44px 10px 20px 10px;
    color: #a3205a; font-size: 13px; letter-spacing: 2px;
    position: relative; z-index: 1;
}
.footer-heart {
    font-size: 40px; color: #e83e8c;
    animation: beat 1.4s infinite;
}
@keyframes beat {
    0%, 100% { transform: scale(1); }
    50%      { transform: scale(1.2); }
}

/* ---------- Surprise ---------- */
.gift-wrap {
    text-align: center; padding: 50px 20px 20px 20px;
    position: relative; z-index: 1;
}
.gift {
    font-size: 130px; display: inline-block;
    animation: shake 2.4s ease-in-out infinite;
    filter: drop-shadow(0 14px 22px rgba(216, 27, 115, 0.35));
}
@keyframes shake {
    0%, 60%, 100% { transform: rotate(0deg) scale(1); }
    65% { transform: rotate(-9deg) scale(1.06); }
    72% { transform: rotate(9deg) scale(1.06); }
    79% { transform: rotate(-6deg) scale(1.04); }
    86% { transform: rotate(5deg) scale(1.02); }
}
.gift-wrap h2 { font-size: 44px; font-style: italic; margin: 6px 0; }
.gift-wrap p  { color: #6b3a52; font-size: 17px; }

.reveal {
    text-align: center;
    background:
        radial-gradient(circle at 15% 20%, rgba(255,255,255,0.25) 0%, transparent 35%),
        linear-gradient(135deg, #ff7fb0 0%, #e83e8c 50%, #b3124f 100%);
    color: #fff; border-radius: 32px;
    padding: 60px 26px;
    box-shadow: 0 22px 55px rgba(200, 30, 100, 0.38);
    position: relative; z-index: 1;
}
.reveal .script { font-family: 'Great Vibes', cursive; font-size: 34px; color: #ffe3ee; }
.reveal .year {
    font-family: 'Cormorant Garamond', serif;
    font-size: 110px; font-weight: 600; font-style: italic; line-height: 1;
    text-shadow: 0 4px 24px rgba(120, 0, 50, 0.3);
}
.reveal h2 { color: #fff; font-size: 40px; margin: 6px 0 14px 0; font-style: italic; }
.reveal p  { max-width: 640px; margin: 0 auto; font-size: 18px; line-height: 1.8; color: #fff0f6; }

.tiles { display: flex; flex-wrap: wrap; gap: 14px; justify-content: center; margin: 8px 0 4px 0; position: relative; z-index: 1; }
.tile {
    background: #fff; border: 1px solid #ffc2da; border-radius: 20px;
    padding: 20px 26px; min-width: 150px; text-align: center;
    box-shadow: 0 8px 22px rgba(232, 62, 140, 0.15);
}
.tile .num { font-family: 'Cormorant Garamond', serif; font-size: 48px; font-weight: 700; color: #c2185b; line-height: 1; }
.tile .lbl { font-size: 13px; color: #a3205a; margin-top: 6px; font-weight: 600; }

.month-card {
    background: #fff; border: 1px solid #ffc2da; border-radius: 18px;
    padding: 18px 20px; margin-bottom: 14px; min-height: 140px;
    box-shadow: 0 6px 18px rgba(232, 62, 140, 0.1);
    position: relative; z-index: 1;
}
.month-card .m { font-family: 'Great Vibes', cursive; font-size: 26px; color: #d6478a; line-height: 1; }
.month-card p { margin: 6px 0 0 0; font-size: 14.5px; line-height: 1.65; color: #5d2c44; }

.yes-box {
    text-align: center; background: #fff; border: 2px dashed #ff8fbb;
    border-radius: 26px; padding: 34px 24px; margin-top: 10px;
    position: relative; z-index: 1;
}
.yes-box h3 { font-size: 34px; font-style: italic; margin: 0 0 6px 0; }
.yes-box p  { color: #6b3a52; font-size: 16px; }

/* ---------- Mobile ---------- */
@media (max-width: 700px) {
    .hero h1 { font-size: 48px; }
    .reveal .year { font-size: 76px; }
    .gift { font-size: 100px; }
    .hero { padding: 50px 18px; }
    .section-heading h2 { font-size: 34px; }
    .pillar-hero h2 { font-size: 40px; }
    .quote-box { padding: 38px 24px 28px 24px; }
    .quote-box .q { font-size: 24px; }
    .letter { padding: 30px 22px; font-size: 20px; }
    button[data-baseweb="tab"] { padding: 8px 14px; font-size: 13px; }
}
@media (prefers-reduced-motion: reduce) {
    .hearts span, .footer-heart, .pillar-hero .big-icon { animation: none; }
}
</style>

<div class="hearts">
    <span>♥</span><span>♡</span><span>♥</span><span>♡</span><span>♥</span>
    <span>♡</span><span>♥</span><span>♡</span><span>♥</span><span>♡</span>
</div>
""",
    unsafe_allow_html=True,
)

# ------------------------- SURPRISE SETTINGS -------------------------
# CHANGE THIS to your real engagement date (year, month, day)
ENGAGEMENT_DATE = date(2025, 12, 20)

MONTHS = [
    ("Month 1", "The day we said yes to forever. My heart has never been so sure."),
    ("Month 2", "Little by little, I found new reasons to smile every time I thought of you."),
    ("Month 3", "I learned that home is not a place. It is the sound of your voice."),
    ("Month 4", "Even the busiest days felt lighter because I knew you were mine."),
    ("Month 5", "I fell in love with the way you care, quietly and completely."),
    ("Month 6", "Halfway through our first year, and I would choose you all over again."),
    ("Month 7", "Our silences became my favorite kind of conversation."),
    ("Month 8", "You turned ordinary moments into memories I will keep forever."),
    ("Month 9", "Every dream I have about the future now has you in it."),
    ("Month 10", "I realised love isn't loud. It is you, staying beside me, every day."),
    ("Month 11", "Almost a year, and my heart still skips when I see your name."),
    ("Month 12", "One year of us. And this is only the beginning."),
]

REASONS = [
    "The way you make my hardest days feel soft.",
    "Your kindness, which reaches everyone around you.",
    "The comfort I feel when I hear your voice.",
    "Your strength, even when you don't realise you have it.",
    "How you make me want to be a better person.",
    "Because with you, I am simply home.",
]

# ------------------------- DATA -------------------------
PILLARS = {
    "love": {
        "tab": "💖 Love",
        "icon": "💖",
        "script": "the heart of everything",
        "title": "Love",
        "description": (
            "Love is the quiet way you turn an ordinary day into something warm. "
            "It is gentle, deep and true, and it grows softer and stronger with every "
            "passing day. With you, love is not only a feeling. It is a choice I get "
            "to make again and again, and I would make it in every lifetime."
        ),
        "points": [
            ("🌷", "Gentle", "I love you softly, with patience, tenderness and care in the smallest things."),
            ("🌅", "Daily", "Not just on special days, but in every sunrise, every message and every goodnight."),
            ("♾️", "Lasting", "A love that doesn't fade with time, it only becomes deeper and more certain."),
        ],
        "quotes": [
            "With you, every ordinary day feels like a love story I never want to end.",
            "Love is not just the words we say, it is the way we choose each other, every single day.",
            "In your eyes, I found a love that feels like forever.",
            "To love you is easy. To understand you is my joy. To stay beside you is my promise.",
            "Every sunrise is sweeter because I get to share it with you.",
            "You are my calm, my home, and my favorite place to be.",
        ],
        "promise": "I promise to love you honestly, tenderly and without conditions, today and always.",
    },
    "understanding": {
        "tab": "🤝 Understanding",
        "icon": "🤝",
        "script": "two hearts, one rhythm",
        "title": "Mutual Understanding",
        "description": (
            "Understanding is listening with the heart and speaking with kindness. "
            "It means holding each other through every mood and moment, and "
            "choosing to understand before we judge. When we understand each other, "
            "even silence feels like conversation."
        ),
        "points": [
            ("👂", "Listening", "I listen to understand you, not only to reply."),
            ("🕊️", "Kindness", "Even when we disagree, I will speak softly and with care."),
            ("🌙", "Patience", "On your quiet days and your loud days, I am here, and I am not going anywhere."),
        ],
        "quotes": [
            "Your heart is the only place where I never feel lost.",
            "You make my heart feel safe, my soul feel seen, and my life feel complete.",
            "Together, we are not two halves but two whole hearts, beating as one.",
            "The best conversations with you are the ones where words aren't even needed.",
            "To understand you is my favorite way of loving you.",
            "With you, I never have to pretend. I can simply be me.",
        ],
        "promise": "I promise to listen with patience, to speak with kindness, and to always try to see the world through your eyes.",
    },
    "loyalty": {
        "tab": "🛡️ Loyalty",
        "icon": "🛡️",
        "script": "always yours",
        "title": "Loyalty",
        "description": (
            "Loyalty is choosing each other in good times and hard times, with a "
            "promise that never wavers. It is trust you can rest your whole heart on, "
            "and the certainty that whatever life brings, you will never face it alone."
        ),
        "points": [
            ("🔒", "Trust", "My word to you is something you can always hold on to."),
            ("⚓", "Steady", "When life gets loud and uncertain, I will be the one who stays."),
            ("💍", "Devoted", "My eyes, my heart and my future all point to one person: you."),
        ],
        "quotes": [
            "Loyalty is my love, spoken in a language that never fades.",
            "If I had to choose again, I would still choose you, in every lifetime.",
            "When the world changes, my promise to you stays the same.",
            "Loyalty is loving you the same on the days nobody is watching.",
            "I don't look for anyone else, because everything I need is already you.",
            "Storms may come, but my place is always by your side.",
        ],
        "promise": "I promise to stay true and steady, in joy and in hardship, and to choose you every single day.",
    },
    "respect": {
        "tab": "🌹 Respect",
        "icon": "🌹",
        "script": "where real love begins",
        "title": "Respect",
        "description": (
            "Respect is honoring who you are: your dreams, your voice and your space. "
            "It is the foundation that lets love grow without fear. "
            "I admire you not only as the one I love, but as the strong, "
            "beautiful person you are."
        ),
        "points": [
            ("🌟", "Your dreams", "I will always cheer for your goals as proudly as if they were mine."),
            ("🗣️", "Your voice", "Your thoughts and feelings matter, and they will always be heard."),
            ("🏡", "Your space", "Love that gives you room to breathe is love that truly lasts."),
        ],
        "quotes": [
            "Respect is how love shows it will last, and with you, it always will.",
            "I love you for who you are, and I admire you for who you are becoming.",
            "Your dreams are safe with me, and I will protect them like my own.",
            "The greatest compliment I can give you is to treat you with honor, every day.",
            "Real love never makes you smaller. It helps you shine.",
            "I will always see you as an equal, a partner and my greatest inspiration.",
        ],
        "promise": "I promise to honor your dreams, hear your voice, and respect you in every word and every action.",
    },
}

# ------------------------- HELPERS -------------------------
def _next_quote(key: str, quotes: list):
    current = st.session_state.get(key)
    options = [q for q in quotes if q != current] or quotes
    st.session_state[key] = random.choice(options)


@_fragment
def render_pillar(key: str):
    p = PILLARS[key]
    state_key = f"quote_{key}"
    if state_key not in st.session_state:
        st.session_state[state_key] = random.choice(p["quotes"])

    # Description
    st.markdown(
        f"""
<div class="pillar-hero">
    <div class="big-icon">{p['icon']}</div>
    <div class="script">{p['script']}</div>
    <h2>{p['title']}</h2>
    <p>{p['description']}</p>
</div>
""",
        unsafe_allow_html=True,
    )

    # What it means
    st.markdown(
        f"""
<div class="section-heading">
    <div class="script">what it means to us</div>
    <h2>{p['title']}, in three ways</h2>
</div>
""",
        unsafe_allow_html=True,
    )
    cols = st.columns(3)
    for col, (emoji, head, text) in zip(cols, p["points"]):
        with col:
            st.markdown(
                f"""
<div class="point-card">
    <div class="emoji">{emoji}</div>
    <h4>{head}</h4>
    <p>{text}</p>
</div>
""",
                unsafe_allow_html=True,
            )

    # Featured quote
    st.markdown(
        """
<div class="section-heading">
    <div class="script">words from my heart</div>
    <h2>A Note About This</h2>
</div>
""",
        unsafe_allow_html=True,
    )
    left, mid, right = st.columns([1, 6, 1])
    with mid:
        st.markdown(
            f"""
<div class="quote-box">
    <div class="q">{st.session_state[state_key]}”</div>
    <div class="by">for Kiran, with love</div>
</div>
""",
            unsafe_allow_html=True,
        )
        st.button(
            "💌 Another love note",
            key=f"btn_{key}",
            on_click=_next_quote,
            args=(state_key, p["quotes"]),
        )

    # All quotes
    st.markdown(
        f"""
<div class="section-heading">
    <div class="script">collected for you</div>
    <h2>More Whispers of {p['title']}</h2>
</div>
""",
        unsafe_allow_html=True,
    )
    qa, qb = st.columns(2)
    for i, q in enumerate(p["quotes"]):
        with (qa if i % 2 == 0 else qb):
            st.markdown(f'<div class="mini-quote">“{q}”</div>', unsafe_allow_html=True)

    # Promise
    st.markdown(
        f"""
<div class="promise">
    <div class="label">my promise</div>
    <p>{p['promise']}</p>
</div>
""",
        unsafe_allow_html=True,
    )


def _open_surprise():
    st.session_state.surprise_open = True
    st.session_state.surprise_fx = True


def _close_surprise():
    st.session_state.surprise_open = False
    st.session_state.said_yes = False


def _say_yes():
    st.session_state.said_yes = True
    st.session_state.yes_fx = True


@_fragment
def render_surprise():
    st.session_state.setdefault("surprise_open", False)
    st.session_state.setdefault("said_yes", False)

    # ---- Locked gift ----
    if not st.session_state.surprise_open:
        st.markdown(
            """
<div class="gift-wrap">
    <div class="gift">🎁</div>
    <h2>Kiran, there is something for you</h2>
    <p>I made this one just for you. Tap the button to open it.</p>
</div>
""",
            unsafe_allow_html=True,
        )
        _, mid, _ = st.columns([1, 2, 1])
        with mid:
            st.button("🎁 Open your surprise", key="open_gift", on_click=_open_surprise)
        return

    if st.session_state.get("surprise_fx"):
        st.balloons()
        st.session_state.surprise_fx = False

    # ---- Reveal ----
    st.markdown(
        """
<div class="reveal">
    <div class="script">happy anniversary, my love</div>
    <div class="year">1</div>
    <h2>Year of Being Engaged</h2>
    <p>
        A year ago you said yes, and my whole world got brighter.
        This year with you was the most beautiful one of my life.
        Thank you for every smile, every patient moment and every bit of love.
        I'd choose you again today, tomorrow and always.
    </p>
</div>
""",
        unsafe_allow_html=True,
    )

    # ---- Counter ----
    days = (date.today() - ENGAGEMENT_DATE).days
    if days >= 0:
        title, tiles = "Our Time Together as Fiancés", [
            (f"{days:,}", "days"),
            (f"{days // 7:,}", "weeks"),
            (f"{days * 24:,}", "hours"),
            (f"{days * 24 * 60:,}", "minutes"),
        ]
    else:
        title, tiles = "Counting Down to Our Anniversary", [(f"{-days:,}", "days to go")]
    st.markdown(
        f"""
<div class="section-heading">
    <div class="script">every moment counts</div>
    <h2>{title}</h2>
</div>
<div class="tiles">
    {''.join(f'<div class="tile"><div class="num">{n}</div><div class="lbl">{l}</div></div>' for n, l in tiles)}
</div>
""",
        unsafe_allow_html=True,
    )

    # ---- 12 months ----
    st.markdown(
        """
<div class="section-heading">
    <div class="script">twelve months of us</div>
    <h2>Our First Year</h2>
</div>
""",
        unsafe_allow_html=True,
    )
    cols = st.columns(3)
    for i, (m, text) in enumerate(MONTHS):
        with cols[i % 3]:
            st.markdown(
                f'<div class="month-card"><div class="m">{m}</div><p>{text}</p></div>',
                unsafe_allow_html=True,
            )

    # ---- Reasons ----
    st.markdown(
        """
<div class="section-heading">
    <div class="script">just a few of them</div>
    <h2>Why I'd Say Yes Again</h2>
</div>
""",
        unsafe_allow_html=True,
    )
    ra, rb = st.columns(2)
    for i, r in enumerate(REASONS):
        with (ra if i % 2 == 0 else rb):
            st.markdown(f'<div class="mini-quote">💗 {r}</div>', unsafe_allow_html=True)

    # ---- Final question ----
    st.markdown('<div class="ornament">♡ ✦ ♡</div>', unsafe_allow_html=True)
    if not st.session_state.said_yes:
        st.markdown(
            """
<div class="yes-box">
    <h3>One last question, Kiran</h3>
    <p>Will you keep choosing me, for every year that comes?</p>
</div>
""",
            unsafe_allow_html=True,
        )
        _, mid, _ = st.columns([1, 2, 1])
        with mid:
            st.button("💍 Yes, forever", key="say_yes", on_click=_say_yes)
    else:
        if st.session_state.get("yes_fx"):
            st.balloons()
            st.snow()
            st.session_state.yes_fx = False
        st.markdown(
            """
<div class="promise">
    <div class="label">you said yes again</div>
    <p>Then here's to year two, and to a lifetime after that. I love you, Kiran. Forever.</p>
</div>
""",
            unsafe_allow_html=True,
        )

    _, mid, _ = st.columns([1, 2, 1])
    with mid:
        st.button("↺ Close the gift", key="close_gift", on_click=_close_surprise)


# ------------------------- HERO -------------------------
st.markdown(
    """
<div class="hero">
    <div class="script">with all my heart</div>
    <h1>Forever, Kiran ♡</h1>
    <p>A little corner of the world made only for you, filled with the love, care and promises I hold closest to my heart.</p>
    <div class="chips">
        <span>Love</span><span>Mutual Understanding</span><span>Loyalty</span><span>Respect</span>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# ------------------------- TABS -------------------------
tab_home, tab_love, tab_und, tab_loy, tab_res, tab_letter, tab_surprise = st.tabs(
    [
        "🏠 Home",
        PILLARS["love"]["tab"],
        PILLARS["understanding"]["tab"],
        PILLARS["loyalty"]["tab"],
        PILLARS["respect"]["tab"],
        "💌 My Letter",
        "🎁 Surprise",
    ]
)

# ---- Home ----
with tab_home:
    st.markdown(
        """
<div class="section-heading">
    <div class="script">our story</div>
    <h2>Where Our Hearts Meet</h2>
</div>
<div class="card">
    <h3>Dear Kiran,</h3>
    <p>
        Some people walk into your life and quietly turn it into something beautiful.
        You are that person for me. Everything here is built on four simple promises:
        to love you honestly, to understand you deeply, to stay loyal always,
        and to respect you in every way.
    </p>
</div>
""",
        unsafe_allow_html=True,
    )

    st.markdown('<div class="ornament">♡ ✦ ♡</div>', unsafe_allow_html=True)

    st.markdown(
        """
<div class="section-heading">
    <div class="script">our foundation</div>
    <h2>The Four Promises of Our Love</h2>
</div>
""",
        unsafe_allow_html=True,
    )

    short = {
        "love": "A love that is gentle, deep and true, growing stronger with every passing day.",
        "understanding": "Listening with the heart and holding each other through every mood.",
        "loyalty": "Choosing each other in good times and hard times, always.",
        "respect": "Honoring your dreams, your voice and your space.",
    }
    cols = st.columns(4)
    for col, key in zip(cols, PILLARS):
        p = PILLARS[key]
        with col:
            st.markdown(
                f"""
<div class="card overview-card">
    <div class="icon">{p['icon']}</div>
    <h3>{p['title']}</h3>
    <p>{short[key]}</p>
</div>
""",
                unsafe_allow_html=True,
            )
    st.markdown(
        '<div class="hint">Open any tab above to read more and find love notes about it ♡ &nbsp;·&nbsp; and do not miss the 🎁 Surprise tab</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
<div class="section-heading">
    <div class="script">little moments</div>
    <h2>Memories I Treasure</h2>
</div>
""",
        unsafe_allow_html=True,
    )
    m1, m2, m3 = st.columns(3)
    memories = [
        ("✨", "Your Smile", "The simplest thing in the world, yet it can turn my hardest day into the softest one."),
        ("🌙", "Our Conversations", "Late talks, little laughs and quiet silences, each one a place where I feel closest to you."),
        ("🌸", "Your Kindness", "The gentle way you care for the world is the reason I fall for you again and again."),
    ]
    for col, (icon, head, text) in zip((m1, m2, m3), memories):
        with col:
            st.markdown(
                f"""
<div class="card" style="background: linear-gradient(135deg, #ffe9f2, #ffd0e3);">
    <h3>{icon} {head}</h3>
    <p>{text}</p>
</div>
""",
                unsafe_allow_html=True,
            )

# ---- Pillar tabs ----
with tab_love:
    render_pillar("love")
with tab_und:
    render_pillar("understanding")
with tab_loy:
    render_pillar("loyalty")
with tab_res:
    render_pillar("respect")

# ---- Letter ----
with tab_letter:
    st.markdown(
        """
<div class="section-heading">
    <div class="script">a letter for you</div>
    <h2>My Promise to You</h2>
</div>
<div class="letter">
    My dearest Kiran,<br>
    I promise to love you without conditions, to listen to understand and not only to reply,
    to stay loyal when life gets loud, and to respect you as the beautiful soul you are.
    Whatever tomorrow brings, I want to face it holding your hand.<br>
    You are my today, my tomorrow and my always.
    <div class="sign">Forever yours ♡</div>
</div>
""",
        unsafe_allow_html=True,
    )

# ---- Surprise ----
with tab_surprise:
    render_surprise()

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
    unsafe_allow_html=True,
)


