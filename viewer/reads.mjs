// Fixed same-origin reads. The service validates CLI data and preserves integers.
export class ReadError extends Error {
  constructor(code, message, cliResult = null) {
    super(message);
    this.name = 'ReadError';
    this.code = code;
    // Only a validated CLI envelope carries observation evidence.
    this.cliResult = cliResult;
  }
}

// A null transport disables network access. It reports no CLI observation.
// Injection also permits a host to supply its own real Fetch implementation.
export class ReadTransport {
  #fetch;

  constructor({fetch = globalThis.fetch?.bind(globalThis)} = {}) { this.#fetch = fetch; }

  get enabled() { return this.#fetch != null; }

  readRequest({operation, parameters}) {
    return this.read(readPath(operation, parameters));
  }

  async read(path) {
    if (!this.enabled) throw new ReadError('transport-disabled', 'Read transport is disabled.');
    let response;
    try {
      response = await this.#fetch(path, { cache: 'no-store', redirect: 'error' });
    } catch {
      throw new ReadError('disconnected', 'The local service could not be reached.');
    }
    let result;
    try {
      result = await response.json();
    } catch {
      throw new ReadError('incompatible-output', 'The service did not return JSON.');
    }
    if (result?.error && typeof result.error.code === 'string' &&
        typeof result.error.message === 'string') {
      throw new ReadError(result.error.code, result.error.message,
        result.format === 'systura/1' ? result : null);
    }
    if (!response.ok) {
      throw new ReadError('http-error', `The service returned HTTP ${response.status}.`);
    }
    if (result?.format !== 'systura/1') {
      throw new ReadError('incompatible-output', 'The service returned an unsupported result.');
    }
    return result;
  }
}

const transport = new ReadTransport();
const read = path => transport.read(path);

// URLSearchParams keeps authored IDs and exact decimal revisions as values.
export function readPath(operation, parameters = {}) {
  const query = new URLSearchParams(parameters).toString();
  return `/api/${operation}${query ? `?${query}` : ''}`;
}

export function readGraph(state = 'working') {
  return read(readPath('graph', { state }));
}

export function readNode(id, state = 'working') {
  return read(readPath('node', { id, state }));
}

export function readValidate(state = 'working') {
  return read(readPath('validate', { state }));
}

export function readStatus(id, state = 'working') {
  return read(readPath('status', { id, state }));
}

export function readAllStatus(state = 'working') {
  return read(readPath('status', { all: 'true', state }));
}

export function readHistory(id) {
  return read(readPath('history', { id }));
}

export function readResolve(id, revision) {
  return read(readPath('resolve', { id, revision }));
}

// Queue descriptors use the same fixed transport as individual read helpers.
export function readRequest({operation, parameters}) {
  return read(readPath(operation, parameters));
}
