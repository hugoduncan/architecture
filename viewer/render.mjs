import {representation, priority, regionIntents, nestedIntents, listMembership, neighborhood, detailFreshness, endpointAnnotation, edgeAttention} from './presentation.mjs';

// Keep local interaction state across replacement, without relying on graph labels.
export function preserveRenderInteraction(container, render) {
  const disclosures = [...container.querySelectorAll('details')].map(item => item.open);
  const active = container.contains(container.ownerDocument.activeElement)
    ? container.ownerDocument.activeElement : null;
  const selector = 'button, summary, a';
  const controls = [...container.querySelectorAll(selector)];
  const activeIndex = controls.indexOf(active);
  const label = active?.textContent;
  const graphIdentity = active?.dataset.graphControl;
  render();
  [...container.querySelectorAll('details')].forEach((item, index) => {
    if (disclosures[index] !== undefined) item.open = disclosures[index];
  });
  if (active && !active.isConnected) {
    const replacements = [...container.querySelectorAll(selector)];
    // A removed graph control must not transfer focus to a different endpoint.
    const replacement = graphIdentity !== undefined
      ? replacements.find(item => item.dataset.graphControl === graphIdentity)
      : replacements[activeIndex]?.textContent === label
        ? replacements[activeIndex] : replacements.find(item => item.textContent === label);
    (replacement || container).focus();
  }
}

// DOM boundary: authored values enter textContent only, never markup or URLs.
function element(document, tag, text) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  return node;
}

function fields(document, values) {
  const list = element(document, 'dl');
  for (const [key, value] of Object.entries(values)) {
    list.append(element(document, 'dt', key), element(document, 'dd',
      typeof value === 'string' ? value : JSON.stringify(value)));
  }
  return list;
}

function button(document, label, id, select) {
  const control = element(document, 'button', label);
  control.type = 'button';
  control.addEventListener('click', () => select(id));
  return control;
}

// Store only identity and location so Close can find a replacement control.
function inspectControl(row, edge, location, inspect) {
  if (!inspect || !['depends-on', 'addresses'].includes(edge.kind)) return;
  const key = {source: edge.source, kind: edge.kind, target: edge.target};
  const control = button(row.ownerDocument, 'Inspect evidence', key,
    value => inspect(value, location));
  control.dataset.edgeKey = JSON.stringify(key);
  control.dataset.inspectLocation = location;
  row.append(control);
}

export function renderObservation(container, input) {
  const document = container.ownerDocument;
  const { diagnostics, diagnosticCoverage, ...metadata } = input;
  container.replaceChildren(fields(document, metadata),
    element(document, 'p', diagnosticCoverage),
    element(document, 'h3', 'Diagnostics'),
    element(document, 'pre', JSON.stringify(diagnostics, null, 2)));
}

function semanticEntity(node, kind, defaultIntent, input, diagnostics = node) {
  const selected = representation(kind, defaultIntent, input.intent);
  node.dataset.role = kind;
  node.dataset.intent = selected.intent;
  node.dataset.priority = priority(input);
  if (selected.fallback) {
    node.dataset.fallback = 'true';
    diagnostics.append(element(node.ownerDocument, 'p', selected.diagnostic));
  }
}

// Summary counts belong to the graph observation, not the filtered list.
export function renderSummary(container, input, applyFacet) {
  const document = container.ownerDocument;
  container.replaceChildren(element(document, 'h3', 'Model summary'));
  for (const name of ['entity', 'type', 'lifecycle']) {
    const group = element(document, 'fieldset');
    group.append(element(document, 'legend', name));
    for (const {value, count} of input[name]) {
      group.append(button(document, `${value}: ${count}`, value,
        selected => applyFacet(name, selected)));
    }
    container.append(group);
  }
  container.append(element(document, 'p',
    `Pending index: ${input.pending.index}; working: ${input.pending.working}; not pending: ${input.pending.notPending}.`));
}

// Keep the select elements mounted so changing a facet preserves keyboard focus.
export function renderFilters(container, counts, input, search) {
  const document = container.ownerDocument;
  const messages = [];
  for (const [name, facet] of Object.entries(input.facets)) {
    if (name === 'type' && Array.isArray(facet.selected)) {
      messages.push(`Hidden by type: ${input.hidden.type}.`);
      continue;
    }
    const control = container.querySelector(`#filter-${name}`);
    const values = facet.absent ? [...facet.values, facet.selected] : facet.values;
    const options = [['', 'All'], ...values.map(value => [value, value])];
    control.replaceChildren(...options.map(([value, label]) => {
      const option = element(document, 'option', label);
      option.value = value;
      return option;
    }));
    control.value = facet.selected;
    if (facet.selected) messages.push(`Hidden by ${name}: ${input.hidden[name]}.`);
    if (facet.absent) messages.push(`${name}: ${facet.selected} is not in the loaded graph.`);
  }
  if (input.hidden.attention) messages.push(`Hidden by attention: ${input.hidden.attention}.`);
  if (search.trim()) messages.push(`Hidden by search: ${input.hidden.search}.`);
  if (messages.length) messages.push('Hidden counts can overlap.');
  counts.textContent = messages.join(' ');
}

