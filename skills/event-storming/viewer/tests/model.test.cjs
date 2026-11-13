'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const M = require('../model.js');
const sample = require('../sample.js');
const copy = () => structuredClone(sample);

test('sample validates without changing data; JSON round trip preserves the model', () => {
  const model = copy();
  const result = M.admitValue(model);
  assert.equal(result.ok, true);
  assert.deepEqual(model, sample);
  assert.deepEqual(result.board, sample);
});

test('every supported note type is accepted', () => {
  for (const type of Object.keys(M.types)) {
    const model = copy();
    model.notes[0].type = type;
    assert.equal(M.admitValue(model).ok, true, type);
  }
});

test('rejects missing, malformed, oversized, and dangling model fields', () => {
  const cases = [
    [m => { m.version = 2; }, /version/],
    [m => { delete m.session; }, /session/],
    [m => { m.session.title = ' '; }, /title/],
    [m => { m.session.review = 2; }, /review/],
    [m => { m.session.behavior = 'mixed'; }, /behavior/],
    [m => { m.session.format = 'unknown'; }, /format/],
    [m => { m.columns = []; }, /columns/],
    [m => { m.lanes = null; }, /lanes/],
    [m => { m.columns.push(m.columns[0]); }, /duplicate/],
    [m => { m.notes[0] = null; }, /object/],
    [m => { m.notes[0].id = 'not an id'; }, /id/],
    [m => { m.notes[0].title = 'a'.repeat(4001); }, /4,000/],
    [m => { m.notes[0].type = 'constructor'; }, /type/],
    [m => { m.notes[0].status = 'validated'; }, /status/],
    [m => { m.notes[0].owner = {}; }, /owner/],
    [m => { m.notes[0].column = 'absent'; }, /column/],
    [m => { m.notes[0].lane = 'absent'; }, /lane/],
    [m => { m.notes.push(m.notes[0]); }, /duplicate/],
    [m => { m.links = {}; }, /links/],
    [m => { m.links[0].from = 'absent'; }, /unknown note/],
    [m => { m.links[0].to = m.links[0].from; }, /different occurrences/],
    [m => { m.links[0].label = ''; }, /label/],
    [m => { m.links[0].condition = []; }, /condition/],
    [m => { m.notes = Array(301).fill(m.notes[0]); }, /300/],
    [m => { m.links = Array(601).fill(m.links[0]); }, /600/],
    [m => { m.columns = Array(31).fill(m.columns[0]); }, /30/],
    [m => { m.lanes = Array(13).fill(m.lanes[0]); }, /12/]
  ];
  for (const [mutate, error] of cases) {
    const model = copy();
    mutate(model);
    assert.match(M.admitValue(model).error, error);
  }
  for (const bad of [null, [], 1, '']) assert.match(M.admitValue(bad).error, /object/);
});

test('empty board and optional descriptive fields are valid', () => {
  const model = copy();
  model.notes = [];
  model.links = [];
  assert.equal(M.admitValue(model).ok, true);
  const minimal = copy();
  minimal.notes.forEach(note => ['description', 'evidence', 'owner'].forEach(key => { delete note[key]; }));
  assert.equal(M.admitValue(minimal).ok, true);
});

test('text is data, including markup and prototype-like valid IDs', () => {
  const model = copy();
  model.notes[0].title = '<img src=x onerror=alert(1)>';
  model.notes[0].id = '__proto__'.slice(2);
  model.links.forEach(link => { if (link.from === 'A1') link.from = model.notes[0].id; });
  const result = M.admitValue(model);
  assert.equal(result.ok, true);
  assert.equal(result.index.notes.get('proto__').title, model.notes[0].title);
});

test('search is case-insensitive, trims queries, searches evidence and combines with type', () => {
  const {board, index} = M.admitValue(sample);
  const visible = (query, type = '') => M.projection(board, index,
    M.transition(M.initialView(), {type: 'filter', filters: {query, type}})).visible;
  assert.equal(visible(' PROVIDER TERMS ', 'hotspot').has('H2'), true);
  assert.equal(visible('provider terms', 'event').has('H2'), false);
  assert.equal(visible('Payment specialist').has('H2'), true);
  assert.equal(visible('unknown').has('H2'), true);
  assert.equal(visible('hot spot').has('H2'), true);
  assert.equal(visible('not present').size, 0);
  assert.equal(visible('').size, sample.notes.length);
});

