import json
import sqlite3

import pytest

from app import create_app, export_tasks, init_db


@pytest.fixture
def resources(tmp_path):
    database = tmp_path / "tasks.db"
    export_file = tmp_path / "tasks.json"
    application = create_app(database, export_file)
    application.config["TESTING"] = True
    return application, database, export_file


@pytest.fixture
def client(resources):
    application, _, _ = resources
    return application.test_client()


def test_create_task_updates_http_database_and_json(client, resources):
    application, database, export_file = resources

    response = client.post("/tasks", json={"title": "Вивчити pytest"})

    assert response.status_code == 201
    assert response.get_json() == {"id": 1, "title": "Вивчити pytest"}

    with sqlite3.connect(database) as connection:
        row = connection.execute(
            "SELECT id, title FROM tasks"
        ).fetchone()
    assert row == (1, "Вивчити pytest")

    assert json.loads(export_file.read_text(encoding="utf-8")) == [
        {"id": 1, "title": "Вивчити pytest"}
    ]


def test_get_tasks_returns_database_data(client):
    client.post("/tasks", json={"title": "Перше завдання"})
    client.post("/tasks", json={"title": "Друге завдання"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.get_json() == [
        {"id": 1, "title": "Перше завдання"},
        {"id": 2, "title": "Друге завдання"},
    ]


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"title": ""},
        {"title": "   "},
        None,
    ],
)
def test_create_task_rejects_missing_or_empty_title(client, payload):
    response = client.post("/tasks", json=payload)

    assert response.status_code == 400
    assert response.get_json() == {"error": "title is required"}


def test_two_tasks_keep_database_insertion_order(resources):
    application, database, _ = resources
    client = application.test_client()

    client.post("/tasks", json={"title": "Завдання A"})
    client.post("/tasks", json={"title": "Завдання B"})

    with sqlite3.connect(database) as connection:
        rows = connection.execute(
            "SELECT id, title FROM tasks ORDER BY id ASC"
        ).fetchall()

    assert rows == [(1, "Завдання A"), (2, "Завдання B")]


def test_export_empty_database(resources):
    _, database, export_file = resources
    init_db(database)

    result = export_tasks(database, export_file)

    assert result == []
    assert json.loads(export_file.read_text(encoding="utf-8")) == []


def test_export_replaces_corrupted_json_file(resources):
    _, database, export_file = resources
    init_db(database)
    with sqlite3.connect(database) as connection:
        connection.execute(
            "INSERT INTO tasks (title) VALUES (?)",
            ("Відновлене завдання",),
        )
    export_file.write_text("{not valid json", encoding="utf-8")

    result = export_tasks(database, export_file)

    assert result == [{"id": 1, "title": "Відновлене завдання"}]
    assert json.loads(export_file.read_text(encoding="utf-8")) == result


def test_delete_task_removes_database_row_and_updates_json(client, resources):
    _, database, export_file = resources
    client.post("/tasks", json={"title": "Залишити"})
    client.post("/tasks", json={"title": "Видалити"})

    response = client.delete("/tasks/2")

    assert response.status_code == 200
    assert response.get_json() == {"message": "task deleted", "id": 2}

    with sqlite3.connect(database) as connection:
        rows = connection.execute(
            "SELECT id, title FROM tasks ORDER BY id ASC"
        ).fetchall()
    assert rows == [(1, "Залишити")]
    assert json.loads(export_file.read_text(encoding="utf-8")) == [
        {"id": 1, "title": "Залишити"}
    ]


def test_delete_unknown_task_returns_404(client):
    response = client.delete("/tasks/999")

    assert response.status_code == 404
    assert response.get_json() == {"error": "task not found"}
