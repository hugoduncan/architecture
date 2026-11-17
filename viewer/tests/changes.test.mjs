import test from 'node:test';
import assert from 'node:assert/strict';
import {planChange} from '../changes.mjs';
import {emptyQueue, queueChange, takeRead, completeRead} from '../queue.mjs';

const edge = {source: 'R1', kind: 'Depends on', target: 'R2'};
const regions = change => change.reads.map(read => read.region);
const context = {selected: 'R1', state: 'head', evidence: edge};

test('open uses working state; Refresh includes evidence before findings', () => {
  const open = planChange('open', context);
  assert.deepEqual(regions(open), ['graph', 'structural', 'freshness']);
  assert.ok(open.reads.every(read => read.requestedState === 'working'));
  const refresh = planChange('refresh', context);
  assert.deepEqual(regions(refresh), ['graph', 'detail-node', 'detail-status',
    'evidence-status', 'evidence-source', 'evidence-target', 'evidence-basis',
    'structural', 'freshness']);
  assert.deepEqual(refresh.stale, ['history', 'historical-text']);
  assert.deepEqual(refresh.reads.slice(3, 7).map(read => read.requestedState),
    ['working', 'head', 'head', 'retained']);
  assert.deepEqual(refresh.reads[6].request.parameters, {id: 'R2'});
  assert.deepEqual(refresh.reads[6].edge, edge);
});

test('state changes exclude fixed-state regions and keep model identity', () => {
  const change = planChange('state', context);
  assert.deepEqual(regions(change), ['graph', 'detail-node', 'detail-status', 'structural', 'freshness']);
  assert.deepEqual(change.stale, []);
  assert.deepEqual(change.reads.map(read => read.identity),
    planChange('state', {...context, state: 'working'}).reads.map(read => read.identity));
  assert.ok(change.reads.every(read => read.request.parameters.state === 'head'));
});

test('selection preserves same-ID history and removes different-ID history', () => {
  assert.deepEqual(planChange('select', {...context, previousSelected: 'R1'}).remove, []);
  assert.deepEqual(planChange('select', {...context, previousSelected: 'R2'}).remove,
    ['history', 'historical-text']);
  const history = planChange('history', context).reads[0];
  assert.deepEqual(history.request.parameters, {id: 'R1'});
  assert.equal(history.requestedState, 'retained');
  const revision = '9007199254740993';
  const text = planChange('revision', {...context, revision}).reads[0];
  assert.deepEqual(text.request.parameters, {id: 'R1', revision});
  assert.equal(text.identity, JSON.stringify(['R1', revision]));
});

test('repeated Inspect retains only the same edge; Close removes all evidence', () => {
  assert.deepEqual(planChange('inspect', {...context, previousEvidence: {...edge}}).remove, []);
  const other = {...edge, kind: 'Addresses'};
  const change = planChange('inspect', {...context, previousEvidence: other});
  assert.deepEqual(change.remove, planChange('close').remove);
  assert.ok(change.reads.every(read => read.identity === JSON.stringify(['R1', 'Depends on', 'R2'])));
});

test('planned selection during Refresh preserves the specified remaining send order', () => {
  let queue = takeRead(queueChange(emptyQueue(), planChange('refresh', {selected: 'R1'})));
  queue = queueChange(queue, planChange('select', {selected: 'R2', previousSelected: 'R1'}));
  const sent = [];
  while (queue.active || queue.pending.length) {
    queue = takeRead(queue);
    sent.push([queue.active.region, queue.active.request.parameters.id ?? null]);
    queue = completeRead(queue, queue.active, {error: new Error('Disconnected')}, 'now');
  }
  assert.deepEqual(sent, [['graph', null], ['structural', null], ['freshness', null],
    ['detail-node', 'R2'], ['detail-status', 'R2']]);
  assert.equal(queue.regions['detail-node'].identity, 'R2');
});

test('Close discards a sent evidence response and drops its unsent reads', () => {
  let queue = takeRead(queueChange(emptyQueue(), planChange('inspect', context)));
  const sent = queue.active;
  queue = queueChange(queue, planChange('close'));
  queue = completeRead(queue, sent, {error: new Error('Disconnected')}, 'now');
  assert.equal(queue.pending.length, 0);
  for (const region of Object.values(queue.regions)) {
    assert.equal(region.identity, null);
    assert.equal(region.failure, null);
  }
});
