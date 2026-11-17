import test from 'node:test';
import assert from 'node:assert/strict';
import {basisSelection} from '../presentation.mjs';

const first = {commits: ['a'.repeat(40), 'b'.repeat(40)],
  exact_available: true, content: '<script>literal basis</script>'};
const second = {commits: ['c'.repeat(40)], exact_available: true, content: 'Other basis'};
const result = {id: 'TGT', revision: '9007199254740993', occurrences: [first, second]};

test('multiple occurrences have no default, even when a choice lacks a previous read', () => {
  for (const choice of [null, first.commits]) {
    assert.deepEqual(basisSelection(result, null, choice), {selected: null,
      chosenCommits: null, message: 'Choose a retained occurrence.', content: null});
  }
});

test('explicit choice survives an unchanged occurrence set in a different order', () => {
  const before = structuredClone(result);
  const refreshed = {...result, occurrences: [second, first]};
  const view = basisSelection(refreshed, result, first.commits);
  assert.equal(view.selected, first);
  assert.equal(view.content, first.content);
  assert.deepEqual(view.chosenCommits, first.commits);
  assert.notEqual(view.chosenCommits, first.commits);
  assert.deepEqual(result, before);
});

test('a changed occurrence set clears the choice even if the chosen occurrence remains', () => {
  for (const occurrences of [[first, second, {...second, commits: ['d'.repeat(40)]}],
    [first, {...second, commits: [...second.commits, 'e'.repeat(40)]}]]) {
    assert.equal(basisSelection({...result, occurrences}, result, first.commits).selected, null);
  }
  for (const changed of [{...result, id: 'OTHER'}, {...result, revision: '9007199254740994'}]) {
    assert.equal(basisSelection(changed, result, first.commits).selected, null);
  }
  assert.equal(basisSelection(result, result, ['missing']).selected, null);
  assert.equal(basisSelection(result, result, [...first.commits].reverse()).selected, null);
});

test('one occurrence is shown without a choice; unavailable content is never exposed', () => {
  assert.equal(basisSelection({...result, occurrences: [first]}).content, first.content);
  const unavailable = {...first, exact_available: false, content: 'Do not display'};
  const view = basisSelection({...result, occurrences: [unavailable]});
  assert.equal(view.selected, unavailable);
  assert.equal(view.content, null);
  assert.equal(view.message, 'Exact content unavailable for this occurrence.');
  assert.deepEqual(basisSelection({...result, occurrences: []}), {selected: null,
    chosenCommits: null, message: 'No retained occurrences.', content: null});
});
