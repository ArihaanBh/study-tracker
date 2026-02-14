import json
import os
from datetime import datetime

FILE_NAME = "sessions.json"


def load_sessions():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []


def save_sessions(sessions):
    with open(FILE_NAME, "w") as f:
        json.dump(sessions, f, indent=4)


def add_session(subject, duration):
    sessions = load_sessions()

    session = {
        "subject": subject,
        "duration": duration,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    sessions.append(session)
    save_sessions(sessions)


def delete_session(index):
    sessions = load_sessions()

    if 0 <= index < len(sessions):
        sessions.pop(index)
        save_sessions(sessions)


def get_total_time():
    sessions = load_sessions()
    return sum(s["duration"] for s in sessions)
