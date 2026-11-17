import test from 'node:test';
import assert from 'node:assert/strict';
import {detailFreshness, relationship} from '../presentation.mjs';

const pin = '9007199254740993';
const edge = {source: 'A', kind: 'depends-on', target: 'B', pin, reviewable: true};
const entry = {...edge, status: 'stale', reason: 'target-changed',
  target_committed_revision: '9007199254740994'};
const result = {dependencies: [entry,
  {...entry, source: 'C'}, {...entry, target: 'C'}],
  addresses: [{...entry, kind: 'addresses'}]};

test('detail freshness matches the complete edge key and preserves status fields', () => {
  const before = structuredClone(result);
  const view = detailFreshness(relationship(edge, 'outgoing'), result);
  assert.deepEqual(view, {entries: [{entry, nodePin: pin,
    disagreement: false, message: ''}], source: null, message: ''});
  assert.equal(view.entries[0].entry, entry);
  assert.deepEqual(result, before);
  const addresses = detailFreshness(relationship({...edge, kind: 'addresses'}, 'outgoing'), result);
  assert.equal(addresses.entries[0].entry, result.addresses[0]);
});

test('pin disagreement preserves both exact values including null', () => {
  for (const nodePin of [null, '9007199254740992']) {
    const view = detailFreshness(relationship({...edge, pin: nodePin}, 'outgoing'), result);
    assert.equal(view.entries[0].nodePin, nodePin);
    assert.equal(view.entries[0].entry.pin, pin);
    assert.equal(view.entries[0].disagreement, true);
    assert.equal(view.entries[0].message, 'Reads disagree; refresh.');
  }
});

test('absent observation is not a successful read with no matching entry', () => {
  const outgoing = relationship(edge, 'outgoing');
  assert.equal(detailFreshness(outgoing).message, '');
  assert.equal(detailFreshness(outgoing, {dependencies: [], addresses: []}).message,
    'No freshness entry in status read.');
});

test('incoming reviewable edges route to their source without borrowing status', () => {
  assert.deepEqual(detailFreshness(relationship(edge, 'incoming'), result), {
    entries: [], source: 'A', message: 'Freshness belongs to source A'});
  for (const direction of ['incoming', 'outgoing']) {
    assert.deepEqual(detailFreshness(relationship({...edge, kind: 'refines',
      reviewable: false, pin: null}, direction), result), {
      entries: [], source: null, message: 'No freshness stream for this kind.'});
  }
});
