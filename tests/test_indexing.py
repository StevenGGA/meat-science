from pathlib import Path

from meat_science.indexing import render_experiment_index

ROOT = Path(__file__).resolve().parents[1]


def test_experiment_index_is_current() -> None:
    expected = render_experiment_index(ROOT)
    actual = (ROOT / "docs" / "experiments" / "index.md").read_text(encoding="utf-8")
    assert actual == expected
