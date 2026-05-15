import streamlit as st
from pages.sidebar import show_sidebar
from pages.habits import show_habits
from pages.tasks import show_tasks
from pages.focus import show_focus
from pages.reports import show_reports
from datetime import date

def show_dashboard():
    show_sidebar()

    page = st.session_state.get("active_page", "dashboard")

    if page == "dashboard":
        _home()
    elif page == "habits":
        show_habits()
    elif page == "tasks":
        show_tasks()
    elif page == "focus":
        show_focus()
    elif page == "reports":
        show_reports()

def _home():
    user = st.session_state.user
    today = date.today().strftime("%A, %B %d")

    st.markdown(f"""
    <div class="welcome-banner">
        <div style="font-size:1.6rem;font-weight:800;">Good day, {user['name']}! 👋</div>
        <div style="color:var(--text-muted);margin-top:0.2rem;">{today}</div>
    </div>
    """, unsafe_allow_html=True)

    habits = st.session_state.get("habits", [])
    tasks = st.session_state.get("tasks", [])
    today_habit_log = st.session_state.get("today_habit_log", {})
    today_task_log = st.session_state.get("today_task_log", {})

    done_habits = sum(1 for h in habits if today_habit_log.get(h["id"], False))
    done_tasks = sum(1 for t in tasks if today_task_log.get(t["id"], False))
    total_habits = len(habits)
    total_tasks = len(tasks)

    # Stats row
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Habits Today", f"{done_habits}/{total_habits}", help="Habits completed today")
    with c2:
        st.metric("Tasks Done", f"{done_tasks}/{total_tasks}", help="Tasks completed today")
    with c3:
        pct = int((done_habits / total_habits * 100)) if total_habits else 0
        st.metric("Habit Rate", f"{pct}%", help="Today's habit completion rate")
    with c4:
        tpct = int((done_tasks / total_tasks * 100)) if total_tasks else 0
        st.metric("Task Rate", f"{tpct}%", help="Today's task completion rate")

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 🔁 Today's Habits")
        if not habits:
            st.info("No habits yet. Go to **Habit Tracker** to add some!")
        else:
            for h in habits[:5]:
                done = today_habit_log.get(h["id"], False)
                icon = "✅" if done else "⬜"
                st.markdown(f"""
                <div class="habit-row">
                    <span>{icon} <b>{h['name']}</b></span>
                    <span class="badge badge-green">{h.get('category','General')}</span>
                </div>
                """, unsafe_allow_html=True)
            if len(habits) > 5:
                st.caption(f"+ {len(habits)-5} more habits in Habit Tracker")

    with col2:
        st.markdown("#### ✅ Today's Tasks")
        if not tasks:
            st.info("No tasks yet. Go to **Task Manager** to add some!")
        else:
            pending = [t for t in tasks if not today_task_log.get(t["id"], False)]
            done_list = [t for t in tasks if today_task_log.get(t["id"], False)]
            for t in (pending + done_list)[:5]:
                is_done = today_task_log.get(t["id"], False)
                style = "text-decoration:line-through;color:var(--text-muted);" if is_done else ""
                priority_map = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}
                icon = priority_map.get(t.get("priority", "Medium"), "🟡")
                st.markdown(f"""
                <div class="habit-row">
                    <span style="{style}">{icon} {t['name']}</span>
                    <span class="badge badge-purple">{t.get('priority','Medium')}</span>
                </div>
                """, unsafe_allow_html=True)

    st.markdown("---")
    # Quick progress bars
    st.markdown("#### 📈 Today's Progress")
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("**Habits**")
        st.progress(pct / 100 if 'pct' in dir() else 0)
        st.caption(f"{done_habits} of {total_habits} habits completed")
    with col_b:
        st.markdown("**Tasks**")
        st.progress(tpct / 100 if 'tpct' in dir() else 0)
        st.caption(f"{done_tasks} of {total_tasks} tasks completed")

    # Quick tips
    st.markdown("---")
    st.markdown("#### 💡 Quick Actions")
    q1, q2, q3, q4 = st.columns(4)
    with q1:
        if st.button("➕ Add Habit", use_container_width=True):
            st.session_state.active_page = "habits"
            st.rerun()
    with q2:
        if st.button("➕ Add Task", use_container_width=True):
            st.session_state.active_page = "tasks"
            st.rerun()
    with q3:
        if st.button("⏱️ Start Focus", use_container_width=True):
            st.session_state.active_page = "focus"
            st.rerun()
    with q4:
        if st.button("📊 View Report", use_container_width=True):
            st.session_state.active_page = "reports"
            st.rerun()
