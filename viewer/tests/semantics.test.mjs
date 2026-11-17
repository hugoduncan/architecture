import test from 'node:test';
import assert from 'node:assert/strict';
import {regionIntents, nestedIntents, representation, priority, prioritize}
  from '../presentation.mjs';

test('all supported entity and intent pairs select without fallback', () => {
  for (const kind of ['proposition', 'relationship', 'finding', 'occurrence']) {
    for (const intent of ['overview', 'list-item', 'detail', 'review']) {
      const supported = ['proposition', 'relationship'].includes(kind)
        || ['list-item', 'detail'].includes(intent);
      assert.deepEqual(representation(kind, intent), {
        intent: supported ? intent : 'list-item', fallback: !supported,
        diagnostic: supported ? ''
          : `Unsupported representation: ${intent} for ${kind}; list item shown.`,
      });
    }
  }
});

test('explicit nested overrides take precedence over region defaults', () => {
  assert.equal(representation('proposition', regionIntents.summary).intent, 'overview');
  assert.equal(representation('proposition', regionIntents.propositions).intent, 'list-item');
  assert.equal(representation('finding', regionIntents.findings).intent, 'list-item');
  for (const [part, intent] of Object.entries(nestedIntents)) {
    const kind = ['history', 'basisOccurrences'].includes(part) ? 'occurrence'
      : part === 'edgeFacts' ? 'finding' : 'proposition';
    assert.deepEqual(representation(kind, regionIntents.evidence, intent),
      {intent, fallback: false, diagnostic: ''});
  }
  assert.equal(representation('relationship', regionIntents.detail, 'review').intent, 'review');
  assert.equal(representation('finding', 'detail', 'unknown').fallback, true);
});

test('priority follows domain signals with high taking precedence', () => {
  for (const input of [{failed: true}, {severity: 'error'}, {status: 'stale'},
    {status: 'pending'}, {disagreement: true}]) {
    assert.equal(priority({...input, stale: true}), 'high');
  }
  for (const input of [{status: 'unassessed'}, {severity: 'incomplete'}, {stale: true}]) {
    assert.equal(priority(input), 'medium');
  }
  for (const input of [{status: 'fresh'}, {reviewable: false}, {}, {severity: 'unknown'}]) {
    assert.equal(priority(input), 'low');
  }
});

test('priority ordering is stable and changes no meaning fields', () => {
  const items = [
    {source: 'A', target: 'B', status: 'fresh', reason: 'same', pin: '9007199254740993'},
    {source: 'C', target: 'B', status: 'pending', reason: 'pending-source'},
    {source: 'D', target: 'B', status: 'stale', reason: 'changed'},
    {source: 'E', target: 'B', status: 'unassessed', reason: 'no-pin'},
  ].map(item => Object.freeze({...item, kind: 'depends-on', controls: ['inspect']}));
  const ordered = prioritize(items);
  assert.deepEqual(ordered.map(row => row.item.source), ['C', 'D', 'E', 'A']);
  const alternate = prioritize(items, () => 'low');
  assert.deepEqual(alternate.map(row => row.item), items);
  for (const row of ordered) assert.equal(row.item, items.find(item => item.source === row.item.source));
  assert.deepEqual(items.map(item => item.source), ['A', 'C', 'D', 'E']);
});
