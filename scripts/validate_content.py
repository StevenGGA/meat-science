from __future__ import annotations

import argparse
from pathlib import Path

from meat_science.validation import validate_repository


def main() -> int:
    parser = argparse.ArgumentParser(description="验证百科页面、引用、实验 YAML 和结果 CSV")
    parser.add_argument("--strict", action="store_true", help="将警告视为错误")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    report = validate_repository(root, strict=args.strict)
    for warning in report.warnings:
        print(f"WARNING: {warning}")
    for error in report.errors:
        print(f"ERROR: {error}")
    if report.ok:
        print("内容验证通过")
        return 0
    print(f"内容验证失败：{len(report.errors)} 个错误")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
