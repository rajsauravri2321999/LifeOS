import streamlit as st
from utils.session import init_session
from utils.theme import apply_theme

st.set_page_config(
    page_title="LifeOS",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_session()
apply_theme()

# Route based on auth state
if not st.session_state.get("authenticated"):
    from pages.auth import show_auth
    show_auth()
else:
    from pages.dashboard import show_dashboard
    show_dashboard()
