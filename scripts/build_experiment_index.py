from __future__ import annotations

import argparse
from pathlib import Path

from meat_science.indexing import render_experiment_index


def main() -> int:
    parser = argparse.ArgumentParser(description="生成实验索引")
    parser.add_argument("--check", action="store_true", help="仅检查索引是否最新")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    output = root / "docs" / "experiments" / "index.md"
    expected = render_experiment_index(root)
    if args.check:
        actual = output.read_text(encoding="utf-8") if output.exists() else ""
        if actual != expected:
            print("ERROR: 实验索引已过期，请运行 python scripts/build_experiment_index.py")
            return 1
        print("实验索引检查通过")
        return 0
    output.write_text(expected, encoding="utf-8")
    print(f"已生成 {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
