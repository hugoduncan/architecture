import {edgeKey, exactStatusEntry, sameEdge} from './basis.mjs';
import {ReadDriver} from './driver.mjs';
import {basisMessage, evidenceAgreement, evidenceDetails, basisSelection, listItems, outgoingAttention, topLevelScopes, modelMapLayout, modelSummary, detail, retainedHistory, historicalText, structuralFindings, freshnessFindings, findingsAttention, regionAvailability, graphViewState, graphViewTransition, linkAttention, neighborhoodLayout, topLevelCards, modelMap, initialFilters, graphModes, nodeTypes} from './presentation.mjs';
import {emptyRegion, regionDisplay} from './regions.mjs';
import {preserveRenderInteraction, renderModelMap, renderTopLevelCards, renderNeighborhoodLayout, renderFindingsAttention, renderEvidenceComparison, renderEvidenceAgreement, renderEvidenceFacts, renderEvidenceEndpoint, renderBasis, renderHistory, renderHistoricalText, renderDetailFreshness, renderFreshnessFindings, renderStructuralFindings, renderMembership, renderRelationshipTitles, renderRelationshipAttention, renderSummary, renderFilters, renderList, renderRegionObservation, renderDetail} from './render.mjs';

const byId = id => document.getElementById(id);
// The mode and type controls must offer exactly the lists that the app uses.
function checkControls(id, selector, values) {
  const offered = [...byId(id).querySelectorAll(selector)].map(control => control.value);
  if (JSON.stringify(offered) !== JSON.stringify(values)) {
    throw new Error(`#${id} offers ${offered.join(', ')}; expected ${values.join(', ')}`);
  }
}
checkControls('graph-mode', 'option', graphModes);
checkControls('filter-type', 'input', nodeTypes);
const driver = new ReadDriver();
// graphState owns the selection; only select and Back change it.
let graphState = graphViewState();
let evidence = null;
let openingLocation = null;
let shownBasis = null;
let basisChoice = null;
const comparison = renderEvidenceComparison(byId('evidence-comparison'));
const history = [];
const filters = initialFilters();
const categories = {structural: '', freshness: ''};
const region = name => driver.state.regions[name] || emptyRegion();
const context = () => ({selected: graphState.selected, evidence, state: byId('state').value});

// One rule for every keyed value: recompute when an input identity changes.
const sameInputs = (inputs, previous) => previous !== undefined
  && inputs.length === previous.length && inputs.every((value, index) => value === previous[index]);

// A keyed value: compute(...inputs) runs only when an input identity changes.
function memo(compute) {
  let shown = {key: undefined, value: undefined};
  return inputs => {
    if (!sameInputs(inputs, shown.key)) shown = {key: inputs, value: compute(...inputs)};
    return shown;
  };
}

// Each render boundary owns its inputs and its local interaction state.
const shownInputs = new WeakMap();
function changed(container, inputs) {
  if (sameInputs(inputs, shownInputs.get(container))) return false;
  shownInputs.set(container, inputs);
  return true;
}
function update(container, inputs, render) {
  if (changed(container, inputs)) preserveRenderInteraction(container, render);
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
    const count = findingTabs.length;
    const target = {ArrowRight: (index + 1) % count, ArrowLeft: (index + count - 1) % count,
      Home: 0, End: count - 1}[event.key];
    if (target === undefined) return;
    event.preventDefault();
    selectFindingTab(findingTabs[target]);
    byId(`${findingTabs[target]}-tab`).focus();
  });
}

function showObservation(container, value) {
  update(container, [value], () => renderRegionObservation(container, regionDisplay(value)));
}

// Outgoing attention, the map layout, and the top-level scopes depend only on the
// graph and freshness reads, not on search, filters, or selection.
const outgoingInput = memo((graph, freshness) =>
  graph ? outgoingAttention(graph.result, freshness) : null);
const currentOutgoing = () => outgoingInput([region('graph').good, region('freshness')]).value;
const layoutInput = memo(graph => graph ? modelMapLayout(graph.result) : null);
const scopesInput = memo(outgoing => outgoing ? topLevelScopes(outgoing) : null);