test('relationships use explicit links in either direction, not board placement', () => {
  const {board, index} = M.admitValue(sample);
  const view = M.initialView();
  const r = M.relationships(index, view, 'E4');
  assert.deepEqual([...r.outgoing, ...r.incoming].map(e => e.link.id), ['L8', 'L10', 'L16']);
  assert.deepEqual(r.incoming.map(e => e.direction), ['incoming', 'incoming', 'incoming']);
  const none = M.relationships(index, view, 'missing');
  assert.deepEqual([none.outgoing, none.incoming, none.branches], [[], [], false]);
});

test('admission stages parse, validation, copy, freeze and index without touching input', () => {
  const input = copy();
  input.extra = {kept: true};
  const result = M.admitValue(input);
  assert.equal(result.ok, true);
  assert.notEqual(result.board, input);
  assert.deepEqual(result.board, input);
  assert.equal(Object.isFrozen(result.board.notes[0]), true);
  assert.equal(Object.isFrozen(input), false);
  assert.throws(() => { result.board.notes[0].title = 'changed'; }, TypeError);
  assert.deepEqual(JSON.parse(JSON.stringify(result.board)), input, 'custom fields round trip');
  assert.equal(result.index.notes.get('E4').title, sample.notes.find(n => n.id === 'E4').title);
  assert.deepEqual(result.index.outgoing.get('E4'), []);
  assert.deepEqual(result.index.incoming.get('E4').map(l => l.id), ['L8', 'L10', 'L16']);
});

test('admission reports failures as values', () => {
  assert.deepEqual(M.admit('{not json'), {ok: false, error: M.admit('{not json').error});
  assert.match(M.admit('{}').error, /version/);
  assert.match(M.admit('{}', M.maxBytes + 1).error, /2 MiB/);
});

test('view transitions are pure and maintain back/forward history', () => {
  const v0 = M.initialView();
  const v1 = M.transition(v0, {type: 'select', id: 'E1'});
  const v2 = M.transition(v1, {type: 'select', id: 'E2'});
  assert.equal(v0.selected, null);
  assert.equal(M.transition(v2, {type: 'select', id: 'E2'}), v2);
  const b = M.transition(v2, {type: 'back'});
  assert.equal(b.selected, 'E1');
  assert.equal(M.transition(b, {type: 'forward'}).selected, 'E2');
  assert.deepEqual(M.transition(b, {type: 'select', id: 'E3'}).forward, []);
  assert.equal(M.transition(v0, {type: 'back'}), v0);
  assert.throws(() => M.transition(v0, {type: 'nope'}), /Unknown/);
});

test('filter and viewport resets are independent; selection survives filtering', () => {
  const {board, index} = M.admitValue(sample);
  let v = M.transition(M.initialView(), {type: 'select', id: 'E2'});
  v = M.transition(v, {type: 'filter', filters: {query: 'provider terms'}});
  v = M.transition(v, {type: 'zoom', zoom: 0.7});
  assert.deepEqual([...M.projection(board, index, v).visible], ['H2']);
  assert.equal(M.projection(board, index, v).selectedOutsideFilters, true);
  const cleared = M.transition(v, {type: 'clear-filters'});
  assert.equal(cleared.zoom, 0.7);
  assert.equal(cleared.selected, 'E2');
  assert.equal(M.projection(board, index, cleared).visible.size, sample.notes.length);
  const reset = M.transition(v, {type: 'reset-viewport'});
  assert.equal(reset.zoom, 1);
  assert.equal(reset.filters.query, 'provider terms');
});

test('partial filter updates merge; all-links toggles independently of selection', () => {
  let v = M.transition(M.initialView(), {type: 'filter', filters: {query: 'refund'}});
  v = M.transition(v, {type: 'filter', filters: {type: 'event'}});
  assert.deepEqual(v.filters, {query: 'refund', type: 'event', status: ''});
  v = M.transition(v, {type: 'all-links', value: true});
  assert.equal(v.allLinks, true);
  assert.equal(v.selected, null);
  assert.throws(() => M.transition(v, {type: 'bogus'}), /Unknown view action/);
});

test('version-1 custom fields at every level survive admission, export and re-admission', () => {
  const input = copy();
  input.custom = {top: [1, {deep: 'x'}]};
  input.session.facilitatorNote = 'kept';
  input.columns[0].extra = 'col';
  input.lanes[0].extra = {lane: true};
  input.notes[0].tags = ['a', 'b'];
  input.links[0].weight = 0.5;
  const first = M.admitValue(input);
  const text = M.serialize(first.board);
  assert.equal(text.endsWith('\n'), true);
  assert.deepEqual(JSON.parse(text), input);
  const second = M.admit(text);
  assert.equal(second.ok, true);
  assert.equal(M.serialize(second.board), text, 'export is stable across re-admission');
});

