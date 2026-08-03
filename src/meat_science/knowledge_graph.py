"""Build the validated semantic knowledge graph consumed by the site renderer."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path, PurePosixPath
from typing import Any

import yaml

RELATION_LABELS = {
    "includes_topic": "学习路线包含",
    "indexes": "索引条目",
    "modifies": "影响机制",
    "used_in": "用于工艺",
    "requires_boundary": "需要安全边界",
    "guides": "指导实践",
    "tests": "检验",
}
CLAIM_LABELS = {
    "taxonomy": "分类关系",
    "mechanism": "机制关系",
    "practice": "实践近似",
    "safety": "安全规则",
    "study": "实验设计",
}
CATEGORY_CENTERS = {
    "root": (0.0, 0.0, 0.0),
    "species": (-250.0, 10.0, 20.0),
    "cut": (-165.0, 95.0, -35.0),
    "science": (0.0, 175.0, 25.0),
    "method": (175.0, 95.0, -20.0),
    "ingredient": (225.0, -75.0, 35.0),
    "safety": (45.0, -210.0, -35.0),
    "protocol": (-105.0, -190.0, 45.0),
    "experiment": (-220.0, -135.0, -25.0),
    "diagnosis": (-270.0, -45.0, 90.0),
    "resource": (15.0, -105.0, 165.0),
}


def load_knowledge_graph(root: Path) -> dict[str, Any]:
    path = root / "data" / "knowledge_graph.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: knowledge graph must be an object")
    return data


def load_page_frontmatter(root: Path, page: str) -> dict[str, Any]:
    path = root / "docs" / page
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing YAML frontmatter")
    frontmatter = yaml.safe_load(text.split("---\n", 2)[1])
    if not isinstance(frontmatter, dict):
        raise ValueError(f"{path}: frontmatter must be an object")
    return frontmatter


def page_directory_url(page: str) -> str:
    path = PurePosixPath(page)
    if path.name in {"index.md", "README.md"}:
        route = path.parent.as_posix()
    else:
        route = path.with_suffix("").as_posix()
    return f"../../{route.strip('/')}/" if route != "." else "../../"


def stable_coordinates(node_id: str, category: str) -> tuple[float, float, float]:
    if category == "root":
        return (0.0, 0.0, 0.0)
    digest = hashlib.sha256(node_id.encode("utf-8")).digest()
    offsets = tuple(((digest[index] / 255.0) * 2.0 - 1.0) * 48.0 for index in range(3))
    center = CATEGORY_CENTERS[category]
    return tuple(round(center[index] + offsets[index], 3) for index in range(3))


def build_knowledge_graph(root: Path) -> dict[str, Any]:
    data = load_knowledge_graph(root)
    rendered_nodes: list[dict[str, Any]] = []
    for node in data["nodes"]:
        frontmatter = load_page_frontmatter(root, node["page"])
        x, y, z = stable_coordinates(node["id"], node["category"])
        rendered_nodes.append(
            {
                "id": node["id"],
                "title": frontmatter["title"],
                "category": node["category"],
                "url": page_directory_url(node["page"]),
                "summary": frontmatter["summary"],
                "keywords": node["keywords"],
                "weight": node["weight"],
                "x": x,
                "y": y,
                "z": z,
                "citation_ids": frontmatter.get("citation_ids", []),
            }
        )
    rendered_links: list[dict[str, Any]] = []
    for link in data["links"]:
        source_url = page_directory_url(link["source_page"])
        if link.get("source_anchor"):
            source_url += f"#{link['source_anchor']}"
        rendered_links.append(
            {
                "id": link["id"],
                "source": link["source"],
                "target": link["target"],
                "relation": link["relation"],
                "relation_label": RELATION_LABELS[link["relation"]],
                "claim_class": link["claim_class"],
                "claim_label": CLAIM_LABELS[link["claim_class"]],
                "scope": link["scope"],
                "note": link["note"],
                "source_url": source_url,
                "citation_ids": link["citation_ids"],
            }
        )
    return {
        "schema_version": data["schema_version"],
        "categories": data["categories"],
        "nodes": rendered_nodes,
        "links": rendered_links,
    }


def render_knowledge_graph_json(root: Path) -> str:
    return json.dumps(build_knowledge_graph(root), ensure_ascii=False, indent=2) + "\n"
