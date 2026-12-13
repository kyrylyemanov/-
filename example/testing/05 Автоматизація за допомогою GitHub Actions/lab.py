"""A small program from the previous laboratory work."""

from pathlib import Path
import sys
import tempfile
import uuid

REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
INTEGRATION_TESTING_DIR = REPOSITORY_ROOT / "04"
sys.path.insert(0, str(INTEGRATION_TESTING_DIR))

from app import create_app


def main():
    directory = Path(tempfile.gettempdir()) / f"github-actions-{uuid.uuid4().hex}"
    directory.mkdir()
    database = directory / "tasks.db"
    export_file = directory / "tasks.json"
    application = create_app(database, export_file)

    client = application.test_client()
    response = client.post("/tasks", json={"title": "Перевірка GitHub Actions"})

    print("Status:", response.status_code)
    print("Response:", response.get_json())


if __name__ == "__main__":
    main()
