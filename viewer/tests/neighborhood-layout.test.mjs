import test from 'node:test';
import assert from 'node:assert/strict';
import {neighborhoodLayout as layoutOf, linkAttention, graphViewState, graphViewTransition, initialFilters} from '../presentation.mjs';

const center = {id: 'CENTER', type: 'requirements'};
const edges = (count, kind = 'refines', direction = 'outgoing') =>
  Array.from({length: count}, (_, index) => {
    const endpoint = `N${index}`;
    return {source: direction === 'incoming' ? endpoint : center.id,
      target: direction === 'incoming' ? center.id : endpoint,
      endpoint, direction, kind, reviewable: kind !== 'refines', pin: '1'};
  });
const input = (outgoing, incoming = []) => ({node: center, incoming, outgoing});
const freshness = rows => ({phase: 'idle', good: {observation: {state: 'working'},
  result: {dependencies: rows, addresses: []}}});
const nodeTypes = initialFilters().type;
// The app classifies the input links once for each freshness read.
const neighborhoodLayout = (value, graph, region, types, view) =>
  layoutOf(value, graph, linkAttention([...value.incoming, ...value.outgoing], region), types, view);
const selected = graphViewTransition(graphViewState(), {type: 'select', id: center.id});

test('six rows stay individual; seven bundle with unknown types and exact rows', () => {
  assert.equal(neighborhoodLayout(input(edges(6)), null, null, nodeTypes, selected).outgoing.nodes.length, 6);
  const rows = edges(7);
  const view = neighborhoodLayout(input(rows), null, null, [], selected);
  assert.equal(view.center, center);
  assert.equal(view.outgoing.hidden, 0);
  assert.equal(view.outgoing.unknown, 7);
  const bundle = view.outgoing.nodes[0];
  assert.equal(bundle.type, 'bundle');
  assert.equal(bundle.count, 7);
  assert.equal(bundle.unknownTypes, 7);
  assert.deepEqual(bundle.statusCounts, {'not-reviewable': 7});
  const expanded = graphViewTransition(selected, {type: 'expand', direction: 'outgoing', kind: 'refines'});
  assert.deepEqual(neighborhoodLayout(input(rows), null, null, [], expanded)
    .outgoing.nodes.map(node => [node.type, node.edge]), rows.map(row => ['endpoint', row]));
});

test('expansion is per side and kind; wrapping starts after eight displayed nodes', () => {
  const expanded = graphViewTransition(selected,
    {type: 'expand', direction: 'outgoing', kind: 'refines'});
  for (const count of [8, 9]) {
    const view = neighborhoodLayout(input(edges(count), edges(7, 'refines', 'incoming')),
      null, null, nodeTypes, expanded);
    assert.equal(view.incoming.nodes.length, 1);
    assert.equal(view.outgoing.nodes.length, count);
    assert.equal(view.outgoing.compact, count === 9);
    assert.deepEqual(view.outgoing.nodes.at(-1).column, 0);
    assert.equal(view.outgoing.nodes.at(-1).row, count === 9 ? 4 : 7);
  }
  const otherKind = edges(7, 'custom').map(edge => ({...edge, reviewable: false}));
  const view = neighborhoodLayout(input([...edges(7), ...otherKind]), null, null, nodeTypes, expanded);
  assert.equal(view.outgoing.nodes.filter(node => node.type === 'bundle')[0].kind, 'custom');
});

test('attention and unknown links stay individual; mixed eligible statuses stay explicit', () => {
  const rows = edges(11, 'depends-on');
  const entries = rows.map((edge, index) => ({...edge,
    status: index === 0 ? 'stale' : index === 1 ? 'unassessed' : index === 2 ? 'pending'
      : index === 3 ? 'pending' : 'fresh',
    pin: index === 1 ? null : '1',
    comparison: index === 2 ? 'no-committed-target' : 'match'}));
  rows[1].pin = null;
  const view = neighborhoodLayout(input(rows), null, freshness(entries), nodeTypes, selected);
  // Stale, then no pin, then unknown: individual rows before the bundle.
  assert.deepEqual(view.outgoing.nodes.slice(0, 3).map(node => node.edge.endpoint), ['N0', 'N1', 'N2']);
  assert.deepEqual(view.outgoing.nodes.slice(0, 3).map(node => node.attention.group),
    ['attention', 'attention', 'unknown']);
  const bundle = view.outgoing.nodes[3];
  assert.equal(bundle.count, 8);
  assert.deepEqual(bundle.statusCounts, {pending: 1, fresh: 7});
  const failed = neighborhoodLayout(input(rows), null, {...freshness(entries), failure: {code: 'failed'}},
    nodeTypes, selected);
  assert.equal(failed.outgoing.nodes.length, 11);
  assert.ok(failed.outgoing.nodes.every(node => node.attention.group === 'unknown'));
});

test('type filtering precedes bundles and preserves parallel edges, cycles, and center', () => {
  const rows = [...edges(7), {...edges(1)[0], kind: 'addresses'},
    {...edges(1)[0], endpoint: center.id, target: center.id}];
  const graph = {phase: 'idle', good: {result: {nodes: [center,
    ...edges(7).map(edge => ({id: edge.endpoint, type: 'decisions'}))]}}};
  const view = neighborhoodLayout(input(rows), graph, null, ['decisions'], selected);
  assert.equal(view.center, center);
  assert.equal(view.outgoing.total, 9);
  assert.equal(view.outgoing.hidden, 1);
  assert.equal(view.outgoing.nodes.length, 2);
  assert.equal(view.outgoing.nodes[0].edge.kind, 'addresses');
  assert.equal(view.outgoing.nodes[1].count, 7);
  const all = neighborhoodLayout(input(rows), graph, null, nodeTypes, selected);
  assert.equal(all.outgoing.nodes[1].count, 8);
  const expanded = graphViewTransition(selected, {type: 'expand', direction: 'outgoing', kind: 'refines'});
  const constituents = neighborhoodLayout(input(rows), graph, null, nodeTypes, expanded).outgoing.nodes;
  assert.equal(constituents.length, 9);
  assert.ok(constituents.every(node => node.type === 'endpoint'));
  assert.ok(constituents.some(node => node.edge.target === center.id && node.edge.kind === 'refines'));
});