export function renderList(container, input, select) {
  const document = container.ownerDocument;
  const list = element(document, 'ul');
  for (const item of input.items) {
    const row = element(document, 'li');
    semanticEntity(row, 'proposition', regionIntents.propositions, item);
    const line = element(document, 'div');
    line.className = 'proposition-line';
    line.append(button(document, `${item.id}: ${item.title}`, item.id, select));
    const attention = input.attention?.[item.id];
    if (attention && (attention.attention || attention.unknown)) {
      line.append(element(document, 'span',
        `Outgoing links: ${attention.attention} need attention; ${attention.unknown} unknown (freshness observation).`));
    }
    const metadata = element(document, 'details');
    metadata.append(element(document, 'summary', `Metadata for ${item.id}`),
      fields(document, {revision: item.revision, lifecycle: item.lifecycle,
        pending: item.pending, pending_states: item.pending_states}));
    row.append(line, metadata);
    list.append(row);
  }
  const status = input.status === 'empty-model' ? 'Empty model.'
    : input.status === 'no-match' ? 'No matches.' : '';
  // Keep the live region mounted so later search changes can be announced.
  let counts = container.querySelector('[role="status"]');
  if (!counts) {
    counts = element(document, 'p');
    counts.setAttribute('role', 'status');
    container.replaceChildren(counts, list);
  } else {
    counts.nextElementSibling.replaceWith(list);
  }
  counts.textContent = `Showing ${input.visible} of ${input.total}. ${status}`;
}

// Explicit destinations keep node-owned content together without requiring one pane.
export function renderDetail(container, input, select, {
  includeObservation = true, inspect, overviewSemantics = {},
  linksContainer = container, graphContainer = container,
} = {}) {
  renderDefinition(container, input, includeObservation);
  if (linksContainer !== container) linksContainer.replaceChildren();
  renderRelationships(linksContainer, input, select, inspect);
  if (graphContainer && graphContainer !== container && graphContainer !== linksContainer) graphContainer.replaceChildren();
  if (graphContainer) renderNeighborhood(graphContainer, neighborhood(input), overviewSemantics);
}

function renderDefinition(container, input, includeObservation) {
  const document = container.ownerDocument;
  const provenance = element(document, 'section');
  provenance.setAttribute('aria-label', 'Detail observation');
  renderObservation(provenance, input.observation);
  const proposition = element(document, 'article');
  semanticEntity(proposition, 'proposition', regionIntents.detail, input);
  proposition.append(element(document, 'h2', input.node.id),
    fields(document, {...input.node, committed_reference: input.node.committed_reference === null
      ? 'No committed reference' : input.node.committed_reference}), element(document, 'h3', 'Definition'),
    element(document, 'pre', input.content));
  container.replaceChildren(proposition);
  if (includeObservation) container.append(provenance);
}

function renderRelationships(container, input, select, inspect) {
  const document = container.ownerDocument;
  for (const direction of ['incoming', 'outgoing']) {
    const section = element(document, 'section');
    section.setAttribute('aria-label', `${direction} relationships`);
    section.append(element(document, 'h3', `${direction} relationships`));
    section.dataset.relationshipDirection = direction;
    if (!input[direction].length) section.append(element(document, 'p', 'None.'));
    for (const edge of input[direction]) {
      const row = element(document, 'article');
      semanticEntity(row, 'relationship', regionIntents.detail, edge);
      row.relationshipEdge = edge;
      const line = element(document, 'div');
      line.className = 'relationship-line';
      line.append(element(document, 'span', `${direction} · ${edge.kind}`),
        button(document, `Open ${edge.endpoint}`, edge.endpoint, select));
      const title = element(document, 'span');
      title.dataset.graphEndpoint = edge.endpoint;
      const attention = element(document, 'span');
      attention.dataset.linkAttention = '';
      line.append(title, attention);
      inspectControl(line, edge, 'detail', inspect);
      const disclosure = element(document, 'details');
      disclosure.append(element(document, 'summary', `Link facts: ${edge.endpoint}`),
        fields(document, {source: edge.source, target: edge.target,
          direction: edge.direction, kind: edge.kind, pin: edge.pinLabel,
          meaning: edge.meaning}));
      const membership = element(document, 'p');
      membership.dataset.listEndpoint = edge.endpoint;
      const provenance = element(document, 'p');
      provenance.dataset.graphTitleProvenance = edge.endpoint;
      const freshness = element(document, 'p');
      freshness.dataset.linkFreshnessProvenance = '';
      disclosure.append(membership, provenance, freshness);
      row.append(line, disclosure);
      section.append(row);
    }
    container.append(section);
  }
}

