"""Real Chromium fetches through the production HTTP and CLI boundaries."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading

from scripts.systura_viewer_http import ViewerHandler, ViewerServer
from scripts.systura_viewer_process import ReadAdapter
from tests.systura_fixtures import RepoFixture, tree_state


class BrowserChangesTests(RepoFixture):
    def test_external_changes_preserve_separate_observations(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('model', {'R1': {}, 'R2': {}})
        original_head = self.repo.git('rev-parse', 'HEAD')
        checkpoints = []
        repo = self.repo
        completed = threading.Event()
        outcomes = []
        armed = threading.Event()
        blocked = threading.Event()
        release = threading.Event()
        self.addCleanup(release.set)
        page = b'''<!doctype html><iframe src="/" id="app"></iframe>
<script type="module">
const assert = (value, message) => { if (!value) throw Error(message); };
const frame = document.querySelector('#app');
await new Promise(resolve => frame.addEventListener('load', resolve));
const doc = frame.contentDocument;
function until(predicate) {
  if (predicate()) return Promise.resolve();
  return new Promise(resolve => {
    const observer = new MutationObserver(() => {
      if (predicate()) { observer.disconnect(); resolve(); }
    });
    observer.observe(doc.body, {subtree: true, childList: true, characterData: true});
  });
}
let outcome;
try {
  await until(() => doc.querySelector('#list button'));
  const change = async phase => {
    const response = await fetch('/test-change/' + phase, {method: 'POST'});
    assert(response.ok, 'fixture phase failed: ' + phase);
    return response.text();
  };
  const counts = () => doc.querySelector('#list').textContent.includes('Showing 2 of 2');
  const open = id => [...doc.querySelectorAll('#relationships button')]
    .find(button => button.textContent === 'Open ' + id).click();
  const loaded = id => until(() => doc.querySelector('#detail h2')?.textContent === id);
  assert(counts(), 'initial counts');
  const graphObservation = doc.querySelector('#graph-observation').textContent;
  const newHead = await change('add');
  doc.querySelector('#list button').click();
  await loaded('R1');
  assert(doc.querySelector('#detail-node-observation').textContent.includes(newHead), 'new node provenance');
  assert(doc.querySelector('#graph-observation').textContent === graphObservation, 'old graph provenance');
  assert(doc.querySelector('#detail').textContent.includes('9007199254740993'), 'new exact pin');
  open('R3');
  await loaded('R3');
  assert(doc.querySelector('#detail-status').textContent.includes('Not in loaded list'), 'absent label');
  assert(counts(), 'added endpoint leaves counts unchanged');
  open('R1');
  await loaded('R1');
  doc.querySelector('#back').click();
  await loaded('R3');
  assert(counts(), 'Back reads absent endpoint without changing counts');
  await change('arm');
  doc.querySelector('#refresh').click();
  await change('blocked');
  const restoredHead = await change('restore');
  await until(() => doc.querySelector('#detail-node-observation').textContent.includes(restoredHead) && doc.querySelector('#freshness-observation [data-state="ready"]'));
  assert(doc.querySelector('#detail-status').textContent.includes('Not in loaded list'), 'refresh absent label');
  assert(doc.querySelector('#detail h2')?.textContent === 'R3', 'selection preserved');
  assert(doc.querySelector('#detail-node-observation').textContent.includes(restoredHead), 'refreshed node owns provenance');
  assert(doc.querySelector('#detail').textContent.includes('Restored detail'), 'current definition');
  assert(doc.querySelector('#list').textContent.includes('Showing 1 of 1'), 'detail does not change graph counts');
  assert(!doc.querySelector('#graph-observation').textContent.includes(restoredHead), 'graph retains earlier provenance');
  open('R1');
  await loaded('R1');
  await change('remove');
  open('R3');
  await until(() => doc.querySelector('#detail-node-observation').textContent.includes('unknown-id'));
  assert(!doc.querySelector('#detail h2'), 'removed endpoint has no old detail');
  assert(!doc.querySelector('#back').disabled, 'Back remains available');
  const removedRefreshHead = await change('arm-removed-refresh');
  doc.querySelector('#refresh').click();
  await change('blocked');
  await change('release-removed-refresh');
  await until(() => doc.querySelector('#graph-observation').textContent.includes(removedRefreshHead)
    && doc.querySelector('#detail-node-observation').textContent.includes(removedRefreshHead)
    && doc.querySelector('#freshness-observation [data-state="ready"]')
    && doc.querySelector('#detail-node-observation').textContent.includes('unknown-id'));
  assert(doc.querySelector('#graph-observation [data-state="ready"]'), 'new graph completed');
  assert(doc.querySelector('#list').textContent.includes('Showing 1 of 1'), 'replacement graph');
  assert(!doc.querySelector('#detail h2'), 'refresh absent selection has no old detail');
  doc.querySelector('#back').click();
  await loaded('R1');
  outcome = 'PASS: browser reads';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script>''' 

        class TestPageHandler(ViewerHandler):
            def send_bytes(self, status, body, content_type):
                if self.path == '/api/graph?state=working' and armed.is_set():
                    armed.clear()
                    blocked.set()
                    if not release.wait(10):
                        raise RuntimeError('Graph response barrier timed out')
                super().send_bytes(status, body, content_type)

            def do_POST(self):
                if self.path.startswith('/test-change/'):
                    if self.path == '/test-change/blocked':
                        self.send_bytes(200 if blocked.wait(10) else 500, b'barrier', 'text/plain')
                        return
                    if checkpoints:
                        assert checkpoints[-1] == (tree_state(repo.root), repo.git('rev-parse', 'HEAD'))
                    else:
                        assert repo.git('rev-parse', 'HEAD') == original_head
                    if self.path == '/test-change/add':
                        repo.commit('add endpoint', {
                            'R1': {'links': [('Depends on', 'R3@9007199254740993', 'R3')]},
                            'R2': {}, 'R3': {'revision': 9007199254740993}})
                    elif self.path == '/test-change/arm':
                        repo.commit('graph omits selection', {'R1': {}})
                        armed.set()
                    elif self.path == '/test-change/restore':
                        repo.commit('restore selection after graph read', {
                            'R1': {}, 'R3': {'body': 'Restored detail',
                                           'links': [('Depends on', 'R1@1', 'R1')]}})
                    elif self.path == '/test-change/remove':
                        repo.commit('remove endpoint', {'R1': {}})
                    elif self.path == '/test-change/arm-removed-refresh':
                        # A new HEAD distinguishes both reads from the earlier unknown-id.
                        repo.commit('refresh removed selection', {'R1': {'body': 'New graph read'}})
                        blocked.clear()
                        release.clear()
                        armed.set()
                    elif self.path == '/test-change/release-removed-refresh':
                        release.set()
                        self.send_bytes(200, b'released', 'text/plain')
                        return
                    else:
                        self.send_bytes(404, b'unknown phase', 'text/plain')
                        return
                    checkpoints.append((tree_state(repo.root), repo.git('rev-parse', 'HEAD')))
                    self.send_bytes(200, repo.git('rev-parse', 'HEAD').encode(), 'text/plain')
                    if self.path == '/test-change/restore':
                        release.set()
                elif self.path == '/test-result':
                    outcomes.append(self.rfile.read(int(self.headers['Content-Length'])).decode())
                    self.send_bytes(200, b'ok', 'text/plain')
                    completed.set()
                else:
                    super().do_POST()

            def do_GET(self):
                if self.path == '/test-page':
                    self.send_bytes(200, page, 'text/html; charset=utf-8')
                else:
                    super().do_GET()

        adapter = ReadAdapter(self.repo.root)
        self.addCleanup(adapter.close)
        with ViewerServer(adapter) as server:
            server.RequestHandlerClass = TestPageHandler
            thread = threading.Thread(target=server.serve_forever)
            thread.start()
            try:
                with tempfile.TemporaryDirectory() as profile:
                    process = subprocess.Popen([
                        browser, '--headless', '--no-first-run',
                        '--disable-background-networking', f'--user-data-dir={profile}',
                        f'http://127.0.0.1:{server.server_port}/test-page',
                    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    try:
                        self.assertTrue(completed.wait(20), 'Browser did not report a result')
                        self.assertEqual(['PASS: browser reads'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                release.set()
                server.shutdown()
                thread.join()
        self.assertEqual(5, len(checkpoints))
        self.assertEqual(checkpoints[-1], (tree_state(repo.root), repo.git('rev-parse', 'HEAD')))
