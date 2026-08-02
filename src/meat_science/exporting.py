"""Export canonical encyclopedia data without creating a second source of truth."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

from .frontmatter import read_frontmatter


def export_dataset(root: Path, output: Path) -> None:
    pages: list[dict[str, object]] = []
    for path in sorted((root / "docs").rglob("*.md")):
        metadata, _ = read_frontmatter(path)
        pages.append({"path": path.relative_to(root).as_posix(), **metadata})
    experiments: list[dict[str, object]] = []
    for path in sorted((root / "docs" / "experiments").glob("EXP-*/experiment.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        experiments.append({"path": path.relative_to(root).as_posix(), **data})
    output.parent.mkdir(parents=True, exist_ok=True)
    payload = {"pages": pages, "experiments": experiments}
    output.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
