import {edgeKey} from './edges.mjs';

const format = 'systura/decisions-snapshot/1';
const types = ['requirements', 'decisions', 'qualities'];
const kinds = ['addresses', 'depends-on', 'affects', 'refines', 'related-to', 'replaces'];
const scopes = ['active-sources', 'complete'];
const object = value => value !== null && typeof value === 'object' && !Array.isArray(value);
const text = value => typeof value === 'string';
const id = value => text(value) && value.length > 0 && !/[\s\[\]\0@]/u.test(value);
const decimal = value => text(value) && /^[1-9][0-9]{0,99}$/u.test(value);

function relativeLocation(value) {
  return text(value) && !/^[a-z]:|[\\\0]/iu.test(value) &&
    value.split('/').every(part => part !== '' && part !== '.' && part !== '..');
}

function requireField(condition, field) {
  if (!condition) throw new Error(`Invalid snapshot: ${field}.`);
}

function validateNode(node, index) {
  const label = `nodes[${index}]`;
  requireField(object(node), label);
  requireField(id(node.id), `${label}.id`);
  requireField(types.includes(node.type), `${label}.type`);
  requireField(['active', 'retired'].includes(node.lifecycle), `${label}.lifecycle`);
  requireField(decimal(node.revision), `${label}.revision`);
  for (const key of ['model', 'title', 'content']) {
    requireField(text(node[key]), `${label}.${key}`);
  }
  requireField(relativeLocation(node.location), `${label}.location`);
}

function validateEdge(edge, index, byId) {
  const label = `edges[${index}]`;
  requireField(object(edge), label);
  for (const key of ['source', 'target']) {
    requireField(byId.has(edge[key]), `${label}.${key} must name an included node`);
  }
  requireField(kinds.includes(edge.kind), `${label}.kind`);
  requireField(edge.pin === null ||
    (['addresses', 'depends-on'].includes(edge.kind) && decimal(edge.pin)), `${label}.pin`);
}

// Return the file unchanged, or reject it before any data can be rendered.
export function validateSnapshot(snapshot) {
  requireField(object(snapshot), 'expected a JSON object');
  if (snapshot.format !== format) throw new Error('Unsupported snapshot version.');
  requireField(scopes.includes(snapshot.scope), 'scope');
  requireField(Array.isArray(snapshot.nodes), 'nodes');
  requireField(Array.isArray(snapshot.edges), 'edges');

  const byId = new Map();
  for (const [index, node] of snapshot.nodes.entries()) {
    validateNode(node, index);
    requireField(!byId.has(node.id), `duplicate node ID ${node.id}`);
    byId.set(node.id, node);
  }
  const seenEdges = new Set();
  const targets = new Set();
  const activeOnly = snapshot.scope === 'active-sources';
  for (const [index, edge] of snapshot.edges.entries()) {
    validateEdge(edge, index, byId);
    const key = edgeKey(edge);
    requireField(!seenEdges.has(key), `duplicate edge ${key}`);
    requireField(!activeOnly || byId.get(edge.source).lifecycle === 'active',
      `active-sources has an edge from retired node ${edge.source}`);
    seenEdges.add(key);
    targets.add(edge.target);
  }
  if (activeOnly) {
    for (const node of snapshot.nodes) {
      requireField(node.lifecycle === 'active' || targets.has(node.id),
        `active-sources has retired node ${node.id} without an incoming edge`);
    }
  }
  return snapshot;
}
