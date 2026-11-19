import {test} from 'node:test';
import assert from 'node:assert/strict';
import {attentionCounts, freshnessFacts, graphFacts, orderByAttention, freshnessFindings, findingsAttention, listItems, outgoingAttention, initialFilters,
  neighborhoodLayout, linkAttention, graphViewState, graphViewTransition} from '../presentation.mjs';

const edge = {source: 'D1', target: 'R1', kind: 'addresses', pin: 2, reviewable: true};
// Per-source summaries are observed through listItems, as the list renders them,
// and source retention through the list attention filter.
const listed = (edges, region, attention = false) => {
  const graph = {nodes: [{id: 'D1'}, {id: 'R1'}, {id: 'D2'}].map(node => ({...node, title: node.id,
    entity: 'E', type: 'requirements', lifecycle: 'active'})), edges};
  return listItems(outgoingAttention(graph, region), '', {...initialFilters(), attention});
};
// One edge's classification, as the app reads it: an item of the source's
// outgoing-attention summary (each item carries the edge and its classification).
const classify = (value, region) => {
  const graph = {nodes: [{id: value.source}], edges: [value]};
  const [item] = outgoingAttention(graph, region).attention[value.source].items;
  assert.equal(item.edge, value);
  return item;
};
const regionFor = entries => ({phase: 'idle', stale: false, failure: null,
  good: {observation: {state: 'working'}, result: {dependencies: [], addresses: entries, diagnostics: []}}});

test('pending attention preserves CLI categories', () => {
  const cases = [
    [null, 'no-committed-target', 'attention'],
    [2, 'mismatch', 'attention'],
    [2, 'match', 'other'],
    [2, 'no-committed-target', 'unknown'],
  ];
  for (const [pin, comparison, group] of cases) {
    const displayed = {...edge, pin};
    const entry = {...displayed, status: 'pending', comparison};
    const region = regionFor([entry]);
    const annotation = classify(displayed, region);
    assert.equal(annotation.group, group);
    assert.equal(annotation.entry, entry);
    assert.equal(annotation.entry.status, 'pending');
    const summary = listed([displayed, displayed], region).outgoing.attention.D1;
    assert.equal(summary.attention, Number(group === 'attention'));
    assert.equal(summary.unknown, Number(group === 'unknown'));
    assert.deepEqual(listed([displayed, displayed], region, true).items.map(item => item.id),
      group === 'other' ? [] : ['D1']);
    assert.equal(freshnessFindings(region.good.result).counts[0].count, 1);
  }
});

// One freshness case for each attention category, as rows of one kind from one
// center. Endpoints sort opposite to the expected order, so the endpoint tie
// break cannot produce it.
const center = {id: 'CENTER', type: 'requirements'};
const cases = {
  stale: {pin: 2, status: 'stale', comparison: 'mismatch'},
  mismatch: {pin: 2, status: 'pending', comparison: 'mismatch'},
  noPin: {pin: null, status: 'unassessed', comparison: 'no-committed-target'},
  unknown: {pin: 2, status: 'pending', comparison: 'no-committed-target'},
  match: {pin: 2, status: 'pending', comparison: 'match'},
  fresh: {pin: 2, status: 'fresh', comparison: 'match'},
  notReviewable: {pin: 2, reviewable: false},
};
const caseRow = (name, endpoint, kind = 'depends-on') => {
  const {status, comparison, reviewable = true, pin} = cases[name];
  const row = {source: center.id, target: endpoint, endpoint, direction: 'outgoing', kind, pin, reviewable};
  return {row, entry: reviewable ? {...row, status, comparison} : null};
};
const caseRegion = rows => regionFor(rows.map(item => item.entry).filter(Boolean));

