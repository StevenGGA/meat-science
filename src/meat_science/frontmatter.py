"""Small YAML-front-matter reader with useful error messages."""

from __future__ import annotations

from pathlib import Path

import yaml


def read_frontmatter(path: Path) -> tuple[dict[str, object], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: 缺少 YAML front matter")
    try:
        raw_header, body = text[4:].split("\n---\n", maxsplit=1)
    except ValueError as exc:
        raise ValueError(f"{path}: YAML front matter 没有结束标记") from exc
    data = yaml.safe_load(raw_header)
    if not isinstance(data, dict):
        raise ValueError(f"{path}: YAML front matter 必须是对象")
    return data, body
