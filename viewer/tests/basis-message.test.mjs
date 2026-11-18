import test from 'node:test';
import assert from 'node:assert/strict';
import {basisMessage} from '../presentation.mjs';

const idle = {phase: 'idle', good: null, failure: null, stale: false};
const currentStatus = {result: {}};
const pinned = {pin: '9007199254740993'};
const unpinned = {pin: null};
const retained = {...idle, good: {result: {}}, stale: true};
const noEntry = 'Basis unavailable: no single status entry for this edge.';
const skipped = 'Basis not read again: no single status entry for this edge.';

for (const [name, basis, status, entry, expected] of [
  ['first open without status', idle, null, null, noEntry],
  ['first open without one matching entry', idle, currentStatus, null, noEntry],
  ['first open without a pin', idle, currentStatus, unpinned,
    'No pin. There is no retained basis to compare.'],
  ['completed pinned read', {...idle, good: {result: {}}}, currentStatus, pinned, ''],
  ['failed first read', {...idle, failure: {}}, currentStatus, pinned, 'Basis unavailable'],
  ['failed retained read', {...retained, failure: {}}, currentStatus, pinned, 'Basis unavailable'],
  ['skipped retained read without pin', retained, currentStatus, unpinned,
    'Basis not read again: the status entry has no pin.'],
  ['skipped retained read without one entry', retained, currentStatus, null, skipped],
  ['skipped retained read after unavailable status', retained, null, null, skipped],
]) {
  test(`basis message: ${name}`, () => {
    assert.equal(basisMessage(basis, status, entry), expected);
  });
}

for (const phase of ['waiting', 'loading']) {
  test(`basis message while ${phase} uses current status, not retained content`, () => {
    for (const region of [idle, retained]) {
      const basis = {...region, phase};
      assert.equal(basisMessage(basis, null, null), '');
      assert.equal(basisMessage(basis, currentStatus, pinned), '');
      assert.equal(basisMessage(basis, currentStatus, null), noEntry);
      assert.equal(basisMessage(basis, currentStatus, unpinned),
        'No pin. There is no retained basis to compare.');
    }
  });
}
