"""Real Chromium fetches through the production HTTP and CLI boundaries."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading

from scripts.systura_viewer_http import ViewerHandler, ViewerServer
from scripts.systura_viewer_process import ReadAdapter
from tests.systura_fixtures import RepoFixture, tree_state


class BrowserObservationTests(RepoFixture):
    def test_regional_observation_dom(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('model', {'R1': {'revision': 10**99 + 7},
                                   'R2': {'links': [('Depends on', 'R1@' + str(10**99 + 7), 'R1')]},
                                   'R3': {'links': [('Depends on', 'R4', 'R4')]}, 'R4': {}})
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        page = b'''<!doctype html><div id="part"></div><pre id="result">NOT RUN</pre>
<script type="module">
import {readGraph, readStatus, readNode, readValidate, readAllStatus, readHistory, readResolve} from '/reads.mjs';
import {renderEvidenceFacts, renderEvidenceEndpoint, renderEvidenceAgreement, renderDetailFreshness, renderFreshnessFindings, renderStructuralFindings, renderRegionObservation, renderList, renderDetail, renderMembership} from '/render.mjs';
import {evidenceDetails, evidenceAgreement, observation, freshnessFindings, structuralFindings, listItems, detail} from '/presentation.mjs';
import {emptyRegion, prepareRegion, startRegion, finishRegion, failRegion,
  regionDisplay, skipRegion} from '/regions.mjs';
const assert = (value, message) => { if (!value) throw Error(message); };
const part = document.querySelector('#part');
const show = region => renderRegionObservation(part, regionDisplay(region));
const text = () => part.textContent;
const frame = () => part.querySelector('[data-state]')?.dataset.state;
try {
  {
  const edge = {source: 'R2', kind: 'depends-on', target: 'R1'};
  const status = await readStatus('R2', 'working');
  const source = await readNode('R2', 'head');
  const target = await readNode('R1', 'head');
  const provenance = {status: observation(status, 'status time'),
    source: observation(source, 'source time'), target: observation(target, 'target time')};
  const agreement = evidenceAgreement(edge, status, source, target);
  const details = evidenceDetails(edge, agreement.entry, source, target);
  assert(details.question === 'Is the source valid and applicable under this target revision?',
    'CLI edge kind selects the informational review question');
  assert(details.facts.entry.kind === 'depends-on', 'working facts retain canonical kind');
  renderEvidenceFacts(part, details);
  assert(text().includes(details.question) && text().includes(details.judgmentNote),
    'review question is information, not a control');
  assert(part.querySelector('[data-role="finding"]').dataset.intent === 'detail',
    'edge facts use nested finding semantics');
  assert(text().includes('working status read') && text().includes(agreement.entry.target_revision),
    'status facts retain exact revision and attribution');
  assert(!part.querySelector('button'), 'no judgment controls');
  renderEvidenceEndpoint(part, details.source, 'source', details.sourceNote);
  assert(part.querySelector('pre').textContent === source.content
    && text().includes(details.sourceNote), 'source is literal with authored-note guidance');
  assert(part.querySelector('[data-role="source-definition"]').dataset.intent === 'detail',
    'source pane semantic override');
  renderEvidenceEndpoint(part, details.target, 'target');
  assert(part.querySelector('pre').textContent === target.content
    && text().includes('Current committed \\u2014 R1@' + target.node.revision)
    && text().includes('Lifecycle (HEAD node read)'), 'target content and identity belong to HEAD');
  assert(!text().includes('pending'), 'HEAD pane does not borrow working pending flags');
  const unavailableDetails = evidenceDetails(edge, null, null, null);
  renderEvidenceFacts(part, unavailableDetails);
  assert(text().includes('pending flags unavailable') && !part.querySelector('dl'),
    'absent status does not invent facts');
  renderEvidenceEndpoint(part, unavailableDetails.target, 'target');
  assert(text().includes('Committed endpoint unavailable.') && !part.querySelector('pre')
    && !part.querySelector('dl'), 'absent HEAD clears committed fields and text');
  renderEvidenceEndpoint(part, null, 'target');
  assert(text() === '', 'removed endpoint clears all content');
  renderEvidenceAgreement(part, agreement, provenance);
  assert(text().includes('Evidence reads agree on revisions and pin.'), 'agreement result');
  assert(text().includes('This does not prove identical text or approval.'), 'no verdict');
  assert(part.querySelectorAll('[data-read]').length === 8, 'four attributed pairs');
  for (const value of part.querySelectorAll('[data-read]')) {
    const read = value.dataset.read;
    assert(value.textContent.includes(provenance[read].repository)
      && value.textContent.includes(provenance[read].head)
      && value.textContent.includes(read + ' time')
      && value.textContent.includes(read === 'status' ? 'working' : 'head'),
      'each value has its own read provenance');
  }
  assert(text().includes(target.node.revision), 'exact large revision');
  renderEvidenceAgreement(part, evidenceAgreement(edge, status, null, target),
    {...provenance, source: null});
  assert(text().includes('Evidence incomplete') && text().includes('Value unavailable')
    && text().includes('Read unavailable') && !text().includes('source time'),
    'unavailable source does not borrow provenance');
  renderEvidenceAgreement(part, evidenceAgreement(edge, null, source, target),
    {...provenance, status: null});
  assert(text().includes('Status read unavailable') && !text().includes('status time'),
    'unavailable status is separate from endpoint values');
  renderEvidenceAgreement(part, null, {});
  assert(text() === '', 'removed agreement clears all values');
  }
  // Check complete disclosures against each real read, not a shared expected mapper.
  const exactRevision = '1' + '0'.repeat(98) + '7';
  const reads = [
    ['graph', 'working', () => readGraph('working')],
    ['graph', 'head', () => readGraph('head')],
    ['validate', 'working', () => readValidate('working')],
    ['status-all', 'head', () => readAllStatus('head')],
    ['status', 'working', () => readStatus('R2', 'working')],
    ['node', 'head', () => readNode('R1', 'head')],
    ['history', 'retained', () => readHistory('R1')],
    ['resolve', 'retained', () => readResolve('R1', exactRevision)],
  ];
  for (const [key, state, read] of reads) {
    const result = await read();
    let current = prepareRegion(emptyRegion(), key, state);
    current = startRegion(current, current.generation);
    current = finishRegion(current, current.generation, result, key + ' load time');
    show(current);
    const disclosure = part.querySelector('details');
    assert(disclosure && !disclosure.open, key + ' has collapsed provenance');
    disclosure.open = true;
    const values = Object.fromEntries([...disclosure.querySelectorAll('dt')]
      .map(term => [term.textContent, term.nextElementSibling.textContent]));
    for (const field of ['repository', 'head', 'scope', 'pending']) {
      const expected = typeof result[field] === 'string'
        ? result[field] : JSON.stringify(result[field]);
      assert(values[field] === expected, key + ' complete ' + field);
    }
    assert(values.loadedAt === key + ' load time', key + ' own load time');
    assert(disclosure.querySelector('pre').textContent
      === JSON.stringify(result.diagnostics, null, 2), key + ' complete diagnostics');
    assert(text().includes('Read state: ' + result.state)
      && disclosure.querySelector('summary').textContent.includes('Read state: ' + result.state), key + ' visible state');
  }
  let region = emptyRegion();
  show(region);
  assert(!frame() && text() === '', 'idle has no block');
  region = prepareRegion(region, 'graph', 'working');
  show(region);
  assert(!frame() && text() === 'Waiting for earlier reads.', 'waiting has no block');
  region = startRegion(region, region.generation);
  show(region);
  assert(frame() === 'loading' && text().includes('Requested state: working'), 'loading');
  const result = await readGraph();
  region = finishRegion(region, region.generation, result, 'first observation');
  show(region);
  assert(frame() === 'ready' && text().includes('Read state: working'), 'ready state');
  assert(text().includes(result.repository) && text().includes(result.head), 'provenance');
  assert(!part.querySelector('details').open, 'metadata can collapse');
  assert(part.querySelector('details > summary').textContent.includes('Read state: working'), 'state stays visible');
  region = prepareRegion(region, 'graph', 'head');
  show(region);
  assert(frame() === 'stale' && text().includes('Waiting for earlier reads.')
    && text().includes('Retained result state: working'), 'waiting retains provenance');
  region = startRegion(region, region.generation);
  show(region);
  assert(frame() === 'loading' && text().includes('Requested state: head')
    && text().includes('Retained result is stale.'), 'loading precedes stale');
  region = failRegion(region, region.generation,
    {code: 'disconnected', message: '<img src=x onerror=alert(1)>'}, 'failure time');
  show(region);
  assert(frame() === 'failed' && text().includes('Reported state: unavailable')
    && text().includes('Retained result state: working'), 'service failure separation');
  assert(!part.querySelector('img') && text().includes('<img'), 'literal error');
  // Obtain a real CLI failure and preserve its reported provenance.
  let failure;
  try { await readNode('missing', 'head'); } catch (error) { failure = error; }
  region = startRegion(prepareRegion(region, 'graph', 'head'), region.generation + 1);
  region = failRegion(region, region.generation, failure, 'second failure');
  show(region);
  assert(frame() === 'failed' && text().includes('Requested state: head')
    && text().includes('Reported state: ' + failure.cliResult.state), 'CLI error provenance');
  region = prepareRegion(region, 'other', 'retained');
  region = skipRegion(region, region.generation);
  show(region);
  assert(!frame() && text() === '', 'skipped read clears earlier display');
  const listed = listItems(result);
  renderList(part, listed, () => {});
  const rows = [...part.querySelectorAll('[data-role="proposition"]')];
  assert(rows.length === result.nodes.length, 'one representation per proposition');
  for (const [index, row] of rows.entries()) {
    const item = result.nodes[index];
    assert(row.dataset.intent === 'list-item' && row.dataset.priority === 'low', 'list defaults');
    assert(row.textContent.includes(item.id) && row.textContent.includes(item.revision)
      && row.textContent.includes(item.lifecycle)
      && row.textContent.includes(JSON.stringify(item.pending)), 'identity fields');
    assert(!row.hasAttribute('data-state'), 'entities do not claim read frames');
  }
  const original = rows[0].textContent;
  renderList(part, {...listed, items: [{...listed.items[0], stale: true}]}, () => {});
  assert(part.querySelector('li').dataset.priority === 'medium'
    && part.querySelector('li').textContent === original, 'emphasis preserves meaning');
  renderList(part, {...listed, items: [{...listed.items[0], intent: 'unsupported'}]}, () => {});
  const fallback = part.querySelector('li');
  assert(fallback.dataset.fallback === 'true' && fallback.dataset.intent === 'list-item'
    && fallback.textContent.includes('Unsupported representation: unsupported for proposition; list item shown.')
    && fallback.querySelector('button'), 'visible fallback keeps navigation');
  const selected = detail(await readNode('R2'), 'detail observation');
  const opened = [];
  renderDetail(part, selected, id => opened.push(id));
  const diagram = part.querySelector('.neighborhood svg');
  assert(diagram && diagram.getAttribute('role') === 'img', 'accessible diagram');
  assert(diagram.querySelectorAll('line').length === 1
    && diagram.querySelectorAll('polygon').length === 1, 'one directed arrow per edge');
  assert(diagram.textContent.includes(selected.outgoing[0].pin)
    && diagram.textContent.includes('depends-on'), 'diagram exact kind and pin');
  assert(diagram.querySelector('[data-role="proposition"]').dataset.intent === 'overview'
    && diagram.textContent.includes(selected.node.id), 'node-owned overview center');
  assert(!diagram.querySelector('button, a, [tabindex]'), 'diagram is non-interactive');
  assert(part.querySelector('.neighborhood p').textContent ===
    '0 incoming and 1 outgoing relationships. Use the relationship lists for navigation.',
    'text alternative points to navigation');
  const centerText = diagram.querySelector('[data-role="proposition"]').textContent;
  const overviewSiblings = [...part.children].filter(node => !node.matches('.neighborhood'))
    .map(node => node.textContent);
  for (const intent of ['overview', 'list-item', 'detail', 'review', 'unsupported']) {
    renderDetail(part, selected, id => opened.push(id), {overviewSemantics: {intent, stale: true}});
    const center = part.querySelector('.neighborhood [data-role="proposition"]');
    assert(center.dataset.intent === (intent === 'unsupported' ? 'list-item' : intent)
      && center.dataset.priority === 'medium' && center.textContent === centerText,
      'overview override preserves all identity labels independently of priority');
    assert(JSON.stringify([...part.children].filter(node => !node.matches('.neighborhood'))
      .map(node => node.textContent)) === JSON.stringify(overviewSiblings),
      'overview override leaves detail, relationships, and provenance unchanged');
    assert(!part.querySelector('.neighborhood svg p'), 'diagnostic is not invalid SVG content');
    if (intent === 'unsupported') {
      const diagnostic = [...part.querySelectorAll('.neighborhood > p')]
        .find(node => node.textContent.includes('Unsupported representation:'));
      assert(center.dataset.fallback === 'true' && diagnostic
        && diagnostic.getBoundingClientRect().height > 0,
        'overview fallback has visible HTML diagnostic');
    } else assert(!center.hasAttribute('data-fallback'), 'supported overview has no fallback');
  }
  renderDetail(part, selected, id => opened.push(id));
  const restoredCenter = part.querySelector('.neighborhood [data-role="proposition"]');
  assert(restoredCenter.dataset.intent === 'overview' && restoredCenter.dataset.priority === 'low'
    && restoredCenter.textContent === centerText && !part.querySelector('[data-fallback]'),
    'normal overview restores defaults without leftover diagnostics');
  const proposition = part.querySelector('[data-role="proposition"]');
  const edge = part.querySelector('[data-role="relationship"]');
  assert(proposition.dataset.intent === 'detail' && proposition.dataset.priority === 'low',
    'detail proposition defaults');
  for (const value of [selected.node.id, selected.node.revision, selected.node.lifecycle,
      JSON.stringify(selected.node.pending), selected.content]) {
    assert(proposition.textContent.includes(value), 'detail identity and literal content');
  }
  assert(edge.dataset.intent === 'detail' && edge.dataset.priority === 'low',
    'relationship default is supplied by detail region');
  for (const value of ['R2', 'R1', selected.outgoing[0].kind, selected.outgoing[0].pin]) {
    assert(edge.textContent.includes(value), 'edge key and exact pin');
  }
  assert(!proposition.hasAttribute('data-state') && !edge.hasAttribute('data-state'),
    'detail entities do not claim read frames');
  edge.querySelector('button').click();
  assert(JSON.stringify(opened) === '["R1"]', 'outgoing navigation');
  renderMembership(part, result, listItems(result, 'R2'));
  assert(edge.textContent.includes('Hidden by current filters'), 'hidden endpoint label');
  renderMembership(part, {nodes: []}, {items: []});
  assert(edge.textContent.includes('Not in loaded graph')
    && !edge.textContent.includes('Hidden by current filters'), 'absent endpoint label');
  renderMembership(part, result, listItems(result));
  assert(!edge.querySelector('[data-list-endpoint]').textContent, 'visible endpoint has no label');
  const meaning = edge.textContent;
  const definition = proposition.textContent;
  renderDetail(part, {...selected, stale: true,
    outgoing: selected.outgoing.map(item => ({...item, status: 'pending'}))},
    id => opened.push(id));
  assert(part.querySelector('[data-role="proposition"]').dataset.priority === 'medium'
    && part.querySelector('[data-role="proposition"]').textContent === definition,
    'detail emphasis keeps definition');
  assert(part.querySelector('[data-role="relationship"]').dataset.priority === 'high'
    && part.querySelector('[data-role="relationship"]').textContent === meaning,
    'relationship emphasis keeps meaning');
  renderDetail(part, {...selected, intent: 'unsupported',
    outgoing: selected.outgoing.map(item => ({...item, intent: 'unsupported'}))},
    id => opened.push(id));
  for (const kind of ['proposition', 'relationship']) {
    const fallback = part.querySelector(`[data-role="${kind}"]`);
    assert(fallback.dataset.intent === 'list-item' && fallback.dataset.fallback === 'true'
      && fallback.textContent.includes(`Unsupported representation: unsupported for ${kind}; list item shown.`),
      'visible detail fallback');
  }
  part.querySelector('[data-role="relationship"] button').click();
  assert(JSON.stringify(opened) === '["R1","R1"]', 'fallback preserves navigation');
  renderDetail(part, detail(await readNode('R1'), 'incoming observation'),
    id => opened.push(id));
  part.querySelector('[data-role="relationship"] button').click();
  assert(opened.at(-1) === 'R2', 'incoming navigation');
  const validation = await readValidate('working');
  const findings = structuralFindings(validation);
  renderStructuralFindings(part, findings, id => opened.push(id));
  assert(text().includes('Showing ' + findings.total + ' of ' + findings.total),
    'structural counts from validate');
  assert(part.querySelectorAll('[data-role="finding"]').length === validation.diagnostics.length,
    'each CLI diagnostic has a finding representation');
  if (!validation.diagnostics.length) assert(text().includes(
    'validate reported no structural diagnostics. This is not approval or satisfaction.'),
    'empty is not approval');
  const diagnostic = validation.diagnostics[0];
  const finding = part.querySelector('[data-role="finding"]');
  assert(finding && finding.dataset.intent === 'list-item'
    && finding.dataset.priority === 'medium' && !finding.hasAttribute('data-state'),
    'incomplete diagnostic semantic hooks');
  for (const value of Object.values(diagnostic)) assert(finding.textContent.includes(String(value)),
    'all supplied diagnostic fields are literal');
  finding.querySelector('button').click();
  assert(opened.at(-1) === diagnostic.source, 'diagnostic source navigation');
  finding.querySelectorAll('button')[1].click();
  assert(opened.at(-1) === diagnostic.target, 'diagnostic target navigation');
  renderStructuralFindings(part, findings, id => opened.push(id), {failed: true});
  assert(text().includes('Structural findings unavailable') && text().includes('Showing'),
    'failure retains good findings separately');
  renderStructuralFindings(part, null, id => opened.push(id), {failed: true});
  assert(text() === 'Structural findings unavailable' && !part.querySelector('article'),
    'initial failure invents no findings or counts');
  const detailStatus = await readStatus('R2', 'working');
  renderDetailFreshness(part, selected, detailStatus, id => opened.push(id));
  assert(text().includes('fresh') && text().includes(detailStatus.dependencies[0].pin),
    'detail displays real status fields');
  assert(!text().includes('Reads disagree'), 'matching pins agree');
  const incomingDetail = detail(await readNode('R1'), 'incoming');
  renderDetailFreshness(part, incomingDetail, null, id => opened.push(id));
  assert(text().includes('Freshness belongs to source R2'), 'incoming source guidance');
  part.querySelector('button').click();
  assert(opened.at(-1) === 'R2', 'incoming source navigation');
  renderDetailFreshness(part, selected, detailStatus, () => {}, {failed: true});
  assert(text().includes('Freshness unavailable') && text().includes('fresh'),
    'failure keeps status content for its separate retained observation');
  renderDetailFreshness(part, selected, null, () => {}, {failed: true});
  assert(text().includes('Freshness unavailable') && !text().includes('No freshness entry'),
    'no successful observation is not a missing entry');
  const status = await readAllStatus('working');
  const freshness = freshnessFindings(status);
  renderFreshnessFindings(part, freshness, id => opened.push(id));
  const freshnessRows = [...part.querySelectorAll('[data-role="finding"]')];
  assert(freshnessRows.length === freshness.total && freshnessRows.length === 2, 'real status entries');
  for (const [index, {item}] of freshness.items.entries()) {
    const row = freshnessRows[index];
    assert(row.dataset.intent === 'list-item' && !row.hasAttribute('data-state'),
      'freshness semantic hooks');
    for (const value of Object.values(item)) assert(row.textContent.includes(
      typeof value === 'string' ? value : JSON.stringify(value)), 'literal status fields');
    row.querySelector('button').click();
    assert(opened.at(-1) === item.source, 'freshness source navigation');
    row.querySelectorAll('button')[1].click();
    assert(opened.at(-1) === item.target, 'freshness target navigation');
  }
  assert(text().includes('It is not approval. Statuses are direct; nothing is propagated.'),
    'bounded meaning of fresh');
  const diagnostics = part.querySelector('[aria-label="Freshness stream diagnostics"]');
  for (const item of status.diagnostics) for (const value of Object.values(item))
    assert(diagnostics.textContent.includes(String(value)), 'stream diagnostics preserved');
  renderFreshnessFindings(part, freshnessFindings(status, 'stale'), () => {});
  assert(text().includes('No items match this filter') && text().includes('hidden: 2'),
    'zero matching category is not an empty stream');
  renderFreshnessFindings(part, freshness, () => {}, {failed: true});
  assert(text().includes('Freshness unavailable') && part.querySelector('article'),
    'failed status keeps good content');
  renderFreshnessFindings(part, null, () => {}, {failed: true});
  assert(text() === 'Freshness unavailable', 'initial failure invents no counts');
  renderFreshnessFindings(part, freshnessFindings(await readStatus('R1', 'working')), () => {});
  assert(text().includes('status reported no relationship freshness entries.')
    && !text().includes('No items match'), 'real empty status');
  // Controls report identity only; the app owns reads and focus restoration.
  const inspected = [];
  const inspect = (key, location) => inspected.push({key, location});
  const expectedKey = {source: 'R2', kind: 'depends-on', target: 'R1'};
  for (const id of ['R2', 'R1']) {
    renderDetail(part, detail(await readNode(id), 'inspect observation'),
      value => opened.push(value), {inspect});
    const control = part.querySelector('[data-inspect-location="detail"]');
    assert(control.textContent === 'Inspect evidence' && control.type === 'button',
      'labeled non-submit detail control');
    assert(control.dataset.edgeKey === JSON.stringify(expectedKey),
      'incoming and outgoing controls keep source-to-target identity');
    const beforeNavigation = opened.length;
    control.click();
    assert(opened.length === beforeNavigation, 'Inspect does not navigate');
    assert(JSON.stringify(inspected.at(-1)) === JSON.stringify({key: expectedKey,
      location: 'detail'}), 'detail reports exact key and location');
  }
  renderFreshnessFindings(part, freshness, () => {}, {inspect});
  for (const [index, {item}] of freshness.items.entries()) {
    const control = part.querySelectorAll('[data-inspect-location="freshness"]')[index];
    control.click();
    assert(JSON.stringify(inspected.at(-1)) === JSON.stringify({key: {
      source: item.source, kind: item.kind, target: item.target}, location: 'freshness'}),
      'freshness control excludes status and pin from identity');
  }
  // Presentation overrides remain separate from the literal CLI finding fields.
  for (const [render, input] of [[renderStructuralFindings, findings],
      [renderFreshnessFindings, freshness]]) {
    render(part, input, id => opened.push(id), {inspect});
    const baselineRows = [...part.querySelectorAll('[data-role="finding"]')];
    const literalFields = baselineRows.map(row => row.querySelector('dl').textContent);
    const siblings = baselineRows.slice(1).map(row => row.outerHTML);
    const original = JSON.stringify(input);
    for (const intent of ['list-item', 'detail', 'unsupported']) {
      for (const priority of ['high', 'medium', 'low']) {
        render(part, input, id => opened.push(id), {inspect,
          semantics: [{intent, severity: null, status: null,
            failed: priority === 'high', stale: priority === 'medium'}]});
        const rows = [...part.querySelectorAll('[data-role="finding"]')];
        const first = rows[0];
        assert(first.dataset.intent === (intent === 'unsupported' ? 'list-item' : intent)
          && first.dataset.priority === priority && !first.hasAttribute('data-state'),
          'finding intent and independent priority');
        assert(first.hasAttribute('data-fallback') === (intent === 'unsupported'),
          'finding local fallback hook');
        if (intent === 'unsupported') assert(first.textContent.includes(
          'Unsupported representation: unsupported for finding; list item shown.'),
          'finding visible fallback');
        assert(JSON.stringify(rows.map(row => row.querySelector('dl').textContent))
          === JSON.stringify(literalFields), 'overrides cannot alter literal CLI fields');
        assert(JSON.stringify(rows.slice(1).map(row => row.outerHTML))
          === JSON.stringify(siblings), 'finding override stays local');
        first.querySelector('button').click();
        assert(opened.at(-1) === input.items[0].item.source, 'override preserves source navigation');
        first.querySelectorAll('button')[1].click();
        assert(opened.at(-1) === input.items[0].item.target, 'override preserves target navigation');
        const control = first.querySelector('[data-inspect-location]');
        if (control) {
          control.click();
          const item = input.items[0].item;
          assert(JSON.stringify(inspected.at(-1)) === JSON.stringify({key: {
            source: item.source, kind: item.kind, target: item.target}, location: 'freshness'}),
            'override preserves evidence identity');
        }
      }
    }
    render(part, input, () => {}, {inspect});
    assert(!part.querySelector('[data-fallback]')
      && part.querySelector('[data-role="finding"]').dataset.intent === 'list-item',
      'normal finding render restores defaults');
    assert(JSON.stringify(input) === original, 'finding inputs unchanged');
  }
  renderFreshnessFindings(part, freshnessFindings(status, 'stale'), () => {}, {inspect});
  assert(!part.querySelector('[data-edge-key]'), 'filtered-out entries have no focus target');
  // Explicit display inputs cover kind eligibility without replacing read responses.
  for (const kind of ['addresses', 'refines']) {
    renderDetail(part, {...selected, outgoing: selected.outgoing.map(edge => ({...edge, kind}))},
      () => {}, {inspect});
    const control = part.querySelector('[data-edge-key]');
    assert(Boolean(control) === (kind === 'addresses'), 'only reviewable kinds have Inspect');
    if (control) {
      control.click();
      assert(inspected.at(-1).key.kind === kind, 'Addresses identity is unchanged');
    }
  }
  renderDetail(part, selected, () => {});
  assert(!part.querySelector('[data-edge-key]'), 'unconnected renderer has no inert Inspect');
  document.querySelector('#result').textContent = 'PASS: browser observations';
} catch (error) { document.querySelector('#result').textContent = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: document.querySelector('#result').textContent});
</script>'''

        class TestPageHandler(ViewerHandler):
            def do_POST(self):
                if self.path == '/test-result':
                    outcomes.append(self.rfile.read(int(self.headers['Content-Length'])).decode())
                    self.send_bytes(200, b'ok', 'text/plain')
                    completed.set()
                else:
                    super().do_POST()

            def do_GET(self):
                if self.path == '/test-page':
                    self.send_bytes(200, page, 'text/html; charset=utf-8')
                else:
                    super().do_GET()

        adapter = ReadAdapter(self.repo.root)
        self.addCleanup(adapter.close)
        with ViewerServer(adapter) as server:
            server.RequestHandlerClass = TestPageHandler
            thread = threading.Thread(target=server.serve_forever)
            thread.start()
            try:
                with tempfile.TemporaryDirectory() as profile:
                    process = subprocess.Popen([
                        browser, '--headless', '--no-first-run',
                        '--disable-background-networking', f'--user-data-dir={profile}',
                        f'http://127.0.0.1:{server.server_port}/test-page',
                    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    try:
                        self.assertTrue(completed.wait(20), 'BfreshnessRowser did not report a result')
                        self.assertEqual(['PASS: browser observations'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
