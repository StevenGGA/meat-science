"""Build or verify the reader-facing numeric facts page."""

from __future__ import annotations

import argparse
from pathlib import Path

from meat_science.facts import render_numeric_facts


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    destination = root / "docs" / "getting-started" / "numeric-facts.md"
    rendered = render_numeric_facts(root)
    if args.check:
        current = destination.read_text(encoding="utf-8") if destination.exists() else ""
        if current != rendered:
            print(f"numeric facts index is stale: {destination}")
            return 1
        print(f"numeric facts index is current: {destination}")
        return 0
    destination.write_text(rendered, encoding="utf-8")
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
