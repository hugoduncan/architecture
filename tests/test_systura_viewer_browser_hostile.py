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
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        hostile = ('<img src="https://example.invalid/authored" '
                   'onerror="window.authoredExecuted=true">'
                   '<script>window.authoredExecuted=true</script>'
                   '<a href="https://example.invalid/link">link</a>')
        self.repo.commit('hostile model', {'R1': {'title': hostile,
            'body': hostile + '\n[authored link](https://example.invalid/markdown)'}, 'R2': {}})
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
    observer.observe(doc.body, {subtree: true, childList: true, characterData: true});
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
  const successfulObservation = doc.querySelector('#graph-observation').textContent;
  const changed = await fetch('/test-invalid-pin', {method: 'POST'});
  assert(changed.ok, 'fixture edit');
  doc.querySelector('#refresh').click();
  await until(() => doc.querySelector('#detail-status').textContent.includes('invalid-catalog'));
  const diagnostics = JSON.parse(doc.querySelector('#detail pre').textContent);
  assert(diagnostics.some(item => item.message.includes('<svg/onload=window.authoredExecuted=true>')), 'literal hostile diagnostic');
  assert(doc.querySelector('#graph-status').textContent.includes('invalid-catalog'), 'graph failure');
  assert(!doc.querySelector('#detail h2'), 'no old detail on diagnostic failure');
  await new Promise(resolve => frame.contentWindow.requestAnimationFrame(() =>
    frame.contentWindow.requestAnimationFrame(resolve)));
  assert(!frame.contentWindow.authoredExecuted, 'no diagnostic script execution');
  assert(!doc.querySelector('#detail svg, #detail img, #detail script, #detail a, #graph-status img, #graph-status script, #graph-status a'),
    'no diagnostic active elements');
  assert(doc.querySelector('#graph-status').textContent.includes('stale'), 'stale list');
  assert(doc.querySelector('#graph-observation').textContent === successfulObservation,
    'successful graph provenance retained separately');
  for (const target of ['#graph-failure', '#detail']) {
    const text = doc.querySelector(target).textContent;
    assert(text.includes('scope') && text.includes('null') && text.includes('scope is unavailable'), 'honest failed scope');
    assert(text.includes('repository') && text.includes('head') && text.includes('state'), 'failed provenance');
    assert(text.includes('<svg/onload=window.authoredExecuted=true>'), 'literal failed diagnostic');
    assert(text.includes('location'), 'diagnostic location');
  }
  frame.contentWindow.location.reload();
  await new Promise(resolve => frame.addEventListener('load', resolve, {once: true}));
  doc = frame.contentDocument;
  await until(() => doc.querySelector('#graph-status').textContent.includes('invalid-catalog'));
  assert(!doc.querySelector('#list button'), 'initial failure has no selection');
  assert(doc.querySelector('#graph-failure pre').textContent.includes('<svg/onload=window.authoredExecuted=true>'), 'initial diagnostics available');
  assert(!doc.querySelector('#graph-failure svg'), 'initial diagnostic inert');
  assert(!doc.querySelector('#graph-observation').textContent, 'no invented successful observation');
  await fetch('/test-repair', {method: 'POST'});
  assert(doc.querySelector('#graph-status').textContent.includes('invalid-catalog'), 'no automatic recovery');
  doc.querySelector('#refresh').click();
  await until(() => doc.querySelector('#list button'));
  assert(!doc.querySelector('#graph-failure').textContent, 'failed observation cleared on retry');
  doc.querySelector('#list button').click();
  await until(() => doc.querySelector('#detail h2'));
  const resources = frame.contentWindow.performance.getEntriesByType('resource');
  assert(resources.some(entry => entry.name.includes('/api/node')), 'network observation includes detail');
  assert(resources.every(entry => new URL(entry.name).origin === location.origin),
    'only same-origin resources');
  outcome = 'PASS: browser reads';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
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
                server.shutdown()
                thread.join()
        self.assertEqual(1, len(diagnostic_state))
        self.assertNotEqual(before, diagnostic_state[0])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