test('links order: stale or mismatch, no pin, unknown, pending match, fresh, not reviewable', () => {
  const order = ['stale', 'mismatch', 'noPin', 'unknown', 'match', 'fresh', 'notReviewable'];
  // Endpoints Z..T: the stale row is first, but its endpoint sorts last.
  const rows = order.map((name, index) => caseRow(name, String.fromCharCode(90 - index)));
  const region = caseRegion(rows);
  const ordered = orderByAttention([...rows].reverse().map(({row}) => ({edge: row})),
    linkAttention({node: center, incoming: [], outgoing: rows.map(({row}) => row)}, region));
  const rankOrder = ordered.map(item => item.edge.endpoint);
  // Stale and pending mismatch share one category; the endpoint orders them.
  assert.deepEqual(rankOrder.slice(0, 2).sort(), ['Y', 'Z']);
  assert.deepEqual(rankOrder.slice(2), ['X', 'W', 'V', 'U', 'T']);
});

test('pending match, fresh, and not-reviewable rows bundle; no-pin, mismatch, and unknown rows stay individual', () => {
  const selected = graphViewTransition(graphViewState(), {type: 'select', id: center.id});
  for (const name of Object.keys(cases)) {
    const rows = Array.from({length: 7}, (_, index) => caseRow(name, `N${index}`));
    const outgoing = rows.map(item => item.row);
    const view = neighborhoodLayout(linkAttention({node: center, incoming: [], outgoing}, caseRegion(rows)),
      null, initialFilters().type, selected);
    const bundles = view.outgoing.nodes.filter(node => node.type === 'bundle');
    if (['match', 'fresh', 'notReviewable'].includes(name)) {
      assert.equal(bundles.length, 1, name);
      assert.equal(bundles[0].count, 7, name);
    } else {
      assert.equal(bundles.length, 0, name);
      assert.equal(view.outgoing.nodes.length, 7, name);
    }
  }
});

test('exact matching, pins, and ambiguity never invent clear status', () => {
  const entry = {...edge, status: 'fresh', comparison: 'match'};
  for (const entries of [[], [{...entry, source: 'D2'}], [{...entry, kind: 'depends-on'}],
    [{...entry, target: 'R2'}], [entry, entry], [{...entry, pin: 1}]]) {
    assert.equal(classify(edge, regionFor(entries)).group, 'unknown');
  }
  assert.match(classify(edge, regionFor([entry])).message, /not approval/);
  assert.equal(classify(edge, regionFor([entry])).status, 'fresh');
  assert.equal(classify(edge, regionFor([entry, entry])).status, 'unavailable');
  const notReviewable = classify({...edge, reviewable: false}, null);
  assert.equal(notReviewable.group, 'other');
  // Every edge has the same result shape; a non-reviewable edge retains nothing.
  assert.equal(notReviewable.status, 'not-reviewable');
  assert.equal(notReviewable.retained, null);
});

test('attention count text names the counted links only when a subject is given', () => {
  const summary = {attention: 2, unknown: 1};
  assert.equal(attentionCounts(summary), '2 need attention; 1 unknown');
  assert.equal(attentionCounts(summary, 'outgoing links'),
    '2 outgoing links need attention; 1 unknown');
});

test('unavailable reads retain attributed old facts but supply only unknown current counts', () => {
  const region = regionFor([{...edge, status: 'stale', comparison: 'mismatch'}]);
  for (const change of [{stale: true}, {failure: {code: 'read-error'}},
    {phase: 'waiting'}, {phase: 'loading'}]) {
    const unavailable = {...region, ...change};
    const annotation = classify(edge, unavailable);
    assert.equal(annotation.group, 'unknown');
    assert.equal(annotation.retained.group, 'attention');
    assert.equal(annotation.retained.stale, true);
    assert.equal(annotation.observation, region.good.observation);
    const summary = listed([edge], unavailable).outgoing.attention.D1;
    assert.deepEqual([summary.attention, summary.unknown], [0, 1]);
  }
  assert.equal(classify(edge, null).group, 'unknown');
  assert.equal(classify(edge, region).group, 'attention');
});