// One detail input for each node read: the detail pane, the neighborhood, and
// the detail freshness use the same value.
const detailInput = memo(node => node ? detail(node.result, node.observation.loadedAt) : null);
const currentDetail = () => detailInput([region('detail-node').good]).value;
// One classification of the detail links for each detail and freshness read: the
// links pane and the neighborhood order their rows from it.
const linksInput = memo((input, freshness) => input ? linkAttention(input, freshness) : null);
const currentLinks = () => linksInput([currentDetail(), region('freshness')]).value;

// The list input and the values it depends on. Every list, membership, and
// overview render reads the same input; it is recomputed only when a value changes.
const listInput = memo((outgoing, search, entity, type, lifecycle, attention) => outgoing
  ? listItems(outgoing, search, {entity, type, lifecycle, attention}) : null);
function currentList() {
  const {entity, type, lifecycle, attention} = filters;
  return listInput([currentOutgoing(), byId('search').value, entity, type, lifecycle, attention]);
}

// Filter controls change the list, the links annotations, and the graph area together.
function showList() {
  showListPane();
  showLinks();
  showGraph();
}

function showListPane() {
  for (const control of byId('filter-type').querySelectorAll('input')) {
    control.checked = filters.type.includes(control.value);
  }
  byId('filter-attention').checked = filters.attention;
  const {key, value: input} = currentList();
  if (!input) return;
  if (changed(byId('filters'), key)) {
    renderFilters(byId('filters'), byId('filter-counts'), input, byId('search').value);
  }
  update(byId('list'), key, () => renderList(byId('list'), input, select));
}

// Mode changes visibility only; each mode has its own render boundary. Graph
// state changes belong to show() and the event handlers, not to this render.
function showGraph() {
  const {mode} = graphState;
  byId('graph-mode').value = mode;
  for (const name of graphModes) byId(name).hidden = mode !== name;
  byId('overview-observation').hidden = mode === 'neighborhood';
  if (mode !== 'neighborhood') showObservation(byId('overview-observation'), region('graph'));
  if (mode === 'top-level') showTopLevel();
  if (mode === 'model-map') showModelMap();
  showNeighborhood();
}

function showTopLevel() {
  const {key, value: listed} = currentList();
  update(byId('top-level'), key, () => {
    if (!listed) {
      byId('top-level').textContent = 'Top-level requirements unavailable: no graph result.';
      return;
    }
    const scoped = scopesInput([listed.outgoing]).value;
    renderTopLevelCards(byId('top-level'), topLevelCards(scoped, listed), id => {
      select(id, 'top-level');
      byId('neighborhood').focus();
    });
  });
}

function showModelMap() {
  const {key, value: listed} = currentList();
  update(byId('model-map'), [...key, graphState.selected], () => {
    if (!listed) {
      byId('model-map').textContent = 'Model map unavailable: no graph result.';
      return;
    }
    const layout = layoutInput([region('graph').good]).value;
    renderModelMap(byId('model-map'), modelMap(layout, listed, graphState.selected), select);
  });
}

function showNeighborhood() {
  const links = currentLinks();
  const {selected, expanded} = graphState;
  update(byId('neighborhood'), [links, region('graph'),
    filters.type, selected, expanded], () => {
    if (!links) return byId('neighborhood').replaceChildren();
    renderNeighborhoodLayout(byId('neighborhood'), neighborhoodLayout(
      links, region('graph'), filters.type, {selected, expanded}),
    select, (direction, kind) => {
      graphState = graphViewTransition(graphState, {type: 'expand', direction, kind});
      showNeighborhood();
    });
  });
}

// One boundary for the links-pane annotations. It runs after the detail render
// and moves existing rows, so it does not restore disclosures by index.
function showLinks() {
  const container = byId('relationships');
  const listed = currentList().value;
  const graphRegion = region('graph');
  const links = currentLinks();
  if (!changed(container, [graphRegion, links, listed])) return;
  renderMembership(container, graphRegion.good?.result, listed);
  renderRelationshipTitles(container, graphRegion);
  renderRelationshipAttention(container, links);
}

