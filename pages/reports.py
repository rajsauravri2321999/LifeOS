import streamlit as st
from datetime import date, timedelta
import json

def show_reports():
    st.markdown("## 📊 Weekly Report")
    st.markdown("<div style='color:var(--text-muted);margin-bottom:1.2rem;'>Reflect. Improve. Repeat.</div>", unsafe_allow_html=True)

    habits = st.session_state.get("habits", [])
    tasks = st.session_state.get("tasks", [])
    today_habit_log = st.session_state.get("today_habit_log", {})
    today_task_log = st.session_state.get("today_task_log", {})
    sessions = st.session_state.get("focus_sessions", 0)

    # Current week summary
    today = date.today()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)

    st.markdown(f"""
    <div class="welcome-banner">
        <div style="font-weight:700;font-size:1.1rem;">
            Week of {week_start.strftime('%B %d')} – {week_end.strftime('%B %d, %Y')}
        </div>
        <div style="color:var(--text-muted);font-size:0.9rem;margin-top:0.2rem;">
            Day {today.weekday()+1} of 7
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Key metrics
    done_habits = sum(1 for h in habits if today_habit_log.get(h["id"], False))
    done_tasks = sum(1 for t in tasks if today_task_log.get(t["id"], False))
    habit_rate = int(done_habits / len(habits) * 100) if habits else 0
    task_rate = int(done_tasks / len(tasks) * 100) if tasks else 0

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Habits Today", f"{done_habits}/{len(habits)}", f"{habit_rate}%")
    with c2:
        st.metric("Tasks Today", f"{done_tasks}/{len(tasks)}", f"{task_rate}%")
    with c3:
        st.metric("Focus Sessions", sessions)
    with c4:
        score = int((habit_rate + task_rate) / 2)
        grade = "S" if score >= 90 else "A" if score >= 80 else "B" if score >= 70 else "C" if score >= 60 else "D"
        st.metric("Daily Score", f"{score}%", f"Grade: {grade}")

    st.markdown("---")

    # Habit breakdown
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### 🔁 Habit Streaks")
        if habits:
            for h in sorted(habits, key=lambda x: x.get("streak", 0), reverse=True):
                streak = h.get("streak", 0)
                done = today_habit_log.get(h["id"], False)
                bar_width = min(streak * 10, 100)
                color = "#6ee7b7" if done else "#64748b"
                st.markdown(f"""
                <div style="margin-bottom:0.7rem;">
                    <div style="display:flex;justify-content:space-between;margin-bottom:0.2rem;">
                        <span style="font-size:0.9rem;font-weight:600;">{h['name']}</span>
                        <span style="color:var(--text-muted);font-size:0.8rem;">🔥 {streak} day streak</span>
                    </div>
                    <div style="background:var(--bg3);border-radius:99px;height:8px;overflow:hidden;">
                        <div style="background:{color};width:{bar_width}%;height:100%;border-radius:99px;transition:width 0.3s;"></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("Add habits to see streaks!")

    with col2:
        st.markdown("#### ✅ Task Summary")
        if tasks:
            pending = [t for t in tasks if not today_task_log.get(t["id"], False)]
            completed = [t for t in tasks if today_task_log.get(t["id"], False)]

            # Priority breakdown
            priority_counts = {"High": 0, "Medium": 0, "Low": 0}
            priority_done = {"High": 0, "Medium": 0, "Low": 0}
            for t in tasks:
                p = t.get("priority", "Medium")
                priority_counts[p] += 1
                if today_task_log.get(t["id"], False):
                    priority_done[p] += 1

            for priority, color in [("High", "#f87171"), ("Medium", "#f59e0b"), ("Low", "#6ee7b7")]:
                total_p = priority_counts[priority]
                done_p = priority_done[priority]
                pct = int(done_p / total_p * 100) if total_p else 0
                st.markdown(f"""
                <div style="margin-bottom:0.8rem;">
                    <div style="display:flex;justify-content:space-between;margin-bottom:0.2rem;">
                        <span style="font-size:0.9rem;font-weight:600;">{priority} Priority</span>
                        <span style="color:var(--text-muted);font-size:0.8rem;">{done_p}/{total_p}</span>
                    </div>
                    <div style="background:var(--bg3);border-radius:99px;height:8px;overflow:hidden;">
                        <div style="background:{color};width:{pct}%;height:100%;border-radius:99px;"></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("Add tasks to see breakdown!")

    st.markdown("---")

    # Tag breakdown for tasks
    if tasks:
        st.markdown("#### 🏷️ Tasks by Tag")
        tag_counts = {}
        tag_done = {}
        for t in tasks:
            tag = t.get("tag", "Other")
            tag_counts[tag] = tag_counts.get(tag, 0) + 1
            if today_task_log.get(t["id"], False):
                tag_done[tag] = tag_done.get(tag, 0) + 1

        cols = st.columns(min(len(tag_counts), 4))
        for i, (tag, count) in enumerate(tag_counts.items()):
            with cols[i % 4]:
                done_t = tag_done.get(tag, 0)
                st.markdown(f"""
                <div class="stat-card">
                    <div class="stat-number">{done_t}/{count}</div>
                    <div class="stat-label">{tag}</div>
                </div>
                """, unsafe_allow_html=True)

    st.markdown("---")

    # Motivational section
    score = int((habit_rate + task_rate) / 2) if habits or tasks else 0
    if score >= 80:
        msg = "🔥 Outstanding! You're crushing it. Keep up the momentum!"
        color = "#6ee7b7"
    elif score >= 60:
        msg = "👍 Good progress! A little more push and you'll nail it."
        color = "#f59e0b"
    elif score >= 40:
        msg = "💪 Getting there. Stay consistent — small steps add up!"
        color = "#818cf8"
    else:
        msg = "🌱 Every day is a fresh start. You've got this!"
        color = "#f87171"

    st.markdown(f"""
    <div style="background:rgba(110,231,183,0.06);border:1px solid {color}33;
         border-radius:16px;padding:1.5rem;text-align:center;margin-top:0.5rem;">
        <div style="font-size:1.1rem;font-weight:700;color:{color};">{msg}</div>
        <div style="color:var(--text-muted);font-size:0.85rem;margin-top:0.5rem;">
            LifeOS — Your simple system to manage life, not just tasks. 🧠
        </div>
    </div>
    """, unsafe_allow_html=True)