test('results are in column, lane, then file order and respect all filters', () => {
  const input = copy();
  input.notes = [...input.notes].reverse();
  const {board, index} = M.admitValue(input);
  const results = view => M.projection(board, index, view).results.map(id => index.notes.get(id));
  const col = new Map(board.columns.map((c, i) => [c.id, i]));
  const lane = new Map(board.lanes.map((l, i) => [l.id, i]));
  const file = new Map(board.notes.map((n, i) => [n.id, i]));
  const ordered = results(M.initialView());
  assert.equal(ordered.length, board.notes.length);
  for (let i = 1; i < ordered.length; i++) {
    const [a, b] = [ordered[i - 1], ordered[i]];
    const d = col.get(a.column) - col.get(b.column) || lane.get(a.lane) - lane.get(b.lane) ||
      file.get(a.id) - file.get(b.id);
    assert.ok(d < 0, `${a.id} before ${b.id}`);
  }
  const status = board.notes[0].status;
  const v = M.transition(M.initialView(), {type: 'filter', filters: {status}});
  const hits = results(v);
  assert.ok(hits.length > 0);
  assert.ok(hits.every(n => n.status === status));
  assert.deepEqual(hits, ordered.filter(n => n.status === status), 'filtering keeps reading order');
  assert.equal(hits.length, board.notes.filter(n => n.status === status).length);
});

test('filter chips describe active filters and can be cleared one at a time', () => {
  const {board, index} = M.admitValue(sample);
  const chips = view => M.projection(board, index, view).chips;
  let v = M.initialView();
  assert.deepEqual(chips(v), []);
  v = M.transition(v, {type: 'filter', filters: {query: '  terms ', type: 'event', status: 'inferred'}});
  assert.deepEqual(chips(v).map(c => c.key), ['query', 'type', 'status']);
  assert.equal(chips(v)[0].label, 'Text: “terms”');
  v = M.transition(v, {type: 'clear-filter', key: 'type'});
  assert.deepEqual(chips(v).map(c => c.key), ['query', 'status']);
  v = M.transition(v, {type: 'clear-filters'});
  assert.deepEqual(chips(v), []);
});

test('zero results keep the selection and report it as outside filters', () => {
  const {board, index} = M.admitValue(sample);
  let v = M.transition(M.initialView(), {type: 'select', id: board.notes[0].id});
  v = M.transition(v, {type: 'filter', filters: {query: 'zzz-no-such-text'}});
  assert.equal(M.projection(board, index, v).results.length, 0);
  assert.equal(v.selected, board.notes[0].id);
  assert.equal(M.projection(board, index, v).selectedOutsideFilters, true);
});

test('relationships expose direction, condition, branch alternatives, and filtered-out endpoints', () => {
  const {board, index} = M.admitValue(sample);
  let v = M.transition(M.initialView(), {type: 'filter', filters: {query: 'declin'}});
  const r = M.relationships(index, v, 'E2');
  assert.equal(r.branches, true);
  const toE3 = r.outgoing.find(e => e.link.id === 'L7');
  assert.equal(toE3.direction, 'outgoing');
  assert.equal(toE3.other.id, 'E3');
  assert.equal(toE3.link.condition, 'Provider authorizes payment');
  assert.ok(toE3.alternatives.some(a => a.link.id === 'L8' && a.target.id === 'E4'));
  assert.equal(toE3.otherOutsideFilters, !M.projection(board, index, v).visible.has('E3'));
  const fromC2 = r.incoming.find(e => e.link.id === 'L6');
  assert.equal(fromC2.direction, 'incoming');
  assert.equal(fromC2.other.id, 'C2');
  const single = M.relationships(index, M.initialView(), 'A1');
  assert.ok(single.outgoing.every(e => e.otherOutsideFilters === false));
  assert.equal(M.relationships(index, v, 'R1').branches, false);
});

