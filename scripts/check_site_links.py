from __future__ import annotations

import argparse
from pathlib import Path

from meat_science.site_links import validate_site_links


def main() -> int:
    parser = argparse.ArgumentParser(
        description="检查 MkDocs 构建产物中的站内页面链接与页内锚点"
    )
    parser.add_argument("site_dir", nargs="?", default="site", type=Path)
    parser.add_argument(
        "--base-path",
        default="",
        help="部署 URL 的路径前缀，例如 /meat-science/",
    )
    args = parser.parse_args()

    errors = validate_site_links(args.site_dir, base_path=args.base_path)
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        print(f"站内链接检查失败：{len(errors)} 个错误")
        return 1
    print("站内页面链接与锚点检查通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