// Render the observation at the start of a read-owned part. Content rendering
// remains with its entity renderer; this function never combines observations.
export function renderRegionObservation(container, display) {
  const document = container.ownerDocument;
  container.replaceChildren();
  if (!display.hasBlock) {
    if (display.message) container.append(element(document, 'p', display.message));
    return;
  }
  const block = element(document, 'section');
  block.dataset.role = 'observation';
  block.dataset.state = display.frame;
  block.dataset.priority = priority({failed: Boolean(display.failure), stale: Boolean(display.content?.stale)});
  block.setAttribute('aria-label', 'Read observation');
  const disclosure = element(document, 'details');
  const summary = element(document, 'summary');
  const labels = [];
  if (display.message) labels.push(display.message);
  if (display.request) labels.push(`Requested state: ${display.request.state}`);
  function provenance(label, value) {
    labels.push(`${label}: ${value.state}`);
    const metadata = element(document, 'section');
    metadata.setAttribute('aria-label', label);
    metadata.append(element(document, 'h3', label));
    renderObservation(metadata, value);
    disclosure.append(metadata);
  }
  if (display.failure) {
    labels.push(`${display.failure.code}: ${display.failure.message}`);
    if (display.failure.detail) {
      disclosure.append(element(document, 'h3', 'Read error detail'),
        fields(document, display.failure.detail));
    }
    if (display.failure.observation) {
      provenance('Reported state', display.failure.observation);
    } else {
      labels.push('Reported state: unavailable (service failure).');
    }
  }
  if (display.content) {
    if (display.content.label) labels.push(display.content.label);
    provenance(display.content.stale ? 'Retained result state' : 'Read state',
      display.content.observation);
  }
  summary.textContent = [...labels, 'Observation provenance'].join(' · ');
  disclosure.prepend(summary);
  block.append(disclosure);
  container.append(block);
}

// Update only list annotations: node fields and navigation retain their observation.
export function renderMembership(container, graph, listed) {
  for (const label of container.querySelectorAll('[data-list-endpoint]')) {
    label.textContent = listMembership(graph, listed, label.dataset.listEndpoint);
  }
}

// Graph titles are annotations, not fields of the node observation.
export function renderRelationshipTitles(container, graphRegion) {
  for (const label of container.querySelectorAll('[data-graph-endpoint]')) {
    const annotation = endpointAnnotation(label.dataset.graphEndpoint, graphRegion);
    label.textContent = annotation.title === null
      ? `Title unavailable; ${annotation.cause}` : annotation.title;
    const provenance = label.closest('article').querySelector('[data-graph-title-provenance]');
    provenance.textContent = `Graph observation: ${JSON.stringify(annotation.observation)}; ` +
      `state: ${JSON.stringify(annotation.state)}`;
  }
}

// Move existing rows rather than rebuilding controls or losing open disclosures.
export function renderRelationshipAttention(container, freshnessRegion) {
  const document = container.ownerDocument;
  const focused = document.activeElement;
  for (const section of container.querySelectorAll('[data-relationship-direction]')) {
    const rows = [...section.querySelectorAll('article')];
    if (!rows.length) continue;
    const annotated = rows.map(row => ({row, edge: row.relationshipEdge,
      attention: edgeAttention(row.relationshipEdge, freshnessRegion)}));
    annotated.sort((a, b) => a.attention.rank - b.attention.rank ||
      a.edge.kind.localeCompare(b.edge.kind) || a.edge.endpoint.localeCompare(b.edge.endpoint));
    for (const [group, label] of [['attention', 'Needs attention'], ['unknown', 'Unknown'], ['other', 'Other']]) {
      let holder = section.querySelector(`[data-attention-group="${group}"]`);
      if (!holder) {
        holder = element(document, 'section');
        holder.dataset.attentionGroup = group;
        holder.append(element(document, 'h4', label));
        section.append(holder);
      }
      const members = annotated.filter(item => item.attention.group === group);
      holder.hidden = members.length === 0;
      for (const {row, attention} of members) {
        row.querySelector('[data-link-attention]').textContent =
          `Freshness: ${attention.message}`;
        row.querySelector('[data-link-freshness-provenance]').textContent =
          `Freshness observation: ${JSON.stringify(attention.observation)}; ` +
          `CLI status: ${attention.entry?.status ?? 'unavailable'}; ` +
          `retained annotation: ${JSON.stringify(attention.retained ?? null)}`;
        holder.append(row);
      }
    }
  }
  if (focused && container.contains(focused) && document.activeElement !== focused) {
    focused.focus({preventScroll: true});
  }
}

// SVG is a view of this node read only; relationship lists own navigation.
function renderNeighborhood(container, input, semantics) {
  const document = container.ownerDocument;
  const section = element(document, 'section');
  section.className = 'neighborhood';
  section.setAttribute('aria-label', 'Neighborhood');
  section.append(element(document, 'h3', 'Neighborhood'),
    element(document, 'p', input.alternative));
  const svg = (tag, attributes = {}, text) => {
    const node = document.createElementNS('http://www.w3.org/2000/svg', tag);
    for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value);
    if (text !== undefined) node.textContent = text;
    return node;
  };
  const diagram = svg('svg', {viewBox: `0 0 ${input.width} ${input.height}`,
    role: 'img', 'aria-label': input.alternative});
  for (const row of [...input.incoming, ...input.outgoing]) {
    const {from, to, endpoint, edge} = row;
    const group = svg('g');
    const angle = Math.atan2(to.y - from.y, to.x - from.x);
    const wing = offset => `${to.x - 12 * Math.cos(angle + offset)},${to.y - 12 * Math.sin(angle + offset)}`;
    group.append(svg('line', {x1: from.x, y1: from.y, x2: to.x, y2: to.y,
      stroke: 'currentColor'}),
    svg('polygon', {points: `${to.x},${to.y} ${wing(.4)} ${wing(-.4)}`,
      fill: 'currentColor'}),
    svg('text', {x: endpoint.x, y: endpoint.y - 12, 'text-anchor': 'middle'}, endpoint.id),
    svg('text', {x: (from.x + to.x) / 2, y: (from.y + to.y) / 2 - 8,
      'text-anchor': 'middle'}, `${edge.kind}: ${edge.pinLabel}`));
    diagram.append(group);
  }
  const center = svg('g');
  semanticEntity(center, 'proposition', input.center.intent, semantics, section);
  const node = input.center.node;
  const labels = [node.id, `Revision: ${node.revision}`, `Lifecycle: ${node.lifecycle}`,
    `Pending: ${node.pending_states.join(", ") || "Not pending"}`];
  labels.forEach((label, index) => center.append(svg('text', {
    x: input.center.x, y: input.center.y + index * 20,
    'text-anchor': 'middle'}, label)));
  diagram.append(center);
  section.append(diagram);
  container.append(section);
}

