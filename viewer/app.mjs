import {exactStatusEntry} from './basis.mjs';
import {ReadDriver} from './driver.mjs';
import {basisMessage, evidenceAgreement, evidenceDetails, basisSelection, listItems, modelSummary, detail, retainedHistory, historicalText, structuralFindings, freshnessFindings, findingsAttention, graphViewState, graphViewTransition, neighborhoodLayout, topLevelCards, modelMap} from './presentation.mjs';
import {emptyRegion, regionDisplay} from './regions.mjs';
import {preserveRenderInteraction, renderModelMap, renderTopLevelCards, renderNeighborhoodLayout, renderFindingsAttention, renderEvidenceComparison, renderEvidenceAgreement, renderEvidenceFacts, renderEvidenceEndpoint, renderBasis, renderHistory, renderHistoricalText, renderDetailFreshness, renderFreshnessFindings, renderStructuralFindings, renderMembership, renderRelationshipTitles, renderRelationshipAttention, renderSummary, renderFilters, renderList, renderRegionObservation, renderDetail} from './render.mjs';

const byId = id => document.getElementById(id);
const driver = new ReadDriver();
let selected = null;
let graphState = graphViewState();
let evidence = null;
let openingLocation = null;
let shownBasis = null;
let basisChoice = null;
const comparison = renderEvidenceComparison(byId('evidence-comparison'));
const history = [];
const allTypes = ['requirements', 'decisions', 'qualities'];
const filters = {entity: '', type: [...allTypes], lifecycle: '', attention: false};
const categories = {structural: '', freshness: ''};
let shownGraph = null;
let shownListFreshness = null;
let shownDetail = null;
let shownHistory = null;
let shownHistoricalText = null;
const region = name => driver.state.regions[name] || emptyRegion();
const context = () => ({selected, evidence, state: byId('state').value});

// Each render boundary owns its inputs and its local interaction state.
const shownInputs = new WeakMap();
function update(container, inputs, render) {
  const previous = shownInputs.get(container);
  if (previous && inputs.every((value, index) => value === previous[index])) return;
  shownInputs.set(container, inputs);
  preserveRenderInteraction(container, render);
}

// Tabs change visibility only; each stream keeps its category and observation.
const findingTabs = ['attention', 'structural', 'freshness'];
function selectFindingTab(name) {
  for (const item of findingTabs) {
    const active = item === name;
    byId(`${item}-tab`).setAttribute('aria-selected', String(active));
    byId(`${item}-tab`).tabIndex = active ? 0 : -1;
    byId(`${item}-panel`).hidden = !active;
  }
}
for (const [index, name] of findingTabs.entries()) {
  byId(`${name}-tab`).addEventListener('click', () => selectFindingTab(name));
  byId(`${name}-tab`).addEventListener('keydown', event => {
    const target = {ArrowRight: (index + 1) % 3, ArrowLeft: (index + 2) % 3,
      Home: 0, End: 2}[event.key];
    if (target === undefined) return;
    event.preventDefault();
    selectFindingTab(findingTabs[target]);
    byId(`${findingTabs[target]}-tab`).focus();
  });
}

function showObservation(container, value) {
  update(container, [value], () => renderRegionObservation(container, regionDisplay(value)));
}

function showList() {
  const graph = region('graph').good?.result;
  for (const control of byId('filter-type').querySelectorAll('input')) {
    control.checked = filters.type.includes(control.value);
  }
  byId('filter-attention').checked = filters.attention;
  if (!graph) return;
  const input = listItems(graph, byId('search').value, filters, region('freshness'));
  renderFilters(byId('filters'), byId('filter-counts'), input, byId('search').value);
  update(byId('list'), [graph, byId('search').value, ...Object.values(filters), region('freshness')],
    () => renderList(byId('list'), input, select));
  showMembership();
  showNeighborhood();
}

