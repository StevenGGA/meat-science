"""Build deterministic generated indexes."""

from __future__ import annotations

from pathlib import Path

import yaml

STATUS_ZH = {
    "planned": "计划中",
    "in_progress": "进行中",
    "complete": "已完成",
    "inconclusive": "无定论",
    "abandoned": "已终止",
}


def render_experiment_index(root: Path) -> str:
    rows: list[tuple[str, str, str, str]] = []
    experiments_dir = root / "docs" / "experiments"
    for path in sorted(experiments_dir.glob("EXP-*/experiment.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        readme = path.parent.relative_to(experiments_dir).as_posix() + "/README.md"
        rows.append(
            (
                str(data["experiment_id"]),
                str(data["title"]),
                STATUS_ZH.get(str(data["status"]), str(data["status"])),
                readme,
            )
        )
    lines = [
        "---",
        "schema_version: 1",
        "id: experiment-index",
        "title: 实验索引",
        "type: index",
        "status: published",
        "summary: 所有结构化肉类烹饪实验的状态与入口。",
        "citation_ids: []",
        "---",
        "",
        "# 实验索引",
        "",
        "<!-- 此文件由 scripts/build_experiment_index.py 生成，请勿手工编辑表格。 -->",
        "",
        "| 实验 ID | 标题 | 状态 |",
        "| --- | --- | --- |",
    ]
    lines.extend(
        f"| {item_id} | [{title}]({link}) | {status} |"
        for item_id, title, status, link in rows
    )
    lines.extend(
        [
            "",
            "新实验请复制 `_template/`，先定义假设与组别，详见",
            "[对照实验设计](../protocols/controlled-experiments.md)；",
            "再按[测量协议](../protocols/measurement.md)填写 YAML 与 CSV，最后运行验证和指标计算。",
            "",
        ]
    )
    return "\n".join(lines)
