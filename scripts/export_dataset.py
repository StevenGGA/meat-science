from __future__ import annotations

import argparse
from pathlib import Path

from meat_science.exporting import export_dataset


def main() -> int:
    parser = argparse.ArgumentParser(description="导出页面与实验元数据")
    parser.add_argument("--output", type=Path, default=Path("build/exports/meat-science.json"))
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    output = args.output if args.output.is_absolute() else root / args.output
    export_dataset(root, output)
    print(f"已导出 {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
