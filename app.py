from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_NAME = "study.db"


# ----------------------------
# Database Setup
# ----------------------------
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            duration INTEGER NOT NULL,
            date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# ----------------------------
# Home Page
# ----------------------------
@app.route("/")
def index():
    return render_template("index.html")


# ----------------------------
# API: Get All Sessions
# ----------------------------
@app.route("/api/sessions", methods=["GET"])
def get_sessions():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sessions ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()

    sessions = []
    for row in rows:
        sessions.append({
            "id": row[0],
            "subject": row[1],
            "duration": row[2],
            "date": row[3]
        })

    return jsonify(sessions)


# ----------------------------
# API: Add Session
# ----------------------------
@app.route("/api/sessions", methods=["POST"])
def add_session():
    data = request.json

    subject = data.get("subject")
    duration = data.get("duration")

    if not subject or not isinstance(duration, int):
        return jsonify({"error": "Invalid input"}), 400

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO sessions (subject, duration, date) VALUES (?, ?, ?)",
        (subject, duration, datetime.now().strftime("%Y-%m-%d %H:%M"))
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Session added"}), 201


# ----------------------------
# API: Delete Session
# ----------------------------
@app.route("/api/sessions/<int:id>", methods=["DELETE"])
def delete_session(id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM sessions WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Deleted"})


# ----------------------------
# Run App
# ----------------------------
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
