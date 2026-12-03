import {loadSnapshot, parseSnapshotSource} from './snapshot-source.mjs';
import {renderSnapshot} from './snapshot-view.mjs';

const sourceLabel = document.querySelector('#snapshot-source');
const status = document.querySelector('#snapshot-status');
const content = document.querySelector('#snapshot-content');

async function showSnapshot(search) {
  let snapshot;
  try {
    const {repo, ref, path} = parseSnapshotSource(search);
    sourceLabel.textContent = `Repository: ${repo} · Ref: ${ref} · Path: ${path}`;
    snapshot = await loadSnapshot(search);
  } catch (error) {
    status.textContent = error.message;
    return;
  }
  status.textContent = `Scope: ${snapshot.scope}.${snapshot.nodes.length ? '' : ' No definitions in this snapshot.'}`;
  document.querySelector('#snapshot-reports').hidden = false;
  renderSnapshot(content, snapshot);
}

await showSnapshot(location.search);