function showNeighborhood() {
  const node = region('detail-node').good;
  graphState = graphViewTransition(graphState, {type: 'select', id: selected});
  graphState = graphViewTransition(graphState, {type: 'observations',
    graph: region('graph').good, node});
  const overview = graphState.mode !== 'neighborhood';
  byId('graph-mode').value = graphState.mode;
  byId('neighborhood').hidden = overview;
  byId('top-level').hidden = graphState.mode !== 'top-level';
  byId('model-map').hidden = graphState.mode !== 'model-map';
  byId('overview-observation').hidden = !overview;
  if (overview) {
    const graph = region('graph');
    showObservation(byId('overview-observation'), graph);
    if (graphState.mode === 'model-map') {
      update(byId('model-map'), [graph, region('freshness'), selected,
        byId('search').value, ...Object.values(filters)], () => {
        if (!graph.good) {
          byId('model-map').textContent = 'Model map unavailable: no graph result.';
          return;
        }
        renderModelMap(byId('model-map'), modelMap(graph.good.result,
          listItems(graph.good.result, byId('search').value, filters, region('freshness')),
          selected, region('freshness')), select);
      });
    }
    if (graphState.mode === 'top-level') update(byId('top-level'), [graph, region('freshness'), byId('search').value,
      ...Object.values(filters)], () => {
      if (!graph.good) {
        byId('top-level').textContent = 'Top-level requirements unavailable: no graph result.';
        return;
      }
      renderTopLevelCards(byId('top-level'), topLevelCards(graph.good.result,
        listItems(graph.good.result, byId('search').value, filters, region('freshness')),
        region('freshness')), id => {
        graphState = graphViewTransition(graphState, {type: 'select', id, origin: 'top-level'});
        select(id);
        showNeighborhood();
        byId('neighborhood').focus();
      });
    });
  }
  update(byId('neighborhood'), [node, region('graph'), region('freshness'),
    filters.type, graphState.expanded], () => {
    if (!node) return byId('neighborhood').replaceChildren();
    renderNeighborhoodLayout(byId('neighborhood'), neighborhoodLayout(
      detail(node.result, node.observation.loadedAt), region('graph'),
      region('freshness'), filters.type, graphState), select, (direction, kind) => {
      graphState = graphViewTransition(graphState, {type: 'expand', direction, kind});
      showNeighborhood();
    });
  });
}

function showMembership() {
  const graph = region('graph').good?.result;
  renderMembership(byId('relationships'), graph,
    graph ? listItems(graph, byId('search').value, filters, region('freshness')) : {items: []});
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
  byId('evidence-heading').focus();
}

function showEvidence() {
  byId('evidence').hidden = evidence === null;
  byId('detail').hidden = evidence !== null;
  if (!evidence) return;
  byId('evidence-heading').textContent = `Link evidence: ${evidence.source} — ${evidence.kind} — ${evidence.target}`;
  const parts = {
    status: {observation: byId('evidence-status-observation'), content: byId('evidence-status-content')},
    source: {observation: byId('evidence-source-observation'), content: byId('evidence-source-content')},
    target: comparison.current, basis: comparison.basis,
  };
  for (const [name, part] of Object.entries(parts)) {
    showObservation(part.observation, region(`evidence-${name}`));
  }
  // Agreement uses only completed current reads. Retained content stays under
  // its own regional stale observation and is never a current comparison input.
  const current = name => {
    const value = region(`evidence-${name}`);
    return value.phase === 'idle' && !value.failure && !value.stale ? value.good : null;
  };
  const status = current('status'), source = current('source'), target = current('target');
  const agreement = evidenceAgreement(evidence, status?.result, source?.result, target?.result);
  update(byId('evidence-agreement'), [evidence, status, source, target], () =>
    renderEvidenceAgreement(byId('evidence-agreement'), agreement,
      {status: status?.observation, source: source?.observation, target: target?.observation}));
  const retainedStatus = region('evidence-status').good?.result;
  const entry = exactStatusEntry(evidence, retainedStatus);
  const input = evidenceDetails(evidence, entry, region('evidence-source').good?.result,
    region('evidence-target').good?.result);
  update(parts.status.content, [evidence, retainedStatus], () => renderEvidenceFacts(parts.status.content, input));
  update(parts.source.content, [evidence, region('evidence-source').good], () =>
    renderEvidenceEndpoint(parts.source.content, input.source, 'source', input.sourceNote));
  update(parts.target.content, [evidence, region('evidence-target').good], () =>
    renderEvidenceEndpoint(parts.target.content, input.target, 'target'));
  const basis = region('evidence-basis');
  byId('evidence-basis-message').textContent = basisMessage(basis, status, agreement.entry);
  if (basis.good !== shownBasis) {
    basisChoice = basis.good ? basisSelection(basis.good.result, shownBasis?.result,
      basisChoice?.chosenCommits) : null;
    shownBasis = basis.good;
    showBasis();
  }
}

function showBasis() {
  update(comparison.basis.content, [shownBasis, basisChoice], () => renderBasis(comparison.basis.content, shownBasis?.result, basisChoice, commits => {
    basisChoice = basisSelection(shownBasis.result, shownBasis.result, commits);
    showBasis();
  }));
}

