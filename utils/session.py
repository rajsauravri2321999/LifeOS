import streamlit as st
from datetime import date

def init_session():
    defaults = {
        "authenticated": False,
        "user": None,
        "theme": "dark",
        "habits": [],
        "tasks": [],
        "focus_running": False,
        "focus_seconds": 1500,
        "focus_elapsed": 0,
        "active_page": "dashboard",
        "weekly_data": {},
        "today_log": {},
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val
