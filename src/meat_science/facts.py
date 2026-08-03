"""Load and render the evidence-aware numeric facts registry."""

from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import Any

import yaml

TYPE_LABELS = {
    "safety": "安全底线",
    "study": "研究条件",
    "practice": "实践测量",
}
TYPE_ORDER = ("safety", "study", "practice")
SPECIES_LABELS = {
    "all": "全部",
    "beef": "牛",
    "pork": "猪",
    "lamb": "羊",
    "chicken": "鸡",
    "turkey": "火鸡",
    "duck": "鸭",
}


def load_numeric_facts(root: Path) -> dict[str, Any]:
    path = root / "data" / "numeric_facts.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: 数值事实注册表必须是对象")
    return data


def _format_number(value: int | float) -> str:
    return f"{value:g}"


def _format_seconds(value: int | float) -> str:
    if value % 3600 == 0:
        return f"{_format_number(value / 3600)} 小时"
    if value % 60 == 0:
        return f"{_format_number(value / 60)} 分钟"
    return f"{_format_number(value)} 秒"


def _format_canonical(fact: dict[str, Any]) -> str:
    canonical = fact["canonical"]
    unit = canonical["unit"]
    if canonical["kind"] == "scalar":
        if unit == "s":
            rendered = _format_seconds(canonical["value"])
        else:
            rendered = f"{_format_number(canonical['value'])} {unit}"
    else:
        if unit == "s":
            rendered = (
                f"{_format_seconds(canonical['min'])}–"
                f"{_format_seconds(canonical['max'])}"
            )
        else:
            rendered = (
                f"{_format_number(canonical['min'])}–"
                f"{_format_number(canonical['max'])} {unit}"
            )
    if fact.get("approximate", False):
        rendered = f"约 {rendered}"
    duration_seconds = fact.get("duration_seconds")
    if duration_seconds is None:
        return rendered
    duration = _format_seconds(duration_seconds)
    return f"{rendered}；{fact['duration_label']} {duration}"


def _format_quantity(quantity: dict[str, Any]) -> str:
    unit = quantity["unit"]
    if quantity["kind"] == "scalar":
        if unit == "s":
            return _format_seconds(quantity["value"])
        return f"{_format_number(quantity['value'])} {unit}"
    if unit == "s":
        return (
            f"{_format_seconds(quantity['min'])}–"
            f"{_format_seconds(quantity['max'])}"
        )
    return (
        f"{_format_number(quantity['min'])}–"
        f"{_format_number(quantity['max'])} {unit}"
    )


def _format_conditions(fact: dict[str, Any]) -> str:
    conditions = fact.get("conditions", [])
    if not conditions:
        return "—"
    return "；".join(
        f"{condition['label']} {_format_quantity(condition['quantity'])}"
        for condition in conditions
    )


def _format_species(species: str | list[str]) -> str:
    if isinstance(species, str):
        return SPECIES_LABELS[species]
    return "、".join(SPECIES_LABELS[item] for item in species)


def _escape_cell(value: object) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def render_numeric_facts(root: Path) -> str:
    data = load_numeric_facts(root)
    facts = data.get("facts", [])
    citation_ids = list(dict.fromkeys(str(fact["source_citation_id"]) for fact in facts))
    type_counts = Counter(str(fact["fact_type"]) for fact in facts)
    citation_yaml = ", ".join(citation_ids)
    lines = [
        "---",
        "schema_version: 1",
        "id: numeric-facts",
        "title: 数值事实索引",
        "type: guide",
        "status: published",
        "summary: 集中列出带适用范围、来源和不可外推边界的安全、研究与实践数值。",
        f"citation_ids: [{citation_yaml}]",
        "---",
        "",
        "# 数值事实索引",
        "",
        "本页由 `data/numeric_facts.yaml` 构建。数值不是脱离上下文的答案：",
        "安全底线、研究条件和实践测量必须分开阅读。",
        "公制值是注册表的规范值；显示精度不代表测量准确度。",
        "",
        "## 当前概览",
        "",
        f"- 事实总数：{len(facts)}",
        f"- 安全底线：{type_counts['safety']}",
        f"- 研究条件：{type_counts['study']}",
        f"- 实践测量：{type_counts['practice']}",
        "",
    ]
    for fact_type in TYPE_ORDER:
        selected = [fact for fact in facts if fact["fact_type"] == fact_type]
        if not selected:
            continue
        lines.extend(
            [
                f"## {TYPE_LABELS[fact_type]}",
                "",
                "| 事实 | 物种 / 形态 | 规范数值 | 对应条件 | 条件与边界 |",
                "| --- | --- | --- | --- | --- |",
            ]
        )
        for fact in selected:
            title = f"[{fact['title']}](../{fact['page']})"
            source = f"[来源](../references.md#{fact['source_citation_id']})"
            species_and_form = f"{_format_species(fact['species'])} / `{fact['food_form']}`"
            boundary = (
                f"{fact['context']} **定位：**{fact['source_locator']} "
                f"**不可外推：**{fact['non_extrapolation']} {source}"
            )
            cells = [
                title,
                species_and_form,
                _format_canonical(fact),
                _format_conditions(fact),
                boundary,
            ]
            lines.append("| " + " | ".join(_escape_cell(cell) for cell in cells) + " |")
        lines.append("")
    lines.extend(
        [
            "## 使用规则",
            "",
            "- `safety` 是明确来源下的安全底线，不与口感终点混写。",
            "- `study` 只描述给定样品、设备和实验设计，不自动生成家庭配方。",
            "- `practice` 是测量或实验起点，必须保留仪器、原始读数和偏差。",
            "- 注册表只保存规范公制值；换算显示不改变原始数据。",
            "",
        ]
    )
    return "\n".join(lines)
