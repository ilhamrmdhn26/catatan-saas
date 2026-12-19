import sqlite3
from flask import Flask, jsonify, render_template, request
from config import Config

app = Flask(__name__)
app.config.from_object(Config)


def db():
    conn = sqlite3.connect(Config.DATABASE_URL)
    conn.row_factory = sqlite3.Row
    conn.execute(
        "CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, text TEXT NOT NULL)"
    )
    return conn


@app.route("/")
def index():
    return render_template("index.html", app_name=Config.APP_NAME, env=Config.APP_ENV)


@app.get("/api/notes")
def list_notes():
    with db() as c:
        return jsonify([dict(r) for r in c.execute("SELECT * FROM notes ORDER BY id DESC")])


@app.post("/api/notes")
def add_note():
    text = (request.get_json(silent=True) or {}).get("text", "").strip()
    if not text:
        return jsonify(error="teks tidak boleh kosong"), 400
    with db() as c:
        cur = c.execute("INSERT INTO notes (text) VALUES (?)", (text,))
        return jsonify(id=cur.lastrowid, text=text), 201


@app.delete("/api/notes/<int:note_id>")
def delete_note(note_id):
    with db() as c:
        c.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    return "", 204


if __name__ == "__main__":
    app.run(port=Config.APP_PORT, debug=Config.DEBUG)