test('zoom is bounded; viewport reset keeps filters and selection; filter reset keeps viewport', () => {
  let v = M.initialView();
  const zoomTo = zoom => M.transition(v, {type: 'zoom', zoom}).zoom;
  const [lo, hi] = [zoomTo(0), zoomTo(99)];
  assert.ok(lo > 0 && lo < 1 && hi > 1 && Number.isFinite(hi), 'bounds bracket the default zoom');
  assert.equal(zoomTo(-5), lo, 'small requests clamp to a fixed lower bound');
  assert.equal(zoomTo(1e6), hi, 'large requests clamp to a fixed upper bound');
  assert.equal(zoomTo(0.7), 0.7, 'in-range requests are unchanged');
  assert.equal(M.transition(v, {type: 'zoom', zoom: 'x'}), v);
  v = M.transition(M.transition(M.transition(v, {type: 'select', id: 'E2'}),
    {type: 'filter', filters: {query: 'pay'}}), {type: 'zoom', zoom: 0.7});
  const vp = M.transition(v, {type: 'reset-viewport'});
  assert.equal(vp.zoom, 1);
  assert.equal(vp.selected, 'E2');
  assert.equal(vp.filters.query, 'pay');
  const f = M.transition(v, {type: 'clear-filters'});
  assert.equal(f.zoom, 0.7);
  assert.equal(f.selected, 'E2');
  assert.deepEqual(f.back, v.back);
});

test('fitZoom fits the board in the viewport without enlarging, within bounds', () => {
  assert.equal(M.fitZoom({width: 1000, height: 500}, {width: 500, height: 500}), 0.5);
  assert.equal(M.fitZoom({width: 100, height: 100}, {width: 500, height: 500}), 1);
  assert.equal(M.fitZoom({width: 100000, height: 10}, {width: 100, height: 100}),
    M.transition(M.initialView(), {type: 'zoom', zoom: 0}).zoom, 'clamped to the view zoom lower bound');
  assert.equal(M.fitZoom({width: 0, height: 0}, {width: 100, height: 100}), 1);
});

test('rescroll keeps the viewport centre on the same board coordinate across zoom', () => {
  const size = {width: 2000, height: 1000}, viewport = {width: 400, height: 200};
  const scroll = {left: 600, top: 300};             // centre (800, 400) at zoom 1
  const at2 = M.rescroll(scroll, viewport, size, 1, 2);
  assert.deepEqual(at2, {left: 1400, top: 700});     // centre (1600, 800) = 2×
  assert.deepEqual(M.rescroll(at2, viewport, size, 2, 1), scroll);
  assert.deepEqual(M.rescroll({left: 0, top: 0}, viewport, size, 1, 0.1), {left: 0, top: 0});
});

test('stepResult moves through ordered results with clamping and Home/End', () => {
  const ids = ['A', 'B', 'C'];
  assert.equal(M.stepResult(ids, 'A', 'ArrowDown'), 'B');
  assert.equal(M.stepResult(ids, 'C', 'ArrowDown'), 'C');
  assert.equal(M.stepResult(ids, 'A', 'ArrowUp'), 'A');
  assert.equal(M.stepResult(ids, 'B', 'Home'), 'A');
  assert.equal(M.stepResult(ids, 'A', 'End'), 'C');
  assert.equal(M.stepResult(ids, 'Z', 'ArrowDown'), 'A');
  assert.equal(M.stepResult(ids, undefined, 'ArrowUp'), 'C');
  assert.equal(M.stepResult(ids, 'B', 'x'), 'B');
  assert.equal(M.stepResult([], 'B', 'ArrowDown'), undefined);
});

test('stepNote moves spatially between visible board notes', () => {
  const {board, index} = M.admitValue(sample);
  const ids = M.projection(board, index, M.initialView()).results;
  const step = (cur, key, only = ids) => M.stepNote(index, only, cur, key);
  assert.equal(step('A1', 'ArrowDown'), 'R1', 'stack neighbour in same cell');
  assert.equal(step('R1', 'ArrowDown'), 'C1', 'top of next lane in column');
  assert.equal(step('C1', 'ArrowUp'), 'R1', 'bottom of previous lane in column');
  assert.equal(step('E1', 'ArrowDown'), 'E1', 'clamps at column bottom');
  assert.equal(step('A1', 'ArrowRight'), 'P1', 'nearest lane when same lane empty');
  assert.equal(step('E1', 'ArrowRight'), 'C2', 'same lane, nearest slot');
  assert.equal(step('P1', 'ArrowLeft'), 'C1');
  assert.equal(step('E5', 'ArrowRight'), 'E5', 'clamps at last column');
  assert.equal(step('A1', 'ArrowRight', ids.filter(id => id !== 'P1')), 'C2', 'skips filtered notes');
  assert.equal(step('A1', 'x'), 'A1');
  assert.equal(step(undefined, 'ArrowRight'), 'A1', 'no selection → first in reading order');
  assert.equal(step(undefined, 'ArrowUp'), ids.at(-1), 'no selection, backwards → last in reading order');
  assert.equal(step('A1', 'ArrowDown', []), undefined);
});

