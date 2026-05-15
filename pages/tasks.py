import streamlit as st
import uuid
from datetime import date
from utils.data import save_user_data

PRIORITIES = ["High", "Medium", "Low"]
TAGS = ["Work", "Study", "Personal", "Health", "Finance", "Creative", "Other"]

def show_tasks():
    st.markdown("## ✅ Task Manager")
    st.markdown("<div style='color:var(--text-muted);margin-bottom:1.2rem;'>Get things done. One task at a time.</div>", unsafe_allow_html=True)

    tasks = st.session_state.get("tasks", [])
    today_log = st.session_state.get("today_task_log", {})

    # ── Add task ──
    with st.expander("➕ Add New Task", expanded=len(tasks) == 0):
        col1, col2, col3 = st.columns([3, 1.5, 1.5])
        with col1:
            t_name = st.text_input("Task Name", placeholder="e.g., Complete assignment", key="t_name")
        with col2:
            t_priority = st.selectbox("Priority", PRIORITIES, key="t_priority")
        with col3:
            t_tag = st.selectbox("Tag", TAGS, key="t_tag")

        t_due = st.date_input("Due Date (optional)", value=None, key="t_due")
        t_notes = st.text_area("Notes", placeholder="Details about this task...", height=80, key="t_notes")

        if st.button("Add Task", key="add_task_btn"):
            if t_name.strip():
                new_task = {
                    "id": str(uuid.uuid4())[:8],
                    "name": t_name.strip(),
                    "priority": t_priority,
                    "tag": t_tag,
                    "due": str(t_due) if t_due else None,
                    "notes": t_notes,
                    "created": str(date.today()),
                }
                tasks.append(new_task)
                st.session_state.tasks = tasks
                _auto_save()
                st.success(f"Task '{t_name}' added! ✅")
                st.rerun()
            else:
                st.error("Please enter a task name.")

    # ── Filter & sort ──
    if tasks:
        col1, col2, col3 = st.columns(3)
        with col1:
            filter_status = st.selectbox("Status", ["All", "Pending", "Completed"], key="task_status_filter")
        with col2:
            filter_priority = st.selectbox("Priority", ["All"] + PRIORITIES, key="task_priority_filter")
        with col3:
            filter_tag = st.selectbox("Tag", ["All"] + TAGS, key="task_tag_filter")

        filtered = tasks
        if filter_status == "Pending":
            filtered = [t for t in filtered if not today_log.get(t["id"], False)]
        elif filter_status == "Completed":
            filtered = [t for t in filtered if today_log.get(t["id"], False)]
        if filter_priority != "All":
            filtered = [t for t in filtered if t.get("priority") == filter_priority]
        if filter_tag != "All":
            filtered = [t for t in filtered if t.get("tag") == filter_tag]

        # Summary
        done_count = sum(1 for t in tasks if today_log.get(t["id"], False))
        pending_count = len(tasks) - done_count

        c1, c2, c3 = st.columns(3)
        with c1:
            st.metric("Total", len(tasks))
        with c2:
            st.metric("Pending", pending_count)
        with c3:
            st.metric("Completed", done_count)

        st.markdown("<div class='section-header'>Tasks</div>", unsafe_allow_html=True)

        priority_icon = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}
        tag_badge = {
            "Work": "badge-green", "Study": "badge-purple", "Personal": "badge-yellow",
            "Health": "badge-green", "Finance": "badge-yellow", "Creative": "badge-purple",
            "Other": "badge-purple"
        }

        for task in filtered:
            tid = task["id"]
            is_done = today_log.get(tid, False)

            col1, col2, col3, col4 = st.columns([0.5, 4, 2, 0.8])
            with col1:
                checked = st.checkbox("", value=is_done, key=f"task_cb_{tid}", label_visibility="collapsed")
                if checked != is_done:
                    today_log[tid] = checked
                    st.session_state.today_task_log = today_log
                    _auto_save()
                    st.rerun()
            with col2:
                done_style = "text-decoration:line-through;color:var(--text-muted);" if is_done else ""
                due_text = f" · Due {task['due']}" if task.get("due") else ""
                icon = priority_icon.get(task.get("priority", "Medium"), "🟡")
                st.markdown(f"""
                <span style="{done_style}font-weight:600;">{icon} {task['name']}</span>
                <br><small style="color:var(--text-muted);">{task.get('notes','')[:60]}{'...' if len(task.get('notes',''))>60 else ''}{due_text}</small>
                """, unsafe_allow_html=True)
            with col3:
                badge = tag_badge.get(task.get("tag", "Other"), "badge-purple")
                st.markdown(f"""
                <span class="badge badge-purple">{task.get('priority','Medium')}</span>
                &nbsp;<span class="badge {badge}">{task.get('tag','Other')}</span>
                """, unsafe_allow_html=True)
            with col4:
                if st.button("🗑️", key=f"del_task_{tid}", help="Delete"):
                    tasks.remove(task)
                    if tid in today_log:
                        del today_log[tid]
                    st.session_state.tasks = tasks
                    st.session_state.today_task_log = today_log
                    _auto_save()
                    st.rerun()

            st.markdown("<hr style='margin:0.3rem 0;border-color:var(--border);'>", unsafe_allow_html=True)
    else:
        st.info("No tasks yet. Add your first task above! 📝")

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
