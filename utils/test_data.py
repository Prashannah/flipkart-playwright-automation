import json
from pathlib import Path


def load_test_data(project_root: Path | None = None) -> dict:
    if project_root is None:
        project_root = Path(__file__).resolve().parents[1]
    data_file = project_root / "test_data" / "test_data.json"
    with data_file.open("r", encoding="utf-8") as file:
        return json.load(file)
