'use strict';
/* Deterministic representative boards for model tests and manual browser checks
   (open any *.json via "Open board"). Run: node tests/fixtures/generate.cjs */
const fs = require('node:fs');
const path = require('node:path');
const sample = require('../../sample.js');

const session = (title, extra = {}) => ({...structuredClone(sample.session), title, ...extra});
const base = (title, columns, lanes) => ({version: 1, session: session(title),
  columns: columns.map((label, i) => ({id: `c${i + 1}`, label})),
  lanes: lanes.map((label, i) => ({id: `l${i + 1}`, label})), notes: [], links: []});

function empty() { return base('Empty board', ['Only column'], ['Only lane']); }

function longText() {
  const b = base('Long text '.repeat(40).trim(), ['A column label that keeps going '.repeat(8).trim()],
    ['A lane label that keeps going '.repeat(8).trim()]);
  const long = 'Unbroken' + 'x'.repeat(3992);
  const words = 'word '.repeat(799) + 'last';
  b.notes.push({id: 'N1', type: 'event', title: words.slice(0, 4000), lane: 'l1', column: 'c1',
    status: 'observed', description: long, owner: words.slice(0, 4000), evidence: long});
  b.notes.push({id: 'N2', type: 'command', title: 'Short', lane: 'l1', column: 'c1', status: 'reported'});
  b.links.push({id: 'L1', from: 'N2', to: 'N1', label: long, condition: words.slice(0, 4000)});
  return b;
}

function branching() {
  const b = base('Branching outcomes', ['Decide', 'Outcome'], ['Main', 'Alt A', 'Alt B']);
  b.notes.push({id: 'D', type: 'policy', title: 'Route payment', lane: 'l1', column: 'c1', status: 'proposed'});
  ['Approved', 'Declined', 'Timed out'].forEach((t, i) =>
    b.notes.push({id: `O${i + 1}`, type: 'event', title: t, lane: `l${i + 1}`, column: 'c2', status: 'inferred'}));
  ['approved', 'declined', 'no response in 30s'].forEach((c, i) =>
    b.links.push({id: `L${i + 1}`, from: 'D', to: `O${i + 1}`, label: 'leads to', condition: c}));
  return b;
}

function repeated() {
  const b = base('Repeated occurrences', ['First', 'Retry', 'Again'], ['Main']);
  ['c1', 'c2', 'c3'].forEach((column, i) =>
    b.notes.push({id: `E${i + 1}`, type: 'event', title: 'Payment requested', lane: 'l1', column, status: 'reported'}));
  b.links.push({id: 'L1', from: 'E1', to: 'E2', label: 'retried as'},
    {id: 'L2', from: 'E2', to: 'E3', label: 'retried as'}, {id: 'L3', from: 'E3', to: 'E1', label: 'loops to'});
  return b;
}

/* At the validator's limits: 30 columns, 12 lanes, 300 notes, 600 links. */
function dense() {
  const b = base('Dense board at limits', Array.from({length: 30}, (_, i) => `Step ${i + 1}`),
    Array.from({length: 12}, (_, i) => `Lane ${i + 1}`));
  const types = ['event', 'command', 'actor', 'policy', 'information', 'external', 'aggregate', 'hotspot'];
  const statuses = ['observed', 'reported', 'inferred', 'proposed', 'unknown'];
  for (let i = 0; i < 300; i++)
    b.notes.push({id: `N${i}`, type: types[i % 8], title: `Note ${i}`, lane: `l${(i % 12) + 1}`,
      column: `c${(Math.floor(i / 10) % 30) + 1}`, status: statuses[i % 5]});
  for (let i = 0; i < 600; i++) {
    const from = i % 300, to = (from + 1 + Math.floor(i / 300) * 7) % 300;
    b.links.push({id: `L${i}`, from: `N${from}`, to: `N${to}`, label: 'next'});
  }
  return b;
}

function unsafe() {
  const b = base('<script>alert("title")</script>', ['<b>col</b>'], ['<i onmouseover=alert(1)>lane</i>']);
  b.session.review = '"><img src=x onerror=alert(1)>';
  b.notes.push({id: 'proto__', type: 'event', title: '<img src=x onerror=alert(1)>', lane: 'l1', column: 'c1',
    status: 'observed', description: 'javascript:alert(1)', evidence: '{{constructor.constructor("alert(1)")()}}'});
  b.notes.push({id: 'constructor', type: 'hotspot', title: '&lt;entity&gt; & \u202Ertl', lane: 'l1', column: 'c1', status: 'unknown'});
  b.links.push({id: 'hasOwnProperty', from: 'proto__', to: 'constructor', label: '<a href="javascript:alert(1)">x</a>'});
  return b;
}

/* Each malformed fixture names the error it must produce. */
function malformed() {
  const ok = branching();
  const variant = f => { const b = structuredClone(ok); f(b); return b; };
  return {
    'malformed-version': variant(b => { b.version = 2; }),
    'malformed-dangling-link': variant(b => { b.links[0].to = 'missing'; }),
    'malformed-duplicate-id': variant(b => { b.notes[1].id = b.notes[0].id; }),
    'malformed-self-link': variant(b => { b.links[0].to = b.links[0].from; }),
    'malformed-type': variant(b => { b.notes[0].type = '__proto__'; })
  };
}

const valid = {empty, 'long-text': longText, branching, repeated, dense, unsafe};
const fixtures = () => ({...Object.fromEntries(Object.entries(valid).map(([k, f]) => [k, f()])), ...malformed()});
const text = board => JSON.stringify(board, null, 2) + '\n';

module.exports = {fixtures, text, validNames: Object.keys(valid)};

if (require.main === module)
  for (const [name, board] of Object.entries(fixtures()))
    fs.writeFileSync(path.join(__dirname, `${name}.json`), text(board));