// Render computed slots without borrowing relationship facts from graph annotations.
// The application owns selection, expansion, and observation updates.
export function renderNeighborhoodLayout(container, input, select, expand) {
  const document = container.ownerDocument;
  const section = element(document, 'section');
  section.className = 'interactive-neighborhood';
  section.setAttribute('aria-label', 'Selectable neighborhood');
  section.append(element(document, 'p',
    'Arrows run from source to target. Freshness is separate from node relationships; fresh is not approval.'));
  const legend = element(document, 'ul');
  legend.className = 'graph-status-legend';
  legend.setAttribute('aria-label', 'Graph status legend');
  for (const [group, text] of [
    ['attention', 'Dashed: needs attention — stale, committed-target mismatch, or no reviewed pin.'],
    ['unknown', 'Dotted: unknown — missing, conflicting, or unavailable freshness.'],
    ['other', 'Solid: other — fresh, pending with a matching committed target, or not reviewable. Bundles keep their status counts.'],
  ]) {
    const item = element(document, 'li', text);
    item.dataset.attention = group;
    legend.append(item);
  }
  section.append(legend);
  const diagram = element(document, 'div');
  diagram.className = 'neighborhood-slots';
  const center = element(document, 'div', `Selected: ${input.center.id}`);
  center.className = 'neighborhood-center';
  for (const direction of ['incoming', 'outgoing']) {
    const side = input[direction];
    const region = element(document, 'section');
    region.setAttribute('aria-label', direction);
    region.append(element(document, 'p',
      `${direction}: ${side.total} relationships; ${side.hidden} hidden by type; ${side.unknown} retained with unknown type.`));
    const slots = element(document, 'div');
    slots.className = 'neighborhood-side';
    slots.style.gridTemplateColumns = `repeat(${side.columns}, 12rem)`;
    for (const item of side.nodes) {
      const row = element(document, 'article');
      row.style.gridColumn = String(item.column + 1);
      row.style.gridRow = String(item.row + 1);
      if (item.type === 'bundle') {
        const control = button(document, `+${item.count} ${item.kind}`, item,
          value => expand(value.direction, value.kind));
        control.dataset.graphControl = JSON.stringify([direction, 'bundle', item.kind]);
        row.append(control, element(document, 'p',
          `Status counts: ${JSON.stringify(item.statusCounts)}; unknown types: ${item.unknownTypes}`));
      } else {
        const {edge, annotation, attention} = item;
        const name = `${edge.endpoint}${annotation.title === null ? '' : ': ' + annotation.title}`;
        const control = element(document, 'a', side.compact ? edge.endpoint : name);
        // The fragment is local and constant; authored IDs never become URLs.
        control.href = '#neighborhood';
        control.dataset.graphControl = JSON.stringify([direction, edge.source, edge.kind, edge.target]);
        control.addEventListener('click', event => {
          event.preventDefault();
          select(edge.endpoint);
        });
        control.setAttribute('aria-label', `Open ${name}; ${edge.source} → ${edge.target}; ${edge.kind}; ${attention.message}`);
        control.title = name;
        const title = element(document, 'span', name);
        title.className = 'neighborhood-focus-title';
        row.dataset.attention = attention.group;
        row.append(control, title, element(document, 'p',
          `${edge.source} → ${edge.target}; ${edge.kind}; ${attention.message}`));
        const metadata = element(document, 'details');
        metadata.append(element(document, 'summary', 'Separate annotations'),
          fields(document, {graph: annotation, freshness: attention}));
        row.append(element(document, 'p', annotation.message), metadata);
      }
      slots.append(row);
    }
    region.append(slots);
    diagram.append(region);
    if (direction === 'incoming') diagram.append(center);
  }
  section.append(diagram);
  container.replaceChildren(section);
}

// Category controls use only counts from this stream's retained observation.
function findingControls(container, input, category, change) {
  if (!change) return;
  const document = container.ownerDocument;
  const controls = element(document, 'fieldset');
  controls.append(element(document, 'legend', `Filter by ${category}`));
  controls.append(element(document, 'p', `Active ${category}: ${input.selected || 'All'}`));
  for (const {value, count} of input.counts) {
    const control = button(document, `${value}: ${count}`, value, change);
    control.setAttribute('aria-pressed', String(input.selected === value));
    controls.append(control);
  }
  controls.append(button(document, 'Show all findings', '', change));
  container.append(controls);
}

