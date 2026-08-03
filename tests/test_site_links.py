from pathlib import Path

from meat_science.site_links import validate_site_links


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def test_site_link_validator_accepts_pages_and_fragments(tmp_path: Path) -> None:
    _write(
        tmp_path / "index.html",
        '<a href="cuts/">部位</a><a href="cuts/#brisket">牛胸</a>',
    )
    _write(
        tmp_path / "cuts" / "index.html",
        '<h2 id="brisket">牛胸</h2><a href="../">首页</a>',
    )

    assert validate_site_links(tmp_path) == []


def test_site_link_validator_reports_missing_page_and_fragment(tmp_path: Path) -> None:
    _write(
        tmp_path / "index.html",
        '<a href="missing/">不存在</a><a href="cuts/#missing">错误锚点</a>',
    )
    _write(tmp_path / "cuts" / "index.html", '<h2 id="brisket">牛胸</h2>')

    errors = validate_site_links(tmp_path)

    assert errors == [
        "index.html: missing target: missing/",
        "index.html: missing fragment #missing in cuts/index.html",
    ]


def test_site_link_validator_understands_deployment_base_path(tmp_path: Path) -> None:
    _write(
        tmp_path / "404.html",
        '<a href="/meat-science/">首页</a><a href="/meat-science/cuts/">部位</a>',
    )
    _write(tmp_path / "index.html", '<h1 id="home">首页</h1>')
    _write(tmp_path / "cuts" / "index.html", '<h1 id="cuts">部位</h1>')

    assert validate_site_links(tmp_path, base_path="/meat-science/") == []


def test_site_link_validator_checks_lazy_graph_assets(tmp_path: Path) -> None:
    _write(
        tmp_path / "explore" / "knowledge-map" / "index.html",
        '<div data-graph-url="../../assets/data/graph.json" '
        'data-library-url="../../assets/vendor/graph.min.js"></div>',
    )
    _write(tmp_path / "assets" / "data" / "graph.json", "{}")

    errors = validate_site_links(tmp_path)

    assert errors == [
        "explore/knowledge-map/index.html: missing asset: ../../assets/vendor/graph.min.js"
    ]
