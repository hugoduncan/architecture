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


class BrowserEmptyTests(RepoFixture):
    def test_empty_model_search_and_refresh(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('empty model', {})
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        blocked = threading.Event()
        release = threading.Event()
        completed = threading.Event()
        outcomes = []
        page = rb'''<!doctype html><iframe src="/" id="app"></iframe>
<script type="module">
const assert = (value, message) => { if (!value) throw Error(message); };
const frame = document.querySelector('#app');
await new Promise(resolve => frame.addEventListener('load', resolve));
const doc = frame.contentDocument;
// Visibility is the rendered result (test review 13), not the `hidden` property.
const shown = item => item.checkVisibility({visibilityProperty: true, opacityProperty: true}) &&
  [...item.getClientRects()].some(box => box.width > 0 && box.height > 0);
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
  const barrier = await fetch('/test-control/blocked', {method: 'POST'});
  assert(barrier.ok, 'initial graph response is held');
  assert(doc.querySelector('#graph-observation [data-state="loading"]'), 'initial loading');
  assert(!doc.querySelector('#list').textContent, 'loading is not empty-model or no-match');
  assert(!doc.querySelector('#graph-observation dl, #graph-observation pre'), 'no invented provenance');
  assert(doc.querySelector('#graph-observation summary').textContent.includes('Requested state: working'),
    'loading summary identifies the request without result metadata');
  assert(doc.querySelector('#findings-attention-summary').textContent.includes('current attention counts unavailable'),
    'waiting freshness does not imply zero attention');
  assert(!doc.querySelector('#detail').textContent, 'no invented detail while loading');
  assert(doc.querySelector('#back').disabled, 'no history while loading');
  assert(!doc.querySelector('#refresh').disabled, 'refresh remains available');
  const checkOverviews = (state, text) => {
    const observation = doc.querySelector('#graph-observation').textContent;
    for (const mode of ['top-level', 'model-map']) {
      const control = doc.querySelector('#graph-mode');
      control.value = mode;
      control.dispatchEvent(new Event('change'));
      const panel = doc.getElementById(mode);
      assert(shown(panel) && panel.textContent.includes(text), mode + ': ' + text);
      assert(shown(doc.querySelector('#overview-observation')), 'overview provenance visible');
      assert(doc.querySelector('#overview-observation [data-state="' + state + '"]'),
        mode + ' has its graph observation state');
      assert(doc.querySelector('#graph-observation').textContent === observation,
        'mode change preserves graph observation');
      assert(!panel.querySelector('a'), 'no invented overview nodes');
      assert(!doc.querySelector('#detail').textContent, 'mode change invents no selection');
    }
  };
  checkOverviews('loading', 'unavailable: no graph result.');
  const released = await fetch('/test-control/release', {method: 'POST'});
  assert(released.ok, 'release initial response');
  await until(() => doc.querySelector('#freshness-observation [data-state="ready"]'));
  const checkEmpty = () => {
    assert(doc.querySelector('#findings-attention-summary').textContent.includes('Freshness observation (current): 0 need attention; 0 unknown'),
      'empty successful freshness supplies attributed zero counts');
    assert(doc.querySelector('#list').textContent.includes('Showing 0 of 0. Empty model.'), 'valid empty model');
    assert(!doc.querySelector('#list button'), 'no proposition controls');
    assert(!doc.querySelector('#detail').textContent, 'no invented detail');
    assert(doc.querySelector('#back').disabled, 'no history');
    assert(doc.querySelector('#detail-status').textContent === 'Select a proposition.', 'no missing-ID error');
    assert(doc.querySelector('#graph-observation').textContent.includes('complete graph read'), 'empty result has provenance');
    assert(!doc.querySelector('#graph-observation [data-state="failed"]'), 'empty is not failure');
    checkOverviews('ready', 'Empty model.');
  };
  checkEmpty();
  const search = doc.querySelector('#search');
  search.value = 'absent';
  search.dispatchEvent(new Event('input'));
  checkEmpty();
  assert(!doc.querySelector('#list').textContent.includes('No matches'), 'empty differs from no-match');
  doc.querySelector('#clear-search').click();
  assert(search.value === '', 'clear search');
  assert(doc.activeElement === search, 'clear returns focus');
  const previousObservation = doc.querySelector('#graph-observation').textContent;
  doc.querySelector('#refresh').click();
  await until(() => doc.querySelector('#graph-observation [data-state="loading"]'));
  await until(() => doc.querySelector('#freshness-observation [data-state="ready"]'));
  checkEmpty();
  assert(doc.querySelector('#graph-observation').textContent !== previousObservation, 'refresh supplies a new observation');
  outcome = 'PASS: browser reads';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script>''' 

        class TestPageHandler(ViewerHandler):
            def send_bytes(self, status, body, content_type):
                # Hold the real CLI response, not the browser clock or adapter.
                if self.path == '/api/graph?state=working' and not blocked.is_set():
                    blocked.set()
                    if not release.wait(15):
                        raise RuntimeError('Initial response barrier timed out')
                super().send_bytes(status, body, content_type)

            def do_POST(self):
                if self.path == '/test-control/blocked':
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
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
