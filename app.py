from flask import Flask, request, jsonify, render_template
import sqlite3
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "notes.db")

app = Flask(__name__, static_folder="static", template_folder="templates")

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL,
    created_at TEXT NOT NULL
);
"""


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    os.makedirs(BASE_DIR, exist_ok=True)
    conn = get_db_connection()
    conn.execute(CREATE_TABLE_SQL)
    conn.commit()
    conn.close()


@app.before_first_request
def setup_database():
    init_db()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/notes", methods=["GET"])
def list_notes():
    conn = get_db_connection()
    notes = conn.execute("SELECT id, content, created_at FROM notes ORDER BY id DESC").fetchall()
    conn.close()
    return jsonify([
        {"id": note["id"], "content": note["content"], "created_at": note["created_at"]}
        for note in notes
    ])


@app.route("/api/notes", methods=["POST"])
def create_note():
    data = request.get_json(silent=True)
    if not data or "content" not in data:
        return jsonify({"error": "Request JSON must include 'content'."}), 400

    content = data["content"].strip()
    if not content:
        return jsonify({"error": "Note content cannot be empty."}), 400

    created_at = datetime.utcnow().isoformat() + "Z"
    conn = get_db_connection()
    cursor = conn.execute(
        "INSERT INTO notes (content, created_at) VALUES (?, ?)",
        (content, created_at),
    )
    conn.commit()
    note_id = cursor.lastrowid
    conn.close()

    return jsonify({"id": note_id, "content": content, "created_at": created_at}), 201


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
