from pathlib import Path

from meat_science.validation import validate_repository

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
