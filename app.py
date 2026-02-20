import streamlit as st
import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

st.set_page_config(
    page_title="HERcompass",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;0,900;1,400&family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400;600&display=swap');

html, body, .stApp {
    background: #0D0B14 !important;
    font-family: 'Inter', sans-serif !important;
}

/* ── SIDEBAR MASTERPIECE ── */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #0A0612 0%,
        #0D0820 30%,
        #0A0612 60%,
        #0D0820 100%) !important;
    border-right: 1px solid rgba(168,85,247,0.12) !important;
    width: 260px !important;
}

/* Sidebar shimmer line */
[data-testid="stSidebar"]::before {
    content: '';
    position: fixed;
    top: 0;
    left: 258px;
    width: 2px;
    height: 100vh;
    background: linear-gradient(
        180deg,
        transparent 0%,
        rgba(168,85,247,0.6) 20%,
        rgba(236,72,153,0.8) 50%,
        rgba(168,85,247,0.6) 80%,
        transparent 100%);
    z-index: 999;
    animation: shimmer 4s ease-in-out infinite;
}

@keyframes shimmer {
    0%, 100% { opacity: 0.4; }
    50% { opacity: 1; }
}

/* Force all sidebar text */
[data-testid="stSidebar"] * {
    color: #6B5F8A !important;
    font-family: 'Inter', sans-serif !important;
}

[data-testid="stSidebar"] hr {
    border: none !important;
    height: 1px !important;
    background: linear-gradient(
        90deg, transparent,
        rgba(168,85,247,0.25),
        transparent) !important;
    margin: 0.6rem 0 !important;
}

/* Nav buttons — the star of the show */
[data-testid="stSidebar"] .stButton > button {
    background: transparent !important;
    border: none !important;
    border-radius: 10px !important;
    color: #4A3F6B !important;
    font-size: 0.8rem !important;
    font-weight: 400 !important;
    padding: 0.5rem 0.7rem !important;
    margin: 0.05rem 0 !important;
    text-align: left !important;
    width: 100% !important;
    box-shadow: none !important;
    transition: all 0.25s cubic-bezier(0.4,0,0.2,1) !important;
    letter-spacing: 0.2px !important;
    position: relative !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(168,85,247,0.08) !important;
    color: #E2D9F3 !important;
    transform: translateX(6px) !important;
    box-shadow: none !important;
    border-left: 2px solid #A855F7 !important;
    padding-left: 0.9rem !important;
}

/* ── GLOBAL TEXT ── */
p, span, li, label, div {
    color: #E2D9F3 !important;
    font-family: 'Inter', sans-serif !important;
}
h1, h2, h3, h4 {
    font-family: 'Playfair Display', serif !important;
    color: #F0EBF8 !important;
}

/* ── MAIN BUTTONS ── */
.stButton > button {
    background: linear-gradient(
        135deg, #7C3AED, #A855F7, #C084FC) !important;
    color: white !important;
    border: none !important;
    border-radius: 50px !important;
    padding: 0.65rem 1.5rem !important;
    font-weight: 600 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.88rem !important;
    width: 100% !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 20px rgba(124,58,237,0.35) !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 30px rgba(124,58,237,0.55) !important;
}

/* ── INPUTS ── */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(180,120,255,0.2) !important;
    border-radius: 12px !important;
    color: #E2D9F3 !important;
    font-family: 'Inter', sans-serif !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #A855F7 !important;
    box-shadow: 0 0 0 3px rgba(168,85,247,0.15) !important;
}
.stTextInput > div > div > input::placeholder,
.stTextArea > div > div > textarea::placeholder {
    color: #4A3F6B !important;
}

