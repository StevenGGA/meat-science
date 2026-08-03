"""Cross-file validation for encyclopedia content and experiments."""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote

import yaml

from .atlas_page import render_atlas_page
from .frontmatter import read_frontmatter
from .knowledge_graph import render_knowledge_graph_json
from .metrics import DERIVED_COLUMNS
from .schemas import load_schema, schema_errors

LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")

CORE_PAGE_LINK_RULES = {
    "science": {"minimum": 6, "sections": {"cuts", "methods", "ingredients"}},
    "cut": {"minimum": 6, "sections": {"science", "methods", "ingredients"}},
    "method": {"minimum": 6, "sections": {"science", "cuts", "ingredients"}},
    "ingredient": {"minimum": 6, "sections": {"science", "cuts", "methods"}},
}
PUBLISHED_MINIMUM_LINKS = 2
LINK_COVERAGE_EXEMPT_TYPES = {"reference"}

RESULT_REQUIRED_COLUMNS = {
    "trial_id",
    "group_id",
    "raw_mass_g",
    "post_marination_mass_g",
    "post_rest_mass_g",
    "initial_thickness_mm",
    "final_thickness_mm",
    *DERIVED_COLUMNS,
}

REQUIRED_SECTIONS = {
    "science": [
        "摘要",
        "机制",
        "为什么重要",
        "关键变量",
        "常见误解",
        "实践建议",
        "建议实验",
        "参考",
    ],
    "cut": [
        "生物结构",
        "脂肪与胶原",
        "纹理",
        "推荐方法",
        "主要失败模式",
        "测量建议",
    ],
    "method": ["传热", "表面环境", "控制变量", "适合切块", "失败模式", "示例协议"],
    "ingredient": [
        "主要成分",
        "对肉的作用",
        "关键变量",
        "常见误解",
        "常见例子",
        "失败模式",
        "建议实验",
        "参考",
    ],
}


@dataclass
class ValidationReport:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors


def _load_yaml(path: Path) -> object:
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise ValueError(f"{path}: YAML 无法解析: {exc}") from exc


def _validate_internal_links(
    path: Path, body: str, docs_dir: Path, report: ValidationReport
) -> None:
    for raw_target in LINK_RE.findall(body):
        target = raw_target.split()[0].strip("<>")
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        relative = unquote(target.split("#", maxsplit=1)[0])
        if not relative:
            continue
        resolved = (path.parent / relative).resolve()
        if docs_dir.resolve() not in resolved.parents and resolved != docs_dir.resolve():
            report.errors.append(f"{path}: 内部链接越出 docs 目录: {target}")
        elif not resolved.exists():
            report.errors.append(f"{path}: 内部链接不存在: {target}")


def _validate_link_coverage(
    path: Path,
    body: str,
    docs_dir: Path,
    page_type: str,
    status: str,
    report: ValidationReport,
) -> None:
    """Require core encyclopedia pages to participate in the knowledge graph."""
    rule = CORE_PAGE_LINK_RULES.get(page_type)
    if rule is None and (
        status != "published" or page_type in LINK_COVERAGE_EXEMPT_TYPES
    ):
        return

    targets: set[Path] = set()
    linked_sections: set[str] = set()
    for raw_target in LINK_RE.findall(body):
        target = raw_target.split()[0].strip("<>")
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        relative = unquote(target.split("#", maxsplit=1)[0])
        if not relative:
            continue
        resolved = (path.parent / relative).resolve()
        if resolved.exists() and resolved != path.resolve():
            targets.add(resolved)
            try:
                section = resolved.relative_to(docs_dir.resolve()).parts[0]
            except ValueError:
                continue
            linked_sections.add(section)

    minimum = int(rule["minimum"]) if rule else PUBLISHED_MINIMUM_LINKS
    if len(targets) < minimum:
        report.errors.append(
            f"{path}: {page_type} 页面只有 {len(targets)} 个不同内部链接，至少需要 {minimum} 个"
        )
    missing_sections = sorted(set(rule["sections"]) - linked_sections) if rule else []
    if missing_sections:
        report.errors.append(
            f"{path}: {page_type} 页面缺少跨知识域链接: {', '.join(missing_sections)}"
        )


