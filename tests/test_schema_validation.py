import json
from pathlib import Path

import yaml

from meat_science.schemas import schema_errors

ROOT = Path(__file__).resolve().parents[1]


def _schema(name: str) -> dict[str, object]:
    return json.loads((ROOT / "schemas" / name).read_text(encoding="utf-8"))


def _experiment() -> dict[str, object]:
    path = ROOT / "docs" / "experiments" / "EXP-001-covered-vs-uncovered-brisket"
    return yaml.safe_load((path / "experiment.yaml").read_text(encoding="utf-8"))


def test_valid_experiment_yaml() -> None:
    assert schema_errors(_experiment(), _schema("experiment.schema.json")) == []


def test_missing_required_field() -> None:
    data = _experiment()
    del data["title"]
    errors = schema_errors(data, _schema("experiment.schema.json"))
    assert any("title" in error and "required" in error for error in errors)


def test_impossible_salt_percentage() -> None:
    data = _experiment()
    data["pretreatment"]["salt_percent"] = -1
    errors = schema_errors(data, _schema("experiment.schema.json"))
    assert any("salt_percent" in error for error in errors)


def test_invalid_experiment_id() -> None:
    data = _experiment()
    data["experiment_id"] = "experiment-one"
    errors = schema_errors(data, _schema("experiment.schema.json"))
    assert any("experiment_id" in error for error in errors)
