from pathlib import Path

from meat_science.actions import load_action_knowledge, render_action_knowledge
from meat_science.facts import load_numeric_facts
from meat_science.schemas import load_schema, schema_errors

ROOT = Path(__file__).resolve().parents[1]


def test_action_knowledge_manifest_is_valid() -> None:
    data = load_action_knowledge(ROOT)
    schema = load_schema(ROOT / "schemas", "action-knowledge.schema.json")
    assert schema_errors(data, schema) == []


def test_action_ids_orders_fact_ids_and_pages_are_valid() -> None:
    actions = load_action_knowledge(ROOT)["actions"]
    ids = [action["id"] for action in actions]
    orders = [action["order"] for action in actions]
    fact_ids = {fact["id"] for fact in load_numeric_facts(ROOT)["facts"]}
    assert len(ids) == len(set(ids))
    assert len(orders) == len(set(orders))
    assert sorted(orders) == list(range(1, len(actions) + 1))
    for action in actions:
        assert set(action["numeric_fact_ids"]) <= fact_ids, action["id"]
        for page in action["pages"]:
            assert (ROOT / "docs" / page).exists(), page


def test_every_action_separates_physics_chemistry_and_failure_modes() -> None:
    for action in load_action_knowledge(ROOT)["actions"]:
        assert action["physics"], action["id"]
        assert action["chemistry"], action["id"]
        assert action["failure_modes"], action["id"]


def test_generated_action_reasoning_page_is_current() -> None:
    path = ROOT / "docs" / "getting-started" / "action-reasoning.md"
    assert path.read_text(encoding="utf-8") == render_action_knowledge(ROOT)
