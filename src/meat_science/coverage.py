"""Render the encyclopedia coverage manifest as a reader-facing Markdown page."""

from __future__ import annotations

from collections import Counter
from pathlib import Path

import yaml

STATUS_LABELS = {
    "usable": "可用",
    "expand": "需深化",
    "planned": "待建设",
    "deferred": "暂缓",
}
PRIORITY_LABELS = {"p0": "P0", "p1": "P1", "p2": "P2", "later": "以后"}
TIER_LABELS = {"core": "核心", "btw": "BTW", "future": "未来"}


def load_coverage(root: Path) -> dict[str, object]:
    path = root / "data" / "encyclopedia_coverage.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: coverage manifest 必须是对象")
    return data


def render_coverage(root: Path) -> str:
    data = load_coverage(root)
    domains = data.get("domains", [])
    entries = [
        entry
        for domain in domains
        if isinstance(domain, dict)
        for entry in domain.get("entries", [])
        if isinstance(entry, dict)
    ]
    status_counts = Counter(str(entry.get("status")) for entry in entries)
    lines = [
        "---",
        "schema_version: 1",
        "id: encyclopedia-coverage",
        "title: 百科覆盖与建设进度",
        "type: guide",
        "status: published",
        "summary: 用可验证的领域清单追踪核心物种、知识条目、缺口和优先级。",
        "citation_ids: []",
        "---",
        "",
        "# 百科覆盖与建设进度",
        "",
        "本页不是用页面数量制造完成感，而是公开说明哪些知识已经可用、哪些仍需深化。",
        "核心物种是牛、猪、羊、鸡；火鸡和鸭只作为 BTW 补充；鱼与海鲜留给未来独立领域。",
        "可从[互动知识图](../explore/knowledge-map.md)探索现有关系，或沿[七站学习路线](bbq-mastery-path.md)学习。",
        "",
        "## 当前概览",
        "",
        f"- 条目总数：{len(entries)}",
        f"- 可用：{status_counts['usable']}",
        f"- 需深化：{status_counts['expand']}",
        f"- 待建设：{status_counts['planned']}",
        f"- 暂缓：{status_counts['deferred']}",
        "",
        "“可用”不表示最终真理；所有核心条目仍需随证据、测量和实验更新。",
        "",
    ]
    for domain in domains:
        if not isinstance(domain, dict):
            continue
        lines.extend(
            [
                f"## {domain['title']}",
                "",
                "| 条目 | 层级 | 状态 | 优先级 | 主要缺口 |",
                "| --- | --- | --- | --- | --- |",
            ]
        )
        for entry in domain.get("entries", []):
            if not isinstance(entry, dict):
                continue
            title = str(entry["title"])
            page = entry.get("page")
            if isinstance(page, str):
                title = f"[{title}](../{page})"
            gaps = "；".join(str(gap) for gap in entry.get("gaps", [])) or "—"
            lines.append(
                "| "
                + " | ".join(
                    [
                        title,
                        TIER_LABELS[str(entry["tier"])],
                        STATUS_LABELS[str(entry["status"])],
                        PRIORITY_LABELS[str(entry["priority"])],
                        gaps,
                    ]
                )
                + " |"
            )
        lines.append("")
    lines.extend(
        [
            "## 完整条目的最低标准",
            "",
            "一个核心条目至少需要定义、机制、关键变量、带条件的数值、实践应用、失败诊断、",
            "安全边界、测量方法、证据来源和相关条目。缺少其中任一部分时，状态不应标为“可用”。",
            "",
        ]
    )
    return "\n".join(lines)
