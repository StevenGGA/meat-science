(() => {
  "use strict";

  let disposeActiveAtlas = null;

  function loadScript(url) {
    if (window.ForceGraph3D) return Promise.resolve();
    return new Promise((resolve, reject) => {
      const existing = document.querySelector(`script[data-atlas-library="${url}"]`);
      if (existing) {
        existing.addEventListener("load", resolve, { once: true });
        existing.addEventListener("error", reject, { once: true });
        return;
      }
      const script = document.createElement("script");
      script.src = url;
      script.async = true;
      script.dataset.atlasLibrary = url;
      script.addEventListener("load", resolve, { once: true });
      script.addEventListener("error", () => reject(new Error("3D 运行时加载失败")), {
        once: true,
      });
      document.head.append(script);
    });
  }

  function supportsWebGL2() {
    try {
      const canvas = document.createElement("canvas");
      return Boolean(canvas.getContext("webgl2", { failIfMajorPerformanceCaveat: true }));
    } catch (_error) {
      return false;
    }
  }

  function categoryMap(categories) {
    const result = new Map();
    if (Array.isArray(categories)) {
      categories.forEach((category) => result.set(category.id, category));
    } else if (categories && typeof categories === "object") {
      Object.entries(categories).forEach(([id, value]) => result.set(id, { id, ...value }));
    }
    return result;
  }

  function colorForCategory(category) {
    const colors = {
      core: "#ff7a1a",
      root: "#ff7a1a",
      species: "#ef8b4f",
      cut: "#d65f38",
      science: "#e8ddc7",
      method: "#d9a441",
      ingredient: "#a8aa7e",
      safety: "#df6a60",
      protocol: "#7fa7b3",
      experiment: "#9b8fc2",
      diagnosis: "#bc7d9e",
      resource: "#8f9ca8",
    };
    return colors[category] || "#c8c1b5";
  }

  async function initAtlas() {
    const root = document.getElementById("bbq-atlas");
    if (!root || root.dataset.initialized === "true") return;
    if (disposeActiveAtlas) disposeActiveAtlas();
    root.dataset.initialized = "true";
    root.classList.add("is-enhanced");

    const core = window.MeatAtlasCore;
    const stage = root.querySelector(".atlas-3d-stage");
    const canvasHost = root.querySelector(".atlas-3d-canvas");
    const visual = root.querySelector(".atlas-visual");
    const labels = root.querySelector(".atlas-3d-labels");
    const directory = root.querySelector(".atlas-directory");
    const loading = root.querySelector(".atlas-loading");
    const search = root.querySelector("#atlas-search");
    const count = root.querySelector(".atlas-count");
    const status = root.querySelector("#atlas-status");
    const reset = root.querySelector(".atlas-reset");
    const moveToggle = root.querySelector(".atlas-move-toggle");
    const touchToggle = root.querySelector(".atlas-touch-toggle");
    const filterButtons = Array.from(root.querySelectorAll(".atlas-filter"));
    const viewButtons = Array.from(root.querySelectorAll(".atlas-view-button"));
    const cameraButtons = Array.from(root.querySelectorAll("[data-camera]"));
    const directoryLinks = Array.from(root.querySelectorAll(".atlas-directory-link"));
    const detailKicker = root.querySelector(".atlas-detail-kicker");
    const detailTitle = root.querySelector(".atlas-detail-title");
    const detailSummary = root.querySelector(".atlas-detail-summary");
    const detailLink = root.querySelector(".atlas-detail-link");
    const detailRelationsHeading = root.querySelector(".atlas-detail-relations-heading");
    const relatedList = root.querySelector(".atlas-related-list");
    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
    const coarsePointer = window.matchMedia("(pointer: coarse)");
    const cleanups = [];
    let graph = null;
    let graphData = null;
    let nodeDegrees = new Map();
    let visibleData = { nodes: [], links: [] };
    let categories = new Map();
    let selectedId = "";
    let rootId = "";
    let activeCategory = "all";
    let activeView = "list";
    let highlightedIds = new Set();
    let lastDragAt = 0;
    let cameraTarget = { x: 0, y: 0, z: 0 };
    let labelFrame = 0;
    let resizeObserver = null;
    let visibilityObserver = null;

    function listen(target, event, handler, options) {
      target.addEventListener(event, handler, options);
      cleanups.push(() => target.removeEventListener(event, handler, options));
    }

    function announce(message) {
      status.textContent = message;
    }

    function setView(view) {
      activeView = view === "3d" && graph ? "3d" : "list";
      visual.hidden = activeView !== "3d";
      directory.hidden = activeView === "3d";
      viewButtons.forEach((button) => {
        button.setAttribute("aria-pressed", String(button.dataset.view === activeView));
      });
      if (graph) {
        if (activeView === "3d" && !document.hidden) {
          graph.resumeAnimation();
          scheduleLabels();
        } else {
          graph.pauseAnimation();
        }
      }
    }

    function setFallback(message) {
      root.classList.add("is-fallback");
      loading.textContent = message;
      setView("list");
      moveToggle.disabled = true;
      if (touchToggle) touchToggle.disabled = true;
      cameraButtons.forEach((button) => {
        button.disabled = true;
      });
      announce(`${message}，已切换到完整节点目录。`);
    }

    function nodeById(id) {
      return visibleData.nodes.find((node) => node.id === id) || null;
    }

    function updateDirectory() {
      const visibleIds = new Set(visibleData.nodes.map((node) => node.id));
      directoryLinks.forEach((link) => {
        link.hidden = !visibleIds.has(link.dataset.node);
        link.classList.toggle("is-selected", link.dataset.node === selectedId);
        if (link.dataset.node === selectedId) link.setAttribute("aria-current", "true");
        else link.removeAttribute("aria-current");
      });
      root.querySelectorAll(".atlas-directory-group").forEach((group) => {
        group.hidden = !Array.from(group.querySelectorAll(".atlas-directory-link")).some(
          (link) => !link.hidden,
        );
      });
    }

    function renderDetail(id, shouldAnnounce = true) {
      const node = nodeById(id) || graphData.nodes.find((item) => item.id === id);
      if (!node) return;
      selectedId = id;
      const category = categories.get(node.category);
      const related = core.connections(graphData.links, id).filter((connection) =>
        visibleData.nodes.some((item) => item.id === connection.neighborId),
      );
      highlightedIds = new Set([id, ...related.map((connection) => connection.neighborId)]);
      detailKicker.textContent = category ? category.title : "知识节点";
      detailTitle.textContent = node.title;
      detailSummary.textContent = node.summary;
      detailLink.href = node.url;
      detailLink.hidden = false;
      detailRelationsHeading.hidden = false;
      relatedList.replaceChildren();
      related.forEach((connection) => {
        const relatedNode = graphData.nodes.find((item) => item.id === connection.neighborId);
        if (!relatedNode) return;
        const item = document.createElement("li");
        const button = document.createElement("button");
        const relation = document.createElement("span");
        const claim = document.createElement("span");
        const title = document.createElement("strong");
        const scope = document.createElement("span");
        const source = document.createElement("a");
        item.className = "atlas-relation-card";
        button.type = "button";
        button.className = "atlas-relation-target";
        relation.className = "atlas-relation-label";
        relation.textContent = connection.relation_label || connection.relation;
        claim.className = "atlas-claim-label";
        claim.textContent = connection.claim_label || connection.claim_class;
        title.textContent = relatedNode.title;
        scope.className = "atlas-relation-scope";
        scope.textContent = connection.scope;
        source.className = "atlas-relation-source";
        source.href = connection.source_url;
        source.textContent = "查看关系来源 →";
        button.append(relation, claim, title, scope);
        button.addEventListener("click", () => selectNode(relatedNode.id, true));
        button.setAttribute(
          "aria-label",
          `${relation.textContent}；${claim.textContent}；${relatedNode.title}；${connection.scope}`,
        );
        item.append(button, source);
        relatedList.append(item);
      });
      updateDirectory();
      if (graph) {
        graph.refresh();
        scheduleLabels();
      }
      if (shouldAnnounce) announce(`已选择${node.title}，显示 ${related.length} 条直接关系。`);
    }

    function renderEmptyDetail() {
      selectedId = "";
      highlightedIds = new Set();
      detailKicker.textContent = "筛选结果";
      detailTitle.textContent = "没有匹配节点";
      detailSummary.textContent = "请缩短关键词、换一个术语，或重置知识域筛选。";
      detailRelationsHeading.hidden = true;
      relatedList.replaceChildren();
      detailLink.hidden = true;
      updateDirectory();
      if (graph) graph.refresh();
    }

    function focusNode(node) {
      if (!graph || !Number.isFinite(node.x)) return;
      cameraTarget = { x: node.x, y: node.y, z: node.z };
      graph.cameraPosition(
        core.cameraForNode(node, window.innerWidth < 640 ? 165 : 135),
        cameraTarget,
        reducedMotion.matches ? 0 : 520,
      );
    }

    function selectNode(id, focus = false) {
      const node = nodeById(id);
      if (!node) return;
      renderDetail(id);
      if (focus) focusNode(node);
    }

    function activeNodeIds() {
      return highlightedIds;
    }

    function scheduleLabels() {
      if (!graph || labelFrame) return;
      labelFrame = window.requestAnimationFrame(() => {
        labelFrame = 0;
        updateLabels();
      });
    }

    function updateLabels() {
      if (!graph || activeView !== "3d") return;
      const activeIds = activeNodeIds();
      const showAll = visibleData.nodes.length <= 18;
      const occupied = [];
      const candidates = visibleData.nodes
        .map((node) => ({
          node,
          priority: node.id === selectedId ? 100 : activeIds.has(node.id) ? 80 : node.weight >= 2 ? 50 : showAll ? 30 : 0,
        }))
        .filter((item) => item.priority > 0 && Number.isFinite(item.node.x))
        .sort((a, b) => b.priority - a.priority || a.node.title.localeCompare(b.node.title, "zh-CN"));
      labels.querySelectorAll("[data-label-node]").forEach((label) => {
        label.hidden = true;
      });
      candidates.forEach(({ node }) => {
        const label = labels.querySelector(`[data-label-node="${CSS.escape(node.id)}"]`);
        if (!label) return;
        const point = graph.graph2ScreenCoords(node.x, node.y, node.z);
        if (point.x < 12 || point.y < 12 || point.x > stage.clientWidth - 12 || point.y > stage.clientHeight - 12) return;
        const width = Math.min(150, Math.max(42, node.title.length * 13));
        const box = { left: point.x - width / 2, right: point.x + width / 2, top: point.y - 12, bottom: point.y + 12 };
        if (occupied.some((other) => !(box.right < other.left || box.left > other.right || box.bottom < other.top || box.top > other.bottom))) return;
        occupied.push(box);
        label.hidden = false;
        label.classList.toggle("is-selected", node.id === selectedId);
        label.style.transform = `translate(${Math.round(point.x)}px, ${Math.round(point.y)}px)`;
      });
    }

    function rebuildLabels() {
      labels.replaceChildren();
      visibleData.nodes.forEach((node) => {
        const label = document.createElement("span");
        label.dataset.labelNode = node.id;
        label.textContent = node.title;
        label.hidden = true;
        labels.append(label);
      });
      scheduleLabels();
    }

    function applyFilters() {
      visibleData = core.filterGraph(graphData, search.value, activeCategory);
      count.textContent = `${visibleData.nodes.length} 个节点 · ${visibleData.links.length} 条关系`;
      const selectedVisible = visibleData.nodes.some((node) => node.id === selectedId);
      if (!selectedVisible) selectedId = visibleData.nodes[0]?.id || "";
      updateDirectory();
      if (graph) {
        graph.graphData(visibleData);
        rebuildLabels();
        if (selectedId) {
          renderDetail(selectedId, false);
          window.setTimeout(() => graph.zoomToFit(reducedMotion.matches ? 0 : 320, 72), 80);
        } else {
          renderEmptyDetail();
        }
      } else if (selectedId) {
        renderDetail(selectedId, false);
      } else {
        renderEmptyDetail();
      }
      announce(
        visibleData.nodes.length
          ? `当前显示 ${visibleData.nodes.length} 个节点和 ${visibleData.links.length} 条关系。`
          : "没有匹配结果，请尝试其他关键词。",
      );
    }

    function cameraAction(action) {
      if (!graph) return;
      if (action === "reset") {
        cameraTarget = { x: 0, y: 0, z: 0 };
        graph.zoomToFit(reducedMotion.matches ? 0 : 420, 74);
        announce("视角已重置并居中。");
        return;
      }
      const position = graph.cameraPosition();
      let next = position;
      if (action === "left") next = core.rotatePosition(position, cameraTarget, -0.18, 0);
      if (action === "right") next = core.rotatePosition(position, cameraTarget, 0.18, 0);
      if (action === "up") next = core.rotatePosition(position, cameraTarget, 0, -0.15);
      if (action === "down") next = core.rotatePosition(position, cameraTarget, 0, 0.15);
      if (action === "in") next = core.zoomPosition(position, cameraTarget, 0.82);
      if (action === "out") next = core.zoomPosition(position, cameraTarget, 1.22);
      graph.cameraPosition(next, cameraTarget, reducedMotion.matches ? 0 : 180);
      announce("3D 视角已调整。");
    }

    function initializeGraph() {
      const antialias = !coarsePointer.matches;
      graph = new window.ForceGraph3D(canvasHost, {
        controlType: "orbit",
        rendererConfig: { alpha: true, antialias, powerPreference: "high-performance" },
      })
        .width(stage.clientWidth)
        .height(stage.clientHeight)
        .backgroundColor("rgba(0,0,0,0)")
        .showNavInfo(false)
        .nodeId("id")
        .nodeVal((node) => core.nodeVolume(node, nodeDegrees.get(node.id)))
        .nodeResolution(coarsePointer.matches ? 6 : 10)
        .nodeOpacity(0.92)
        .nodeColor((node) => {
          const active = activeNodeIds();
          if (node.id === selectedId) return "#ff7a1a";
          if (active.has(node.id)) return colorForCategory(node.category);
          return selectedId ? "#4b4741" : colorForCategory(node.category);
        })
        .nodeLabel((node) => {
          const tooltip = document.createElement("div");
          tooltip.className = "atlas-tooltip";
          const degree = nodeDegrees.get(node.id) || 0;
          tooltip.textContent = `${node.title} · ${degree} 条直接关系`;
          return tooltip;
        })
        .linkColor((link) => {
          const source = core.endpointId(link.source);
          const target = core.endpointId(link.target);
          return source === selectedId || target === selectedId ? "#ff8a2f" : "#7b7469";
        })
        .linkOpacity(0.22)
        .linkWidth((link) => {
          const source = core.endpointId(link.source);
          const target = core.endpointId(link.target);
          return source === selectedId || target === selectedId ? 1.25 : 0.12;
        })
        .linkLabel((link) => link.relation_label || link.relation)
        .enableNodeDrag(!coarsePointer.matches)
        .enableNavigationControls(true)
        .warmupTicks(70)
        .cooldownTicks(reducedMotion.matches ? 0 : 150)
        .cooldownTime(reducedMotion.matches ? 0 : 6500)
        .onNodeClick((node) => {
          if (Date.now() - lastDragAt > 240) selectNode(node.id, true);
        })
        .onNodeDrag(() => scheduleLabels())
        .onNodeDragEnd((node, translation) => {
          if (core.translationMagnitude(translation) > 3) {
            node.fx = node.x;
            node.fy = node.y;
            node.fz = node.z;
            lastDragAt = Date.now();
            announce(`已移动并固定${node.title}。`);
          }
          scheduleLabels();
        })
        .onBackgroundClick(() => {
          if (visibleData.nodes.some((node) => node.id === rootId)) selectNode(rootId, false);
        })
        .onEngineTick(scheduleLabels)
        .onEngineStop(() => {
          scheduleLabels();
          if (!selectedId && visibleData.nodes.length) selectNode(visibleData.nodes[0].id, false);
        });

      graph.renderer().setPixelRatio(
        Math.min(window.devicePixelRatio || 1, coarsePointer.matches ? 1.25 : 1.75),
      );
      graph.d3Force("charge").strength(-72);
      graph.d3Force("link").distance(48).strength(0.65);
      const controls = graph.controls();
      controls.enableDamping = !reducedMotion.matches;
      controls.dampingFactor = reducedMotion.matches ? 0 : 0.08;
      controls.addEventListener("change", scheduleLabels);
      cleanups.push(() => controls.removeEventListener("change", scheduleLabels));

      const canvas = canvasHost.querySelector("canvas");
      if (canvas) {
        canvas.setAttribute("aria-hidden", "true");
        listen(canvas, "webglcontextlost", (event) => {
          event.preventDefault();
          setFallback("3D 图形上下文已丢失");
        });
      }

      visibleData = core.filterGraph(graphData, "", "all");
      graph.graphData(visibleData);
      rebuildLabels();
      loading.hidden = true;
      root.classList.add("is-3d-ready");
      moveToggle.disabled = false;
      moveToggle.setAttribute("aria-pressed", String(!coarsePointer.matches));
      cameraButtons.forEach((button) => {
        button.disabled = false;
      });
      setView("3d");
      renderDetail(selectedId, false);
      if (coarsePointer.matches) {
        cameraTarget = { x: 0, y: 0, z: 0 };
        graph.cameraPosition({ x: 0, y: 0, z: 520 }, cameraTarget, 0);
      } else {
        window.setTimeout(() => graph.zoomToFit(reducedMotion.matches ? 0 : 500, 74), 180);
      }

      resizeObserver = new ResizeObserver(() => {
        if (!graph || !stage.clientWidth || !stage.clientHeight) return;
        graph.width(stage.clientWidth).height(stage.clientHeight);
        scheduleLabels();
      });
      resizeObserver.observe(stage);

      visibilityObserver = new IntersectionObserver(
        ([entry]) => {
          if (!graph) return;
          if (entry.isIntersecting && !document.hidden && activeView === "3d") graph.resumeAnimation();
          else graph.pauseAnimation();
        },
        { threshold: 0.01 },
      );
      visibilityObserver.observe(visual);
    }

    function dispose() {
      if (labelFrame) window.cancelAnimationFrame(labelFrame);
      resizeObserver?.disconnect();
      visibilityObserver?.disconnect();
      cleanups.splice(0).forEach((cleanup) => cleanup());
      if (graph) {
        graph.pauseAnimation();
        graph.renderer()?.dispose?.();
      }
      graph = null;
      root.dataset.initialized = "false";
      if (disposeActiveAtlas === dispose) disposeActiveAtlas = null;
    }
    disposeActiveAtlas = dispose;

    if (!core) {
      setFallback("知识图核心脚本未加载");
      return;
    }

    try {
      const response = await fetch(root.dataset.graphUrl, { credentials: "same-origin" });
      if (!response.ok) throw new Error(`知识图数据加载失败：HTTP ${response.status}`);
      graphData = await response.json();
      nodeDegrees = core.nodeDegrees(graphData.nodes, graphData.links);
      categories = categoryMap(graphData.categories);
      rootId = graphData.nodes.find((node) => node.category === "root")?.id || graphData.nodes[0]?.id || "";
      selectedId = rootId;
      visibleData = core.filterGraph(graphData, "", "all");
      count.textContent = `${graphData.nodes.length} 个节点 · ${graphData.links.length} 条关系`;
      renderDetail(selectedId, false);
      updateDirectory();
    } catch (error) {
      setFallback(error instanceof Error ? error.message : "知识图数据加载失败");
      return;
    }

    listen(search, "input", applyFilters);
    filterButtons.forEach((button) => {
      listen(button, "click", () => {
        activeCategory = button.dataset.category;
        filterButtons.forEach((item) => item.setAttribute("aria-pressed", String(item === button)));
        applyFilters();
      });
    });
    listen(reset, "click", () => {
      search.value = "";
      activeCategory = "all";
      selectedId = rootId;
      filterButtons.forEach((button) => button.setAttribute("aria-pressed", String(button.dataset.category === "all")));
      applyFilters();
      search.focus();
    });
    viewButtons.forEach((button) => listen(button, "click", () => setView(button.dataset.view)));
    cameraButtons.forEach((button) => listen(button, "click", () => cameraAction(button.dataset.camera)));
    listen(moveToggle, "click", () => {
      if (!graph) return;
      const enabled = moveToggle.getAttribute("aria-pressed") !== "true";
      graph.enableNodeDrag(enabled);
      moveToggle.setAttribute("aria-pressed", String(enabled));
      announce(enabled ? "节点移动已开启；拖动节点会固定其位置。" : "节点移动已关闭；拖动空白区域旋转视角。");
    });
    if (touchToggle) {
      listen(touchToggle, "click", () => {
        const captured = touchToggle.getAttribute("aria-pressed") !== "true";
        root.classList.toggle("is-touch-captured", captured);
        touchToggle.setAttribute("aria-pressed", String(captured));
        touchToggle.textContent = captured ? "退出触控" : "触控 3D";
        announce(
          captured
            ? "触控 3D 已开启；请用页面上的“退出触控”恢复在画布区域纵向滚动。"
            : "触控 3D 已关闭；现在可在画布区域纵向滚动页面。",
        );
      });
    }
    directoryLinks.forEach((link) => {
      listen(link, "click", (event) => {
        if (!graph || root.classList.contains("is-fallback")) return;
        event.preventDefault();
        setView("3d");
        selectNode(link.dataset.node, true);
      });
    });
    listen(document, "visibilitychange", () => {
      if (!graph) return;
      if (document.hidden || activeView !== "3d") graph.pauseAnimation();
      else graph.resumeAnimation();
    });

    if (!supportsWebGL2()) {
      setFallback("此设备不支持可用的 WebGL 2");
      return;
    }

    try {
      await loadScript(root.dataset.libraryUrl);
      if (!window.ForceGraph3D) throw new Error("3D 运行时初始化失败");
      initializeGraph();
    } catch (error) {
      setFallback(error instanceof Error ? error.message : "3D 运行时初始化失败");
    }
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", initAtlas);
  else initAtlas();
  if (typeof document$ !== "undefined") document$.subscribe(initAtlas);
})();
