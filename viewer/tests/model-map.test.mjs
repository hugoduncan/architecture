import {test} from 'node:test';
import assert from 'node:assert/strict';
import {modelMap, modelMapLayout, listItems, outgoingAttention, initialFilters} from '../presentation.mjs';

// The app passes complete filters; the map reads freshness from the list input.
const list = (graph, search = '', filters = {}, freshness = null) =>
  listItems(outgoingAttention(graph, freshness), search, {...initialFilters(), ...filters});

const node = (id, extra = {}) => ({id, title: id, entity: 'viewer',
  type: 'requirements', lifecycle: 'active', ...extra});
const refines = (source, target) => ({source, target, kind: 'refines'});
const positions = layout => layout.clusters.flatMap(cluster => cluster.nodes);

// The app reads map coordinates through modelMap; refinement order is relative y.
const map = graph => modelMap(modelMapLayout(graph), list(graph), null);
// The first and last points of the link subpath (the first subpath; the
// arrowhead follows). Reads absolute M/L/H/V/C/S/Q/T commands of any count.
const pathEnds = path => {
  const arity = {M: 2, L: 2, H: 1, V: 1, C: 6, S: 4, Q: 4, T: 2};
  const commands = [...path.matchAll(/([A-Za-z])([^A-Za-z]*)/g)];
  let start = null;
  let point = null;
  for (const [index, [, command, args]] of commands.entries()) {
    if (command === 'M' && index > 0) break;
    assert.ok(command in arity, `absolute command expected, got ${command}`);
    const numbers = (args.match(/-?[\d.]+(?:e-?\d+)?/g) ?? []).map(Number);
    for (let at = 0; at + arity[command] <= numbers.length; at += arity[command]) {
      const values = numbers.slice(at, at + arity[command]);
      point = command === 'H' ? {x: values[0], y: point.y}
        : command === 'V' ? {x: point.x, y: values[0]}
        : {x: values.at(-2), y: values.at(-1)};
      start ??= point;
    }
  }
  return {start, end: point};
};
// A point lies on a node box: inside it and on one of its edges.
const onBoundary = (point, box, {width, height}) => {
  const inside = point.x >= box.x && point.x <= box.x + width && point.y >= box.y && point.y <= box.y + height;
  const onEdge = [box.x, box.x + width].includes(point.x) || [box.y, box.y + height].includes(point.y);
  return inside && onEdge;
};
const coords = layout => Object.fromEntries(positions(layout).map(item => [item.node.id, [item.x, item.y]]));

test('map rows collapse cycles and follow the longest parent path, retaining every node', () => {
  const graph = {nodes: ['A', 'B', 'C', 'D', 'E', 'SELF', 'MISSING'].map(id => node(id)),
    edges: [refines('B', 'A'), refines('C', 'B'), refines('B', 'C'),
      refines('D', 'C'), refines('E', 'A'), refines('E', 'D'),
      refines('SELF', 'SELF'), refines('MISSING', 'absent')]};
  const at = coords(map(graph));
  const y = id => at[id][1];
  assert.equal(positions(map(graph)).length, graph.nodes.length);
  // Roots, self-loops, and missing parents share the first row.
  const first = Math.min(...Object.values(at).map(([, top]) => top));
  assert.deepEqual(['A', 'SELF', 'MISSING'].map(y), [first, first, first]);
  // Cycle members share a row below their parent.
  assert.equal(y('B'), y('C'));
  assert.ok(y('B') > y('A'));
  // Each child is below each of its parents; E follows the longer path through D.
  assert.ok(y('D') > y('C'));
  assert.ok(y('E') > y('A') && y('E') > y('D'));
  const reversed = {nodes: [...graph.nodes].reverse(), edges: [...graph.edges].reverse()};
  assert.deepEqual(coords(map(reversed)), at);
});

