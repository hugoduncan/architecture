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

export function renderObservation(container, input) {
  const document = container.ownerDocument;
  const { diagnostics, diagnosticCoverage, ...metadata } = input;
  container.replaceChildren(fields(document, metadata),
    element(document, 'p', diagnosticCoverage),
    element(document, 'h3', 'Diagnostics'),
    element(document, 'pre', JSON.stringify(diagnostics, null, 2)));
}

export function renderList(container, input, select) {
  const document = container.ownerDocument;
  const list = element(document, 'ul');
  for (const item of input.items) {
    const row = element(document, 'li');
    row.append(button(document, `${item.id}: ${item.title}`, item.id, select),
      element(document, 'span', ` — ${item.lifecycle}`));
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
  counts.textContent = `${input.visible} / ${input.total} propositions. ${status}`;
}

export function renderDetail(container, input, select) {
  const document = container.ownerDocument;
  const provenance = element(document, 'section');
  provenance.setAttribute('aria-label', 'Detail observation');
  renderObservation(provenance, input.observation);
  container.replaceChildren(element(document, 'h2', input.node.id),
    fields(document, input.node), element(document, 'h3', 'Definition'),
    element(document, 'pre', input.content), provenance);
  for (const direction of ['incoming', 'outgoing']) {
    const section = element(document, 'section');
    section.setAttribute('aria-label', `${direction} relationships`);
    section.append(element(document, 'h3', `${direction} relationships`));
    if (!input[direction].length) section.append(element(document, 'p', 'None.'));
    for (const edge of input[direction]) {
      const row = element(document, 'article');
      row.append(fields(document, { source: edge.source, target: edge.target,
        direction: edge.direction, kind: edge.kind, pin: edge.pinLabel,
        meaning: edge.meaning }),
      button(document, `Open ${edge.endpoint}`, edge.endpoint, select));
      section.append(row);
    }
    container.append(section);
  }
}
