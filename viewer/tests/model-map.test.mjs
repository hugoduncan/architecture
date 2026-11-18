import {test} from 'node:test';
import assert from 'node:assert/strict';
import {modelMapLayout, listItems} from '../presentation.mjs';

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
    const ids = new Set(listItems(graph, '', filters).items.map(item => item.id));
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
  assert.equal(items[4].x, items[0].x);
  assert.equal(items[4].y, items[0].y + 100);
});
