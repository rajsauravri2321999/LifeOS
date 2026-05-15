import streamlit as st
import time
from datetime import datetime

PRESETS = {
    "Pomodoro (25 min)": 25 * 60,
    "Short Focus (15 min)": 15 * 60,
    "Deep Work (50 min)": 50 * 60,
    "Quick Sprint (10 min)": 10 * 60,
    "Custom": 0,
}

def show_focus():
    st.markdown("## ⏱️ Focus Timer")
    st.markdown("<div style='color:var(--text-muted);margin-bottom:1.2rem;'>Enter the zone. Silence distractions.</div>", unsafe_allow_html=True)

    # Preset selector
    col1, col2 = st.columns([2, 3])
    with col1:
        preset = st.selectbox("Choose a session", list(PRESETS.keys()), key="focus_preset")

    if preset == "Custom":
        with col2:
            custom_mins = st.number_input("Minutes", min_value=1, max_value=180, value=25, key="custom_mins")
        duration = custom_mins * 60
    else:
        duration = PRESETS[preset]

    # Task label
    focus_task = st.text_input("What are you working on?", placeholder="e.g., Writing essay, Coding project...", key="focus_task")

    st.markdown("---")

    # Timer state
    if "focus_total" not in st.session_state:
        st.session_state.focus_total = duration
    if "focus_elapsed" not in st.session_state:
        st.session_state.focus_elapsed = 0
    if "focus_running" not in st.session_state:
        st.session_state.focus_running = False
    if "focus_start_time" not in st.session_state:
        st.session_state.focus_start_time = None
    if "focus_sessions" not in st.session_state:
        st.session_state.focus_sessions = 0

    # If not started/reset, sync duration
    if not st.session_state.focus_running and st.session_state.focus_elapsed == 0:
        st.session_state.focus_total = duration

    total = st.session_state.focus_total
    elapsed = st.session_state.focus_elapsed

    # Calculate remaining
    if st.session_state.focus_running and st.session_state.focus_start_time:
        elapsed = int(time.time() - st.session_state.focus_start_time)
        st.session_state.focus_elapsed = elapsed

    remaining = max(0, total - elapsed)
    mins, secs = divmod(remaining, 60)
    progress = elapsed / total if total > 0 else 0

    # Display timer
    timer_color = "#6ee7b7" if remaining > total * 0.25 else "#f59e0b" if remaining > 60 else "#f87171"

    st.markdown(f"""
    <div style="text-align:center;padding:2rem 0 1rem;">
        <div style="font-family:'Space Mono',monospace;font-size:5rem;font-weight:700;
             color:{timer_color};letter-spacing:0.05em;line-height:1;">
            {mins:02d}:{secs:02d}
        </div>
        <div style="color:var(--text-muted);margin-top:0.5rem;font-size:0.9rem;">
            {"🔴 Running — Stay focused!" if st.session_state.focus_running else "⏸ Ready to start"}
        </div>
        {f'<div style="color:var(--text-muted);font-size:0.85rem;margin-top:0.3rem;">Working on: <b>{focus_task}</b></div>' if focus_task else ""}
    </div>
    """, unsafe_allow_html=True)

    st.progress(min(progress, 1.0))

    # Check if finished
    if remaining == 0 and st.session_state.focus_running:
        st.session_state.focus_running = False
        st.session_state.focus_sessions += 1
        st.balloons()
        st.success(f"🎉 Session complete! Great work. Total sessions today: {st.session_state.focus_sessions}")

    # Controls
    col1, col2, col3 = st.columns(3)
    with col1:
        if not st.session_state.focus_running:
            if st.button("▶️ Start", use_container_width=True, key="focus_start"):
                st.session_state.focus_running = True
                st.session_state.focus_total = duration
                st.session_state.focus_elapsed = 0
                st.session_state.focus_start_time = time.time()
                st.rerun()
        else:
            if st.button("⏸ Pause", use_container_width=True, key="focus_pause"):
                st.session_state.focus_running = False
                st.session_state.focus_elapsed = elapsed
                st.rerun()
    with col2:
        if st.button("🔄 Reset", use_container_width=True, key="focus_reset"):
            st.session_state.focus_running = False
            st.session_state.focus_elapsed = 0
            st.session_state.focus_total = duration
            st.session_state.focus_start_time = None
            st.rerun()
    with col3:
        if st.session_state.focus_running:
            time.sleep(1)
            st.rerun()

    # Session stats
    st.markdown("---")
    st.markdown("#### 📈 Today's Focus Stats")
    s1, s2, s3 = st.columns(3)
    with s1:
        st.metric("Sessions Completed", st.session_state.focus_sessions)
    with s2:
        total_focus_mins = st.session_state.focus_sessions * (total // 60) if total else 0
        st.metric("Focus Minutes", total_focus_mins)
    with s3:
        st.metric("Current Streak", f"{st.session_state.focus_sessions} 🔥")

    # Tips
    st.markdown("---")
    st.markdown("#### 💡 Focus Tips")
    tips = [
        "📵 Put your phone on silent and face-down.",
        "🎧 Try lo-fi music or nature sounds.",
        "💧 Keep water nearby — stay hydrated.",
        "🚪 Close unnecessary browser tabs.",
        "📝 Write down distracting thoughts to handle later.",
    ]
    for tip in tips:
        st.markdown(f"<div style='color:var(--text-muted);padding:0.3rem 0;font-size:0.9rem;'>{tip}</div>", unsafe_allow_html=True)
