"""Load and render the action-to-theory learning registry."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from meat_science.facts import _format_canonical, load_numeric_facts
from meat_science.frontmatter import read_frontmatter


def load_action_knowledge(root: Path) -> dict[str, Any]:
    path = root / "data" / "action_knowledge.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: 动作推理注册表必须是对象")
    return data


def _escape_cell(value: object) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def _render_bullets(items: list[str]) -> list[str]:
    return [f"- {item}" for item in items]


def render_action_knowledge(root: Path) -> str:
    actions = sorted(load_action_knowledge(root)["actions"], key=lambda item: item["order"])
    facts = {fact["id"]: fact for fact in load_numeric_facts(root)["facts"]}
    citation_ids = list(
        dict.fromkeys(
            facts[fact_id]["source_citation_id"]
            for action in actions
            for fact_id in action["numeric_fact_ids"]
        )
    )
    citation_yaml = ", ".join(citation_ids)
    lines = [
        "---",
        "schema_version: 1",
        "id: action-reasoning",
        "title: 从动作到理论：完整烹饪推理链",
        "type: guide",
        "status: published",
        (
            "summary: 按实际操作顺序解释每个动作怎么做、为什么、看什么信号，"
            "以及背后的物理、化学、数值和失败边界。"
        ),
        f"citation_ids: [{citation_yaml}]",
        "---",
        "",
        "# 从动作到理论：完整烹饪推理链",
        "",
        "这不是一份固定菜谱，而是一套可以迁移到牛、猪、羊和鸡的推理骨架。",
        "第一次阅读只看“先会做”和“观察信号”；第二次补上“为什么”；",
        "第三次进入物理与化学；最后结合数值锚点和失败边界，尝试在厚度、部位或设备变化后自己推导。",
        "",
        "## 一眼看懂整个流程",
        "",
        "| 顺序 | 阶段 | 动作 | 最先回答的问题 |",
        "| --- | --- | --- | --- |",
    ]
    for action in actions:
        first_action = action["do"][0]
        cells = [
            f"{action['order']:02d}",
            action["stage"],
            f"[{action['title']}](#{action['id']})",
            first_action,
        ]
        lines.append("| " + " | ".join(_escape_cell(cell) for cell in cells) + " |")

    lines.extend(
        [
            "",
            "## 阅读层级",
            "",
            "1. **能执行**：知道动作、顺序和最基本的停止条件。",
            "2. **能解释**：知道动作正在控制哪个变量，而不是背口令。",
            "3. **能测量**：把温度、时间、质量、厚度和感官信号写成记录。",
            "4. **能推导**：理解热、质量传递和蛋白化学后，能处理陌生切块与设备。",
            "5. **能证伪**：失败时提出互斥假设，用单变量实验判断是哪条机制。",
            "",
        ]
    )

    for action in actions:
        lines.extend(
            [
                f"## {action['order']:02d} · {action['title']} {{#{action['id']}}}",
                "",
                f"**阶段：**{action['stage']}",
                "",
                "### 先会做",
                "",
            ]
        )
        lines.extend(f"{index}. {item}" for index, item in enumerate(action["do"], 1))
        lines.extend(["", "### 为什么", "", action["why"], "", "### 观察信号", ""])
        lines.extend(_render_bullets(action["observe"]))
        lines.extend(["", "### 物理底层", ""])
        lines.extend(_render_bullets(action["physics"]))
        lines.extend(["", "### 化学底层", ""])
        lines.extend(_render_bullets(action["chemistry"]))

        fact_ids = action["numeric_fact_ids"]
        lines.extend(["", "### 数值锚点", ""])
        if fact_ids:
            for fact_id in fact_ids:
                fact = facts[fact_id]
                lines.append(
                    f"- **[{fact['title']}](../{fact['page']})：{_format_canonical(fact)}。** "
                    f"{fact['context']} 不可外推：{fact['non_extrapolation']}"
                )
        else:
            lines.append(
                "- 此动作当前没有可脱离具体切块使用的统一数值；记录自己的厚度、质量与温度曲线，"
                "不要把经验口令伪装成常数。"
            )

        lines.extend(["", "### 常见失效", ""])
        lines.extend(_render_bullets(action["failure_modes"]))
        links = " · ".join(
            f"[{read_frontmatter(root / 'docs' / page)[0]['title']}](../{page})"
            for page in action["pages"]
        )
        lines.extend(["", f"**继续深入：**{links}", ""])

    lines.extend(
        [
            "## 怎样确认自己真正理解",
            "",
            "选一块从未做过的肉，不查固定时间表，先写出：风险形态、最大厚度、盐质量、",
            "热源边界、探针位置、阶段切换信号、安全终点、口感终点、静置与冷却计划。",
            "再为每个动作分别写一句物理解释和一句化学解释。能在实际曲线偏离预期时修改计划，",
            "而不是继续背原时间表，才算从“会照做”进入“会推导”。",
            "",
            "所有数字的完整条件、来源定位和不可外推边界见[数值事实索引](numeric-facts.md)。",
            "",
        ]
    )
    return "\n".join(lines)
