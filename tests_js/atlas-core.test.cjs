const test = require("node:test");
const assert = require("node:assert/strict");

const atlas = require("../docs/assets/javascripts/atlas-core.js");

const DATA = {
  nodes: [
    { id: "home", title: "肉类科学百科", category: "core", keywords: ["总览"] },
    { id: "brisket", title: "牛胸", category: "cuts", keywords: ["胶原"] },
    { id: "smoking", title: "烟熏", category: "methods", keywords: ["木材"] },
  ],
  links: [
    { id: "a", source: "home", target: "brisket" },
    { id: "b", source: { id: "brisket" }, target: { id: "smoking" } },
  ],
};

test("filterGraph filters nodes and keeps only valid cloned links", () => {
  const result = atlas.filterGraph(DATA, "胶原", "all");
  assert.deepEqual(result.nodes.map((node) => node.id), ["brisket"]);
  assert.equal(result.links.length, 0);
  assert.notEqual(result.nodes[0], DATA.nodes[1]);
});

test("connections supports both string and mutated object endpoints", () => {
  const result = atlas.connections(DATA.links, "brisket");
  assert.deepEqual(
    result.map(({ neighborId, direction }) => [neighborId, direction]),
    [
      ["home", "incoming"],
      ["smoking", "outgoing"],
    ],
  );
});

test("nodeDegrees counts direct links with string and object endpoints", () => {
  const degrees = atlas.nodeDegrees(DATA.nodes, [
    ...DATA.links,
    { id: "c", source: { id: "home" }, target: "smoking" },
    { id: "ignored", source: "missing", target: "home" },
  ]);
  assert.deepEqual(Object.fromEntries(degrees), { home: 3, brisket: 2, smoking: 2 });
});

test("nodeVolume grows sublinearly with degree and has a visual ceiling", () => {
  const leaf = atlas.nodeVolume({ weight: 1 }, 1);
  const hub = atlas.nodeVolume({ weight: 1 }, 5);
  const root = atlas.nodeVolume({ weight: 2.4 }, 21);
  const extreme = atlas.nodeVolume({ weight: 99 }, 10000);
  assert.ok(leaf < hub);
  assert.ok(hub < root);
  assert.equal(extreme, 2.65 ** 3);
  assert.ok(atlas.nodeVolume({ weight: 1.4 }, 5) > hub);
});

test("camera rotation preserves distance from its target", () => {
  const target = { x: 2, y: -3, z: 4 };
  const position = { x: 2, y: -3, z: 104 };
  const rotated = atlas.rotatePosition(position, target, Math.PI / 2, Math.PI / 8);
  assert.ok(Math.abs(atlas.distanceBetween(rotated, target) - 100) < 1e-9);
});

test("camera zoom respects near and far clamps", () => {
  const target = { x: 0, y: 0, z: 0 };
  assert.equal(atlas.distanceBetween(atlas.zoomPosition({ x: 0, y: 0, z: 50 }, target, 0.1), target), 36);
  assert.equal(atlas.distanceBetween(atlas.zoomPosition({ x: 0, y: 0, z: 500 }, target, 10), target), 900);
});

test("cameraForNode stays finite for the central node", () => {
  assert.deepEqual(atlas.cameraForNode({ x: 0, y: 0, z: 0 }), { x: 0, y: 0, z: 135 });
  assert.equal(atlas.translationMagnitude({ x: 3, y: 4, z: 12 }), 13);
});