function inspect(edge, location) {
  const previousEvidence = evidence;
  evidence = edge;
  openingLocation = location;
  if (previousEvidence === null || !sameEdge(previousEvidence, edge)) {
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
    return regionAvailability(value, name).state === 'current' ? value.good : null;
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
  // The summary text belongs to the same render as the drawer content.
  update(byId('findings-attention-content'), [freshness], () => {
    const attention = findingsAttention(freshness);
    byId('findings-attention-summary').textContent = attention.message;
    renderFindingsAttention(byId('findings-attention-content'), attention, select);
  });
  update(byId('freshness-content'), [freshness.good, freshness.failure, categories.freshness], () => renderFreshnessFindings(byId('freshness-content'),
    freshness.good ? freshnessFindings(freshness.good.result, categories.freshness) : null, select,
    {failed: Boolean(freshness.failure), inspect,
      changeCategory: value => { categories.freshness = value; show(); }}));
  const graph = region('graph').good;
  // A driver change is the only source of new graph or node observations.
  graphState = graphViewTransition(graphState, {type: 'observations',
    graph, node: region('detail-node').good});
  // Each graph-area render is keyed on its inputs: list pane, then the links
  // annotations after the detail render (both write the links pane), then the graph modes.
  showListPane();
  if (changed(byId('model-summary'), [graph])) {
    if (graph) renderSummary(byId('model-summary'), modelSummary(graph.result), (name, value) => {
      filters[name] = name === 'type' ? [value] : value;
      showList();
    });
  }
  const node = region('detail-node').good;
  if (changed(byId('detail'), [node])) {
    if (node) {
      renderDetail(byId('detail'), byId('relationships'), currentDetail(), select,
        {includeObservation: false, inspect});
    } else {
      for (const id of ['detail', 'relationships']) byId(id).replaceChildren();
    }
  }
  showLinks();
  showGraph();
  const detailStatus = region('detail-status');
  update(byId('detail-freshness-content'), [node, detailStatus.good, detailStatus.failure], () => renderDetailFreshness(byId('detail-freshness-content'),
    currentDetail(),
    detailStatus.good?.result, select, {failed: Boolean(detailStatus.failure),
      nodeState: node?.observation.state, statusState: detailStatus.good?.observation.state}));
  byId('retained-history').hidden = graphState.selected === null;
  const retained = region('history').good;
  if (changed(byId('history-content'), [retained])) {
    renderHistory(byId('history-content'), retained ? retainedHistory(retained.result) : null,
      revision => driver.change('revision', {...context(), revision}));
  }
  const historical = region('historical-text').good;
  if (changed(byId('historical-text-content'), [historical])) {
    renderHistoricalText(byId('historical-text-content'),
      historical ? historicalText(historical.result) : null);
  }
  const {selected} = graphState;
  const absent = graph && selected !== null && !graph.result.nodes.some(node => node.id === selected);
  byId('detail-status').textContent = selected === null ? 'Select a proposition.'
    : absent ? `${selected}: Not in loaded list.` : selected;
  byId('back').disabled = history.length === 0;
}

// Renderers call select(id); the top-level cards also give their origin.
function select(id, origin) {
  const previousSelected = graphState.selected;
  if (previousSelected !== null && previousSelected !== id) history.push(previousSelected);
  graphState = graphViewTransition(graphState, {type: 'select', id, origin});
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
  showGraph();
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
  Object.assign(filters, initialFilters());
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
  const previousSelected = graphState.selected;
  graphState = graphViewTransition(graphState, {type: 'select', id: history.pop()});
  driver.change('select', {...context(), previousSelected});
});
byId('close-evidence').addEventListener('click', () => {
  const key = edgeKey(evidence);
  const location = openingLocation;
  evidence = null;
  shownBasis = null;
  basisChoice = null;
  // One list: each cleared container also loses its key, so the same evidence renders again.
  for (const container of [byId('evidence-status-content'), byId('evidence-source-content'),
    byId('evidence-agreement'), comparison.basis.content, comparison.current.content]) {
    container.replaceChildren();
    shownInputs.delete(container);
  }
  driver.change('close');
  const control = [...document.querySelectorAll('[data-inspect-location]')].find(item =>
    item.dataset.inspectLocation === location && item.dataset.edgeKey === key);
  const destination = control || byId(location);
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
  if (graphState.selected !== null) driver.change('history', context());
});
byId('refresh').addEventListener('click', () => driver.change('refresh', context()));
byId('state').addEventListener('change', () => driver.change('state', context()));
driver.addEventListener('change', show);
driver.change('open');
