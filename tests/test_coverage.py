from pathlib import Path

from meat_science.coverage import load_coverage, render_coverage
from meat_science.schemas import load_schema, schema_errors

ROOT = Path(__file__).resolve().parents[1]


def test_coverage_manifest_is_valid() -> None:
    data = load_coverage(ROOT)
    schema = load_schema(ROOT / "schemas", "coverage.schema.json")
    assert schema_errors(data, schema) == []


def test_core_species_scope_is_explicit() -> None:
    data = load_coverage(ROOT)
    assert set(data["scope"]["core_species"]) == {"beef", "pork", "lamb", "chicken"}
    assert set(data["scope"]["supplementary_species"]) == {"turkey", "duck"}
    assert set(data["scope"]["excluded_domains"]) == {"fish", "seafood"}


def test_coverage_entry_ids_are_unique_and_pages_exist() -> None:
    data = load_coverage(ROOT)
    ids: list[str] = []
    for domain in data["domains"]:
        for entry in domain["entries"]:
            ids.append(entry["id"])
            if entry["page"] is not None:
                assert (ROOT / "docs" / entry["page"]).exists(), entry["page"]
    assert len(ids) == len(set(ids))


def test_generated_coverage_page_is_current() -> None:
    path = ROOT / "docs" / "getting-started" / "encyclopedia-coverage.md"
    assert path.read_text(encoding="utf-8") == render_coverage(ROOT)