def _validate_result_csv(
    path: Path, group_ids: set[str], report: ValidationReport, require_rows: bool
) -> None:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        columns = set(reader.fieldnames or [])
        missing = sorted(RESULT_REQUIRED_COLUMNS - columns)
        if missing:
            report.errors.append(f"{path}: CSV 缺少列: {', '.join(missing)}")
        seen_trials: set[str] = set()
        rows = list(reader)
        if require_rows and not rows:
            report.errors.append(f"{path}: 完成状态的实验必须至少有一行结果")
        for row_number, row in enumerate(rows, start=2):
            trial_id = (row.get("trial_id") or "").strip()
            group_id = (row.get("group_id") or "").strip()
            if not trial_id:
                report.errors.append(f"{path}: 第 {row_number} 行缺少 trial_id")
            elif trial_id in seen_trials:
                report.errors.append(f"{path}: 第 {row_number} 行 trial_id 重复: {trial_id}")
            seen_trials.add(trial_id)
            if group_id not in group_ids:
                report.errors.append(f"{path}: 第 {row_number} 行引用未知 group_id: {group_id}")
            for field_name in (
                "raw_mass_g",
                "post_marination_mass_g",
                "post_rest_mass_g",
                "initial_thickness_mm",
                "final_thickness_mm",
            ):
                raw = (row.get(field_name) or "").strip()
                if not raw:
                    continue
                try:
                    value = float(raw)
                except ValueError:
                    report.errors.append(
                        f"{path}: 第 {row_number} 行 {field_name} 不是数字: {raw!r}"
                    )
                    continue
                if value <= 0:
                    report.errors.append(
                        f"{path}: 第 {row_number} 行 {field_name} 必须大于 0，实际为 {raw}"
                    )


