import {ReadDriver} from './driver.mjs';
import {evidenceAgreement, evidenceDetails, basisSelection, listItems, modelSummary, detail, retainedHistory, historicalText, structuralFindings, freshnessFindings} from './presentation.mjs';
import {emptyRegion, regionDisplay} from './regions.mjs';
import {renderEvidenceComparison, renderEvidenceAgreement, renderEvidenceFacts, renderEvidenceEndpoint, renderBasis, renderHistory, renderHistoricalText, renderDetailFreshness, renderFreshnessFindings, renderStructuralFindings, renderMembership, renderSummary, renderFilters, renderList, renderRegionObservation, renderDetail} from './render.mjs';

const byId = id => document.getElementById(id);
const driver = new ReadDriver();
let selected = null;
let evidence = null;
let openingLocation = null;
let shownBasis = null;
let basisChoice = null;
const comparison = renderEvidenceComparison(byId('evidence-comparison'));
const history = [];
const filters = {entity: '', type: '', lifecycle: ''};
const categories = {structural: '', freshness: ''};
let shownGraph = null;
let shownDetail = null;
let shownHistory = null;
let shownHistoricalText = null;
const region = name => driver.state.regions[name] || emptyRegion();
const context = () => ({selected, evidence, state: byId('state').value});

function showList() {
  const graph = region('graph').good?.result;
  if (!graph) return;
  const input = listItems(graph, byId('search').value, filters);
  renderFilters(byId('filters'), byId('filter-counts'), input, byId('search').value);
  renderList(byId('list'), input, select);
  showMembership();
}

function showMembership() {
  const graph = region('graph').good?.result;
  renderMembership(byId('detail'), graph,
    graph ? listItems(graph, byId('search').value, filters) : {items: []});
}

function inspect(edge, location) {
  const previousEvidence = evidence;
  evidence = edge;
  openingLocation = location;
  if (JSON.stringify(previousEvidence) !== JSON.stringify(edge)) {
    shownBasis = null;
    basisChoice = null;
    comparison.basis.content.replaceChildren();
  }
  driver.change('inspect', {...context(), previousEvidence});
}

function showEvidence() {
  byId('evidence').hidden = evidence === null;
  if (!evidence) return;
  byId('evidence-heading').textContent = `Link evidence: ${evidence.source} — ${evidence.kind} — ${evidence.target}`;
  const parts = {
    status: {observation: byId('evidence-status-observation'), content: byId('evidence-status-content')},
    source: {observation: byId('evidence-source-observation'), content: byId('evidence-source-content')},
    target: comparison.current, basis: comparison.basis,
  };
  for (const [name, part] of Object.entries(parts)) {
    renderRegionObservation(part.observation, regionDisplay(region(`evidence-${name}`)));
  }
  // Agreement uses only completed current reads. Retained content stays under
  // its own regional stale observation and is never a current comparison input.
  const current = name => {
    const value = region(`evidence-${name}`);
    return value.phase === 'idle' && !value.failure && !value.stale ? value.good : null;
  };
  const status = current('status'), source = current('source'), target = current('target');
  const agreement = evidenceAgreement(evidence, status?.result, source?.result, target?.result);
  renderEvidenceAgreement(byId('evidence-agreement'), agreement,
    {status: status?.observation, source: source?.observation, target: target?.observation});
  const retainedStatus = region('evidence-status').good?.result;
  const entry = evidenceAgreement(evidence, retainedStatus, null, null).entry;
  const input = evidenceDetails(evidence, entry, region('evidence-source').good?.result,
    region('evidence-target').good?.result);
  renderEvidenceFacts(parts.status.content, input);
  renderEvidenceEndpoint(parts.source.content, input.source, 'source', input.sourceNote);
  renderEvidenceEndpoint(parts.target.content, input.target, 'target');
  const basis = region('evidence-basis');
  byId('evidence-basis-message').textContent = basis.good && basis.phase === 'idle' && !basis.failure && basis.stale
    ? agreement.entry?.pin === null
      ? 'Basis not read again: the status entry has no pin.'
      : 'Basis not read again: no single status entry for this edge.'
    : basis.failure ? 'Basis unavailable'
    : status && !agreement.entry ? 'Basis unavailable: no single status entry for this edge.'
      : agreement.entry?.pin === null ? 'No pin. There is no retained basis to compare.'
        : !status && basis.phase === 'idle' ? 'Basis unavailable: no single status entry for this edge.' : '';
  if (basis.good !== shownBasis) {
    basisChoice = basis.good ? basisSelection(basis.good.result, shownBasis?.result,
      basisChoice?.chosenCommits) : null;
    shownBasis = basis.good;
    showBasis();
  }
}

