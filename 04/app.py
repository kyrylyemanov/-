"""Small Flask application used for integration testing."""

import json
import sqlite3
from pathlib import Path
from typing import Optional, Union

from flask import Flask, jsonify, request


BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "tasks.db"
EXPORT_FILE = BASE_DIR / "tasks.json"


def _path(value: Optional[Union[str, Path]]) -> Path:
    return Path(value) if value is not None else None


def init_db(db_path: Optional[Union[str, Path]] = None) -> Path:
    """Create the tasks table and return the resolved database path."""
    path = _path(db_path)
    if path is None:
        path = Path(DATABASE)
    path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(path) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL
            )
            """
        )
    return path


def export_tasks(
    db_path: Optional[Union[str, Path]] = None,
    export_path: Optional[Union[str, Path]] = None,
) -> list[dict]:
    """Export tasks ordered by insertion ID to a JSON file."""
    database = _path(db_path)
    if database is None:
        database = Path(DATABASE)

    output = _path(export_path)
    if output is None:
        output = Path(EXPORT_FILE)
    output.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(database) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            "SELECT id, title FROM tasks ORDER BY id ASC"
        ).fetchall()

    tasks = [{"id": row["id"], "title": row["title"]} for row in rows]
    with output.open("w", encoding="utf-8") as json_file:
        json.dump(tasks, json_file, ensure_ascii=False, indent=2)

    return tasks


def create_app(
    database: Optional[Union[str, Path]] = None,
    export_file: Optional[Union[str, Path]] = None,
) -> Flask:
    app = Flask(__name__)
    app.config["DATABASE"] = str(database or DATABASE)
    app.config["EXPORT_FILE"] = str(export_file or EXPORT_FILE)

    def get_database() -> Path:
        return init_db(app.config["DATABASE"])

    def get_export_file() -> Path:
        return Path(app.config["EXPORT_FILE"])

    @app.get("/tasks")
    def list_tasks():
        database_path = get_database()
        with sqlite3.connect(database_path) as connection:
            connection.row_factory = sqlite3.Row
            rows = connection.execute(
                "SELECT id, title FROM tasks ORDER BY id ASC"
            ).fetchall()
        return jsonify([dict(row) for row in rows])

    @app.post("/tasks")
    def create_task():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error="title is required"), 400

        title = data.get("title")
        if not isinstance(title, str) or not title.strip():
            return jsonify(error="title is required"), 400

        database_path = get_database()
        with sqlite3.connect(database_path) as connection:
            cursor = connection.execute(
                "INSERT INTO tasks (title) VALUES (?)",
                (title.strip(),),
            )
            task_id = cursor.lastrowid

        export_tasks(database_path, get_export_file())
        return jsonify(id=task_id, title=title.strip()), 201

    @app.delete("/tasks/<int:task_id>")
    def delete_task(task_id: int):
        database_path = get_database()
        with sqlite3.connect(database_path) as connection:
            cursor = connection.execute(
                "DELETE FROM tasks WHERE id = ?",
                (task_id,),
            )

        if cursor.rowcount == 0:
            return jsonify(error="task not found"), 404

        export_tasks(database_path, get_export_file())
        return jsonify(message="task deleted", id=task_id), 200

    init_db(app.config["DATABASE"])
    return app


app = create_app()
