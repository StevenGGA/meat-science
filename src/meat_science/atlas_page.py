# ruff: noqa: E501
"""Render the progressive-enhancement shell and semantic fallback for the 3D atlas."""

from __future__ import annotations

from collections import defaultdict
from html import escape
from pathlib import Path

from .knowledge_graph import build_knowledge_graph


def _directory(graph: dict[str, object]) -> list[str]:
    nodes = graph["nodes"]
    categories = graph["categories"]
    grouped: dict[str, list[dict[str, object]]] = defaultdict(list)
    for node in nodes:
        grouped[str(node["category"])].append(node)
    lines = ['  <div class="atlas-directory" aria-label="完整知识节点目录">']
    for category in categories:
        category_id = str(category["id"])
        category_nodes = grouped.get(category_id, [])
        if not category_nodes:
            continue
        lines.extend(
            [
                f'    <section class="atlas-directory-group" data-directory-category="{escape(category_id)}">',
                f"      <h3>{escape(str(category['title']))}</h3>",
                "      <ul>",
            ]
        )
        for node in sorted(category_nodes, key=lambda item: str(item["title"])):
            lines.append(
                "        <li>"
                f'<a class="atlas-directory-link" href="{escape(str(node["url"]))}" '
                f'data-node="{escape(str(node["id"]))}">{escape(str(node["title"]))}</a>'
                "</li>"
            )
        lines.extend(["      </ul>", "    </section>"])
    lines.append("  </div>")
    return lines


def _initial_relations(graph: dict[str, object], node_id: str) -> list[str]:
    nodes = {str(node["id"]): node for node in graph["nodes"]}
    lines: list[str] = []
    for link in graph["links"]:
        source = str(link["source"])
        target = str(link["target"])
        if source != node_id and target != node_id:
            continue
        related_id = target if source == node_id else source
        related = nodes.get(related_id)
        if not related:
            continue
        lines.append(
            '        <li class="atlas-relation-card">'
            f'<a class="atlas-relation-target" href="{escape(str(related["url"]))}">'
            f'<span class="atlas-relation-label">{escape(str(link["relation_label"]))}</span>'
            f'<span class="atlas-claim-label">{escape(str(link["claim_label"]))}</span>'
            f"<strong>{escape(str(related['title']))}</strong>"
            f'<span class="atlas-relation-scope">{escape(str(link["scope"]))}</span>'
            "</a>"
            f'<a class="atlas-relation-source" href="{escape(str(link["source_url"]))}">查看关系来源 →</a>'
            "</li>"
        )
    return lines