function show() {
  showEvidence();
  for (const name of ['graph', 'detail-node', 'detail-status', 'structural', 'freshness', 'history', 'historical-text']) {
    showObservation(byId(`${name}-observation`), region(name));
  }
  const structural = region('structural');
  update(byId('structural-content'), [structural.good, structural.failure, categories.structural], () => renderStructuralFindings(byId('structural-content'),
    structural.good ? structuralFindings(structural.good.result, categories.structural) : null, select,
    {failed: Boolean(structural.failure),
      changeCategory: value => { categories.structural = value; show(); }}));
  const freshness = region('freshness');
  byId('findings-attention-summary').textContent = findingsAttention(freshness).message;
  update(byId('findings-attention-content'), [freshness], () =>
    renderFindingsAttention(byId('findings-attention-content'), findingsAttention(freshness), select));
  update(byId('freshness-content'), [freshness.good, freshness.failure, categories.freshness], () => renderFreshnessFindings(byId('freshness-content'),
    freshness.good ? freshnessFindings(freshness.good.result, categories.freshness) : null, select,
    {failed: Boolean(freshness.failure), inspect,
      changeCategory: value => { categories.freshness = value; show(); }}));
  const graph = region('graph').good;
  if (graph !== shownGraph || freshness !== shownListFreshness) {
    showList();
    shownListFreshness = freshness;
  }
  if (graph !== shownGraph) {
    shownGraph = graph;
    if (graph) renderSummary(byId('model-summary'), modelSummary(graph.result), (name, value) => {
      filters[name] = name === 'type' ? [value] : value;
      showList();
    });
  }
  const node = region('detail-node').good;
  if (node !== shownDetail) {
    shownDetail = node;
    if (node) {
      renderDetail(byId('detail'), detail(node.result, node.observation.loadedAt), select,
        {includeObservation: false, inspect,
          linksContainer: byId('relationships'), graphContainer: null});
    } else {
      for (const id of ['detail', 'relationships', 'neighborhood']) byId(id).replaceChildren();
    }
    showMembership();
  }
  showNeighborhood();
  renderRelationshipTitles(byId('relationships'), region('graph'));
  renderRelationshipAttention(byId('relationships'), freshness);
  const detailStatus = region('detail-status');
  update(byId('detail-freshness-content'), [node, detailStatus.good, detailStatus.failure], () => renderDetailFreshness(byId('detail-freshness-content'),
    node ? detail(node.result, node.observation.loadedAt) : null,
    detailStatus.good?.result, select, {failed: Boolean(detailStatus.failure),
      nodeState: node?.observation.state, statusState: detailStatus.good?.observation.state}));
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

function setGraphWidth(wide) {
  document.querySelector('.explorer').classList.toggle('graph-wide', wide);
  for (const side of ['list', 'links']) {
    byId(`${side}-pane`).hidden = wide;
    byId(`restore-${side}`).hidden = !wide;
  }
  byId('widen-graph').setAttribute('aria-pressed', String(wide));
}
byId('widen-graph').addEventListener('click', () => {
  setGraphWidth(byId('widen-graph').getAttribute('aria-pressed') !== 'true');
});
for (const side of ['list', 'links']) {
  byId(`restore-${side}`).addEventListener('click', () => {
    setGraphWidth(false);
    byId('widen-graph').focus();
  });
}

byId('graph-mode').addEventListener('change', event => {
  graphState = graphViewTransition(graphState, {type: 'mode', mode: event.target.value});
  showNeighborhood();
});

for (const name of ['entity', 'lifecycle']) {
  byId(`filter-${name}`).addEventListener('change', event => {
    filters[name] = event.target.value;
    showList();
  });
}
byId('filter-type').addEventListener('change', () => {
  filters.type = [...byId('filter-type').querySelectorAll('input:checked')].map(control => control.value);
  showList();
});
byId('filter-attention').addEventListener('change', event => {
  filters.attention = event.target.checked;
  showList();
});
byId('clear-filters').addEventListener('click', () => {
  Object.assign(filters, {entity: '', type: [...allTypes], lifecycle: '', attention: false});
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
  for (const container of [byId('evidence-status-content'), byId('evidence-source-content'), byId('evidence-agreement'), comparison.basis.content, comparison.current.content]) shownInputs.delete(container);
  driver.change('close');
  const control = [...document.querySelectorAll('[data-inspect-location]')].find(item =>
    item.dataset.inspectLocation === location && item.dataset.edgeKey === key);
  const destination = control || byId(location === 'detail' ? 'relationships' : 'freshness-content');
  if (destination.closest('.links-pane')) setGraphWidth(false);
  const panel = destination.closest('[role="tabpanel"]');
  if (panel) selectFindingTab(panel.id.replace('-panel', ''));
  // A native disclosure may have closed while evidence was open.
  for (let parent = destination.parentElement; parent; parent = parent.parentElement) {
    if (parent.tagName === 'DETAILS') parent.open = true;
  }
  destination.focus();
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
