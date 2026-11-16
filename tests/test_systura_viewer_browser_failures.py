"""Real Chromium fetches through the production HTTP and CLI boundaries."""

import os
from contextlib import ExitStack
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import threading

from scripts import systura_publish as publish
from scripts.systura_viewer_http import ViewerHandler, ViewerServer
from scripts.systura_viewer_process import ReadAdapter
from tests.systura_fixtures import RepoFixture, tree_state
from tests.systura_viewer_barriers import cli_barrier


class BrowserFailureTests(RepoFixture):
    def test_unavailable_cli_refresh_and_explicit_recovery(self):
        self.check_failed_refresh('unavailable-cli')

    def test_timed_out_reads_and_explicit_recovery(self):
        self.check_failed_refresh('timeout')

    def test_disconnected_reads_and_explicit_recovery(self):
        self.check_failed_refresh('disconnected')

    def test_busy_cli_refresh_and_explicit_recovery(self):
        self.check_failed_refresh('writer-busy')

    def test_unfinished_journal_refresh_and_explicit_recovery(self):
        self.check_failed_refresh('recovery-required')

    def check_failed_refresh(self, error_code):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('model', {'R1': {}, 'R2': {}})
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        disconnected = threading.Event()
        held_lock = ExitStack()
        self.addCleanup(held_lock.close)
        journal = publish.journal_path(self.repo.root)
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
  const status = id => doc.querySelector(id).textContent;
  const control = async phase => {
    const response = await fetch('/test-cli/' + phase, {method: 'POST'});
    assert(response.ok, 'CLI configuration change');
  };
  doc.querySelector('#list button').click();
  await until(() => doc.querySelector('#detail h2'));
  const list = status('#list');
  const provenance = status('#graph-observation');
  await control('remove');
  doc.querySelector('#refresh').click();
  assert(!doc.querySelector('#detail h2'), 'refresh immediately invalidates detail');
  await until(() => status('#graph-status').includes('EXPECTED_ERROR') &&
    status('#detail-status').includes('EXPECTED_ERROR'));
  assert(status('#list') === list, 'failed read retains list, not empty model');
  assert(status('#graph-observation') === provenance, 'retained provenance');
  assert(status('#graph-status').includes('Retained list is stale'), 'explicit stale label');
  assert(status('#graph-status').includes('Retry with Refresh'), 'explicit retry');
  assert(status('#detail-status').includes('R1'), 'requested identity retained');
  assert(!doc.querySelector('#detail h2'), 'failed detail has no previous content');
  const cliFailure = ['writer-busy', 'recovery-required'].includes('EXPECTED_ERROR');
  for (const selector of ['#graph-failure', '#detail']) {
    const panel = doc.querySelector(selector);
    if (cliFailure) {
      assert(panel.textContent.includes('repository'), 'CLI failure preserves provenance');
      assert(panel.textContent.includes('Diagnostic scope is unavailable'), 'nullable CLI scope');
      assert(panel.querySelector('h3')?.textContent === 'Diagnostics' && panel.querySelector('pre'), 'CLI provenance and diagnostics');
      assert(!panel.textContent.includes('undefined'), 'no invented CLI fields');
    } else {
      assert(panel.childElementCount === 0, 'service failure has no observation or diagnostics');
    }
  }
  await control('restore');
  assert(status('#graph-status').includes('EXPECTED_ERROR'), 'restoration alone does not retry');
  assert(!doc.querySelector('#detail h2'), 'restoration alone does not restore detail');
  doc.querySelector('#refresh').click();
  await until(() => doc.querySelector('#detail h2')?.textContent === 'R1');
  assert(status('#graph-status').startsWith('Graph loaded.'), 'successful explicit recovery');
  assert(!status('#graph-status').includes('stale'), 'new observation is current');
  assert(status('#list') === list, 'recovered list');
  outcome = 'PASS: browser reads';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script>'''.replace(b'EXPECTED_ERROR', error_code.encode('ascii'))

        class TestPageHandler(ViewerHandler):
            def do_POST(self):
                if self.path == '/test-cli/remove':
                    if error_code == 'writer-busy':
                        held_lock.enter_context(publish.operation_lock(adapter.root))
                    elif error_code == 'recovery-required':
                        journal.write_text('{}')
                    elif error_code == 'disconnected':
                        disconnected.set()
                    else:
                        if error_code == 'timeout':
                            adapter.cli = failed_cli
                            adapter.runner.timeout = 0.5
                        else:
                            adapter.cli = failed_cli
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-cli/restore':
                    held_lock.close()
                    if error_code == 'recovery-required':
                        # Only the fixture removes its journal; viewer reads must
                        # leave the unfinished publication untouched.
                        if journal.read_text() != '{}':
                            self.send_bytes(500, b'journal changed', 'text/plain')
                            return
                        journal.unlink()
                    disconnected.clear()
                    adapter.cli = cli
                    adapter.runner.timeout = 30
                    self.send_bytes(200, b'ok', 'text/plain')
                elif self.path == '/test-result':
                    outcomes.append(self.rfile.read(int(self.headers['Content-Length'])).decode())
                    self.send_bytes(200, b'ok', 'text/plain')
                    completed.set()
                else:
                    super().do_POST()

            def do_GET(self):
                # Close real API connections without an HTTP response. Keep the
                # test control channel available for deterministic reconnection.
                if disconnected.is_set() and self.path.startswith('/api/'):
                    self.close_connection = True
                    return
                if self.path == '/test-page':
                    self.send_bytes(200, page, 'text/html; charset=utf-8')
                else:
                    super().do_GET()

        adapter = ReadAdapter(self.repo.root)
        cli = adapter.cli
        # Missing dependency state, not a replacement executable.
        failure_directory = tempfile.TemporaryDirectory()
        self.addCleanup(failure_directory.cleanup)
        failed_cli = Path(failure_directory.name) / 'cli.py'
        if error_code == 'timeout':
            barrier = socket.socket()
            self.addCleanup(barrier.close)
            barrier.bind(('127.0.0.1', 0))
            barrier.listen()
            cli_barrier(failed_cli, barrier)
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
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