def render_atlas_page(root: Path) -> str:
    graph = build_knowledge_graph(root)
    root_node = next(node for node in graph["nodes"] if node["category"] == "root")
    root_id = str(root_node["id"])
    category_buttons = [
        '      <button class="atlas-filter" type="button" data-category="all" aria-pressed="true">全部</button>'
    ]
    for category in graph["categories"]:
        category_buttons.append(
            f'      <button class="atlas-filter" type="button" data-category="{escape(str(category["id"]))}" '
            f'aria-pressed="false">{escape(str(category["title"]))}</button>'
        )
    lines = [
        "---",
        "schema_version: 1",
        "id: interactive-knowledge-map",
        "title: 3D 肉类科学知识图",
        "type: index",
        "status: published",
        "summary: 在可旋转、缩放和拖拽的三维关系图中探索肉类科学百科，并保留完整的语义链接目录。",
        "citation_ids: []",
        "hide: [toc]",
        "---",
        "",
        "# 3D 肉类科学知识图",
        "",
        "这不是装饰性的星空，而是当前百科的语义导航层。每个节点对应一个已发布条目；",
        "每条关系都来自分类结构、正文机制、安全边界、实践建议或实验设计。空间距离和节点位置只服务于浏览，不表示科学强度。",
        "",
        '<div id="bbq-atlas" class="bbq-atlas"',
        '  data-graph-url="../../assets/data/knowledge-graph.json"',
        '  data-library-url="../../assets/vendor/3d-force-graph/1.80.0/3d-force-graph.min.js">',
        '  <div class="atlas-intro">',
        "    <p>拖动空白区域旋转，滚轮或捏合缩放，拖动节点重新布置；选中节点后查看有类型、有来源的直接关系。</p>",
        f'    <span class="atlas-count" aria-live="polite">{len(graph["nodes"])} 个节点 · {len(graph["links"])} 条关系</span>',
        "  </div>",
        "",
        '  <div class="atlas-controls atlas-js-only" aria-label="知识图筛选">',
        '    <div class="atlas-search">',
        '      <label for="atlas-search">搜索节点</label>',
        '      <input id="atlas-search" type="search" placeholder="例如：胶原、牛胸、盐、安全" autocomplete="off">',
        "    </div>",
        '    <div class="atlas-filter-row" aria-label="按知识域筛选">',
        *category_buttons,
        '      <button class="atlas-reset" type="button">重置筛选</button>',
        "    </div>",
        "  </div>",
        "",
        '  <div class="atlas-toolbar atlas-js-only">',
        '    <div class="atlas-view-switch" aria-label="显示模式">',
        '      <button class="atlas-view-button" type="button" data-view="3d" aria-pressed="false">3D 图</button>',
        '      <button class="atlas-view-button" type="button" data-view="list" aria-pressed="true">节点目录</button>',
        "    </div>",
        '    <div class="atlas-toolbar-actions">',
        '      <button class="atlas-move-toggle" type="button" aria-pressed="false" disabled>移动节点</button>',
        '      <button class="atlas-touch-toggle" type="button" aria-pressed="false">触控 3D</button>',
        "    </div>",
        "  </div>",
        "",
        '  <p id="atlas-status" class="atlas-visually-hidden" aria-live="polite">知识图正在加载。</p>',
        "",
        '  <div class="atlas-workspace">',
        '    <div class="atlas-visual atlas-js-only" hidden>',
        '      <div class="atlas-3d-stage">',
        '        <div class="atlas-3d-canvas" aria-hidden="true"></div>',
        '        <p class="atlas-loading">正在装配 3D 知识图…</p>',
        '        <div class="atlas-3d-labels" aria-hidden="true"></div>',
        '        <div class="atlas-camera-controls" aria-label="3D 视角替代控制">',
        '          <button class="atlas-camera-button" type="button" data-camera="left" aria-label="向左旋转" disabled>←</button>',
        '          <button class="atlas-camera-button" type="button" data-camera="up" aria-label="向上旋转" disabled>↑</button>',
        '          <button class="atlas-camera-button" type="button" data-camera="down" aria-label="向下旋转" disabled>↓</button>',
        '          <button class="atlas-camera-button" type="button" data-camera="right" aria-label="向右旋转" disabled>→</button>',
        '          <button class="atlas-camera-button" type="button" data-camera="in" aria-label="放大" disabled>＋</button>',
        '          <button class="atlas-camera-button" type="button" data-camera="out" aria-label="缩小" disabled>−</button>',
        '          <button class="atlas-camera-button" type="button" data-camera="reset" disabled>重置视角</button>',
        "        </div>",
        '        <p class="atlas-gesture-hint">空白处拖动：旋转 · 节点拖动：重排 · 滚轮/捏合：缩放</p>',
        "      </div>",
        "    </div>",
        "",
        *_directory(graph),
        "",
        '    <aside class="atlas-detail" aria-live="polite" aria-atomic="true">',
        '      <p class="atlas-detail-kicker">总览</p>',
        f'      <h2 class="atlas-detail-title">{escape(str(root_node["title"]))}</h2>',
        f'      <p class="atlas-detail-summary">{escape(str(root_node["summary"]))}</p>',
        '      <h3 class="atlas-detail-relations-heading">直接关系</h3>',
        '      <ul class="atlas-related-list">',
        *_initial_relations(graph, root_id),
        "      </ul>",
        f'      <a class="atlas-detail-link" href="{escape(str(root_node["url"]))}">打开完整条目 <span aria-hidden="true">→</span></a>',
        '      <p class="atlas-hint">Canvas 只负责视觉探索；节点目录和这里的链接始终是可访问的权威导航。</p>',
        "    </aside>",
        "  </div>",
        "",
        '  <p class="atlas-fallback-note">如果 3D 初始化失败，完整节点目录仍可浏览和打开。</p>',
        '  <noscript><p class="atlas-noscript">JavaScript 未启用：以下节点目录仍包含全部可用条目和普通链接。</p></noscript>',
        "</div>",
        "",
        "## 如何阅读这张图",
        "",
        "- 节点越大表示全图中的直接关系越多；条目层级只作小幅修正，不表示证据强弱或推荐程度。",
        "- 连线详情会标出关系类型；安全、研究、机制和实践不能互相替代。",
        "- 火鸡和鸭仍是未来 BTW 补充；鱼和海鲜不属于当前图谱范围。",
        "- 想按顺序学习而不是自由探索，请走[七站学习路线](../getting-started/bbq-mastery-path.md)。",
        "- 想核对当前百科边界与缺口，请看[百科覆盖度](../getting-started/encyclopedia-coverage.md)。",
        "",
    ]
    return "\n".join(lines)
