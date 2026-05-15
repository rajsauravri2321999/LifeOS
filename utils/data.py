import json
import os
from datetime import date, datetime

DATA_DIR = "data"

def ensure_data_dir():
    os.makedirs(DATA_DIR, exist_ok=True)

def get_user_file(username):
    ensure_data_dir()
    return os.path.join(DATA_DIR, f"{username}.json")

def load_user_data(username):
    path = get_user_file(username)
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return None

def save_user_data(username, data):
    path = get_user_file(username)
    with open(path, "w") as f:
        json.dump(data, f, indent=2, default=str)

def get_users_file():
    ensure_data_dir()
    return os.path.join(DATA_DIR, "users.json")

def load_users():
    path = get_users_file()
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(get_users_file(), "w") as f:
        json.dump(users, f, indent=2)

def register_user(name, username, password, age, profession):
    users = load_users()
    if username in users:
        return False, "Username already exists."
    users[username] = {
        "name": name,
        "username": username,
        "password": password,
        "age": age,
        "profession": profession,
        "created": str(date.today())
    }
    save_users(users)
    # Init user data
    save_user_data(username, {
        "habits": [],
        "tasks": [],
        "weekly_log": {},
        "today_habit_log": {},
        "today_task_log": {}
    })
    return True, "Success"

def login_user(username, password):
    users = load_users()
    if username not in users:
        return False, None, "User not found."
    if users[username]["password"] != password:
        return False, None, "Incorrect password."
    return True, users[username], "Success"

def today_key():
    return str(date.today())

def get_week_label():
    return datetime.now().strftime("Week of %b %d, %Y")