// Structural content is supplied only by validate; failures keep their separate
// observation and do not turn error diagnostics into structural findings.
export function renderStructuralFindings(container, input, select, {failed = false, changeCategory, semantics = []} = {}) {
  const document = container.ownerDocument;
  container.replaceChildren();
  if (failed) container.append(element(document, 'p', 'Structural findings unavailable'));
  if (!input) return;
  findingControls(container, input, 'severity', changeCategory);
  container.append(fields(document, input.totals), element(document, 'p',
    `Showing ${input.visible} of ${input.total}; hidden: ${input.hidden}.`));
  if (input.absent) container.append(element(document, 'p',
    `Severity ${input.selected} is not in this read.`));
  if (input.status === 'empty') container.append(element(document, 'p',
    'validate reported no structural diagnostics. This is not approval or satisfaction.'));
  if (input.status === 'no-match') container.append(element(document, 'p',
    'No items match this filter'));
  for (const [index, {item}] of input.items.entries()) {
    const row = element(document, 'article');
    semanticEntity(row, 'finding', regionIntents.findings, {...item, ...semantics[index]});
    row.append(fields(document, item));
    for (const endpoint of ['source', 'target']) {
      if (item[endpoint]) row.append(button(document,
        `Open ${endpoint} ${item[endpoint]}`, item[endpoint], select));
    }
    container.append(row);
  }
}

// The attention view uses only status-all, including its retained-read boundary.
export function renderFindingsAttention(container, input, select) {
  const document = container.ownerDocument;
  container.replaceChildren(element(document, 'p', input.message));
  const groups = input.groups ?? input.retainedGroups;
  if (!groups) return;
  const retained = input.groups === null;
  const provenance = element(document, 'details');
  provenance.append(element(document, 'summary',
    `${retained ? 'Retained stale' : 'Current'} freshness observation`),
    fields(document, input.observation ?? {}));
  container.append(provenance, element(document, 'p',
    'Attention is not approval. Structural findings are a separate stream.'));
  for (const {group, items} of groups) {
    const section = element(document, 'section');
    const title = group === 'attention' ? 'Needs attention' : 'Unknown';
    section.append(element(document, 'h3',
      `${retained ? 'Retained stale — ' : ''}${title}: ${items.length}`));
    for (const item of items) {
      const row = element(document, 'article');
      row.append(element(document, 'p',
        `${item.edge.source} → ${item.edge.target} · ${item.edge.kind} · ${item.message}`));
      const facts = element(document, 'details');
      facts.append(element(document, 'summary', 'Exact freshness facts'));
      // An ambiguous identity must not display an arbitrarily selected entry.
      facts.append(item.entry ? fields(document, item.entry)
        : element(document, 'p', 'No unique freshness entry.'));
      row.append(facts);
      for (const endpoint of ['source', 'target']) {
        row.append(button(document, `Open ${endpoint} ${item.edge[endpoint]}`,
          item.edge[endpoint], select));
      }
      section.append(row);
    }
    container.append(section);
  }
}

// Status content remains independent of validate and of proposition filters.
export function renderFreshnessFindings(container, input, select, {failed = false, changeCategory, inspect, semantics = []} = {}) {
  const document = container.ownerDocument;
  container.replaceChildren();
  if (failed) container.append(element(document, 'p', 'Freshness unavailable'));
  if (!input) return;
  findingControls(container, input, 'status', changeCategory);
  container.append(element(document, 'p',
    'Fresh means the pin matches the committed target revision. It is not approval. Statuses are direct; nothing is propagated.'),
    fields(document, Object.fromEntries(input.counts.map(({value, count}) => [value, count]))),
    element(document, 'p', `Showing ${input.visible} of ${input.total}; hidden: ${input.hidden}.`));
  if (input.status === 'empty') container.append(element(document, 'p',
    'status reported no relationship freshness entries.'));
  if (input.status === 'no-match') container.append(element(document, 'p',
    'No items match this filter'));
  for (const [index, {item}] of input.items.entries()) {
    const row = element(document, 'article');
    semanticEntity(row, 'finding', regionIntents.findings, {...item, ...semantics[index]});
    row.append(fields(document, item));
    for (const endpoint of ['source', 'target']) {
      row.append(button(document, `Open ${endpoint} ${item[endpoint]}`, item[endpoint], select));
    }
    inspectControl(row, item, 'freshness', inspect);
    container.append(row);
  }
  const diagnostics = element(document, 'section');
  diagnostics.setAttribute('aria-label', 'Freshness stream diagnostics');
  diagnostics.append(element(document, 'h3', 'Stream diagnostics'));
  for (const item of input.diagnostics) diagnostics.append(fields(document, item));
  container.append(diagnostics);
}

