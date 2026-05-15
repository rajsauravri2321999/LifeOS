import streamlit as st
from utils.data import save_user_data

def show_sidebar():
    with st.sidebar:
        user = st.session_state.user
        # Logo
        st.markdown("""
        <div style="padding:0.5rem 0 1rem;">
            <div style="font-family:'Syne',sans-serif;font-size:1.5rem;font-weight:800;
                 background:linear-gradient(135deg,#6ee7b7,#818cf8);
                 -webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">
                🧠 LifeOS
            </div>
        </div>
        """, unsafe_allow_html=True)

        # User card
        profession_badge = {
            "Student": "badge-purple",
            "Working Professional": "badge-green",
            "Freelancer": "badge-yellow",
            "Entrepreneur": "badge-yellow",
            "Other": "badge-purple"
        }.get(user.get("profession", "Other"), "badge-purple")

        st.markdown(f"""
        <div style="background:var(--bg3);border:1px solid var(--border);border-radius:12px;
             padding:1rem;margin-bottom:1.2rem;">
            <div style="font-weight:700;font-size:1rem;">{user['name']}</div>
            <div style="color:var(--text-muted);font-size:0.8rem;">@{user['username']} · Age {user['age']}</div>
            <div style="margin-top:0.4rem;">
                <span class="badge {profession_badge}">{user['profession']}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Theme toggle
        st.markdown("<div class='section-header'>Appearance</div>", unsafe_allow_html=True)
        theme = st.radio(
            "Theme",
            ["🌙 Dark", "☀️ Light"],
            index=0 if st.session_state.theme == "dark" else 1,
            key="theme_radio",
            label_visibility="collapsed"
        )
        new_theme = "dark" if "Dark" in theme else "light"
        if new_theme != st.session_state.theme:
            st.session_state.theme = new_theme
            st.rerun()

        st.markdown("---")

        # Navigation
        st.markdown("<div class='section-header'>Navigate</div>", unsafe_allow_html=True)
        pages = {
            "dashboard": "🏠  Dashboard",
            "habits":    "🔁  Habit Tracker",
            "tasks":     "✅  Task Manager",
            "focus":     "⏱️  Focus Timer",
            "reports":   "📊  Weekly Report",
        }
        for key, label in pages.items():
            active = st.session_state.active_page == key
            style = "background:rgba(110,231,183,0.12);color:var(--accent);font-weight:700;" if active else ""
            if st.button(label, key=f"nav_{key}", use_container_width=True):
                st.session_state.active_page = key
                st.rerun()

        st.markdown("---")

        # Save & Logout
        if st.button("💾  Save Data", use_container_width=True, key="save_btn"):
            _save(user["username"])
            st.success("Saved!")

        if st.button("🚪  Logout", use_container_width=True, key="logout_btn"):
            _save(user["username"])
            for key in ["authenticated", "user", "habits", "tasks",
                        "weekly_log", "today_habit_log", "today_task_log",
                        "active_page", "focus_running", "focus_elapsed"]:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()

def _save(username):
    save_user_data(username, {
        "habits": st.session_state.get("habits", []),
        "tasks": st.session_state.get("tasks", []),
        "weekly_log": st.session_state.get("weekly_log", {}),
        "today_habit_log": st.session_state.get("today_habit_log", {}),
        "today_task_log": st.session_state.get("today_task_log", {}),
    })
