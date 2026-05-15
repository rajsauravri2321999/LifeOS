import streamlit as st

DARK_THEME = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;700;800&display=swap');

:root {
    --bg:        #0d0f14;
    --bg2:       #13161e;
    --bg3:       #1c2030;
    --border:    #2a2f42;
    --accent:    #6ee7b7;
    --accent2:   #818cf8;
    --accent3:   #f59e0b;
    --text:      #e2e8f0;
    --text-muted:#64748b;
    --danger:    #f87171;
    --card-shadow: 0 4px 24px rgba(0,0,0,0.4);
}

html, body, [data-testid="stAppViewContainer"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Syne', sans-serif;
}

[data-testid="stSidebar"] {
    background: var(--bg2) !important;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] .stMarkdown, [data-testid="stSidebar"] label,
[data-testid="stSidebar"] .stSelectbox label, [data-testid="stSidebar"] p {
    color: var(--text) !important;
}

.stButton > button {
    background: var(--accent) !important;
    color: #0d0f14 !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    padding: 0.5rem 1.5rem !important;
    transition: transform 0.15s, box-shadow 0.15s !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(110,231,183,0.35) !important;
}

.stTextInput > div > div > input,
.stSelectbox > div > div,
.stNumberInput > div > div > input,
.stTextArea > div > div > textarea {
    background: var(--bg3) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
    font-family: 'Syne', sans-serif !important;
}

.stProgress > div > div > div {
    background: var(--accent) !important;
}

.stCheckbox label { color: var(--text) !important; }

h1, h2, h3 { color: var(--text) !important; font-family: 'Syne', sans-serif !important; }

.card {
    background: var(--bg2);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    box-shadow: var(--card-shadow);
    transition: border-color 0.2s;
}
.card:hover { border-color: var(--accent); }

.stat-card {
    background: var(--bg3);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.2rem;
    text-align: center;
}
.stat-number {
    font-size: 2.2rem;
    font-weight: 800;
    color: var(--accent);
    font-family: 'Space Mono', monospace;
}
.stat-label { font-size: 0.78rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.1em; }

.badge {
    display: inline-block;
    padding: 0.2rem 0.7rem;
    border-radius: 99px;
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}
.badge-green { background: rgba(110,231,183,0.15); color: var(--accent); border: 1px solid rgba(110,231,183,0.3); }
.badge-purple { background: rgba(129,140,248,0.15); color: var(--accent2); border: 1px solid rgba(129,140,248,0.3); }
.badge-yellow { background: rgba(245,158,11,0.15); color: var(--accent3); border: 1px solid rgba(245,158,11,0.3); }

.timer-display {
    font-family: 'Space Mono', monospace;
    font-size: 4rem;
    font-weight: 700;
    color: var(--accent);
    text-align: center;
    letter-spacing: 0.05em;
}

.section-header {
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    color: var(--text-muted);
    margin: 1.5rem 0 0.75rem;
}

.habit-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: var(--bg3);
    border-radius: 10px;
    padding: 0.75rem 1rem;
    margin-bottom: 0.5rem;
    border: 1px solid var(--border);
}

.task-done { text-decoration: line-through; color: var(--text-muted) !important; }

.streak-fire { font-size: 1.4rem; }

div[data-testid="metric-container"] {
    background: var(--bg3) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 1rem !important;
}
div[data-testid="metric-container"] label { color: var(--text-muted) !important; }
div[data-testid="metric-container"] div[data-testid="stMetricValue"] { color: var(--accent) !important; }

.stRadio > div { gap: 0.5rem !important; }
.stRadio label { color: var(--text) !important; }

.sidebar-nav-btn {
    width: 100%;
    text-align: left;
    background: transparent;
    border: none;
    color: var(--text);
    padding: 0.6rem 1rem;
    border-radius: 8px;
    cursor: pointer;
    font-family: 'Syne', sans-serif;
    font-size: 0.95rem;
    transition: background 0.15s;
}
.sidebar-nav-btn:hover { background: var(--bg3); }
.sidebar-nav-btn.active { background: rgba(110,231,183,0.12); color: var(--accent); font-weight: 700; }

[data-testid="stMarkdownContainer"] p { color: var(--text) !important; }