test('boardSummary separates source review from board information', () => {
  const s = M.boardSummary(sample);
  assert.equal(s.title, sample.session.title);
  assert.equal(s.sourceReview, sample.session.review);
  assert.equal(s.tags, `${sample.session.format} / ${sample.session.behavior} behavior`);
  assert.deepEqual(s.counts, {notes: sample.notes.length, links: sample.links.length,
    lanes: sample.lanes.length, columns: sample.columns.length});
});

test('projection keeps board, results list and inspector consistent across view states', () => {
  const {board, index} = M.admitValue(copy());
  const before = M.serialize(board);
  const views = [M.initialView()];
  let v = M.initialView();
  for (const action of [{type: 'select', id: 'E4'}, {type: 'filter', filters: {type: 'event'}},
    {type: 'all-links', value: true}, {type: 'filter', filters: {query: 'zzz-no-match'}},
    {type: 'clear-filters'}, {type: 'back'}, {type: 'select', id: 'missing'}]) {
    v = M.transition(v, action);
    views.push(v);
  }
  for (const view of views) {
    const p = M.projection(board, index, view);
    assert.deepEqual([...p.results].sort(), [...p.visible].sort(), 'results = visible notes (order tested separately)');
    assert.equal(p.count.matching, p.visible.size);
    assert.equal(p.count.total, board.notes.length);
    assert.equal(p.selected, index.notes.has(view.selected) ? view.selected : null);
    assert.equal(p.selectedOutsideFilters, Boolean(p.selected) && !p.results.includes(p.selected));
    for (const id of p.links) {
      const link = index.links.get(id);
      assert.ok(p.visible.has(link.from) && p.visible.has(link.to), 'links only between visible notes');
      if (!view.allLinks) assert.ok([link.from, link.to].includes(p.selected));
    }
  }
  assert.equal(M.serialize(board), before, 'projection never mutates the board');
});

test('projection with no selection and links off shows no links', () => {
  const {board, index} = M.admitValue(copy());
  assert.deepEqual(M.projection(board, index, M.initialView()).links, []);
});

test('inViewport reports overlap of a scaled board rect with the visible region', () => {
  const vp = {width: 400, height: 300}, rect = {x: 100, y: 100, width: 200, height: 100};
  assert.equal(M.inViewport(rect, {left: 0, top: 0}, vp, 1), true);
  assert.equal(M.inViewport(rect, {left: 300, top: 0}, vp, 1), false, 'edge-touching is outside');
  assert.equal(M.inViewport(rect, {left: 301, top: 0}, vp, 0.5), false);
  assert.equal(M.inViewport(rect, {left: 0, top: 0}, vp, 2), true);
  assert.equal(M.inViewport(rect, {left: 0, top: 600}, vp, 2), false);
});

/* AC4: approval-like custom fields are opaque source data — preserved, frozen, never interpreted. */
const approvalLike = () => {
  const input = copy();
  input.approval = {status: 'approved', by: 'someone', at: '2026-01-01'};
  input.session.approved = true;
  input.session.reviewStatus = 'accepted';
  input.notes[0].approvalStatus = 'rejected';
  return input;
};

test('approval-like custom fields round trip unchanged and are not interpreted', () => {
  const input = approvalLike();
  const admitted = M.admitValue(input);
  assert.deepEqual(JSON.parse(M.serialize(admitted.board)), input);
  const summary = M.boardSummary(admitted.board);
  assert.equal(summary.sourceReview, input.session.review, 'only known session.review is surfaced');
  assert.ok(!JSON.stringify(summary).includes('approved'), 'summary does not project approval-like fields');
});

test('accepted board values and source metadata are immutable', () => {
  const {board} = M.admitValue(approvalLike());
  assert.throws(() => { board.approval.status = 'withdrawn'; }, TypeError);
  assert.throws(() => { board.session.review = 'Approved'; }, TypeError);
  assert.throws(() => { board.notes[0].title = 'x'; }, TypeError);
  assert.throws(() => { board.notes.push({}); }, TypeError);
});
