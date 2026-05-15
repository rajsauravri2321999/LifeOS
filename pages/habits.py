import streamlit as st
import uuid
from datetime import date
from utils.data import save_user_data, today_key

CATEGORIES = ["Health", "Fitness", "Learning", "Mindfulness", "Productivity", "Social", "Finance", "Other"]

def show_habits():
    st.markdown("## 🔁 Habit Tracker")
    st.markdown("<div style='color:var(--text-muted);margin-bottom:1.2rem;'>Build streaks. Stay consistent.</div>", unsafe_allow_html=True)

    habits = st.session_state.get("habits", [])
    today_log = st.session_state.get("today_habit_log", {})
    tkey = today_key()

    # ── Add new habit ──
    with st.expander("➕ Add New Habit", expanded=len(habits) == 0):
        col1, col2, col3 = st.columns([3, 2, 1])
        with col1:
            h_name = st.text_input("Habit Name", placeholder="e.g., Morning Run", key="h_name")
        with col2:
            h_cat = st.selectbox("Category", CATEGORIES, key="h_cat")
        with col3:
            h_freq = st.selectbox("Frequency", ["Daily", "Weekdays", "Weekends"], key="h_freq")

        h_notes = st.text_input("Notes (optional)", placeholder="Any extra details...", key="h_notes")

        if st.button("Add Habit", key="add_habit_btn"):
            if h_name.strip():
                new_habit = {
                    "id": str(uuid.uuid4())[:8],
                    "name": h_name.strip(),
                    "category": h_cat,
                    "frequency": h_freq,
                    "notes": h_notes,
                    "created": str(date.today()),
                    "streak": 0,
                    "last_done": None,
                }
                habits.append(new_habit)
                st.session_state.habits = habits
                _auto_save()
                st.success(f"Habit '{h_name}' added! 🎯")
                st.rerun()
            else:
                st.error("Please enter a habit name.")

    # ── Today's check-in ──
    if habits:
        done_count = sum(1 for h in habits if today_log.get(h["id"], False))
        st.markdown(f"""
        <div style="background:var(--bg3);border:1px solid var(--border);border-radius:12px;
             padding:1rem 1.5rem;margin:1rem 0;display:flex;align-items:center;gap:1rem;">
            <div class="stat-number">{done_count}/{len(habits)}</div>
            <div>
                <div style="font-weight:700;">Habits Done Today</div>
                <div style="color:var(--text-muted);font-size:0.85rem;">{date.today().strftime('%A, %B %d')}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.progress(done_count / len(habits))
        st.markdown("<div class='section-header'>Today's Habits</div>", unsafe_allow_html=True)

        cat_filter = st.selectbox("Filter by category", ["All"] + CATEGORIES, key="habit_cat_filter")

        filtered = [h for h in habits if cat_filter == "All" or h["category"] == cat_filter]

        for i, habit in enumerate(filtered):
            hid = habit["id"]
            is_done = today_log.get(hid, False)

            cat_color = {
                "Health": "badge-green", "Fitness": "badge-green", "Learning": "badge-purple",
                "Mindfulness": "badge-purple", "Productivity": "badge-yellow", "Finance": "badge-yellow",
                "Social": "badge-purple", "Other": "badge-purple"
            }.get(habit["category"], "badge-purple")

            col1, col2, col3, col4 = st.columns([0.5, 4, 2, 1])
            with col1:
                checked = st.checkbox("", value=is_done, key=f"habit_cb_{hid}", label_visibility="collapsed")
                if checked != is_done:
                    today_log[hid] = checked
                    st.session_state.today_habit_log = today_log
                    # Update streak
                    if checked:
                        habit["streak"] = habit.get("streak", 0) + 1
                        habit["last_done"] = str(date.today())
                    else:
                        habit["streak"] = max(0, habit.get("streak", 0) - 1)
                    _auto_save()
                    st.rerun()
            with col2:
                done_style = "text-decoration:line-through;color:var(--text-muted);" if is_done else ""
                streak = habit.get("streak", 0)
                st.markdown(f"""
                <span style="{done_style};font-weight:600;">{habit['name']}</span>
                {"&nbsp;🔥" + str(streak) if streak > 0 else ""}
                <br><small style="color:var(--text-muted);">{habit.get('notes','')}</small>
                """, unsafe_allow_html=True)
            with col3:
                st.markdown(f"""
                <span class="badge {cat_color}">{habit['category']}</span>
                &nbsp;<span class="badge badge-purple">{habit['frequency']}</span>
                """, unsafe_allow_html=True)
            with col4:
                if st.button("🗑️", key=f"del_habit_{hid}", help="Delete habit"):
                    habits.remove(habit)
                    if hid in today_log:
                        del today_log[hid]
                    st.session_state.habits = habits
                    st.session_state.today_habit_log = today_log
                    _auto_save()
                    st.rerun()

            st.markdown("<hr style='margin:0.3rem 0;border-color:var(--border);'>", unsafe_allow_html=True)
    else:
        st.info("No habits yet! Add your first habit above to get started. 💪")

def _auto_save():
    user = st.session_state.get("user", {})
    if user:
        save_user_data(user["username"], {
            "habits": st.session_state.get("habits", []),
            "tasks": st.session_state.get("tasks", []),
            "weekly_log": st.session_state.get("weekly_log", {}),
            "today_habit_log": st.session_state.get("today_habit_log", {}),
            "today_task_log": st.session_state.get("today_task_log", {}),
        })
