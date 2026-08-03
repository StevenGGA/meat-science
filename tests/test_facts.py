from pathlib import Path

import yaml

from meat_science.facts import load_numeric_facts, render_numeric_facts
from meat_science.schemas import load_schema, schema_errors

ROOT = Path(__file__).resolve().parents[1]


def test_numeric_facts_manifest_is_valid() -> None:
    data = load_numeric_facts(ROOT)
    schema = load_schema(ROOT / "schemas", "numeric-facts.schema.json")
    assert schema_errors(data, schema) == []


def test_fact_ids_are_unique_and_ranges_are_ordered() -> None:
    facts = load_numeric_facts(ROOT)["facts"]
    ids = [fact["id"] for fact in facts]
    assert len(ids) == len(set(ids))
    for fact in facts:
        canonical = fact["canonical"]
        if canonical["kind"] == "range":
            assert canonical["min"] <= canonical["max"], fact["id"]
        for condition in fact.get("conditions", []):
            quantity = condition["quantity"]
            if quantity["kind"] == "range":
                assert quantity["min"] <= quantity["max"], fact["id"]


def test_numeric_registry_has_depth_and_source_locators() -> None:
    facts = load_numeric_facts(ROOT)["facts"]
    assert len(facts) >= 40
    assert sum(bool(fact.get("conditions")) for fact in facts) >= 20
    assert all(fact["source_locator"].strip() for fact in facts)
    species = {
        item
        for fact in facts
        if isinstance(fact["species"], list)
        for item in fact["species"]
    }
    assert {"beef", "pork", "lamb", "chicken"} <= species


def test_fact_pages_and_citations_exist() -> None:
    facts = load_numeric_facts(ROOT)["facts"]
    citations = yaml.safe_load((ROOT / "data" / "citations.yaml").read_text(encoding="utf-8"))
    citation_ids = {citation["id"] for citation in citations}
    for fact in facts:
        assert (ROOT / "docs" / fact["page"]).exists(), fact["page"]
        assert fact["source_citation_id"] in citation_ids, fact["source_citation_id"]


def test_generated_numeric_facts_page_is_current() -> None:
    path = ROOT / "docs" / "getting-started" / "numeric-facts.md"
    assert path.read_text(encoding="utf-8") == render_numeric_facts(ROOT)
