from pathlib import Path

from meat_science.atlas_page import render_atlas_page

ROOT = Path(__file__).resolve().parents[1]


def test_generated_atlas_page_is_current() -> None:
    path = ROOT / "docs" / "explore" / "knowledge-map.md"
    assert path.read_text(encoding="utf-8") == render_atlas_page(ROOT)


def test_atlas_page_has_progressive_enhancement_contract() -> None:
    page = render_atlas_page(ROOT)
    assert "3d-force-graph.min.js" in page
    assert 'data-graph-url="../../assets/data/knowledge-graph.json"' in page
    assert 'class="atlas-3d-canvas" aria-hidden="true"' in page
    assert 'class="atlas-directory-link"' in page
    assert 'class="atlas-claim-label"' in page
    assert 'class="atlas-relation-source"' in page
    assert "完整节点目录仍可浏览和打开" in page
    assert "节点越大表示全图中的直接关系越多" in page
    assert "<noscript>" in page
    assert ".md\"" not in page
