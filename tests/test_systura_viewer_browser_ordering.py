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


class BrowserOrderingTests(RepoFixture):
    def test_late_success_cannot_replace_new_selection(self):
        self.check_late_response(False)

    def test_late_error_cannot_replace_new_selection(self):
        self.check_late_response(True)

    def test_late_back_cannot_replace_new_selection(self):
        self.check_late_response(False, back=True)

    def test_late_refresh_cannot_replace_new_observations(self):
        self.check_late_response(False, refresh=True)

    def test_late_refresh_error_cannot_replace_new_observations(self):
        self.check_late_response(False, refresh=True, refresh_error=True)

    def check_late_response(self, missing, back=False, refresh=False, refresh_error=False):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('model', {'R1': {}, 'R2': {}})
        armed = threading.Event()
        blocked = threading.Event()
        release = threading.Event()
        self.addCleanup(release.set)
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        delayed_responses = []
        expected_states = [before]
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
  const control = async phase => {
    const response = await fetch('/test-control/' + phase, {method: 'POST'});
    assert(response.ok, phase);
  };
  BEFORE_ARM
  await control('arm');
  START_READ
  await control('blocked');
  doc.querySelectorAll('#list button')[1].click();
  await until(() => doc.querySelector('#detail h2')?.textContent === 'R2');
  const detail = doc.querySelector('#detail').textContent;
  const status = doc.querySelector('#detail-status').textContent;
  // Wait for the browser to consume the released HTTP body, not just for the
  // server to write it. Two frame turns let fetch continuations render.
  const consumed = new Promise(resolve => {
    const observer = new frame.contentWindow.PerformanceObserver(list => {
      if (list.getEntries().some(entry => entry.name.endsWith('/api/node?id=R1'))) {
        observer.disconnect(); resolve();
      }
    });
    observer.observe({type: 'resource'});
  });
  await control('release');
  await consumed;
  await new Promise(resolve => frame.contentWindow.requestAnimationFrame(() =>
    frame.contentWindow.requestAnimationFrame(resolve)));
  assert(doc.querySelector('#detail').textContent === detail, 'late response preserves newer detail');
  assert(doc.querySelector('#detail-status').textContent === status, 'late response preserves newer status');
  doc.querySelector('#back').click();
  await until(() => doc.querySelector('#detail-status').textContent.includes('BACK_RESULT'));
  outcome = 'PASS: browser reads';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script>'''.replace(b'BACK_RESULT', b'unknown-id' if missing else b'Loaded R1.')
        page = page.replace(b'BEFORE_ARM', b'''
  doc.querySelectorAll('#list button')[0].click();
  await until(() => doc.querySelector('#detail h2')?.textContent === 'R1');
  doc.querySelectorAll('#list button')[1].click();
  await until(() => doc.querySelector('#detail h2')?.textContent === 'R2');
''' if back else b'')
        page = page.replace(b'START_READ',
                            b"doc.querySelector('#back').click();" if back else
                            b"doc.querySelectorAll('#list button')[0].click();")

        if refresh:
            page = page.replace(b"await control('arm');", b"""
  doc.querySelectorAll('#list button')[0].click();
  await until(() => doc.querySelector('#detail h2')?.textContent === 'R1');
  await control('arm');
""")
            page = page.replace(
                b"doc.querySelectorAll('#list button')[0].click();\n  await control('blocked');",
                b"doc.querySelector('#refresh').click();\n  await control('blocked');")
            page = page.replace(
                b"doc.querySelectorAll('#list button')[1].click();\n  await until(() => doc.querySelector('#detail h2')?.textContent === 'R2');",
                b"""await control('edit');
  doc.querySelector('#refresh').click();
  await until(() => doc.querySelector('#detail h2')?.textContent === 'R1');
  assert(doc.querySelectorAll('#list button').length === 3, 'new graph loaded');
  const list = doc.querySelector('#list').textContent;
  const observation = doc.querySelector('#graph-observation').textContent;
  const graphStatus = doc.querySelector('#graph-status').textContent;""")
            page = page.replace(b"/api/node?id=R1", b"/api/graph")
            page = page.replace(
                b"doc.querySelector('#back').click();\n  await until(() => doc.querySelector('#detail-status').textContent.includes('Loaded R1'));",
                b"""assert(doc.querySelector('#list').textContent === list, 'late graph preserves newer list');
  assert(doc.querySelector('#graph-observation').textContent === observation, 'late graph preserves provenance');
  assert(doc.querySelector('#graph-status').textContent === graphStatus, 'late graph preserves status');""")

        repo = self.repo

        class TestPageHandler(ViewerHandler):
            def send_bytes(self, status, body, content_type):
                if (self.path == ('/api/graph' if refresh else '/api/node?id=R1')
                        and armed.is_set() and not blocked.is_set()):
                    delayed_responses.append((status, body))
                    blocked.set()
                    if not release.wait(15):
                        raise RuntimeError('Response barrier timed out')
                super().send_bytes(status, body, content_type)

            def do_POST(self):
                if self.path == '/test-control/arm':
                    if refresh_error:
                        adapter.cli = repo.root / 'absent-cli.py'
                    armed.set()
                    if missing:
                        repo.write({'R2': {}})
                        expected_states.append(tree_state(repo.root))
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-control/edit':
                    adapter.cli = cli
                    repo.write({'R1': {}, 'R2': {}, 'R3': {}})
                    expected_states.append(tree_state(repo.root))
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-control/blocked':
                    ready = blocked.wait(10)
                    self.send_bytes(200 if ready else 500, b'barrier', 'text/plain')
                elif self.path == '/test-control/release':
                    release.set()
                    self.send_bytes(200, b'ok', 'text/plain')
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
        cli = adapter.cli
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
        if refresh_error:
            self.assertEqual(1, len(delayed_responses))
            self.assertEqual(503, delayed_responses[0][0])
            self.assertIn(b'unavailable-cli', delayed_responses[0][1])
        self.assertEqual(expected_states[-1], tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
