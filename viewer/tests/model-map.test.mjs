import {test} from 'node:test';
import assert from 'node:assert/strict';
import {modelMapLayout, modelMap, listItems, initialFilters} from '../presentation.mjs';

// The app passes complete filters and an explicit freshness region.
const list = (graph, search = '', filters = {}) =>
  listItems(graph, search, {...initialFilters(), ...filters}, null);

const node = (id, extra = {}) => ({id, title: id, entity: 'viewer',
  type: 'requirements', lifecycle: 'active', ...extra});
const refines = (source, target) => ({source, target, kind: 'refines'});
const positions = layout => layout.clusters.flatMap(cluster => cluster.nodes);

test('map levels collapse cycles and take the longest parent path, retaining every node and edge', () => {
  const graph = {nodes: ['A', 'B', 'C', 'D', 'E', 'SELF', 'MISSING'].map(id => node(id)),
    edges: [refines('B', 'A'), refines('C', 'B'), refines('B', 'C'),
      refines('D', 'C'), refines('E', 'A'), refines('E', 'D'),
      refines('SELF', 'SELF'), refines('MISSING', 'absent')]};
  const layout = modelMapLayout(graph);
  assert.deepEqual(Object.fromEntries(positions(layout).map(item => [item.node.id, item.level])),
    {A: 0, MISSING: 0, SELF: 0, B: 1, C: 1, D: 2, E: 3});
  assert.equal(positions(layout).length, graph.nodes.length);
  assert.equal(layout.edges, graph.edges);
  const reversed = modelMapLayout({nodes: [...graph.nodes].reverse(), edges: [...graph.edges].reverse()});
  assert.deepEqual(reversed.clusters, layout.clusters);
});

test('fixed map slots sort entities by size/name and numeric levels before decisions and qualities', () => {
  const graph = {nodes: Array.from({length: 12}, (_, i) => node(`R${i}`, {lifecycle: 'retired'})),
    edges: Array.from({length: 11}, (_, i) => refines(`R${i + 1}`, `R${i}`))};
  graph.nodes.push(node('D', {type: 'decisions'}), node('Q', {type: 'qualities'}),
    node('Z', {entity: 'zeta'}), node('A', {entity: 'alpha'}));
  const layout = modelMapLayout(graph);
  assert.deepEqual(layout.clusters.map(cluster => cluster.entity), ['viewer', 'alpha', 'zeta']);
  assert.deepEqual(layout.clusters[0].nodes.map(item => item.node.id),
    [...Array.from({length: 12}, (_, i) => `R${i}`), 'D', 'Q']);
  assert.equal(new Set(positions(layout).map(item => `${item.x},${item.y}`)).size, graph.nodes.length);
  // Membership, selection, and viewport belong to consumers, not coordinate inputs.
  const before = structuredClone(layout.clusters);
  for (const filters of [{type: []}, {lifecycle: 'retired'}, {entity: 'alpha'}]) {
    const ids = new Set(list(graph, '', filters).items.map(item => item.id));
    const visible = positions(layout).filter(item => ids.has(item.node.id));
    for (const item of visible) assert.deepEqual(item, positions(modelMapLayout(graph)).find(other => other.node.id === item.node.id));
  }
  assert.deepEqual(layout.clusters, before);
  assert.deepEqual(modelMapLayout({nodes: [], edges: []}), {clusters: [], width: 0, height: 0, edges: []});
});

test('wide rows wrap at fixed slots and disconnected cycles remain level zero', () => {
  const graph = {nodes: ['G', 'F', 'E', 'D', 'C', 'B', 'A'].map(id => node(id)),
    edges: [refines('A', 'B'), refines('B', 'A')]};
  const items = positions(modelMapLayout(graph));
  assert.deepEqual(items.map(item => item.node.id), ['A', 'B', 'C', 'D', 'E', 'F', 'G']);
  assert.ok(items.every(item => item.level === 0));
  // Slots wrap below the first row and restart at the first column.
  const wrapped = items.find(item => item.y !== items[0].y);
  assert.ok(wrapped && wrapped.y > items[0].y);
  assert.equal(wrapped.x, items[0].x);
  assert.ok(items.slice(0, items.indexOf(wrapped)).every(item => item.y === items[0].y));
  assert.equal(new Set(items.map(item => `${item.x},${item.y}`)).size, items.length);
  assert.deepEqual(positions(modelMapLayout({nodes: [...graph.nodes].reverse(), edges: graph.edges})), items);
});

test('map membership keeps fixed slots, visible-endpoint edges, and full outgoing attention', () => {
  const link = {source: 'A', target: 'B', kind: 'depends-on', reviewable: true, pin: null};
  const graph = {nodes: [node('A'), node('B'), node('C', {entity: 'other'})],
    edges: [link, {...link, kind: 'addresses'}, refines('A', 'A'), refines('A', 'missing')]};
  const freshness = {phase: 'idle', good: {observation: {label: 'separate status read'},
    result: {dependencies: [{...link, status: 'unassessed'}], addresses: []}}};
  const before = structuredClone(graph);
  const all = modelMap(graph, list(graph), 'A', freshness);
  assert.equal(all.edges.length, 3);
  assert.ok(all.edges.every(item => item.selected));
  assert.equal(all.edges[0].attention.group, 'attention');
  assert.equal(all.edges[1].attention.group, 'unknown');
  assert.equal(all.edges[0].attention.observation, freshness.good.observation);
  const filtered = modelMap(graph, list(graph, 'A'), 'B', freshness);
  assert.deepEqual([filtered.total, filtered.visible, filtered.hidden], [3, 1, 2]);
  assert.equal(filtered.edges.length, 1); // Self-loop remains; absent endpoints never draw.
  const item = positions(filtered)[0];
  assert.equal(item.selected, false); // A hidden selection is not forced into the map.
  assert.equal(item.attention.attention, 1);
  assert.equal(item.attention.unknown, 1);
  assert.equal(item.attention.complete, false);
  assert.deepEqual([item.x, item.y], [positions(all)[0].x, positions(all)[0].y]);
  assert.deepEqual([filtered.width, filtered.height], [all.width, all.height]);
  assert.deepEqual(graph, before);
});

test('map freshness failure retains separate evidence without clear marks or coordinate changes', () => {
  const edge = {source: 'A', target: 'B', kind: 'depends-on', reviewable: true, pin: '1'};
  const graph = {nodes: [node('A'), node('B')], edges: [edge]};
  const region = {phase: 'idle', good: {observation: {label: 'status'},
    result: {dependencies: [{...edge, status: 'fresh'}], addresses: []}}};
  const current = modelMap(graph, list(graph), 'A', region);
  const failed = modelMap(graph, list(graph), 'B', {...region, failure: {message: 'failed'}});
  assert.equal(failed.edges[0].attention.group, 'unknown');
  assert.equal(failed.edges[0].attention.retained.group, 'other');
  assert.equal(positions(failed)[0].attention.unknown, 1);
  assert.deepEqual(positions(failed).map(({x, y}) => [x, y]),
    positions(current).map(({x, y}) => [x, y]));
  assert.equal(modelMap(graph, list(graph, '', {type: []}), null, null).status, 'no-match');
  const empty = {nodes: [], edges: []};
  assert.equal(modelMap(empty, list(empty), null, null).status, 'empty-model');
});