test('fixed map slots sort entities by size/name and numeric levels before decisions and qualities', () => {
  const graph = {nodes: Array.from({length: 12}, (_, i) => node(`R${i}`, {lifecycle: 'retired'})),
    edges: Array.from({length: 11}, (_, i) => refines(`R${i + 1}`, `R${i}`))};
  graph.nodes.push(node('D', {type: 'decisions'}), node('Q', {type: 'qualities'}),
    node('Z', {entity: 'zeta'}), node('A', {entity: 'alpha'}));
  const layout = map(graph);
  assert.deepEqual(layout.clusters.map(cluster => cluster.entity), ['viewer', 'alpha', 'zeta']);
  const viewer = layout.clusters[0].nodes;
  assert.deepEqual(viewer.map(item => item.node.id),
    [...Array.from({length: 12}, (_, i) => `R${i}`), 'D', 'Q']);
  // Each refinement level, then decisions, then qualities, takes a lower row.
  assert.ok(viewer.every((item, i) => i === 0 || item.y > viewer[i - 1].y));
  assert.equal(new Set(positions(layout).map(item => `${item.x},${item.y}`)).size, graph.nodes.length);
  const empty = map({nodes: [], edges: []});
  assert.deepEqual([empty.clusters, empty.width, empty.height], [[], 0, 0]);
});

test('wide rows wrap at fixed slots and disconnected cycles remain on the first row', () => {
  const graph = {nodes: ['G', 'F', 'E', 'D', 'C', 'B', 'A'].map(id => node(id)),
    edges: [refines('A', 'B'), refines('B', 'A')]};
  const items = positions(map(graph));
  assert.deepEqual(items.map(item => item.node.id), ['A', 'B', 'C', 'D', 'E', 'F', 'G']);
  assert.equal(items[1].y, items[0].y);
  // Slots wrap below the first row and restart at the first column.
  const wrapped = items.find(item => item.y !== items[0].y);
  assert.ok(wrapped && wrapped.y > items[0].y);
  assert.equal(wrapped.x, items[0].x);
  assert.ok(items.slice(0, items.indexOf(wrapped)).every(item => item.y === items[0].y));
  assert.equal(new Set(items.map(item => `${item.x},${item.y}`)).size, items.length);
  const reversed = {nodes: [...graph.nodes].reverse(), edges: graph.edges};
  assert.deepEqual(coords(map(reversed)), coords(map(graph)));
});

test('map membership keeps fixed slots, visible-endpoint edges, and full outgoing attention', () => {
  const link = {source: 'A', target: 'B', kind: 'depends-on', reviewable: true, pin: null};
  const graph = {nodes: [node('A'), node('B'), node('C', {entity: 'other'})],
    edges: [link, {...link, kind: 'addresses'}, refines('A', 'A'), refines('A', 'missing')]};
  const freshness = {phase: 'idle', good: {observation: {label: 'separate status read'},
    result: {dependencies: [{...link, status: 'unassessed'}], addresses: []}}};
  const before = structuredClone(graph);
  const all = modelMap(modelMapLayout(graph), list(graph, '', {}, freshness), 'A');
  assert.equal(all.edges.length, 3);
  assert.ok(all.edges.every(item => item.selected));
  const mapEdge = (view, kind, source = 'A', target = 'B') => view.edges.find(item =>
    item.edge.kind === kind && item.edge.source === source && item.edge.target === target);
  assert.equal(mapEdge(all, 'depends-on').attention.group, 'attention');
  assert.equal(mapEdge(all, 'addresses').attention.group, 'unknown');
  assert.equal(mapEdge(all, 'depends-on').attention.observation, freshness.good.observation);
  assert.ok(mapEdge(all, 'refines', 'A', 'A'));
  const filtered = modelMap(modelMapLayout(graph), list(graph, 'A', {}, freshness), 'B');
  assert.deepEqual([filtered.total, filtered.visible, filtered.hidden], [3, 1, 2]);
  assert.equal(filtered.edges.length, 1); // Self-loop remains; absent endpoints never draw.
  const item = positions(filtered)[0];
  assert.equal(item.selected, false); // A hidden selection is not forced into the map.
  assert.equal(item.attention.attention, 1);
  assert.equal(item.attention.unknown, 1);
  assert.deepEqual([item.x, item.y], [positions(all)[0].x, positions(all)[0].y]);
  assert.deepEqual([filtered.width, filtered.height], [all.width, all.height]);
  assert.deepEqual(graph, before);
});

