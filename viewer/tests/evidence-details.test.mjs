import test from 'node:test';
import assert from 'node:assert/strict';
import {evidenceAgreement, evidenceDetails} from '../presentation.mjs';

const edge = {source: 'D1', kind: 'addresses', target: 'R1'};
const entry = {...edge, source_pending: true, target_pending: false,
  source_lifecycle: 'retired', target_lifecycle: 'active', source_revision: '3'};
const source = {node: {revision: '2', lifecycle: 'active'},
  content: '<script>adverse review prose</script>', outgoing: []};
const target = {node: {revision: '9'.repeat(100), lifecycle: 'retired'}, content: 'target'};

test('endpoint values retain their read attribution without merging working lifecycles', () => {
  const input = structuredClone({edge, entry, source, target});
  const result = evidenceDetails(edge, entry, source, target);
  assert.equal(result.facts.entry, entry);
  assert.deepEqual(result.source.committed, {read: 'source', state: 'head',
    revision: '2', lifecycle: 'active', content: source.content});
  assert.deepEqual(result.source.pending, {read: 'status', state: 'working', value: true});
  assert.equal(result.source.message, 'Uncommitted changes; committed content shown');
  assert.equal(result.target.committed.revision, '9'.repeat(100));
  assert.equal(result.target.committed.lifecycle, 'retired');
  assert.equal(result.target.pending.value, false);
  assert.equal(result.target.message, '');
  assert.deepEqual({edge, entry, source, target}, input);
});

test('unavailable HEAD never substitutes working revision or lifecycle', () => {
  const result = evidenceDetails(edge, entry, null, target);
  assert.equal(result.source.committed, null);
  assert.equal(result.source.pending.value, true);
  assert.equal(result.source.unavailable, 'Committed endpoint unavailable.');
  assert.equal(result.target.unavailable, '');
});

test('missing or ambiguous status leaves pending flags unknown, not false', () => {
  for (const status of [null, {dependencies: [], addresses: []},
    {dependencies: [], addresses: [entry, entry]}]) {
    const agreement = evidenceAgreement(edge, status, source, target);
    const result = evidenceDetails(edge, agreement.entry, source, target);
    assert.equal(result.facts, null);
    assert.equal(result.source.pending, null);
    assert.equal(result.target.pending, null);
    assert.equal(result.source.message, '');
    assert.equal(result.source.committed.content, source.content);
  }
});

test('review questions are informational and do not classify authored prose', () => {
  const result = evidenceDetails(edge, entry, source, target);
  assert.equal(result.question, 'Is this decision appropriate for this requirement revision?');
  assert.equal(result.judgmentNote, 'This viewer records no judgment.');
  assert.equal(result.sourceNote,
    'Authored review notes are part of the definition text. The viewer does not classify them.');
  assert.equal(evidenceDetails({...edge, kind: 'depends-on'}, null, null, null).question,
    'Is the source valid and applicable under this target revision?');
  assert.equal(evidenceDetails({...edge, kind: 'refines'}, null, null, null).question, '');
});
