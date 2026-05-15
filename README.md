# 🧠 LifeOS

> **Your simple system to manage life, not just tasks.**

LifeOS is an all-in-one productivity web app combining **Habit Tracker**, **Task Manager**, **Focus Timer**, and **Weekly Reports** — built with Streamlit.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔐 Auth | Sign up / Login with name, age, profession |
| 🔁 Habit Tracker | Daily habits with streaks, categories, frequency |
| ✅ Task Manager | Tasks with priority, tags, due dates |
| ⏱️ Focus Timer | Pomodoro + custom sessions |
| 📊 Weekly Reports | Progress breakdown, scores, streaks |
| 🌙☀️ Dark / Light | Full theme toggle |
| 📱 Responsive | Works on mobile, tablet, desktop |

---

## 🚀 Deploy on Streamlit Cloud

### Step 1 — Push to GitHub

```bash
git init
git add .
git commit -m "Initial LifeOS commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/lifeos.git
git push -u origin main
```

### Step 2 — Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click **"New app"**
3. Select your GitHub repo → Branch: `main` → Main file: `app.py`
4. Click **Deploy** 🎉

---

## 💻 Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 📁 Project Structure

```
LifeOS/
├── app.py                  # Entry point
├── requirements.txt        # Dependencies
├── .streamlit/
│   └── config.toml         # Streamlit config & theme
├── pages/
│   ├── auth.py             # Login & Sign Up
│   ├── dashboard.py        # Home dashboard
│   ├── sidebar.py          # Navigation sidebar
│   ├── habits.py           # Habit Tracker
│   ├── tasks.py            # Task Manager
│   ├── focus.py            # Focus Timer
│   └── reports.py          # Weekly Reports
├── utils/
│   ├── session.py          # Session state init
│   ├── theme.py            # Dark/Light CSS
│   └── data.py             # JSON data persistence
└── data/                   # Auto-created, stores user data
```

---

## 🗒️ Notes

- User data is stored as JSON files in the `data/` folder (auto-created on first run).
- On Streamlit Cloud, data resets on redeployment. For persistent storage, consider integrating Supabase or Firebase.
- The `.gitignore` excludes `data/*.json` for privacy.

---

**LifeOS** — Built for focus, discipline & growth 🌱