test('map freshness failure retains separate evidence without clear marks or coordinate changes', () => {
  const edge = {source: 'A', target: 'B', kind: 'depends-on', reviewable: true, pin: '1'};
  const graph = {nodes: [node('A'), node('B')], edges: [edge]};
  const region = {phase: 'idle', good: {observation: {label: 'status'},
    result: {dependencies: [{...edge, status: 'fresh'}], addresses: []}}};
  const current = modelMap(modelMapLayout(graph), list(graph, '', {}, region), 'A');
  const failedRegion = {...region, failure: {message: 'failed'}};
  const failed = modelMap(modelMapLayout(graph), list(graph, '', {}, failedRegion), 'B');
  assert.equal(failed.edges[0].attention.group, 'unknown');
  assert.equal(failed.edges[0].attention.retained.group, 'other');
  assert.equal(positions(failed)[0].attention.unknown, 1);
  assert.deepEqual(positions(failed).map(({x, y}) => [x, y]),
    positions(current).map(({x, y}) => [x, y]));
  assert.equal(modelMap(modelMapLayout(graph), list(graph, '', {type: []}), null).status, 'no-match');
  const empty = {nodes: [], edges: []};
  assert.equal(modelMap(modelMapLayout(empty), list(empty), null).status, 'empty-model');
});

test('map node size and edge anchors come from the layout: nodes never overlap, anchors lie on node boundaries', () => {
  const graph = {nodes: ['A', 'B', 'C', 'D', 'E', 'F'].map(id => node(id))
    .concat([node('X', {entity: 'other'})]),
  edges: [refines('B', 'A'), {source: 'A', target: 'X', kind: 'depends-on', reviewable: false, pin: null}]};
  const layout = map(graph);
  const {width, height} = layout.node;
  const items = positions(layout);
  for (const [i, a] of items.entries()) {
    for (const b of items.slice(i + 1)) {
      assert.ok(a.x + width <= b.x || b.x + width <= a.x || a.y + height <= b.y || b.y + height <= a.y,
        `${a.node.id} and ${b.node.id} overlap`);
    }
  }
  for (const cluster of layout.clusters) {
    assert.ok(cluster.nodes.every(item => item.x >= cluster.x && item.x + width <= cluster.x + cluster.width));
  }
  assert.ok(layout.clusters.every(cluster => cluster.x + cluster.width <= layout.width));
  const at = Object.fromEntries(items.map(item => [item.node.id, item]));
  for (const {edge, path} of layout.edges) {
    const {start, end} = pathEnds(path);
    assert.ok(onBoundary(start, at[edge.source], layout.node), `${edge.source} → ${edge.target} starts on the source boundary`);
    assert.ok(onBoundary(end, at[edge.target], layout.node), `${edge.source} → ${edge.target} ends on the target boundary`);
  }
});

test('one layout for each graph read serves every list and selection', () => {
  const graph = {nodes: ['A', 'B', 'C'].map(id => node(id)), edges: [refines('B', 'A')]};
  const layout = modelMapLayout(graph);
  const all = modelMap(layout, list(graph), null);
  const filtered = modelMap(layout, list(graph, 'B'), 'B');
  assert.deepEqual(coords(filtered), {B: coords(all).B});
  assert.equal(filtered.hidden, 2);
});

test('map link paths stay distinct for parallel kinds and self-loops', () => {
  const link = (source, target, kind) => ({source, target, kind, reviewable: false, pin: null});
  const graph = {nodes: ['A', 'B'].map(id => node(id)), edges: [refines('B', 'A'),
    link('B', 'A', 'depends-on'), link('B', 'A', 'addresses'), link('A', 'A', 'depends-on'),
    refines('A', 'A')]};
  const layout = map(graph);
  assert.equal(layout.edges.length, 5);
  assert.equal(new Set(layout.edges.map(item => item.path)).size, 5);
  const at = Object.fromEntries(positions(layout).map(item => [item.node.id, item]));
  for (const {edge, path} of layout.edges) {
    const {start, end} = pathEnds(path);
    assert.ok(onBoundary(start, at[edge.source], layout.node), `${path} starts on ${edge.source}`);
    assert.ok(onBoundary(end, at[edge.target], layout.node), `${path} ends on ${edge.target}`);
  }
});
