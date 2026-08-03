"""Validate clickable internal links in a built static documentation site."""

from __future__ import annotations

from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

IGNORED_SCHEMES = {"data", "javascript", "mailto", "tel"}


@dataclass
class ParsedPage:
    links: list[str] = field(default_factory=list)
    assets: list[str] = field(default_factory=list)
    anchors: set[str] = field(default_factory=set)


class PageParser(HTMLParser):
    """Collect links and valid fragment targets from one generated page."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.page = ParsedPage()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {name: value for name, value in attrs if value is not None}
        element_id = values.get("id")
        if element_id:
            self.page.anchors.add(element_id)
        if tag == "a" and values.get("name"):
            self.page.anchors.add(values["name"])
        if tag == "a" and values.get("href"):
            self.page.links.append(values["href"])
        if tag == "script" and values.get("src"):
            self.page.assets.append(values["src"])
        for attribute in ("data-graph-url", "data-library-url"):
            if values.get(attribute):
                self.page.assets.append(values[attribute])


def parse_page(path: Path) -> ParsedPage:
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser.page


def _target_path(site_dir: Path, source: Path, href_path: str) -> Path:
    decoded = unquote(href_path).replace("/", Path("/").anchor or "/")
    if href_path.startswith("/"):
        candidate = site_dir / decoded.lstrip("/\\")
    else:
        candidate = source.parent / decoded
    candidate = candidate.resolve()
    if href_path.endswith(("/", "\\")) or candidate.is_dir():
        return candidate / "index.html"
    return candidate


def _site_relative_path(href_path: str, base_path: str) -> str | None:
    if not href_path.startswith("/") or not base_path:
        return href_path
    normalized_base = "/" + base_path.strip("/")
    if href_path == normalized_base or href_path == f"{normalized_base}/":
        return "/"
    prefix = f"{normalized_base}/"
    if href_path.startswith(prefix):
        return f"/{href_path[len(prefix):]}"
    return None


def validate_site_links(site_dir: Path, base_path: str = "") -> list[str]:
    """Return human-readable errors for broken internal page links and fragments."""
    root = site_dir.resolve()
    pages = {path.resolve(): parse_page(path) for path in sorted(root.rglob("*.html"))}
    errors: list[str] = []

    for source, page in pages.items():
        source_name = source.relative_to(root).as_posix()
        for href in page.links:
            split = urlsplit(href)
            if split.scheme in {"http", "https"} or split.scheme in IGNORED_SCHEMES:
                continue
            if split.netloc or href.startswith("//"):
                continue

            site_path = _site_relative_path(split.path, base_path)
            if site_path is None:
                errors.append(
                    f"{source_name}: absolute link is outside site base {base_path}: {href}"
                )
                continue
            target = _target_path(root, source, site_path) if site_path else source
            try:
                target.relative_to(root)
            except ValueError:
                errors.append(f"{source_name}: link leaves site root: {href}")
                continue

            if not target.exists():
                errors.append(f"{source_name}: missing target: {href}")
                continue

            fragment = unquote(split.fragment)
            if fragment and target.suffix.lower() == ".html":
                target_page = pages.get(target.resolve())
                if target_page is None or fragment not in target_page.anchors:
                    target_name = target.relative_to(root).as_posix()
                    errors.append(
                        f"{source_name}: missing fragment #{fragment} in {target_name}"
                    )

        for asset in page.assets:
            split = urlsplit(asset)
            if split.scheme in {"http", "https"} or split.netloc or asset.startswith("//"):
                continue
            site_path = _site_relative_path(split.path, base_path)
            if site_path is None:
                errors.append(
                    f"{source_name}: absolute asset is outside site base {base_path}: {asset}"
                )
                continue
            target = _target_path(root, source, site_path)
            try:
                target.relative_to(root)
            except ValueError:
                errors.append(f"{source_name}: asset leaves site root: {asset}")
                continue
            if not target.exists():
                errors.append(f"{source_name}: missing asset: {asset}")

    return errors
