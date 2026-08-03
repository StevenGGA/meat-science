from __future__ import annotations

import re
from pathlib import Path

import yaml

from meat_science.knowledge_graph import (
    build_knowledge_graph,
    load_knowledge_graph,
    load_page_frontmatter,
    render_knowledge_graph_json,
)
from meat_science.schemas import load_schema, schema_errors

ROOT = Path(__file__).resolve().parents[1]


def _linked_pages(page: str) -> set[Path]:
    source = ROOT / "docs" / page
    text = source.read_text(encoding="utf-8")
    targets: set[Path] = set()
    for destination in re.findall(r"\]\(([^)]+)\)", text):
        destination = destination.split("#", 1)[0].split("?", 1)[0]
        if not destination or "://" in destination or destination.startswith("mailto:"):
            continue
        target = (source.parent / destination).resolve()
        if not target.suffix:
            target = target.with_suffix(".md")
        targets.add(target)
    return targets


def _has_heading(page: str, anchor: str) -> bool:
    text = (ROOT / "docs" / page).read_text(encoding="utf-8")
    explicit = re.compile(rf"^#{{1,6}}\s+.*\{{#{re.escape(anchor)}\}}\s*$", re.MULTILINE)
    implicit = re.compile(rf"^#{{1,6}}\s+{re.escape(anchor)}\s*$", re.MULTILINE)
    return bool(explicit.search(text) or implicit.search(text))


def test_knowledge_graph_manifest_is_valid() -> None:
    data = load_knowledge_graph(ROOT)
    schema = load_schema(ROOT / "schemas", "knowledge-graph.schema.json")
    assert schema_errors(data, schema) == []


def test_nodes_are_unique_published_canonical_pages() -> None:
    data = load_knowledge_graph(ROOT)
    category_ids = [category["id"] for category in data["categories"]]
    node_ids = [node["id"] for node in data["nodes"]]
    assert len(category_ids) == len(set(category_ids))
    assert len(node_ids) == len(set(node_ids)) == 51
    assert {"fish-seafood", "turkey-duck-btw"}.isdisjoint(node_ids)
    for node in data["nodes"]:
        assert node["category"] in category_ids
        frontmatter = load_page_frontmatter(ROOT, node["page"])
        assert frontmatter["id"] == node["id"], node["page"]
        assert frontmatter["status"] == "published", node["page"]
        assert frontmatter.get("title") and frontmatter.get("summary"), node["page"]


def test_links_have_valid_endpoints_sources_and_citations() -> None:
    data = load_knowledge_graph(ROOT)
    node_pages = {node["id"]: node["page"] for node in data["nodes"]}
    link_ids = [link["id"] for link in data["links"]]
    assert len(link_ids) == len(set(link_ids))
    citations = yaml.safe_load((ROOT / "data" / "citations.yaml").read_text(encoding="utf-8"))
    citation_ids = {citation["id"] for citation in citations}
    for link in data["links"]:
        assert link["source"] in node_pages
        assert link["target"] in node_pages
        assert link["source"] != link["target"]
        assert link["source_page"] == node_pages[link["source"]]
        source_frontmatter = load_page_frontmatter(ROOT, link["source_page"])
        source_citations = set(source_frontmatter.get("citation_ids", []))
        assert set(link["citation_ids"]) <= source_citations <= citation_ids
        if link.get("source_anchor"):
            assert _has_heading(link["source_page"], link["source_anchor"]), link["id"]
        else:
            target = (ROOT / "docs" / node_pages[link["target"]]).resolve()
            assert target in _linked_pages(link["source_page"]), link["id"]


def test_renderer_json_has_directory_urls_and_stable_coordinates() -> None:
    first = build_knowledge_graph(ROOT)
    second = build_knowledge_graph(ROOT)
    assert first == second
    assert len(first["nodes"]) == 51
    for node in first["nodes"]:
        assert node["url"].startswith("../../") and node["url"].endswith("/")
        assert ".md" not in node["url"]
        assert all(isinstance(node[axis], float) for axis in ("x", "y", "z"))
    for link in first["links"]:
        assert link["source_url"].startswith("../../")
        assert ".md" not in link["source_url"]


def test_published_knowledge_graph_is_connected() -> None:
    graph = build_knowledge_graph(ROOT)
    neighbors = {node["id"]: set() for node in graph["nodes"]}
    for link in graph["links"]:
        neighbors[link["source"]].add(link["target"])
        neighbors[link["target"]].add(link["source"])

    root_id = next(node["id"] for node in graph["nodes"] if node["category"] == "root")
    visited = {root_id}
    pending = [root_id]
    while pending:
        current = pending.pop()
        for neighbor in neighbors[current] - visited:
            visited.add(neighbor)
            pending.append(neighbor)

    assert visited == set(neighbors)


def test_generated_knowledge_graph_json_is_current() -> None:
    destination = ROOT / "docs" / "assets" / "data" / "knowledge-graph.json"
    assert destination.read_text(encoding="utf-8") == render_knowledge_graph_json(ROOT)
