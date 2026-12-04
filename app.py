
import os
import sqlite3
import logging
from pathlib import Path

from flask import Flask, request, jsonify, g


def create_app(database=None):
    app = Flask(__name__)

    app.config["DATABASE"] = database or os.getenv(
        "DATABASE_PATH", "data/incidents.db"
    )

    logging.basicConfig(level=logging.INFO)

    Path(app.config["DATABASE"]).parent.mkdir(
        parents=True, exist_ok=True
    )

    def get_db():
        if "db" not in g:
            g.db = sqlite3.connect(app.config["DATABASE"])
            g.db.row_factory = sqlite3.Row
        return g.db

    @app.teardown_appcontext
    def close_db(error):
        db = g.pop("db", None)
        if db is not None:
            db.close()

    with app.app_context():
        db = get_db()
        db.execute("""
            CREATE TABLE IF NOT EXISTS incidents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                priority TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'open',
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        db.commit()

    @app.get("/")
    def home():
        return jsonify(
            application="DevOps IT Incident Tracker",
            version="1.1.0",
            description="IT infrastructure incident management API"
        )

    @app.get("/health")
    def health():
        get_db().execute("SELECT 1")
        return jsonify(status="healthy", database="connected")

    @app.get("/incidents")
    def list_incidents():
        rows = get_db().execute(
            "SELECT * FROM incidents ORDER BY id DESC"
        ).fetchall()

        return jsonify([dict(row) for row in rows])

    @app.post("/incidents")
    def create_incident():
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify(error="Invalid JSON"), 400

        title = data.get("title")
        priority = data.get("priority")

        if not isinstance(title, str) or not title.strip():
            return jsonify(error="Title is required"), 400

        if priority not in ("low", "medium", "high", "critical"):
            return jsonify(error="Invalid priority"), 400

        db = get_db()

        cursor = db.execute(
            "INSERT INTO incidents (title, priority) VALUES (?, ?)",
            (title.strip(), priority)
        )

        db.commit()

        app.logger.info("Incident created: %s", cursor.lastrowid)

        return jsonify(
            id=cursor.lastrowid,
            title=title.strip(),
            priority=priority,
            status="open"
        ), 201

    @app.get("/incidents/<int:incident_id>")
    def get_incident(incident_id):
        row = get_db().execute(
            "SELECT * FROM incidents WHERE id = ?",
            (incident_id,)
        ).fetchone()

        if row is None:
            return jsonify(error="Incident not found"), 404

        return jsonify(dict(row))

    @app.patch("/incidents/<int:incident_id>")
    def update_incident(incident_id):
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify(error="Invalid JSON"), 400

        status = data.get("status")

        if status not in ("open", "in_progress", "resolved"):
            return jsonify(error="Invalid status"), 400

        db = get_db()
        cursor = db.execute(
            "UPDATE incidents SET status = ? WHERE id = ?",
            (status, incident_id)
        )

        db.commit()

        if cursor.rowcount == 0:
            return jsonify(error="Incident not found"), 404

        app.logger.info("Incident %s updated", incident_id)

        return jsonify(id=incident_id, status=status)

    @app.delete("/incidents/<int:incident_id>")
    def delete_incident(incident_id):
        db = get_db()

        cursor = db.execute(
            "DELETE FROM incidents WHERE id = ?",
            (incident_id,)
        )

        db.commit()

        if cursor.rowcount == 0:
            return jsonify(error="Incident not found"), 404

        app.logger.info("Incident %s deleted", incident_id)

        return jsonify(message="Incident deleted")

    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=5000)
