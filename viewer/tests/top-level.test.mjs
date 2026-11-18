import {test} from 'node:test';
import assert from 'node:assert/strict';
import {topLevelScopes, listItems} from '../presentation.mjs';

const node = (id, extra = {}) => ({id, title: id, type: 'requirements',
  entity: 'viewer', lifecycle: 'active', ...extra});
const refines = (source, target) => ({source, target, kind: 'refines', reviewable: false});
const link = (source, target, kind = 'addresses') =>
  ({source, target, kind, reviewable: true, pin: null});

test('roots precede filters; scopes deduplicate diamonds, multiple parents, and cycles', () => {
  const graph = {nodes: ['A', 'B', 'C', 'D', 'E', 'X', 'Y'].map(id => node(id)),
    edges: [refines('C', 'A'), refines('D', 'A'), refines('E', 'C'),
      refines('E', 'D'), refines('E', 'B'), refines('C', 'E'),
      refines('X', 'Y'), refines('Y', 'X')]};
  const scopes = topLevelScopes(graph, null);
  assert.deepEqual(scopes.map(item => [item.node.id, item.scope, item.descendantCount]),
    [['A', ['A', 'C', 'D', 'E'], 3], ['B', ['B', 'C', 'E'], 2]]);
  const visible = new Set(listItems(graph, 'C').items.map(item => item.id));
  assert.deepEqual(scopes.filter(item => visible.has(item.node.id)), []);
  assert.deepEqual(topLevelScopes({nodes: [], edges: []}, null), []);
});

test('only active requirement roots qualify; retired descendants and cross-entity links count', () => {
  const graph = {nodes: [node('A'), node('OLD', {lifecycle: 'retired'}),
    node('D', {type: 'decisions', entity: 'other'}), node('Q', {type: 'qualities'}),
    node('R', {lifecycle: 'retired'}), node('M')],
  edges: [refines('OLD', 'A'), refines('M', 'missing'), link('D', 'A'),
    link('D', 'OLD', 'depends-on'), link('D', 'A'), link('Q', 'OLD')]};
  const entries = graph.edges.filter(edge => edge.reviewable)
    .filter((edge, index) => index !== 2).map(edge => ({...edge, status: 'unassessed'}));
  const region = {phase: 'idle', good: {observation: {state: 'working'}, result: {
    addresses: entries.filter(edge => edge.kind === 'addresses'),
    dependencies: entries.filter(edge => edge.kind === 'depends-on')}}};
  const [scope] = topLevelScopes(graph, region);
  assert.equal(topLevelScopes(graph, region).length, 1);
  assert.equal(scope.descendantCount, 1);
  assert.equal(scope.sourceCount, 2);
  assert.equal(scope.attention.attention, 3);
  assert.equal(scope.attention.unknown, 0);
  assert.equal(scope.attention.items[0].observation, region.good.observation);
  for (const unavailable of [null, {...region, stale: true},
    {...region, phase: 'loading'}, {...region, failure: {message: 'failed'}}]) {
    const attention = topLevelScopes(graph, unavailable)[0].attention;
    assert.equal(attention.attention, 0);
    assert.equal(attention.unknown, 3);
    assert.equal(attention.complete, false);
  }
});
