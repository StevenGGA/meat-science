from __future__ import annotations

import argparse
from pathlib import Path

from meat_science.atlas_page import render_atlas_page


def main() -> int:
    parser = argparse.ArgumentParser(description="生成 3D 知识图页面")
    parser.add_argument("--check", action="store_true", help="仅检查生成页面是否最新")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    path = root / "docs" / "explore" / "knowledge-map.md"
    expected = render_atlas_page(root)
    if args.check:
        if not path.exists() or path.read_text(encoding="utf-8") != expected:
            print("ERROR: 3D 知识图页面已过期，请运行 python scripts/build_atlas_page.py")
            return 1
        print("3D 知识图页面检查通过")
        return 0
    path.write_text(expected, encoding="utf-8", newline="\n")
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
