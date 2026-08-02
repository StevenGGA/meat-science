import json
from pathlib import Path

from meat_science.exporting import export_dataset

ROOT = Path(__file__).resolve().parents[1]


def test_export_contains_pages_and_experiment(tmp_path: Path) -> None:
    output = tmp_path / "export.json"
    export_dataset(ROOT, output)
    data = json.loads(output.read_text(encoding="utf-8"))
    assert any(page["id"] == "home" for page in data["pages"])
    assert data["experiments"][0]["experiment_id"] == "EXP-001"