test('source retention uses outgoing edges only and includes unknown sources', () => {
  const view = listed([edge, {...edge, source: 'D2'}],
    regionFor([{...edge, status: 'fresh', comparison: 'match'}]), true);
  assert.deepEqual(view.items.map(item => item.id), ['D2']);
  assert.equal(view.hidden.attention, 2);
});


test('findings totals belong only to status-all and count ambiguous edges once', () => {
  const pending = {...edge, status: 'pending', comparison: 'mismatch'};
  const region = regionFor([pending, {...pending, target: 'R2', pin: null},
    {...pending, target: 'R3', comparison: 'match'}, pending]);
  const input = findingsAttention(region);
  assert.equal(input.observation, region.good.observation);
  // The duplicated R1 entry is one ambiguous (unknown) edge, not two.
  assert.deepEqual(input.groups.map(({group, items}) => [group, items.map(item => item.edge.target)]),
    [['attention', ['R2']], ['unknown', ['R1']]]);
  assert.match(input.message, /1 need attention; 1 unknown/);
  assert.equal(input.retainedGroups, null);
});

test('findings unavailable counts never imply zero attention, even for an empty retained read', () => {
  for (const region of [regionFor([]), regionFor([{...edge, status: 'stale'}])]) {
    for (const change of [{stale: true}, {failure: {code: 'read-error'}},
      {phase: 'waiting'}, {phase: 'loading'}]) {
      const input = findingsAttention({...region, ...change});
      assert.equal(input.groups, null);
      assert.match(input.message, /current attention counts unavailable/);
      assert.match(input.message, /Retained stale counts/);
      assert.equal(input.retainedGroups[0].items.length, region.good.result.addresses.length);
    }
    assert.notEqual(findingsAttention(region).groups, null);
  }
  assert.equal(findingsAttention(null).groups, null);
  assert.equal(findingsAttention(null).retainedGroups, null);
  assert.match(findingsAttention(null).message, /current attention counts unavailable/);
  assert.match(findingsAttention(regionFor([])).message, /0 need attention; 0 unknown/);
});

test('drawer groups separate attention and unknown while preserving exact freshness facts', () => {
  const entries = [
    {...edge, source: 'no-pin', pin: null, status: 'pending'},
    {...edge, source: 'mismatch', status: 'pending', comparison: 'mismatch'},
    {...edge, source: 'match', status: 'pending', comparison: 'match'},
    {...edge, source: 'unknown', status: 'pending', comparison: 'no-committed-target'},
    {...edge, source: 'fresh', status: 'fresh'},
  ];
  const region = regionFor(entries);
  const before = structuredClone(region);
  const input = findingsAttention(region);
  assert.deepEqual(input.groups.map(({group, items}) => [group, items.map(item => item.edge.source)]),
    [['attention', ['mismatch', 'no-pin']], ['unknown', ['unknown']]]);
  for (const {items} of input.groups) for (const item of items) {
    assert.equal(item.entry, entries.find(entry => entry.source === item.edge.source));
    assert.equal(item.observation, region.good.observation);
    assert.equal(item.entry.status, 'pending');
  }
  assert.equal(input.retainedGroups, null);
  assert.deepEqual(region, before);
  assert.deepEqual(freshnessFindings(region.good.result).counts.map(item => item.count), [4, 0, 0, 1]);
});

