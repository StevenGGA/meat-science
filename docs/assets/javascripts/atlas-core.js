(function (root, factory) {
  "use strict";

  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.MeatAtlasCore = api;
})(typeof globalThis !== "undefined" ? globalThis : this, () => {
  "use strict";

  function endpointId(value) {
    return value && typeof value === "object" ? String(value.id) : String(value);
  }

  function normalizeText(value) {
    return String(value || "").trim().toLocaleLowerCase("zh-CN");
  }

  function nodeMatches(node, query) {
    const normalized = normalizeText(query);
    if (!normalized) return true;
    const keywords = Array.isArray(node.keywords) ? node.keywords.join(" ") : "";
    return normalizeText(`${node.title} ${node.summary || ""} ${keywords}`).includes(normalized);
  }

  function filterGraph(data, query = "", category = "all") {
    const visibleIds = new Set(
      data.nodes
        .filter((node) => (category === "all" || node.category === category) && nodeMatches(node, query))
        .map((node) => node.id),
    );
    return {
      nodes: data.nodes.filter((node) => visibleIds.has(node.id)).map((node) => ({ ...node })),
      links: data.links
        .filter(
          (link) => visibleIds.has(endpointId(link.source)) && visibleIds.has(endpointId(link.target)),
        )
        .map((link) => ({ ...link, source: endpointId(link.source), target: endpointId(link.target) })),
    };
  }

  function connections(links, nodeId) {
    return links
      .filter((link) => endpointId(link.source) === nodeId || endpointId(link.target) === nodeId)
      .map((link) => ({
        ...link,
        source: endpointId(link.source),
        target: endpointId(link.target),
        neighborId:
          endpointId(link.source) === nodeId ? endpointId(link.target) : endpointId(link.source),
        direction: endpointId(link.source) === nodeId ? "outgoing" : "incoming",
      }));
  }

  function nodeDegrees(nodes, links) {
    const degrees = new Map((nodes || []).map((node) => [String(node.id), 0]));
    (links || []).forEach((link) => {
      const source = endpointId(link.source);
      const target = endpointId(link.target);
      if (degrees.has(source)) degrees.set(source, degrees.get(source) + 1);
      if (target !== source && degrees.has(target)) degrees.set(target, degrees.get(target) + 1);
    });
    return degrees;
  }

  function nodeVolume(node, degree) {
    const connectionCount = Number.isFinite(Number(degree)) ? Math.max(0, Number(degree)) : 0;
    const weight = Number.isFinite(Number(node?.weight)) ? Number(node.weight) : 1;
    const hierarchyAdjustment = Math.max(0, Math.min(2, weight - 1)) * 0.08;
    const radiusScale = Math.max(
      1,
      Math.min(2.65, 1 + Math.sqrt(connectionCount) * 0.38 + hierarchyAdjustment),
    );
    return radiusScale ** 3;
  }

  function distanceBetween(position, target) {
    return Math.hypot(
      position.x - target.x,
      position.y - target.y,
      position.z - target.z,
    );
  }

  function rotatePosition(position, target, yaw = 0, pitch = 0) {
    const x = position.x - target.x;
    const y = position.y - target.y;
    const z = position.z - target.z;
    const cosYaw = Math.cos(yaw);
    const sinYaw = Math.sin(yaw);
    const yawX = x * cosYaw + z * sinYaw;
    const yawZ = -x * sinYaw + z * cosYaw;
    const cosPitch = Math.cos(pitch);
    const sinPitch = Math.sin(pitch);
    return {
      x: target.x + yawX,
      y: target.y + y * cosPitch - yawZ * sinPitch,
      z: target.z + y * sinPitch + yawZ * cosPitch,
    };
  }

  function zoomPosition(position, target, factor, minDistance = 36, maxDistance = 900) {
    const currentDistance = distanceBetween(position, target) || minDistance;
    const nextDistance = Math.min(maxDistance, Math.max(minDistance, currentDistance * factor));
    const scale = nextDistance / currentDistance;
    return {
      x: target.x + (position.x - target.x) * scale,
      y: target.y + (position.y - target.y) * scale,
      z: target.z + (position.z - target.z) * scale,
    };
  }

  function cameraForNode(node, distance = 135) {
    const length = Math.hypot(node.x || 0, node.y || 0, node.z || 0);
    if (length < 1) return { x: 0, y: 0, z: distance };
    const scale = 1 + distance / length;
    return { x: node.x * scale, y: node.y * scale, z: node.z * scale };
  }

  function translationMagnitude(translation) {
    if (!translation) return 0;
    return Math.hypot(translation.x || 0, translation.y || 0, translation.z || 0);
  }

  return {
    cameraForNode,
    connections,
    distanceBetween,
    endpointId,
    filterGraph,
    nodeDegrees,
    nodeMatches,
    nodeVolume,
    normalizeText,
    rotatePosition,
    translationMagnitude,
    zoomPosition,
  };
});
