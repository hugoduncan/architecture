import {validateSnapshot} from './snapshot.mjs';

const control = /[\u0000-\u001f\u007f-\u009f]/u;
const keys = ['repo', 'ref', 'path'];

function invalidSource(reason) {
  return new Error(`Invalid snapshot source: ${reason}.`);
}

function validBranch(ref) {
  return !ref.startsWith('-') && ref !== 'HEAD' && !ref.endsWith('.') &&
    !ref.includes('..') && !ref.includes('@{') && !/[ ~^:?*\[\\]/u.test(ref) &&
    ref.split('/').every(part => part && !part.startsWith('.') && !part.endsWith('.lock'));
}

// Decode strictly: URLSearchParams alone replaces malformed UTF-8 and escapes.
export function parseSnapshotSource(search) {
  const params = new Map();
  for (const pair of search.replace(/^\?/u, '').split('&')) {
    const separator = pair.indexOf('=');
    if (separator < 0) throw invalidSource('expected repo, ref and path parameters');
    let key, value;
    try {
      key = decodeURIComponent(pair.slice(0, separator).replaceAll('+', ' '));
      value = decodeURIComponent(pair.slice(separator + 1).replaceAll('+', ' '));
    } catch {
      throw invalidSource('malformed query encoding');
    }
    if (!keys.includes(key) || params.has(key) || !value || control.test(value)) {
      throw invalidSource('expected exactly one nonempty repo, ref and path');
    }
    params.set(key, value);
  }
  if (params.size !== keys.length) throw invalidSource('expected repo, ref and path parameters');
  const [repo, ref, path] = keys.map(key => params.get(key));
  const [owner, project, extra] = repo.split('/');
  if (extra !== undefined || !/^[a-z0-9]+(?:-[a-z0-9]+)*$/iu.test(owner) || owner.length > 39 ||
      !project || !/^[a-z0-9_.-]{1,100}$/iu.test(project) || project === '.' || project === '..') {
    throw invalidSource('expected a GitHub OWNER/PROJECT');
  }
  const commit = /^[0-9a-f]{40}$/iu.test(ref);
  if (!commit && !validBranch(ref)) throw invalidSource('expected a Git branch or full commit ID');
  const parts = path.split('/');
  if (path.includes('\\') || /^[a-z]:/iu.test(path) ||
      parts.some(part => !part || part === '.' || part === '..')) {
    throw invalidSource('expected a repository-relative file path');
  }
  const url = new URL(`https://api.github.com/repos/${repo}/contents/${parts.map(encodeURIComponent).join('/')}`);
  url.searchParams.set('ref', commit ? ref : `refs/heads/${ref}`);
  return {repo, ref, path, url: url.href};
}

export async function readSnapshotResponse(response) {
  if (!response.ok) throw new Error(`GitHub returned HTTP ${response.status} for the snapshot.`);
  let snapshot;
  try {
    const bytes = await response.arrayBuffer();
    snapshot = JSON.parse(new TextDecoder('utf-8', {fatal: true}).decode(bytes));
  } catch {
    throw new Error('Could not read the snapshot as UTF-8 JSON.');
  }
  return validateSnapshot(snapshot);
}

// Build the URL here too: the loader never accepts a caller-supplied fetch URL.
export async function loadSnapshot(search, {signal} = {}) {
  const source = parseSnapshotSource(search);
  let response;
  try {
    response = await fetch(source.url, {
      headers: {Accept: 'application/vnd.github.raw+json'},
      credentials: 'omit', redirect: 'error', cache: 'no-store', signal,
    });
  } catch {
    throw new Error('Could not fetch the snapshot from GitHub.');
  }
  return readSnapshotResponse(response);
}