function showBasis() {
  renderBasis(comparison.basis.content, shownBasis?.result, basisChoice, commits => {
    basisChoice = basisSelection(shownBasis.result, shownBasis.result, commits);
    showBasis();
  });
}

function show() {
  showEvidence();
  for (const name of ['graph', 'detail-node', 'detail-status', 'structural', 'freshness', 'history', 'historical-text']) {
    renderRegionObservation(byId(`${name}-observation`), regionDisplay(region(name)));
  }
  const structural = region('structural');
  renderStructuralFindings(byId('structural-content'),
    structural.good ? structuralFindings(structural.good.result, categories.structural) : null, select,
    {failed: Boolean(structural.failure),
      changeCategory: value => { categories.structural = value; show(); }});
  const freshness = region('freshness');
  renderFreshnessFindings(byId('freshness-content'),
    freshness.good ? freshnessFindings(freshness.good.result, categories.freshness) : null, select,
    {failed: Boolean(freshness.failure), inspect,
      changeCategory: value => { categories.freshness = value; show(); }});
  const graph = region('graph').good;
  if (graph !== shownGraph) {
    shownGraph = graph;
    showList();
    if (graph) renderSummary(byId('model-summary'), modelSummary(graph.result), (name, value) => {
      filters[name] = value;
      showList();
    });
  }
  const node = region('detail-node').good;
  if (node !== shownDetail) {
    shownDetail = node;
    if (node) {
      renderDetail(byId('detail'), detail(node.result, node.observation.loadedAt), select,
        {includeObservation: false, inspect});
    } else byId('detail').replaceChildren();
    showMembership();
  }
  const detailStatus = region('detail-status');
  renderDetailFreshness(byId('detail-freshness-content'),
    node ? detail(node.result, node.observation.loadedAt) : null,
    detailStatus.good?.result, select, {failed: Boolean(detailStatus.failure)});
  byId('retained-history').hidden = selected === null;
  const retained = region('history').good;
  if (retained !== shownHistory) {
    shownHistory = retained;
    renderHistory(byId('history-content'), retained ? retainedHistory(retained.result) : null,
      revision => driver.change('revision', {...context(), revision}));
  }
  const historical = region('historical-text').good;
  if (historical !== shownHistoricalText) {
    shownHistoricalText = historical;
    renderHistoricalText(byId('historical-text-content'),
      historical ? historicalText(historical.result) : null);
  }
  const absent = graph && selected !== null && !graph.result.nodes.some(node => node.id === selected);
  byId('detail-status').textContent = selected === null ? 'Select a proposition.'
    : absent ? `${selected}: Not in loaded list.` : selected;
  byId('back').disabled = history.length === 0;
}

function select(id) {
  const previousSelected = selected;
  if (selected !== null && selected !== id) history.push(selected);
  selected = id;
  return driver.change('select', {...context(), previousSelected});
}

for (const name of Object.keys(filters)) {
  byId(`filter-${name}`).addEventListener('change', event => {
    filters[name] = event.target.value;
    showList();
  });
}
byId('clear-filters').addEventListener('click', () => {
  for (const name of Object.keys(filters)) filters[name] = '';
  byId('search').value = '';
  showList();
});
byId('search').addEventListener('input', showList);
byId('clear-search').addEventListener('click', () => {
  byId('search').value = '';
  showList();
  byId('search').focus();
});
byId('back').addEventListener('click', () => {
  if (!history.length) return;
  const previousSelected = selected;
  selected = history.pop();
  driver.change('select', {...context(), previousSelected});
});
byId('close-evidence').addEventListener('click', () => {
  const key = JSON.stringify(evidence);
  const location = openingLocation;
  evidence = null;
  shownBasis = null;
  basisChoice = null;
  for (const id of ['evidence-status-content', 'evidence-source-content', 'evidence-agreement']) byId(id).replaceChildren();
  comparison.basis.content.replaceChildren();
  comparison.current.content.replaceChildren();
  driver.change('close');
  const control = [...document.querySelectorAll('[data-inspect-location]')].find(item =>
    item.dataset.inspectLocation === location && item.dataset.edgeKey === key);
  (control || byId(location === 'detail' ? 'detail' : 'freshness-content')).focus();
});
for (const role of ['source', 'target']) {
  byId(`evidence-select-${role}`).addEventListener('click', () => select(evidence[role]));
}
byId('load-history').addEventListener('click', () => {
  if (selected !== null) driver.change('history', context());
});
byId('refresh').addEventListener('click', () => driver.change('refresh', context()));
byId('state').addEventListener('change', () => driver.change('state', context()));
driver.addEventListener('change', show);
driver.change('open');