// Status fields stay in the status-owned part, apart from node relationships.
export function renderDetailFreshness(container, input, status, select, {failed = false, nodeState, statusState} = {}) {
  const document = container.ownerDocument;
  container.replaceChildren();
  if (failed) container.append(element(document, 'p', 'Freshness unavailable'));
  if (!input) return;
  for (const edge of [...input.outgoing, ...input.incoming]) {
    const freshness = detailFreshness(edge, status);
    const row = element(document, 'article');
    semanticEntity(row, 'relationship', regionIntents.detail, edge);
    row.append(fields(document, {source: edge.source, kind: edge.kind,
      target: edge.target, direction: edge.direction}));
    if (freshness.message) row.append(element(document, 'p', freshness.message));
    if (freshness.source) row.append(button(document,
      `Open source ${freshness.source}`, freshness.source, select));
    for (const {entry, nodePin, disagreement, message} of freshness.entries) {
      const finding = element(document, 'section');
      semanticEntity(finding, 'finding', regionIntents.findings, {...entry, disagreement});
      if (nodeState && statusState && nodeState !== statusState) {
        finding.append(element(document, 'p', `Read state: ${statusState}`));
      }
      finding.append(fields(document, entry));
      if (disagreement) finding.append(fields(document, {'Node read pin': nodePin,
        'Status read pin': entry.pin}), element(document, 'p', message));
      row.append(finding);
    }
    container.append(row);
  }
}

// Occurrences remain separate even when their revision references are equal.
// The caller owns the enclosing retained-read observation and Load control.
export function renderHistory(container, input, selectRevision) {
  const document = container.ownerDocument;
  container.replaceChildren();
  if (!input) return;
  container.append(element(document, 'p', `Pre-numbering commits: ${input.preNumberingCount}.`));
  if (!input.items.length) container.append(element(document, 'p', 'No retained occurrences.'));
  for (const item of input.items) {
    const row = element(document, 'article');
    semanticEntity(row, 'occurrence', nestedIntents.history, item);
    const {commits, ...metadata} = item.occurrence;
    row.append(element(document, 'h3', item.reference), fields(document, metadata),
      element(document, 'p', `Commits: ${item.commitCount}.`));
    const disclosure = element(document, 'details');
    disclosure.append(element(document, 'summary', 'Full commit list'));
    const list = element(document, 'ul');
    for (const commit of commits) list.append(element(document, 'li', commit));
    disclosure.append(list);
    row.append(disclosure, button(document, `Read historical ${item.reference}`,
      item.occurrence.revision, selectRevision));
    container.append(row);
  }
}

// Historical content has its own retained observation, never the current node's.
export function renderHistoricalText(container, input) {
  const document = container.ownerDocument;
  container.replaceChildren();
  if (!input) return;
  if (!input.length) container.append(element(document, 'p', 'No retained occurrences.'));
  for (const item of input) {
    const row = element(document, 'article');
    semanticEntity(row, 'occurrence', regionIntents.detail, item);
    const {content, commits, ...metadata} = item.occurrence;
    row.append(element(document, 'h3', `Historical text: ${item.label}`), fields(document, metadata));
    const disclosure = element(document, 'details');
    disclosure.append(element(document, 'summary', 'Full commit list'));
    const list = element(document, 'ul');
    for (const commit of commits) list.append(element(document, 'li', commit));
    disclosure.append(list);
    row.append(disclosure);
    if (item.occurrence.exact_available) row.append(element(document, 'pre', content));
    else row.append(element(document, 'p', 'Exact historical content is unavailable.'));
    container.append(row);
  }
}

// The caller owns basis selection and the retained observation. Controls return
// complete commit lists, not indexes that can change after a reload.
export function renderBasis(container, result, selection, choose, semantics = []) {
  const document = container.ownerDocument;
  container.replaceChildren();
  if (!result) return;
  if (selection.message) container.append(element(document, 'p', selection.message));
  for (const [index, occurrence] of result.occurrences.entries()) {
    const row = element(document, 'article');
    semanticEntity(row, 'occurrence', nestedIntents.basisOccurrences, semantics[index] ?? {});
    const label = `${occurrence.id}@${occurrence.revision}, occurrence ${index + 1} of ${result.occurrences.length}`;
    const {content, commits, ...metadata} = occurrence;
    row.append(element(document, 'h3', label), fields(document, metadata),
      element(document, 'p', `Commits: ${commits.length}.`));
    const disclosure = element(document, 'details');
    disclosure.append(element(document, 'summary', 'Full commit list'));
    const list = element(document, 'ul');
    for (const commit of commits) list.append(element(document, 'li', commit));
    disclosure.append(list);
    row.append(disclosure);
    const selected = JSON.stringify(selection.chosenCommits) === JSON.stringify(commits);
    if (result.occurrences.length > 1) {
      const control = button(document, `Choose ${label}`, commits, value => choose([...value]));
      control.setAttribute('aria-pressed', String(selected));
      row.append(control);
    }
    container.append(row);
    if (selected) {
      const pane = element(document, 'section');
      pane.dataset.role = 'retained-basis';
      pane.append(element(document, 'h3', `Retained basis — ${label}`));
      if (selection.content !== null) pane.append(element(document, 'pre', selection.content));
      container.append(pane);
    }
  }
}

