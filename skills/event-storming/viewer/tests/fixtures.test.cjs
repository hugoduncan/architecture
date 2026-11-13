'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const M = require('../model.js');
const {fixtures, text, validNames} = require('./fixtures/generate.cjs');

const dir = path.join(__dirname, 'fixtures');
const read = name => fs.readFileSync(path.join(dir, `${name}.json`), 'utf8');
const all = fixtures();

test('committed fixture files match the generator', () => {
  for (const [name, board] of Object.entries(all)) assert.equal(read(name), text(board), name);
});

test('valid fixtures admit, round-trip, and support every selector', () => {
  for (const name of validNames) {
    const source = read(name);
    const result = M.admit(source);
    assert.ok(result.ok, `${name}: ${result.error}`);
    const {board, index} = result;
    assert.equal(M.serialize(board), source, `${name} export is byte-stable`);
    const view = M.initialView();
    const ids = M.results(board, index, view).map(n => n.id);
    assert.equal(ids.length, board.notes.length, name);
    assert.equal(M.boardSummary(board).title, board.session.title);
    for (const id of ids) {
      const rel = M.relationships(board, index, view, id);
      assert.equal(rel.outgoing.length + rel.incoming.length,
        board.links.filter(l => l.from === id || l.to === id).length, `${name}/${id}`);
      for (const key of ['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'])
        assert.ok(ids.includes(M.stepNote(board, ids, id, key)), `${name}/${id}/${key}`);
    }
  }
});

test('empty fixture yields no results and undefined steps', () => {
  const {board, index} = M.admit(read('empty'));
  assert.deepEqual(M.results(board, index, M.initialView()), []);
  assert.equal(M.stepResult([], null, 'ArrowDown'), undefined);
  assert.equal(M.stepNote(board, [], null, 'ArrowDown'), undefined);
});

test('branching fixture exposes every alternative with its condition', () => {
  const {board, index} = M.admit(read('branching'));
  const rel = M.relationships(board, index, M.initialView(), 'D');
  assert.ok(rel.branches);
  assert.deepEqual(rel.outgoing.map(r => r.link.condition), ['approved', 'declined', 'no response in 30s']);
  rel.outgoing.forEach(r => assert.equal(r.alternatives.length, 2));
});

test('repeated fixture keeps same-titled occurrences distinct and finds all by search', () => {
  const {board, index} = M.admit(read('repeated'));
  const view = M.transition(M.initialView(), {type: 'filter', filters: {query: 'payment requested'}});
  assert.deepEqual(M.results(board, index, view).map(n => n.id), ['E1', 'E2', 'E3']);
});

test('unsafe fixture text stays inert data with prototype-like ids', () => {
  const {board, index} = M.admit(read('unsafe'));
  assert.equal(board.notes[0].title, '<img src=x onerror=alert(1)>');
  assert.equal(index.notes.get('constructor').type, 'hotspot');
  assert.equal(Object.prototype.hasOwnProperty.call({}, 'proto__'), false);
  assert.equal(M.relationships(board, index, M.initialView(), 'proto__').outgoing[0].other.id, 'constructor');
});

test('malformed fixtures are rejected with a specific error', () => {
  const expected = {'malformed-version': /version/, 'malformed-dangling-link': /unknown note/,
    'malformed-duplicate-id': /duplicate/, 'malformed-self-link': /different/, 'malformed-type': /type/};
  assert.deepEqual(Object.keys(expected).sort(), Object.keys(all).filter(n => n.startsWith('malformed')).sort());
  for (const [name, pattern] of Object.entries(expected)) {
    const result = M.admit(read(name));
    assert.equal(result.ok, false, name);
    assert.match(result.error, pattern, name);
  }
});
