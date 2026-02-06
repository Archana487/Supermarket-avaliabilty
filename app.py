from flask import Flask, request, render_template, redirect, url_for, g
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)

DATABASE = "supermarket.db"
DEFAULT_STORE_NAME = "Supermarket"


def time_ago(timestamp_str):
    try:
        past = datetime.fromisoformat(timestamp_str)
    except ValueError:
        return "Last updated: unknown"

    delta = datetime.now() - past
    minutes = int(delta.total_seconds() // 60)
    if minutes < 1:
        return "Last updated just now"
    if minutes < 60:
        return f"Last updated {minutes} minutes ago"
    hours = minutes // 60
    if hours < 24:
        return f"Last updated {hours} hours ago"
    days = hours // 24
    return f"Last updated {days} days ago"


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = sqlite3.connect(DATABASE)
    with open("schema.sql", "r", encoding="utf-8") as f:
        db.executescript(f.read())
    db.close()


if not os.path.exists(DATABASE):
    init_db()


@app.route("/")
def index():
    query = request.args.get("q", "").strip()
    items = []
    if query:
        db = get_db()
        items = db.execute(
            """
            SELECT u.store_name, u.item_name, u.available, u.updated_at
            FROM item_updates u
            JOIN (
                SELECT store_name, item_name, MAX(updated_at) AS max_updated
                FROM item_updates
                WHERE item_name LIKE ?
                GROUP BY store_name, item_name
            ) latest
            ON u.store_name = latest.store_name
            AND u.item_name = latest.item_name
            AND u.updated_at = latest.max_updated
            ORDER BY u.store_name, u.item_name
            """,
            (f"%{query}%",),
        ).fetchall()
    return render_template(
        "index.html",
        store_name=DEFAULT_STORE_NAME,
        items=items,
        query=query,
        time_ago=time_ago,
    )


@app.route("/update", methods=["GET", "POST"])
def update():
    if request.method == "POST":
        store_name_raw = request.form.get("store_name", "")
        name_raw = request.form.get("name", "")
        store_name = store_name_raw.strip()
        name = name_raw.strip()
        available = 1 if request.form.get("available") == "on" else 0
        if not store_name or not name:
            error = "Store name and item name are required."
            return render_template(
                "update.html",
                default_store_name=DEFAULT_STORE_NAME,
                error=error,
                store_name=store_name_raw,
                name=name_raw,
                available=available,
            )
        if name:
            db = get_db()
            now = datetime.now().isoformat(sep=" ", timespec="seconds")
            db.execute(
                "INSERT INTO item_updates (store_name, item_name, available, updated_at) VALUES (?, ?, ?, ?)",
                (store_name, name, available, now),
            )
            db.commit()
        return redirect(url_for("update"))

    return render_template("update.html", default_store_name=DEFAULT_STORE_NAME)


if __name__ == "__main__":
    # Use environment variable for debug mode, default to False for security
    debug_mode = os.getenv("FLASK_DEBUG", "False").lower() == "true"
    app.run(debug=debug_mode)