// Each comparison value keeps its owning read's provenance. The caller supplies
// only successful current reads; retained stale results are not agreement inputs.
export function renderEvidenceAgreement(container, input, observations) {
  const document = container.ownerDocument;
  container.replaceChildren();
  container.dataset.priority = priority({disagreement: input?.rows.some(row => row.outcome === 'disagree')});
  if (!input) return;
  container.append(element(document, 'h3', input.result), element(document, 'p', input.note));
  if (input.reason) container.append(element(document, 'p', input.reason));
  for (const row of input.rows) {
    const section = element(document, 'section');
    section.dataset.priority = priority({disagreement: row.outcome === 'disagree'});
    section.append(element(document, 'h4', row.value), element(document, 'p', row.outcome));
    for (const [read, value] of [['status', row.statusValue], [row.read, row.nodeValue]]) {
      const part = element(document, 'section');
      part.dataset.read = read;
      part.append(element(document, 'h5', read === 'status'
        ? 'Working status read' : `${read === 'source' ? 'Source' : 'Target'} HEAD node read`));
      part.append(element(document, 'p', value === undefined ? 'Value unavailable'
        : value === null ? 'null (no pin or committed revision)' : String(value)));
      if (observations[read]) renderObservation(part.appendChild(element(document, 'div')), observations[read]);
      else part.append(element(document, 'p', 'Read unavailable'));
      section.append(part);
    }
    container.append(section);
  }
}

// Each container belongs to one read observation. Pending flags stay with the
// working status facts, never inside a HEAD-owned endpoint container.
export function renderEvidenceFacts(container, input, semantics = {}) {
  const document = container.ownerDocument;
  container.replaceChildren();
  if (!input) return;
  container.append(element(document, 'p', input.question),
    element(document, 'p', input.judgmentNote));
  if (!input.facts) {
    container.append(element(document, 'p', 'Edge facts and pending flags unavailable: no single status entry for this edge.'));
    return;
  }
  const row = element(document, 'article');
  semanticEntity(row, 'finding', nestedIntents.edgeFacts, {...input.facts.entry, ...semantics});
  row.append(element(document, 'h3', 'Edge facts — working status read'),
    fields(document, Object.fromEntries(Object.entries(input.facts.entry).map(([key, value]) =>
      [key.endsWith('_revision')
        ? `${key} (${key.includes('committed') ? 'committed' : key === 'pinned_revision' ? 'retained pin' : 'working'}; status read)`
        : key, value]))));
  for (const role of ['source', 'target']) {
    const endpoint = input[role];
    row.append(element(document, 'p', `${role} ${endpoint.id} pending (working status read): ${endpoint.pending.value}`));
    if (endpoint.message) row.append(element(document, 'p', endpoint.message));
  }
  container.append(row);
}

export function renderEvidenceEndpoint(container, endpoint, role, sourceNote = '') {
  const document = container.ownerDocument;
  container.replaceChildren();
  if (!endpoint) return;
  const pane = element(document, 'article');
  semanticEntity(pane, 'proposition', role === 'source'
    ? nestedIntents.sourcePane : nestedIntents.currentPane, endpoint);
  pane.dataset.role = role === 'source' ? 'source-definition' : 'current-target';
  const title = role === 'source' ? 'Source definition' : 'Current committed';
  pane.append(element(document, 'h3', `${title} — ${endpoint.id}${endpoint.committed ? '@' + endpoint.committed.revision : ''}`),
    element(document, 'p', `${role === 'source' ? 'Source' : 'Target'} HEAD node read`));
  if (endpoint.committed) {
    pane.append(fields(document, {id: endpoint.id,
      'Committed revision (HEAD node read)': endpoint.committed.revision,
      'Lifecycle (HEAD node read)': endpoint.committed.lifecycle}),
    element(document, 'pre', endpoint.committed.content));
  } else pane.append(element(document, 'p', endpoint.unavailable));
  if (role === 'source') pane.append(element(document, 'p', sourceNote));
  container.append(pane);
}

// Build read-owned panes once; callers update observations and content separately.
export function renderEvidenceComparison(container) {
  const document = container.ownerDocument;
  container.replaceChildren();
  container.classList.add('evidence-comparison');
  const parts = {};
  for (const [role, label] of [['basis', 'Retained basis'], ['current', 'Current committed target']]) {
    const pane = element(document, 'section');
    pane.dataset.role = `${role}-pane`;
    pane.append(element(document, 'h3', label));
    const observation = element(document, 'div');
    const content = element(document, 'div');
    pane.append(observation, content);
    container.append(pane);
    parts[role] = {observation, content};
  }
  return parts;
}

// Full-model scope counts arrive precomputed; selection and mode belong to the app.
export function renderTopLevelCards(container, input, select) {
  const document = container.ownerDocument;
  const section = element(document, 'section');
  section.className = 'top-level-cards';
  section.setAttribute('aria-label', 'Top-level requirements');
  section.append(element(document, 'p',
    `${input.visible} of ${input.total} roots shown; ${input.hidden} hidden by list filters.`));
  const empty = {'empty-model': 'Empty model.', 'no-roots': 'No active requirement roots.',
    'no-match': 'No top-level requirements match the list filters.'}[input.status];
  if (empty) section.append(element(document, 'p', empty));
  for (const group of input.groups) {
    const entity = element(document, 'section');
    entity.append(element(document, 'h3', group.entity));
    for (const card of group.cards) {
      const row = element(document, 'article');
      const name = `${card.node.id}: ${card.node.title}`;
      const control = element(document, 'a', name);
      control.href = '#neighborhood';
      control.dataset.graphControl = JSON.stringify(['top-level', card.node.id]);
      control.setAttribute('aria-label', `Open neighborhood for ${name}`);
      control.addEventListener('click', event => {
        event.preventDefault();
        select(card.node.id);
      });
      row.append(control, element(document, 'p',
        `${card.descendantCount} refining requirements; ${card.sourceCount} incoming-link sources. Counts use the full model.`),
      element(document, 'p',
        `Incoming scope links: ${card.attention.attention} need attention; ${card.attention.unknown} unknown. Freshness is separate; no approval is implied.`));
      const facts = element(document, 'details');
      facts.append(element(document, 'summary', `Freshness annotations for ${card.node.id}`));
      for (const item of card.attention.items) {
        facts.append(element(document, 'p',
          `${item.edge.source} → ${item.edge.target}; ${item.edge.kind}: ${item.message}`),
        fields(document, {observation: item.observation, status: item.entry?.status ?? 'unavailable',
          retained: item.retained ?? null}));
      }
      row.append(facts);
      entity.append(row);
    }
    section.append(entity);
  }
  container.replaceChildren(section);
}

