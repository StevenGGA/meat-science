from __future__ import annotations

import argparse
import csv
from pathlib import Path

from meat_science.metrics import DERIVED_COLUMNS, calculate_row


def main() -> int:
    parser = argparse.ArgumentParser(description="计算实验 CSV 的成品率与质量/厚度变化")
    parser.add_argument("csv_path", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="把计算值写回 CSV")
    mode.add_argument("--check", action="store_true", help="检查已有值是否与重算结果一致")
    args = parser.parse_args()

    with args.csv_path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)
    for column in DERIVED_COLUMNS:
        if column not in fieldnames:
            fieldnames.append(column)

    mismatches: list[str] = []
    for row_number, row in enumerate(rows, start=2):
        expected = calculate_row(row)
        if args.check:
            for column, value in expected.items():
                if (row.get(column) or "").strip() != value:
                    mismatches.append(
                        f"第 {row_number} 行 {column}: 记录值={row.get(column)!r}, 应为={value!r}"
                    )
        row.update(expected)

    if mismatches:
        for message in mismatches:
            print(f"ERROR: {message}")
        return 1
    if args.write:
        with args.csv_path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        print(f"已更新 {args.csv_path}")
    elif args.check:
        print("指标检查通过")
    else:
        for row in rows:
            print(row.get("trial_id", "<unknown>"), calculate_row(row))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
