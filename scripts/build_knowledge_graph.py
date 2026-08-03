"""Build or verify the renderer-facing semantic knowledge graph JSON."""

from __future__ import annotations

import argparse
from pathlib import Path

from meat_science.knowledge_graph import render_knowledge_graph_json


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    destination = root / "docs" / "assets" / "data" / "knowledge-graph.json"
    rendered = render_knowledge_graph_json(root)
    if args.check:
        current = destination.read_text(encoding="utf-8") if destination.exists() else ""
        if current != rendered:
            print(f"knowledge graph JSON is stale: {destination}")
            return 1
        print(f"knowledge graph JSON is current: {destination}")
        return 0
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(rendered, encoding="utf-8")
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
