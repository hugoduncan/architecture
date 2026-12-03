// Index only the relationships in the validated file, not those implied by its text.
export function snapshotView(snapshot) {
  const byId = new Map(snapshot.nodes.map(node => [node.id, {
    node, incoming: [], outgoing: [],
    outgoingOmitted: snapshot.scope === 'active-sources' && node.lifecycle === 'retired',
  }]));
  for (const edge of snapshot.edges) {
    const source = byId.get(edge.source);
    const target = byId.get(edge.target);
    const kind = edge.kind.replaceAll('-', ' ');
    const label = kind[0].toUpperCase() + kind.slice(1);
    source.outgoing.push({label, node: target.node, pin: edge.pin});
    target.incoming.push({label, node: source.node, pin: edge.pin});
  }
  return byId;
}

const nodeLabel = node => `${node.id}: ${node.title} (${node.lifecycle})`;

export function renderSnapshot(container, snapshot) {
  const document = container.ownerDocument;
  const element = (tag, text = '') => {
    const item = document.createElement(tag);
    item.textContent = text;
    return item;
  };
  const view = snapshotView(snapshot);
  if (!view.size) return;

  const controls = new Map();
  let selectedId;
  const detail = element('section');
  detail.id = 'snapshot-detail';
  function control(node, label, track = true) {
    const button = element('button', label);
    button.type = 'button';
    button.setAttribute('aria-controls', detail.id);
    button.addEventListener('click', () => select(node.id, true));
    if (track) {
      if (!controls.has(node.id)) controls.set(node.id, []);
      controls.get(node.id).push(button);
    }
    return button;
  }

  function relationships(direction, links, empty) {
    const section = element('section');
    section.append(element('h3', `${direction} links`));
    if (!links.length) section.append(element('p', empty));
    else {
      const list = element('ul');
      for (const {label, node, pin} of links) {
        const row = element('li');
        row.append(control(node, `${direction} ${label} — ${nodeLabel(node)}`, false));
        if (pin !== null) row.append(` (pin ${pin})`);
        list.append(row);
      }
      section.append(list);
    }
    return section;
  }

  function select(id, focus) {
    const {node, incoming, outgoing, outgoingOmitted} = view.get(id);
    for (const button of controls.get(selectedId) ?? []) button.removeAttribute('aria-current');
    for (const button of controls.get(id)) button.setAttribute('aria-current', 'true');
    selectedId = id;
    const heading = element('h2', nodeLabel(node));
    heading.tabIndex = -1;
    detail.replaceChildren(heading, element('p', `${node.model} · ${node.type} · Revision ${node.revision}`),
      relationships('Incoming', incoming, 'No incoming links in this snapshot'),
      relationships('Outgoing', outgoing, outgoingOmitted ? 'Outgoing links outside this scope' :
        'No outgoing links in this snapshot'),
      element('pre', node.content));
    if (focus) heading.focus();
  }

  const definitions = element('section');
  definitions.id = 'snapshot-list';
  const list = element('ul');
  definitions.append(element('h2', 'Definitions'), list);
  const graph = element('section');
  graph.id = 'snapshot-graph';
  const authors = element('ul');
  graph.append(element('h2', 'Directed graph'), element('p', 'Arrows point from author to target.'), authors);
  for (const {node, outgoing} of view.values()) {
    const item = element('li');
    item.append(control(node, nodeLabel(node)));
    list.append(item);
    const author = element('li');
    author.append(control(node, nodeLabel(node)));
    if (outgoing.length) {
      const targets = element('ul');
      for (const link of outgoing) {
        const target = element('li', `→ ${link.label} `);
        target.append(control(link.node, nodeLabel(link.node)));
        targets.append(target);
      }
      author.append(targets);
    }
    authors.append(author);
  }
  container.append(definitions, detail, graph);
  select(snapshot.nodes[0].id, false);
}
