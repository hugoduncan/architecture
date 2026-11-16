import test from 'node:test';
import assert from 'node:assert/strict';
import { listItems, detail, observation } from '../presentation.mjs';

const huge = '9'.repeat(100);
const isolated = { id: 'ISO', title: 'Isolated', lifecycle: 'active', revision: huge };
const retired = { id: 'OLD', title: '<img src="https://example.invalid">', lifecycle: 'retired' };
const graph = { nodes: [isolated, retired], edges: [] };

test('list search uses ID or title without losing isolated or retired nodes', () => {
  assert.deepEqual(listItems(graph).items.map(item => item.id), ['ISO', 'OLD']);
  assert.equal(listItems(graph, ' old ').items[0].lifecycle, 'retired');
  assert.equal(listItems(graph, 'ISOLATED').items[0].revision, huge);
  assert.equal(listItems(graph, 'nothing').status, 'no-match');
  assert.equal(listItems({nodes: []}).status, 'empty-model');
  assert.equal(listItems(graph, 'nothing').total, 2);
  assert.equal(listItems(graph, '').visible, 2);
});

test('detail preserves its own node, literal content, diagnostics, and provenance', () => {
  const result = { node: { ...isolated, title: 'New title', pending: true,
    pending_states: ['working'], committed_reference: `ISO@${huge}` },
    content: '<script>alert(1)</script> [link](https://example.invalid)',
    incoming: [], outgoing: [], repository: '/new/root', head: 'new-head',
    state: 'working', scope: 'node', pending: ['ISO'],
    diagnostics: [{ message: '<img onerror=alert(1)>', line: huge }] };
  const view = detail(result, 'load-time');
  assert.equal(view.intent, 'detail');
  assert.deepEqual(view.node, result.node);
  assert.equal(view.content, result.content);
  assert.deepEqual(view.observation, observation(result, 'load-time'));
  assert.equal(view.observation.diagnostics[0].line, huge);
  assert.match(view.observation.diagnosticCoverage, /selected source ID/);
});

test('relationships preserve direction, distinct kinds, exact pins, and endpoint IDs', () => {
  const edge = { source: 'ISO', target: 'NEW', kind: 'depends-on', reviewable: true, pin: huge };
  const view = detail({ node: isolated, incoming: [{ ...edge, source: 'OLD', target: 'ISO' }],
    outgoing: [edge, { ...edge, kind: 'addresses', pin: null },
      { ...edge, kind: 'refines', reviewable: false, pin: null }], scope: 'node' }, 'now');
  assert.equal(view.incoming[0].endpoint, 'OLD');
  assert.equal(view.incoming[0].direction, 'incoming');
  assert.deepEqual(view.outgoing.map(item => item.endpoint), ['NEW', 'NEW', 'NEW']);
  assert.deepEqual(view.outgoing.map(item => item.pinLabel),
    [huge, 'Missing reviewable pin', 'Not applicable (non-reviewable)']);
  assert.equal(view.outgoing[2].meaning, 'Child-to-parent');
  assert.equal(listItems(graph).total, 2);
});