// Full-graph coordinates remain unchanged when membership or selection changes.
// The caller owns graph provenance and the selection action's mode behavior.
export function renderModelMap(container, input, select) {
  const document = container.ownerDocument;
  const section = element(document, 'section');
  section.className = 'model-map';
  section.setAttribute('aria-label', 'Model map');
  section.append(element(document, 'p',
    `${input.visible} of ${input.total} propositions shown; ${input.hidden} hidden by list filters.`));
  const empty = {'empty-model': 'Empty model.',
    'no-match': 'No propositions match the list filters.'}[input.status];
  if (empty) section.append(element(document, 'p', empty));
  const canvas = element(document, 'div');
  canvas.className = 'model-map-canvas';
  canvas.style.width = `${input.width}px`;
  canvas.style.height = `${input.height}px`;
  section.append(element(document, 'p',
    'Arrows run from source to target. Selected links are emphasized: dashed means attention, ' +
    'dotted means unknown, solid means other. Freshness is separate; fresh is not approval.'));
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.classList.add('model-map-edges');
  svg.setAttribute('width', input.width);
  svg.setAttribute('height', input.height);
  svg.setAttribute('aria-hidden', 'true');
  const facts = element(document, 'details');
  facts.append(element(document, 'summary', 'Visible map links and separate freshness annotations'));
  const parallelCounts = new Map();
  input.edges.forEach(item => {
    const {edge, from, to, attention} = item;
    // Route from the right side to the target's left side. Self-loops remain
    // visible; offset curves keep parallel kinds from sharing the same path.
    const x1 = from.x + 180, y1 = from.y + 20;
    const x2 = to.x, y2 = to.y + 20;
    const pair = JSON.stringify([edge.source, edge.target]);
    const parallelIndex = parallelCounts.get(pair) || 0;
    parallelCounts.set(pair, parallelIndex + 1);
    const bend = 30 + parallelIndex * 8;
    const curve = edge.source === edge.target
      ? `M ${x1} ${y1} C ${x1 + bend} ${y1 - 70}, ${x2 - bend} ${y2 - 70}, ${x2} ${y2}`
      : `M ${x1} ${y1} C ${x1 + bend} ${y1}, ${x2 - bend} ${y2}, ${x2} ${y2}`;
    const path = document.createElementNS(svg.namespaceURI, 'path');
    path.setAttribute('d', `${curve} M ${x2 - 6} ${y2 - 5} L ${x2} ${y2} L ${x2 - 6} ${y2 + 5}`);
    path.dataset.selected = String(item.selected);
    path.dataset.attention = attention.group;
    svg.append(path);
    const row = element(document, 'details');
    row.dataset.selected = String(item.selected);
    row.append(element(document, 'summary',
      `${item.selected ? 'Selected link: ' : ''}${edge.source} → ${edge.target}; ${edge.kind}; ${attention.message}`),
    fields(document, {graph: edge, freshness: attention}));
    facts.append(row);
  });
  canvas.append(svg);
  for (const cluster of input.clusters) {
    const heading = element(document, 'h3', cluster.entity);
    heading.style.left = `${cluster.x}px`;
    heading.style.top = `${cluster.y}px`;
    canvas.append(heading);
    for (const item of cluster.nodes) {
      const {node, attention} = item;
      const name = `${node.id}: ${node.title}`;
      const mark = `${attention.attention} outgoing links need attention; ${attention.unknown} unknown`;
      const control = element(document, 'a');
      control.append(element(document, 'strong', node.id));
      control.className = 'model-map-node';
      control.href = '#neighborhood';
      control.dataset.graphControl = JSON.stringify(['model-map', node.id]);
      control.dataset.selected = String(item.selected);
      control.setAttribute('aria-label', `${name}; ${mark}. Freshness is separate; not approval.`);
      if (item.selected) control.setAttribute('aria-current', 'true');
      control.title = `${name}; ${mark}`;
      control.style.left = `${item.x}px`;
      control.style.top = `${item.y}px`;
      control.append(element(document, 'span', `${name}; ${mark}`));
      control.addEventListener('click', event => {
        event.preventDefault();
        select(node.id);
      });
      canvas.append(control);
    }
  }
  section.append(canvas, facts);
  container.replaceChildren(section);
}