def validate_repository(root: Path, strict: bool = False) -> ValidationReport:
    report = ValidationReport()
    docs_dir = root / "docs"
    schema_dir = root / "schemas"

    citations_path = root / "data" / "citations.yaml"
    citations = _load_yaml(citations_path)
    for message in schema_errors(citations, load_schema(schema_dir, "citation.schema.json")):
        report.errors.append(f"{citations_path}: {message}")
    citation_ids: set[str] = set()
    if isinstance(citations, list):
        for item in citations:
            if isinstance(item, dict):
                citation_id = str(item.get("id", ""))
                if citation_id in citation_ids:
                    report.errors.append(f"{citations_path}: 引用 ID 重复: {citation_id}")
                citation_ids.add(citation_id)

    coverage_path = root / "data" / "encyclopedia_coverage.yaml"
    coverage = _load_yaml(coverage_path)
    for message in schema_errors(coverage, load_schema(schema_dir, "coverage.schema.json")):
        report.errors.append(f"{coverage_path}: {message}")
    coverage_ids: set[str] = set()
    if isinstance(coverage, dict):
        for domain in coverage.get("domains", []) or []:
            if not isinstance(domain, dict):
                continue
            for entry in domain.get("entries", []) or []:
                if not isinstance(entry, dict):
                    continue
                entry_id = str(entry.get("id", ""))
                if entry_id in coverage_ids:
                    report.errors.append(f"{coverage_path}: coverage ID 重复: {entry_id}")
                coverage_ids.add(entry_id)
                page = entry.get("page")
                if isinstance(page, str) and not (docs_dir / page).exists():
                    report.errors.append(f"{coverage_path}: 页面不存在: {page}")

    numeric_facts_path = root / "data" / "numeric_facts.yaml"
    numeric_facts = _load_yaml(numeric_facts_path)
    for message in schema_errors(
        numeric_facts, load_schema(schema_dir, "numeric-facts.schema.json")
    ):
        report.errors.append(f"{numeric_facts_path}: {message}")
    fact_ids: set[str] = set()
    if isinstance(numeric_facts, dict):
        for fact in numeric_facts.get("facts", []) or []:
            if not isinstance(fact, dict):
                continue
            fact_id = str(fact.get("id", ""))
            if fact_id in fact_ids:
                report.errors.append(f"{numeric_facts_path}: 数值事实 ID 重复: {fact_id}")
            fact_ids.add(fact_id)
            citation_id = str(fact.get("source_citation_id", ""))
            if citation_id not in citation_ids:
                report.errors.append(
                    f"{numeric_facts_path}: 引用未知 citation ID: {citation_id}"
                )
            page = fact.get("page")
            if isinstance(page, str) and not (docs_dir / page).exists():
                report.errors.append(f"{numeric_facts_path}: 页面不存在: {page}")
            canonical = fact.get("canonical")
            if (
                isinstance(canonical, dict)
                and canonical.get("kind") == "range"
                and isinstance(canonical.get("min"), (int, float))
                and isinstance(canonical.get("max"), (int, float))
                and canonical["min"] > canonical["max"]
            ):
                report.errors.append(f"{numeric_facts_path}: 范围上下限颠倒: {fact_id}")

    knowledge_graph_path = root / "data" / "knowledge_graph.yaml"
    knowledge_graph = _load_yaml(knowledge_graph_path)
    for message in schema_errors(
        knowledge_graph, load_schema(schema_dir, "knowledge-graph.schema.json")
    ):
        report.errors.append(f"{knowledge_graph_path}: {message}")
    graph_node_ids: set[str] = set()
    graph_link_ids: set[str] = set()
    if isinstance(knowledge_graph, dict):
        categories = {
            str(category.get("id", ""))
            for category in knowledge_graph.get("categories", []) or []
            if isinstance(category, dict)
        }
        graph_nodes = knowledge_graph.get("nodes", []) or []
        for node in graph_nodes:
            if not isinstance(node, dict):
                continue
            node_id = str(node.get("id", ""))
            if node_id in graph_node_ids:
                report.errors.append(f"{knowledge_graph_path}: 图节点 ID 重复: {node_id}")
            graph_node_ids.add(node_id)
            category = str(node.get("category", ""))
            if category not in categories:
                report.errors.append(f"{knowledge_graph_path}: 图节点引用未知类别: {category}")
            page = node.get("page")
            if isinstance(page, str):
                page_path = docs_dir / page
                if not page_path.exists():
                    report.errors.append(f"{knowledge_graph_path}: 图节点页面不存在: {page}")
                else:
                    try:
                        metadata, _body = read_frontmatter(page_path)
                    except ValueError as exc:
                        report.errors.append(str(exc))
                    else:
                        if metadata.get("status") != "published":
                            report.errors.append(
                                f"{knowledge_graph_path}: 图节点页面未发布: {page}"
                            )
                        if metadata.get("id") != node_id:
                            report.errors.append(
                                f"{knowledge_graph_path}: 图节点 ID 与页面 frontmatter 不一致: "
                                f"{node_id} != {metadata.get('id')}"
                            )
        for link in knowledge_graph.get("links", []) or []:
            if not isinstance(link, dict):
                continue
            link_id = str(link.get("id", ""))
            if link_id in graph_link_ids:
                report.errors.append(f"{knowledge_graph_path}: 图关系 ID 重复: {link_id}")
            graph_link_ids.add(link_id)
            source = str(link.get("source", ""))
            target = str(link.get("target", ""))
            if source not in graph_node_ids or target not in graph_node_ids:
                report.errors.append(
                    f"{knowledge_graph_path}: 图关系端点不存在: {link_id} ({source} -> {target})"
                )
            if source == target:
                report.errors.append(f"{knowledge_graph_path}: 图关系不能自环: {link_id}")
            source_page = link.get("source_page")
            if isinstance(source_page, str) and not (docs_dir / source_page).exists():
                report.errors.append(
                    f"{knowledge_graph_path}: 图关系来源页面不存在: {source_page}"
                )
            for citation_id in link.get("citation_ids", []) or []:
                if citation_id not in citation_ids:
                    report.errors.append(
                        f"{knowledge_graph_path}: 图关系引用未知 citation ID: {citation_id}"
                    )

    graph_json_path = docs_dir / "assets" / "data" / "knowledge-graph.json"
    if not graph_json_path.exists() or graph_json_path.read_text(
        encoding="utf-8"
    ) != render_knowledge_graph_json(root):
        report.errors.append(f"{graph_json_path}: 生成的知识图 JSON 已过期")
    atlas_page_path = docs_dir / "explore" / "knowledge-map.md"
    if not atlas_page_path.exists() or atlas_page_path.read_text(
        encoding="utf-8"
    ) != render_atlas_page(root):
        report.errors.append(f"{atlas_page_path}: 生成的 3D 知识图页面已过期")

    page_ids: set[str] = set()
    cut_ids: set[str] = set()
    schema_by_type = {
        "cut": "cut.schema.json",
        "method": "method.schema.json",
        "ingredient": "ingredient.schema.json",
    }
    for path in sorted(docs_dir.rglob("*.md")):
        try:
            metadata, body = read_frontmatter(path)
        except ValueError as exc:
            report.errors.append(str(exc))
            continue
        page_type = str(metadata.get("type", ""))
        schema_name = schema_by_type.get(page_type, "content.schema.json")
        for message in schema_errors(metadata, load_schema(schema_dir, schema_name)):
            report.errors.append(f"{path}: {message}")
        page_id = str(metadata.get("id", ""))
        if page_id in page_ids:
            report.errors.append(f"{path}: 页面 ID 重复: {page_id}")
        page_ids.add(page_id)
        if page_type == "cut":
            cut_ids.add(page_id)
        for citation_id in metadata.get("citation_ids", []) or []:
            if citation_id not in citation_ids:
                report.errors.append(f"{path}: 引用了不存在的 citation_id: {citation_id}")
        for section in REQUIRED_SECTIONS.get(page_type, []):
            if not re.search(rf"^##+\s+{re.escape(section)}(?:\s|$)", body, re.MULTILINE):
                report.errors.append(f"{path}: {page_type} 页面缺少章节“{section}”")
        _validate_internal_links(path, body, docs_dir, report)
        _validate_link_coverage(
            path,
            body,
            docs_dir,
            page_type,
            str(metadata.get("status", "")),
            report,
        )

    experiment_ids: set[str] = set()
    for experiment_path in sorted((docs_dir / "experiments").glob("EXP-*/experiment.yaml")):
        data = _load_yaml(experiment_path)
        for message in schema_errors(data, load_schema(schema_dir, "experiment.schema.json")):
            report.errors.append(f"{experiment_path}: {message}")
        if not isinstance(data, dict):
            continue
        experiment_id = str(data.get("experiment_id", ""))
        if experiment_id in experiment_ids:
            report.errors.append(f"{experiment_path}: 实验 ID 重复: {experiment_id}")
        experiment_ids.add(experiment_id)
        for citation_id in data.get("citation_ids", []) or []:
            if citation_id not in citation_ids:
                report.errors.append(
                    f"{experiment_path}: 引用了不存在的 citation_id: {citation_id}"
                )
        sample = data.get("sample")
        if isinstance(sample, dict) and sample.get("cut_id") not in cut_ids:
            report.errors.append(
                f"{experiment_path}: 引用了不存在的 cut_id: {sample.get('cut_id')}"
            )
        groups = (
            data.get("design", {}).get("groups", [])
            if isinstance(data.get("design"), dict)
            else []
        )
        group_ids = {str(group.get("id")) for group in groups if isinstance(group, dict)}
        if len(group_ids) != len(groups):
            report.errors.append(f"{experiment_path}: group id 必须唯一")
        results_path = experiment_path.parent / str(data.get("results_file", "results.csv"))
        if not results_path.exists():
            report.errors.append(f"{experiment_path}: results_file 不存在: {results_path.name}")
        else:
            _validate_result_csv(
                results_path,
                group_ids,
                report,
                require_rows=data.get("status") == "complete",
            )

    if strict:
        report.errors.extend(f"严格模式: {warning}" for warning in report.warnings)
    return report
