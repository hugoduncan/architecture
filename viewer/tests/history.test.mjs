import test from 'node:test';
import assert from 'node:assert/strict';
import {retainedHistory, historicalText} from '../presentation.mjs';

const revision = '9007199254740993';
const first = {id: 'R1', revision, commits: ['a'.repeat(40), 'b'.repeat(40)],
  metadata: {title: '<literal title>', location: 'old/path.md', lifecycle: 'retired'},
  exact_available: true, content: '<script>literal</script>\nHistorical definition'};
const second = {...first, commits: ['c'.repeat(64)], exact_available: false,
  metadata: {...first.metadata, location: 'new/path.md', lifecycle: 'active'}, content: ''};
const result = {id: 'R1', revision, occurrences: [first, second],
  pre_numbering_commits: ['d'.repeat(40), 'e'.repeat(40)]};

test('history keeps separate same-revision states and complete occurrence metadata', () => {
  const before = structuredClone(result);
  const view = retainedHistory(result);
  assert.equal(view.preNumberingCount, 2);
  assert.deepEqual(view.items.map(item => item.reference), [`R1@${revision}`, `R1@${revision}`]);
  assert.deepEqual(view.items.map(item => item.commitCount), [2, 1]);
  assert.equal(view.items[0].occurrence, first);
  assert.equal(view.items[1].occurrence, second);
  assert.deepEqual(result, before);
});

test('historical text labels every occurrence without changing literal or unavailable content', () => {
  const view = historicalText(result);
  assert.deepEqual(view.map(item => item.label), [
    `R1@${revision}, occurrence 1 of 2`, `R1@${revision}, occurrence 2 of 2`]);
  assert.ok(view.every(item => item.historical));
  assert.equal(view[0].occurrence, first);
  assert.equal(view[0].occurrence.content, '<script>literal</script>\nHistorical definition');
  assert.equal(view[1].occurrence.exact_available, false);
  assert.equal(view[1].occurrence.content, '');
});

test('empty retained reads remain empty without fabricated occurrences', () => {
  assert.deepEqual(retainedHistory({occurrences: [], pre_numbering_commits: []}),
    {items: [], preNumberingCount: 0});
  assert.deepEqual(historicalText({occurrences: []}), []);
});
