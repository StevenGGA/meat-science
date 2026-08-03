"""Build or verify the reader-facing action reasoning page."""

from __future__ import annotations

import argparse
from pathlib import Path

from meat_science.actions import render_action_knowledge


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    destination = root / "docs" / "getting-started" / "action-reasoning.md"
    rendered = render_action_knowledge(root)
    if args.check:
        current = destination.read_text(encoding="utf-8") if destination.exists() else ""
        if current != rendered:
            print(f"action reasoning index is stale: {destination}")
            return 1
        print(f"action reasoning index is current: {destination}")
        return 0
    destination.write_text(rendered, encoding="utf-8")
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
