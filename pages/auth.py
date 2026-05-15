import streamlit as st
from utils.data import register_user, login_user, load_user_data

def show_auth():
    # Hero section
    st.markdown("""
    <div style="text-align:center; padding: 2.5rem 1rem 1rem;">
        <div style="font-family:'Syne',sans-serif; font-size:3rem; font-weight:800;
             background:linear-gradient(135deg,#6ee7b7,#818cf8);
             -webkit-background-clip:text; -webkit-text-fill-color:transparent;
             background-clip:text; margin-bottom:0.3rem;">
            🧠 LifeOS
        </div>
        <p style="color:var(--text-muted,#64748b); font-size:1.05rem; margin:0;">
            Your simple system to manage life, not just tasks.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Center the form
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        tab1, tab2 = st.tabs(["🔑 Login", "✨ Sign Up"])

        with tab1:
            st.markdown("<div class='section-header'>Welcome back</div>", unsafe_allow_html=True)
            username = st.text_input("Username", key="login_user", placeholder="your_username")
            password = st.text_input("Password", type="password", key="login_pass", placeholder="••••••••")

            if st.button("Login →", key="login_btn", use_container_width=True):
                if not username or not password:
                    st.error("Please fill in all fields.")
                else:
                    ok, user_info, msg = login_user(username, password)
                    if ok:
                        user_data = load_user_data(username)
                        st.session_state.authenticated = True
                        st.session_state.user = user_info
                        st.session_state.habits = user_data.get("habits", [])
                        st.session_state.tasks = user_data.get("tasks", [])
                        st.session_state.weekly_log = user_data.get("weekly_log", {})
                        st.session_state.today_habit_log = user_data.get("today_habit_log", {})
                        st.session_state.today_task_log = user_data.get("today_task_log", {})
                        st.success(f"Welcome back, {user_info['name']}! 🎉")
                        st.rerun()
                    else:
                        st.error(msg)

        with tab2:
            st.markdown("<div class='section-header'>Create your account</div>", unsafe_allow_html=True)
            name = st.text_input("Full Name", key="reg_name", placeholder="Rahul Sharma")
            username_r = st.text_input("Username", key="reg_user", placeholder="rahul_sharma")
            age = st.number_input("Age", min_value=10, max_value=80, value=20, key="reg_age")
            profession = st.selectbox(
                "Profession",
                ["Student", "Working Professional", "Freelancer", "Entrepreneur", "Other"],
                key="reg_prof"
            )
            password_r = st.text_input("Password", type="password", key="reg_pass", placeholder="••••••••")
            confirm = st.text_input("Confirm Password", type="password", key="reg_confirm", placeholder="••••••••")

            if st.button("Create Account →", key="reg_btn", use_container_width=True):
                if not all([name, username_r, password_r, confirm]):
                    st.error("Please fill in all fields.")
                elif password_r != confirm:
                    st.error("Passwords do not match.")
                elif len(password_r) < 6:
                    st.error("Password must be at least 6 characters.")
                else:
                    ok, msg = register_user(name, username_r, password_r, age, profession)
                    if ok:
                        st.success("Account created! Please login. 🎉")
                    else:
                        st.error(msg)

    # Footer
    st.markdown("""
    <div style="text-align:center; margin-top:3rem; color:var(--text-muted,#64748b); font-size:0.8rem;">
        LifeOS · Built for focus, discipline & growth 🌱
    </div>
    """, unsafe_allow_html=True)
