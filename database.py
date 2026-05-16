# database.py
import json
import os

DB_FILE = "users.json"

def load_users():
    if not os.path.exists(DB_FILE):
        return {"admin", "vlad_python", "mama_cutie", "ivan_developer"}
    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return set(data)
    except Exception:
        return {"admin", "vlad_python", "mama_cutie", "ivan_developer"}

def save_users(users_set):
    try:
        with open(DB_FILE, "w", encoding="utf-8") as f:
            json.dump(list(users_set), f, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"Ошибка сохранения базы данных: {e}")

def is_user_exists(username):
    registered_users = load_users()
    return username.lower() in [u.lower() for u in registered_users]

def register_new_user(username):
    registered_users = load_users()
    if not is_user_exists(username):
        registered_users.add(username)
        save_users(registered_users)
        return True
    return False