.stSelectbox > div > div {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(180,120,255,0.2) !important;
    border-radius: 12px !important;
    color: #E2D9F3 !important;
}
.stSelectbox svg { fill: #A855F7 !important; }

.stMultiSelect > div > div {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(180,120,255,0.2) !important;
    border-radius: 12px !important;
}

/* ── EXPANDERS ── */
.streamlit-expanderHeader {
    background: rgba(255,255,255,0.02) !important;
    border: 1px solid rgba(180,120,255,0.12) !important;
    border-radius: 12px !important;
    color: #C4B5FD !important;
}
.streamlit-expanderHeader:hover {
    border-color: rgba(180,120,255,0.35) !important;
    background: rgba(168,85,247,0.05) !important;
}
.streamlit-expanderContent {
    background: rgba(255,255,255,0.015) !important;
    border: 1px solid rgba(180,120,255,0.08) !important;
    border-top: none !important;
    border-radius: 0 0 12px 12px !important;
}

/* ── TABS ── */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(255,255,255,0.02) !important;
    border: 1px solid rgba(180,120,255,0.12) !important;
    border-radius: 50px !important;
    padding: 0.25rem !important;
}
.stTabs [data-baseweb="tab"] {
    color: #6B5F8A !important;
    border-radius: 50px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.85rem !important;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(
        135deg, #7C3AED, #A855F7) !important;
    color: white !important;
    font-weight: 600 !important;
}

/* ── PROGRESS ── */
.stProgress > div > div {
    background: linear-gradient(
        90deg, #7C3AED, #A855F7, #C084FC) !important;
    border-radius: 50px !important;
}
.stProgress > div {
    background: rgba(255,255,255,0.05) !important;
    border-radius: 50px !important;
}

.stCheckbox > label { color: #9B8EC4 !important; }

/* ── ALERTS ── */
.stSuccess > div {
    background: rgba(16,185,129,0.08) !important;
    border: 1px solid rgba(16,185,129,0.3) !important;
    border-radius: 12px !important; color: #34D399 !important;
}
.stInfo > div {
    background: rgba(139,92,246,0.08) !important;
    border: 1px solid rgba(139,92,246,0.3) !important;
    border-radius: 12px !important; color: #C4B5FD !important;
}
.stWarning > div {
    background: rgba(245,158,11,0.08) !important;
    border: 1px solid rgba(245,158,11,0.3) !important;
    border-radius: 12px !important; color: #FCD34D !important;
}
.stError > div {
    background: rgba(239,68,68,0.08) !important;
    border: 1px solid rgba(239,68,68,0.3) !important;
    border-radius: 12px !important; color: #FCA5A5 !important;
}

/* ── CARDS ── */
.purple-card {
    background: rgba(124,58,237,0.08);
    border: 1px solid rgba(124,58,237,0.25);
    border-left: 3px solid #A855F7;
    border-radius: 16px; padding: 1.5rem;
    margin-bottom: 1rem;
}
.green-card {
    background: rgba(16,185,129,0.06);
    border: 1px solid rgba(16,185,129,0.2);
    border-left: 3px solid #10B981;
    border-radius: 16px; padding: 1.5rem;
    margin-bottom: 1rem;
}
.blue-card {
    background: rgba(59,130,246,0.06);
    border: 1px solid rgba(59,130,246,0.2);
    border-left: 3px solid #3B82F6;
    border-radius: 16px; padding: 1.5rem;
    margin-bottom: 1rem;
}
.page-header {
    background: linear-gradient(
        135deg, rgba(30,10,60,0.9),
        rgba(61,26,110,0.8));
    border: 1px solid rgba(168,85,247,0.25);
    padding: 2rem 2.5rem;
    border-radius: 24px;
    margin-bottom: 2rem;
}

/* ── CHAT ── */
.chat-box {
    background: rgba(8,6,16,0.8);
    border: 1px solid rgba(180,120,255,0.15);
    border-radius: 24px; padding: 1.5rem;
    min-height: 400px; max-height: 520px;
    overflow-y: auto;
}
.user-bubble {
    background: linear-gradient(135deg, #7C3AED, #A855F7);
    color: white !important;
    padding: 0.75rem 1.1rem;
    border-radius: 18px 18px 4px 18px;
    margin: 0.5rem 0 0.5rem auto;
    max-width: 70%; width: fit-content;
    font-size: 0.9rem;
    box-shadow: 0 4px 15px rgba(124,58,237,0.3);
    word-wrap: break-word;
}
.ai-bubble {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(180,120,255,0.15);
    color: #E2D9F3 !important;
    padding: 0.75rem 1.1rem;
    border-radius: 18px 18px 18px 4px;
    margin: 0.5rem auto 0.5rem 0;
    max-width: 70%; width: fit-content;
    font-size: 0.9rem; word-wrap: break-word;
}
.chat-name-user {
    text-align: right; color: #A855F7 !important;
    font-size: 0.68rem; margin-bottom: 0.15rem;
    font-family: 'JetBrains Mono', monospace;
}
.chat-name-ai {
    text-align: left; color: #4A3F6B !important;
    font-size: 0.68rem; margin-bottom: 0.15rem;
    font-family: 'JetBrains Mono', monospace;
}

::-webkit-scrollbar { width: 3px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb {
    background: #4C1D95; border-radius: 2px; }

#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }
</style>
""", unsafe_allow_html=True)

# ── SIDEBAR ──────────────────────────────────────
with st.sidebar:

    # Logo block
    st.markdown("""
    <div style='padding: 1.5rem 0.5rem 0.8rem 0.5rem;'>
        <div style='
            display: flex;
            align-items: center;
            gap: 0.7rem;
            margin-bottom: 0.8rem;
        '>
            <div style='
                width: 38px; height: 38px;
                background: linear-gradient(135deg, #7C3AED, #EC4899);
                border-radius: 10px;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 1.2rem;
                flex-shrink: 0;
                box-shadow: 0 4px 15px rgba(124,58,237,0.4);
            '>🧭</div>
            <div>
                <div style='
                    font-family: Playfair Display, serif;
                    font-size: 1.15rem;
                    font-weight: 700;
                    color: #E2D9F3 !important;
                    line-height: 1.1;
                '>HERcompass</div>
                <div style='
                    font-family: JetBrains Mono, monospace;
                    font-size: 0.55rem;
                    color: #4A3F6B !important;
                    letter-spacing: 2px;
                    text-transform: uppercase;
                '>AI CAREER COMPASS</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # User profile pill
    situation = st.session_state.get('situation', None)
    goal = st.session_state.get('goal', None)

    if situation:
        st.markdown(f"""
        <div style='
            background: linear-gradient(
                135deg,
                rgba(124,58,237,0.15),
                rgba(236,72,153,0.1));
            border: 1px solid rgba(168,85,247,0.25);
            border-radius: 12px;
            padding: 0.7rem 0.9rem;
            margin: 0 0 0.8rem 0;
        '>
            <div style='
                font-size: 0.58rem;
                color: #4A3F6B !important;
                letter-spacing: 2px;
                text-transform: uppercase;
                font-family: JetBrains Mono, monospace;
                margin-bottom: 0.3rem;
            '>ACTIVE PROFILE</div>
            <div style='
                font-size: 0.82rem;
                color: #C084FC !important;
                font-weight: 500;
            '>{situation}</div>
            {f'<div style="font-size:0.75rem; color:#6B5F8A !important; margin-top:0.2rem;">🎯 {goal}</div>' if goal else ''}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style='
            background: rgba(255,255,255,0.02);
            border: 1px dashed rgba(168,85,247,0.2);
            border-radius: 12px;
            padding: 0.7rem 0.9rem;
            margin: 0 0 0.8rem 0;
            text-align: center;
        '>
            <div style='
                font-size: 0.75rem;
                color: #4A3F6B !important;
            '>No profile yet</div>
            <div style='
                font-size: 0.68rem;
                color: #3A3050 !important;
            '>Complete Quick Select ↓</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # Nav sections with group labels
    nav_sections = [
        {
            "label": "GET STARTED",
            "color": "#EC4899",
            "items": [
                ("💬", "Chat with AI",
                 "pages/0_chat", "#EC4899"),
                ("⚡", "Quick Select",
                 "pages/2_quick_select", "#A855F7"),
                ("📊", "My Dashboard",
                 "pages/1_dashboard", "#818CF8"),
            ]
        },
        {
            "label": "FIND RESOURCES",
            "color": "#10B981",
            "items": [
                ("🎓", "Scholarships",
                 "pages/4_scholarships", "#10B981"),
                ("💻", "Hackathons",
                 "pages/5_hackathons", "#3B82F6"),
                ("📚", "Learning Vault",
                 "pages/6_learning", "#06B6D4"),
                ("🤝", "Communities",
                 "pages/7_communities", "#10B981"),
                ("💡", "Opportunities",
                 "pages/11_opportunities", "#3B82F6"),
            ]
        },
        {
            "label": "BUILD SKILLS",
            "color": "#F59E0B",
            "items": [
                ("📈", "Skill Gap Analyzer",
                 "pages/3_skillgap", "#F59E0B"),
                ("💼", "Career Toolkit",
                 "pages/8_toolkit", "#F97316"),
            ]
        },
        {
            "label": "SPECIAL PATHS",
            "color": "#C084FC",
            "items": [
                ("🌍", "Visa Guide",
                 "pages/9_visa", "#C084FC"),
                ("🔄", "Returnships",
                 "pages/10_returnship", "#EC4899"),
            ]
        },
        {
            "label": "MY JOURNEY",
            "color": "#34D399",
            "items": [
                ("📅", "My Progress",
                 "pages/12_progress", "#34D399"),
            ]
        },
    ]

    for section in nav_sections:
        st.markdown(f"""
        <div style='
            font-family: JetBrains Mono, monospace;
            font-size: 0.55rem;
            color: {section["color"]} !important;
            letter-spacing: 2.5px;
            text-transform: uppercase;
            padding: 0.5rem 0.2rem 0.3rem 0.2rem;
            opacity: 0.7;
        '>{section["label"]}</div>
        """, unsafe_allow_html=True)

        for emoji, label, page, color in section["items"]:
            # Custom styled button using markdown + button
            col_icon, col_btn = st.columns([1, 5])
            with col_icon:
                st.markdown(f"""
                <div style='
                    width: 26px; height: 26px;
                    background: rgba(255,255,255,0.04);
                    border-radius: 7px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-size: 0.85rem;
                    margin-top: 0.45rem;
                    border: 1px solid rgba(255,255,255,0.05);
                '>{emoji}</div>
                """, unsafe_allow_html=True)
            with col_btn:
                if st.button(
                        label,
                        key=f"nav_{page}",
                        use_container_width=True):
                    st.switch_page(f"{page}.py")

        st.markdown("<div style='height:0.3rem'></div>",
                    unsafe_allow_html=True)

    st.divider()

    # Bottom stats
    completed = len(st.session_state.get(
        'completed_steps', []))
    wins = len(st.session_state.get('wins', []))

    st.markdown(f"""
    <div style='
        display: flex;
        gap: 0.5rem;
        margin-bottom: 0.8rem;
    '>
        <div style='
            flex: 1;
            background: rgba(168,85,247,0.08);
            border: 1px solid rgba(168,85,247,0.15);
            border-radius: 10px;
            padding: 0.6rem;
            text-align: center;
        '>
            <div style='
                font-family: Playfair Display, serif;
                font-size: 1.3rem;
                color: #A855F7 !important;
                font-weight: 700;
                line-height: 1;
            '>{completed}</div>
            <div style='
                font-size: 0.6rem;
                color: #4A3F6B !important;
                margin-top: 0.2rem;
                letter-spacing: 0.5px;
            '>STEPS DONE</div>
        </div>
        <div style='
            flex: 1;
            background: rgba(236,72,153,0.08);
            border: 1px solid rgba(236,72,153,0.15);
            border-radius: 10px;
            padding: 0.6rem;
            text-align: center;
        '>
            <div style='
                font-family: Playfair Display, serif;
                font-size: 1.3rem;
                color: #EC4899 !important;
                font-weight: 700;
                line-height: 1;
            '>{wins}</div>
            <div style='
                font-size: 0.6rem;
                color: #4A3F6B !important;
                margin-top: 0.2rem;
                letter-spacing: 0.5px;
            '>WINS 🏆</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style='
        text-align: center;
        padding: 0.3rem 0 0.5rem 0;
    '>
        <div style='
            font-family: JetBrains Mono, monospace;
            font-size: 0.55rem;
            color: #3A3050 !important;
            letter-spacing: 2px;
            line-height: 2;
        '>
        #75HER CHALLENGE<br>
        <span style='color:#A855F7 !important;'>
        ✦ CREATEHER FEST 2026 ✦</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── MAIN CONTENT ─────────────────────────────────

# Hero
st.markdown("""
<div style='text-align:center; padding:3rem 1rem 2rem 1rem;'>
    <div style='
        width: 40px; height: 1px;
        background: linear-gradient(
            90deg, transparent,
            #A855F7, transparent);
        margin: 0 auto 1.8rem auto;
    '></div>
    <div style='
        font-size: 3.2rem;
        filter: drop-shadow(
            0 0 25px rgba(168,85,247,0.5));
        margin-bottom: 1rem;
    '>🧭</div>
    <div style='
        font-family: Playfair Display, serif;
        font-size: 4rem;
        font-weight: 900;
        background: linear-gradient(
            135deg, #E879F9, #A855F7, #818CF8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0;
        letter-spacing: -2px;
        line-height: 1;
    '>HERcompass</div>
    <div style='
        font-family: Inter, sans-serif;
        font-size: 1.05rem;
        color: #9B8EC4 !important;
        margin: 1.2rem 0 0.5rem 0;
        font-weight: 300;
    '>AI-powered career compass for women
    breaking into tech</div>
    <div style='
        font-family: Playfair Display, serif;
        font-size: 1rem;
        color: #4A3F6B !important;
        font-style: italic;
    '>"Because every woman deserves a path
    built for HER"</div>
    <div style='
        width: 40px; height: 1px;
        background: linear-gradient(
            90deg, transparent,
            #A855F7, transparent);
        margin: 1.8rem auto 0 auto;
    '></div>
</div>
""", unsafe_allow_html=True)

# Stats
c1, c2, c3 = st.columns(3, gap="small")
stats = [
    ("50%", "Women leave tech by age 35", "#F472B6"),
    ("63%", "Zero access to AI training", "#FBBF24"),
    ("33%", "Higher success with mentorship", "#34D399"),
]
for col, (number, text, color) in zip(
        [c1, c2, c3], stats):
    with col:
        st.markdown(f"""
        <div style='
            background: rgba(255,255,255,0.02);
            border: 1px solid rgba(255,255,255,0.04);
            border-top: 2px solid {color};
            border-radius: 20px;
            padding: 1.8rem 1rem;
            text-align: center;
        '>
            <div style='
                font-family: Playfair Display, serif;
                font-size: 3rem;
                font-weight: 900;
                color: {color} !important;
                line-height: 1;
            '>{number}</div>
            <div style='
                font-size: 0.8rem;
                color: #4A3F6B !important;
                margin-top: 0.5rem;
                line-height: 1.5;
            '>{text}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Entry points
st.markdown("""
<div style='
    font-family: Playfair Display, serif;
    font-size: 2rem;
    text-align: center;
    color: #F0EBF8 !important;
    margin-bottom: 1.5rem;
    font-weight: 700;
'>How would you like to begin?</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("""
    <div style='
        background: rgba(124,58,237,0.07);
        border: 1px solid rgba(124,58,237,0.22);
        border-radius: 22px; padding: 2rem;
        text-align: center; margin-bottom: 1rem;
        position: relative; overflow: hidden;
    '>
        <div style='
            position:absolute; top:0;
            left:0; right:0; height:1px;
            background:linear-gradient(
                90deg,transparent,
                #A855F7,transparent);
        '></div>
        <div style='font-size:2rem;
        margin-bottom:0.7rem;'>⚡</div>
        <div style='
            font-family: Playfair Display, serif;
            font-size: 1.5rem;
            color: #C084FC !important;
            font-weight: 700;
            margin-bottom: 0.6rem;
        '>Quick Select</div>
        <div style='
            color: #6B5F8A !important;
            font-size: 0.85rem;
            line-height: 1.7;
        '>4 clicks to your compass.<br>
        Fast, simple, powerful.<br>
        <span style='color:#9B8EC4 !important;
        font-style:italic;'>
        Ready in 30 seconds.</span></div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("⚡ Start Quick Select",
            key="quick"):
        st.switch_page("pages/2_quick_select.py")

with col2:
    st.markdown("""
    <div style='
        background: rgba(236,72,153,0.06);
        border: 1px solid rgba(236,72,153,0.2);
        border-radius: 22px; padding: 2rem;
        text-align: center; margin-bottom: 1rem;
        position: relative; overflow: hidden;
    '>
        <div style='
            position:absolute; top:0;
            left:0; right:0; height:1px;
            background:linear-gradient(
                90deg,transparent,
                #EC4899,transparent);
        '></div>
        <div style='font-size:2rem;
        margin-bottom:0.7rem;'>💬</div>
        <div style='
            font-family: Playfair Display, serif;
            font-size: 1.5rem;
            color: #F9A8D4 !important;
            font-weight: 700;
            margin-bottom: 0.6rem;
        '>Chat with AI</div>
        <div style='
            color: #6B5F8A !important;
            font-size: 0.85rem;
            line-height: 1.7;
        '>Tell your story.<br>
        Get deep personalized guidance.<br>
        <span style='color:#9B8EC4 !important;
        font-style:italic;'>
        Powered by Goose AI.</span></div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("💬 Chat with AI", key="chat"):
        st.switch_page("pages/0_chat.py")

st.markdown("<br>", unsafe_allow_html=True)

# Audiences
st.markdown("""
<div style='
    font-family: Playfair Display, serif;
    font-size: 2rem;
    text-align: center;
    color: #F0EBF8 !important;
    margin-bottom: 0.4rem;
    font-weight: 700;
'>Who is HERcompass for?</div>
<div style='text-align:center;
color:#4A3F6B !important;
font-size:0.82rem; margin-bottom:1.5rem;
'>Built for every woman breaking into tech</div>
""", unsafe_allow_html=True)

audiences = [
    ("🎓", "Students", "Starting your journey", "#EC4899"),
    ("💼", "Job Seekers", "Landing your role", "#A855F7"),
    ("🔄", "Returners", "Coming back", "#10B981"),
    ("🌍", "Immigrants", "New market", "#3B82F6"),
    ("🏳️‍🌈", "Underrepresented", "Breaking barriers", "#F59E0B"),
]
cols = st.columns(5, gap="small")
for col, (emoji, label, desc, color) in zip(
        cols, audiences):
    with col:
        st.markdown(f"""
        <div style='
            text-align: center;
            padding: 1.3rem 0.5rem;
            background: rgba(255,255,255,0.02);
            border-radius: 16px;
            border: 1px solid rgba(255,255,255,0.04);
            border-top: 2px solid {color};
        '>
            <div style='font-size:1.6rem;
            margin-bottom:0.5rem;'>{emoji}</div>
            <div style='
                font-size: 0.78rem;
                color: {color} !important;
                font-weight: 600;
                margin-bottom: 0.25rem;
            '>{label}</div>
            <div style='
                font-size: 0.68rem;
                color: #4A3F6B !important;
            '>{desc}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Features
st.markdown("""
<div style='
    font-family: Playfair Display, serif;
    font-size: 2rem;
    text-align: center;
    color: #F0EBF8 !important;
    margin-bottom: 0.4rem;
    font-weight: 700;
'>Everything in your compass</div>
<div style='text-align:center;
color:#4A3F6B !important;
font-size:0.82rem; margin-bottom:1.5rem;
'>14 powerful tools in one place</div>
""", unsafe_allow_html=True)

features = [
    ("💬", "AI Chat", "#A855F7"),
    ("🗺️", "Career Roadmap", "#EC4899"),
    ("📊", "Skill Gap ML", "#10B981"),
    ("🎓", "Scholarships", "#F59E0B"),
    ("💻", "Hackathons", "#3B82F6"),
    ("📚", "Learning Vault", "#A855F7"),
    ("🤝", "Communities", "#EC4899"),
    ("📝", "Resume AI", "#10B981"),
    ("🎤", "Interview Coach", "#F59E0B"),
    ("💼", "LinkedIn", "#3B82F6"),
    ("🌍", "Visa Navigator", "#A855F7"),
    ("🔄", "Returnships", "#EC4899"),
    ("💡", "Job Matcher", "#10B981"),
    ("📅", "Progress", "#F59E0B"),
]

for i in range(0, len(features), 7):
    cols = st.columns(7, gap="small")
    for j, col in enumerate(cols):
        idx = i + j
        if idx < len(features):
            emoji, title, color = features[idx]
            with col:
                st.markdown(f"""
                <div style='
                    text-align: center;
                    padding: 1rem 0.3rem;
                    background: rgba(255,255,255,0.02);
                    border-radius: 12px;
                    border: 1px solid rgba(255,255,255,0.04);
                    margin-bottom: 0.5rem;
                    border-bottom: 2px solid {color};
                '>
                    <div style='font-size:1.3rem;
                    margin-bottom:0.35rem;'>{emoji}</div>
                    <div style='
                        font-size: 0.68rem;
                        color: {color} !important;
                        font-weight: 600;
                    '>{title}</div>
                </div>
                """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# CTA
st.markdown("""
<div style='
    text-align: center;
    padding: 2.8rem 2rem;
    background: linear-gradient(135deg,
        rgba(124,58,237,0.07),
        rgba(236,72,153,0.05),
        rgba(16,185,129,0.04));
    border: 1px solid rgba(168,85,247,0.15);
    border-radius: 28px;
    margin-bottom: 2rem;
    position: relative; overflow: hidden;
'>
    <div style='
        position:absolute; top:0;
        left:0; right:0; height:1px;
        background:linear-gradient(
            90deg,transparent,
            #A855F7,#EC4899,transparent);
    '></div>
    <div style='
        font-family: JetBrains Mono, monospace;
        font-size: 0.6rem;
        color: #A855F7 !important;
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-bottom: 0.8rem;
    '>YOUR JOURNEY STARTS HERE</div>
    <div style='
        font-family: Playfair Display, serif;
        font-size: 2.4rem;
        color: #F0EBF8 !important;
        margin: 0 0 0.7rem 0;
        font-weight: 700;
        line-height: 1.2;
    '>Ready to find your<br>
    <span style='
        background:linear-gradient(
            135deg,#E879F9,#A855F7);
        -webkit-background-clip:text;
        -webkit-text-fill-color:transparent;
        background-clip:text;
    '>compass?</span></div>
    <div style='
        color: #4A3F6B !important;
        font-size: 0.85rem;
    '>Join women from 70+ countries
    breaking into tech</div>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("✦ Start Your Journey Now",
            key="cta"):
        st.switch_page("pages/2_quick_select.py")

st.markdown("<br>", unsafe_allow_html=True)

# Footer
st.markdown("""
<div style='
    text-align: center;
    padding: 1rem;
    border-top: 1px solid rgba(168,85,247,0.07);
'>
    <div style='
        font-family: JetBrains Mono, monospace;
        font-size: 0.58rem;
        color: #3A3050 !important;
        letter-spacing: 2px;
        text-transform: uppercase;
    '>Built with ✦ for the
    <span style='color:#A855F7 !important;'>
    #75HER CHALLENGE</span>
    — CREATEHER FEST 2026</div>
</div>
""", unsafe_allow_html=True)