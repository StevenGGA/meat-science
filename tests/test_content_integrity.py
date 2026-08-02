from pathlib import Path

from meat_science.frontmatter import read_frontmatter
from meat_science.validation import (
    CORE_PAGE_LINK_RULES,
    LINK_COVERAGE_EXEMPT_TYPES,
    LINK_RE,
    PUBLISHED_MINIMUM_LINKS,
    validate_repository,
)

ROOT = Path(__file__).resolve().parents[1]


def test_repository_content_is_valid() -> None:
    report = validate_repository(ROOT, strict=True)
    assert report.errors == []


def test_no_unresolved_citation_placeholders() -> None:
    offenders: list[str] = []
    for path in (ROOT / "docs").rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        if "TODO-CITATION" in text or "待补来源" in text:
            offenders.append(str(path.relative_to(ROOT)))
    assert offenders == []


def test_core_pages_have_contextual_cross_links() -> None:
    """Keep the encyclopedia connected instead of relying only on the sidebar."""
    for path in (ROOT / "docs").rglob("*.md"):
        metadata, body = read_frontmatter(path)
        rule = CORE_PAGE_LINK_RULES.get(str(metadata.get("type", "")))
        if rule is None:
            continue
        relative_targets = {
            match.split("#", maxsplit=1)[0]
            for match in LINK_RE.findall(body)
            if not match.startswith(("http://", "https://", "mailto:", "#"))
        }
        assert len(relative_targets) >= int(rule["minimum"]), path


def test_published_pages_are_not_knowledge_islands() -> None:
    for path in (ROOT / "docs").rglob("*.md"):
        metadata, body = read_frontmatter(path)
        page_type = str(metadata.get("type", ""))
        if (
            metadata.get("status") != "published"
            or page_type in LINK_COVERAGE_EXEMPT_TYPES
        ):
            continue
        relative_targets = {
            match.split("#", maxsplit=1)[0]
            for match in LINK_RE.findall(body)
            if not match.startswith(("http://", "https://", "mailto:", "#"))
        }
        expected = int(
            CORE_PAGE_LINK_RULES.get(page_type, {"minimum": PUBLISHED_MINIMUM_LINKS})[
                "minimum"
            ]
        )
        assert len(relative_targets) >= expected, path