test('drawer groups distinguish unavailable, retained, ambiguous, and valid empty results', () => {
  const entry = {...edge, status: 'stale'};
  const region = regionFor([entry, entry]);
  const input = findingsAttention(region);
  assert.equal(input.groups[0].items.length, 0);
  assert.equal(input.groups[1].items.length, 1);
  assert.equal(input.groups[1].items[0].entry, null);
  assert.match(input.groups[1].items[0].message, /Ambiguous/);
  for (const change of [{stale: true}, {failure: {code: 'read-error'}},
    {phase: 'waiting'}, {phase: 'loading'}]) {
    const unavailable = findingsAttention({...region, ...change});
    assert.equal(unavailable.groups, null);
    const facts = groups => groups.map(({group, items}) => [group, items.map(item =>
      [item.edge, item.group, item.message, item.entry, item.observation])]);
    assert.deepEqual(facts(unavailable.retainedGroups), facts(input.groups));
    assert.ok(unavailable.retainedGroups.every(({items}) => items.every(item => item.stale)));
    assert.match(unavailable.message, /current attention counts unavailable/);
    assert.equal(unavailable.observation, region.good.observation);
  }
  assert.deepEqual(findingsAttention(region).groups, input.groups);
  assert.equal(findingsAttention(null).groups, null);
  assert.equal(findingsAttention(null).retainedGroups, null);
  assert.deepEqual(findingsAttention(regionFor([])).groups,
    [{group: 'attention', items: []}, {group: 'unknown', items: []}]);
});

test('links-pane order: attention rank, then kind, then endpoint; other item fields are kept', () => {
  const link = (endpoint, kind, reviewable = true) => ({source: endpoint, target: 'R1', endpoint,
    kind, pin: 2, reviewable});
  const stale = link('D9', 'depends-on');
  const region = regionFor([]);
  region.good.result.dependencies = [{...stale, status: 'stale'}];
  const rows = [link('Z', 'refines', false), link('B', 'refines', false), link('A', 'addresses', false),
    link('M', 'addresses'), stale].map((value, index) => ({row: index, edge: value}));
  const ordered = orderByAttention(rows,
    linkAttention({node: {id: 'R1'}, incoming: rows.map(item => item.edge), outgoing: []}, region));
  assert.deepEqual(ordered.map(item => item.edge.endpoint), ['D9', 'M', 'A', 'B', 'Z']);
  assert.deepEqual(ordered.map(item => item.attention.group), ['attention', 'unknown', 'other', 'other', 'other']);
  assert.deepEqual(ordered.map(item => item.row), [4, 3, 2, 1, 0]);
});

test('freshness disclosure states the count status, not a missing read, for a non-reviewable edge', () => {
  const plain = {...edge, kind: 'refines', reviewable: false};
  assert.equal(freshnessFacts(classify(plain, regionFor([])))['CLI status'], 'not-reviewable');
  assert.equal(freshnessFacts(classify(plain, null))['CLI status'], 'not-reviewable');
  assert.equal(freshnessFacts(classify(edge, regionFor([{...edge, status: 'fresh'}])))['CLI status'],
    'fresh');
  assert.equal(freshnessFacts(classify(edge, regionFor([])))['CLI status'], 'unavailable');
});

test('annotation disclosures refer to the read, not copy its diagnostics', () => {
  const region = regionFor([{...edge, status: 'fresh'}]);
  region.good.observation = {state: 'working', head: 'abc', loadedAt: 'read-time', scope: 'complete',
    diagnostics: [{message: 'long diagnostic'}], diagnosticCoverage: 'Diagnostics cover the complete graph read.'};
  const reference = {state: 'working', head: 'abc', loadedAt: 'read-time'};
  assert.deepEqual(freshnessFacts(classify(edge, region)).observation, reference);
  assert.equal(freshnessFacts(classify(edge, null)).observation, null);
  assert.deepEqual(graphFacts({title: 'T', type: 'requirements', observation: region.good.observation,
    cause: ''}), {title: 'T', type: 'requirements', observation: reference, cause: null});
});

test('links order rejects a link that is not in the classified detail input', () => {
  const edge = {source: 'R1', target: 'A', endpoint: 'A', kind: 'refines', pin: null, reviewable: false};
  const links = linkAttention({node: {id: 'R1'}, incoming: [], outgoing: [edge]}, null);
  assert.throws(() => orderByAttention([{edge: {...edge}}], links), /not in the classified detail input/);
});