.logo-text {
    font-family: 'Syne', sans-serif;
    font-size: 1.6rem;
    font-weight: 800;
    background: linear-gradient(135deg, var(--accent), var(--accent2));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.welcome-banner {
    background: linear-gradient(135deg, rgba(110,231,183,0.08), rgba(129,140,248,0.08));
    border: 1px solid rgba(110,231,183,0.2);
    border-radius: 16px;
    padding: 1.5rem 2rem;
    margin-bottom: 1.5rem;
}

div.stAlert { border-radius: 10px !important; }
</style>
"""

LIGHT_THEME = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;700;800&display=swap');

:root {
    --bg:        #f8fafc;
    --bg2:       #ffffff;
    --bg3:       #f1f5f9;
    --border:    #e2e8f0;
    --accent:    #059669;
    --accent2:   #6366f1;
    --accent3:   #d97706;
    --text:      #0f172a;
    --text-muted:#64748b;
    --danger:    #dc2626;
    --card-shadow: 0 4px 24px rgba(0,0,0,0.06);
}

html, body, [data-testid="stAppViewContainer"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Syne', sans-serif;
}

[data-testid="stSidebar"] {
    background: var(--bg2) !important;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] .stMarkdown, [data-testid="stSidebar"] label,
[data-testid="stSidebar"] .stSelectbox label, [data-testid="stSidebar"] p {
    color: var(--text) !important;
}

.stButton > button {
    background: var(--accent) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    padding: 0.5rem 1.5rem !important;
    transition: transform 0.15s, box-shadow 0.15s !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(5,150,105,0.3) !important;
}

.stTextInput > div > div > input,
.stSelectbox > div > div,
.stNumberInput > div > div > input,
.stTextArea > div > div > textarea {
    background: var(--bg3) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
    font-family: 'Syne', sans-serif !important;
}

.stProgress > div > div > div {
    background: var(--accent) !important;
}

.stCheckbox label { color: var(--text) !important; }
h1, h2, h3 { color: var(--text) !important; font-family: 'Syne', sans-serif !important; }

.card {
    background: var(--bg2);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    box-shadow: var(--card-shadow);
    transition: border-color 0.2s;
}
.card:hover { border-color: var(--accent); }

.stat-card {
    background: var(--bg3);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.2rem;
    text-align: center;
}
.stat-number {
    font-size: 2.2rem;
    font-weight: 800;
    color: var(--accent);
    font-family: 'Space Mono', monospace;
}
.stat-label { font-size: 0.78rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.1em; }

.badge {
    display: inline-block;
    padding: 0.2rem 0.7rem;
    border-radius: 99px;
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}
.badge-green { background: rgba(5,150,105,0.1); color: var(--accent); border: 1px solid rgba(5,150,105,0.3); }
.badge-purple { background: rgba(99,102,241,0.1); color: var(--accent2); border: 1px solid rgba(99,102,241,0.3); }
.badge-yellow { background: rgba(217,119,6,0.1); color: var(--accent3); border: 1px solid rgba(217,119,6,0.3); }

.timer-display {
    font-family: 'Space Mono', monospace;
    font-size: 4rem;
    font-weight: 700;
    color: var(--accent);
    text-align: center;
    letter-spacing: 0.05em;
}

.section-header {
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    color: var(--text-muted);
    margin: 1.5rem 0 0.75rem;
}

.habit-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: var(--bg3);
    border-radius: 10px;
    padding: 0.75rem 1rem;
    margin-bottom: 0.5rem;
    border: 1px solid var(--border);
}

.task-done { text-decoration: line-through; color: var(--text-muted) !important; }
.streak-fire { font-size: 1.4rem; }

div[data-testid="metric-container"] {
    background: var(--bg3) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 1rem !important;
}
div[data-testid="metric-container"] label { color: var(--text-muted) !important; }
div[data-testid="metric-container"] div[data-testid="stMetricValue"] { color: var(--accent) !important; }

.stRadio > div { gap: 0.5rem !important; }
.stRadio label { color: var(--text) !important; }

[data-testid="stMarkdownContainer"] p { color: var(--text) !important; }

.logo-text {
    font-family: 'Syne', sans-serif;
    font-size: 1.6rem;
    font-weight: 800;
    background: linear-gradient(135deg, var(--accent), var(--accent2));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.welcome-banner {
    background: linear-gradient(135deg, rgba(5,150,105,0.06), rgba(99,102,241,0.06));
    border: 1px solid rgba(5,150,105,0.2);
    border-radius: 16px;
    padding: 1.5rem 2rem;
    margin-bottom: 1.5rem;
}

div.stAlert { border-radius: 10px !important; }
</style>
"""

def apply_theme():
    theme = st.session_state.get("theme", "dark")
    if theme == "dark":
        st.markdown(DARK_THEME, unsafe_allow_html=True)
    else:
        st.markdown(LIGHT_THEME, unsafe_allow_html=True)
