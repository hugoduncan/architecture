"""Authored text stays inert through real CLI, HTTP, and Chromium reads."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading

from scripts.systura_viewer_http import ViewerHandler, ViewerServer
from scripts.systura_viewer_process import ReadAdapter
from tests.systura_fixtures import RepoFixture, tree_state


class BrowserHostileTextTests(RepoFixture):
    def test_authored_title_and_definition_remain_inert(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file() or not shutil.which('node'):
            self.skipTest('Current Chromium and Node are required')
        hostile = ('<img src="https://example.invalid/authored" '
                   'onerror="window.authoredExecuted=true">'
                   '<script>window.authoredExecuted=true</script>'
                   '<a href="https://example.invalid/link">link</a>')
        self.repo.commit('hostile model', {'R1': {'revision': 9007199254740993, 'title': hostile,
            'body': hostile + '\n[authored link](https://example.invalid/markdown)',
            'links': [('Depends on', 'R2@9007199254740993', 'R2')]},
            'R2': {'revision': 9007199254740993, 'body': hostile}})
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        diagnostic_state = []
        page = b'''<!doctype html><iframe src="/" id="app"></iframe>
<script type="module">
const assert = (value, message) => { if (!value) throw Error(message); };
const frame = document.querySelector('#app');
await new Promise(resolve => frame.addEventListener('load', resolve));
let doc = frame.contentDocument;
function until(predicate) {
  if (predicate()) return Promise.resolve();
  return new Promise(resolve => {
    const observer = new MutationObserver(() => {
      if (predicate()) { observer.disconnect(); resolve(); }
    });
    observer.observe(doc.body, {subtree: true, childList: true, characterData: true, attributes: true});
  });
}
let outcome;
try {
  await until(() => doc.querySelector('#list button'));
  const hostile = '<img src="https://example.invalid/authored" ' +
    'onerror="window.authoredExecuted=true">' +
    '<script>window.authoredExecuted=true</scr' + 'ipt>' +
    '<a href="https://example.invalid/link">link</a>';
  assert(doc.querySelector('#list button').textContent.includes(hostile), 'literal title');
  doc.querySelector('#list button').click();
  await until(() => doc.querySelector('#detail h2'));
  assert(doc.querySelector('#detail').textContent.includes(hostile), 'literal definition');
  assert(doc.querySelector('#detail').textContent.includes(
    '[authored link](https://example.invalid/markdown)'), 'literal markdown');
  await new Promise(resolve => frame.contentWindow.requestAnimationFrame(() =>
    frame.contentWindow.requestAnimationFrame(resolve)));
  assert(!frame.contentWindow.authoredExecuted, 'no authored script execution');
  assert(!doc.querySelector('#list img, #list script, #list a, #detail img, #detail script, #detail a'),
    'no authored active elements');
  doc.querySelector('#retained-history summary').click();
  doc.querySelector('#load-history').click();
  await until(() => doc.querySelector('#history-observation [data-state="ready"]'));
  doc.querySelector('#history-content button').click();
  await until(() => doc.querySelector('#historical-text-observation [data-state="ready"]'));
  const historical = doc.querySelector('#historical-text-content');
  assert(historical.textContent.includes(hostile), 'literal hostile historical text');
  assert(historical.textContent.includes('R1@9007199254740993'), 'exact historical revision');
  assert(historical.textContent.includes('[authored link](https://example.invalid/markdown)'),
    'literal historical Markdown');
  assert(!historical.querySelector('img, script, a, svg'), 'no historical active elements');
  assert(!frame.contentWindow.authoredExecuted, 'no historical script execution');
  doc.querySelector('#relationships [data-inspect-location]').click();
  await until(() => doc.querySelector('[data-role="basis-pane"] [data-state="ready"]'));
  for (const selector of ['#evidence-source-content', '[data-role="retained-basis"]',
    '[data-role="current-pane"]']) {
    const pane = doc.querySelector(selector);
    assert(pane.textContent.includes(hostile), selector + ' literal hostile evidence');
    assert(!pane.querySelector('img, script, a, svg'), selector + ' no active elements');
    assert(pane.textContent.includes('9007199254740993'), selector + ' exact revision');
  }
  assert(doc.querySelector('#evidence-status-content').textContent.includes('9007199254740993'),
    'exact status pin');
  assert(doc.querySelector('#evidence-agreement').textContent.includes(
    'Evidence reads agree on revisions and pin.'), 'large revision agreement');
  assert(!frame.contentWindow.authoredExecuted, 'no evidence script execution');
  const controls = [...doc.querySelectorAll(
    'button, input, select, textarea, [role="button"], [role="checkbox"], [role="switch"]')];
  assert(controls.length > 20, 'loaded exploration, history, and evidence controls');
  for (const control of controls) {
    const label = control.getAttribute('aria-label') || control.textContent || control.value || '';
    assert(!/^(confirm|approve|publish|save|commit|write|update pin|no source change needed)\b/i.test(
      label.trim()), 'no judgment or write control: ' + label);
  }
  const checkboxes = [...doc.querySelectorAll('input[type="checkbox"]')];
  assert(checkboxes.length === 4 && checkboxes.every(control =>
    control.closest('#filter-type') || control.id === 'filter-attention'),
    'checkboxes are limited to read-only list filters');
  assert(!doc.querySelector('textarea, [role="checkbox"], [role="switch"]'),
    'no review confirmation inputs');
  assert(!doc.querySelector('form[action], [contenteditable="true"]'),
    'no submission or authored-content editing surface');
  doc.querySelector('#close-evidence').click();
  const successfulObservation = doc.querySelector('#graph-observation details pre').textContent;
  const changed = await fetch('/test-invalid-pin', {method: 'POST'});
  assert(changed.ok, 'fixture edit');
  doc.querySelector('#refresh').click();
  await until(() => doc.querySelector('#freshness-observation [data-state="failed"]'));
  assert(doc.querySelector('#detail h2'), 'earlier detail retained with stale provenance');
  for (const id of ['graph', 'detail-node', 'detail-status', 'structural', 'freshness']) {
    const region = doc.querySelector('#' + id + '-observation');
    assert(region.textContent.includes('invalid-catalog'), id + ' catalog error');
    assert(region.textContent.includes('stale'), id + ' stale result');
    assert(region.textContent.includes('Reported state: working'), id + ' reported state');
    assert(region.textContent.includes('<svg/onload=window.authoredExecuted=true>'),
      id + ' literal diagnostic');
    assert(!region.querySelector('svg, img, script, a'), id + ' inert diagnostic');
  }
  assert([...doc.querySelectorAll('#graph-observation details pre')]
    .some(pre => pre.textContent === successfulObservation), 'retained graph provenance');
  assert(!frame.contentWindow.authoredExecuted, 'no diagnostic script execution');
  frame.contentWindow.location.reload();
  await new Promise(resolve => frame.addEventListener('load', resolve, {once: true}));
  doc = frame.contentDocument;
  await until(() => doc.querySelector('#graph-observation').textContent.includes('invalid-catalog'));
  assert(!doc.querySelector('#list button'), 'initial failure has no selection');
  assert(doc.querySelector('#graph-observation').textContent.includes('<svg/onload=window.authoredExecuted=true>'), 'initial diagnostics available');
  assert(!doc.querySelector('#graph-observation svg'), 'initial diagnostic inert');
  assert(!doc.querySelector('#graph-observation').textContent.includes('Retained result'), 'no invented successful observation');
  await fetch('/test-repair', {method: 'POST'});
  assert(doc.querySelector('#graph-observation').textContent.includes('invalid-catalog'), 'no automatic recovery');
  doc.querySelector('#refresh').click();
  await until(() => doc.querySelector('#list button'));
  assert(!doc.querySelector('#graph-observation').textContent.includes('invalid-catalog'), 'failed observation cleared on retry');
  doc.querySelector('#list button').click();
  await until(() => doc.querySelector('#detail h2'));
  outcome = 'PASS: browser reads';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
document.body.dataset.outcome = outcome;
</script>''' 

        class TestPageHandler(ViewerHandler):
            def do_POST(self):
                if self.path == '/test-invalid-pin':
                    # A real malformed relationship makes the public CLI include
                    # authored text in its error message and diagnostics.
                    if tree_state(self_repo.root) != before:
                        self.send_bytes(500, b'repository changed during reads', 'text/plain')
                        return
                    self_repo.write({'R1': {'title': hostile, 'links': [
                        ('Depends on', 'R2@<svg/onload=window.authoredExecuted=true>', 'R2')]}, 'R2': {}})
                    diagnostic_state.append(tree_state(self_repo.root))
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-repair':
                    self_repo.git('restore', 'systura')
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

        self_repo = self.repo
        adapter = ReadAdapter(self.repo.root)
        self.addCleanup(adapter.close)
        with ViewerServer(adapter) as server:
            server.RequestHandlerClass = TestPageHandler
            thread = threading.Thread(target=server.serve_forever)
            thread.start()
            try:
                with tempfile.TemporaryDirectory() as profile:
                    result = subprocess.run([
                        'node', str(Path(__file__).resolve().parents[1] /
                                    'viewer/tests/hostile-network.mjs'),
                        browser, profile,
                        f'http://127.0.0.1:{server.server_port}/test-page',
                    ], capture_output=True, text=True, timeout=30)
                    self.assertEqual(0, result.returncode, result.stdout + result.stderr)
                    self.assertTrue(completed.is_set(), 'Browser did not report a result')
                    self.assertEqual(['PASS: browser reads'], outcomes)
                    self.assertIn('PASS: full-scenario page requests', result.stdout)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(1, len(diagnostic_state))
        self.assertNotEqual(before, diagnostic_state[0])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
