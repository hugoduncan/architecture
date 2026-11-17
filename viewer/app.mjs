import {ReadDriver} from './driver.mjs';
import {listItems, modelSummary, detail, retainedHistory, historicalText, structuralFindings, freshnessFindings} from './presentation.mjs';
import {emptyRegion, regionDisplay} from './regions.mjs';
import {renderHistory, renderHistoricalText, renderDetailFreshness, renderFreshnessFindings, renderStructuralFindings, renderMembership, renderSummary, renderFilters, renderList, renderRegionObservation, renderDetail} from './render.mjs';

const byId = id => document.getElementById(id);
const driver = new ReadDriver();
let selected = null;
const history = [];
const filters = {entity: '', type: '', lifecycle: ''};
const categories = {structural: '', freshness: ''};
let shownGraph = null;
let shownDetail = null;
let shownHistory = null;
let shownHistoricalText = null;
const region = name => driver.state.regions[name] || emptyRegion();
const context = () => ({selected, state: byId('state').value});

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

function show() {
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
    {failed: Boolean(freshness.failure),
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
        {includeObservation: false});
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
byId('load-history').addEventListener('click', () => {
  if (selected !== null) driver.change('history', context());
});
byId('refresh').addEventListener('click', () => driver.change('refresh', context()));
byId('state').addEventListener('change', () => driver.change('state', context()));
driver.addEventListener('change', show);
driver.change('open');
