"""Real Chromium fetches through the production HTTP and CLI boundaries."""

import json
import socket
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading

from scripts.systura_viewer_http import ViewerHandler, ViewerServer
from scripts.systura_viewer_process import ReadAdapter
from tests.systura_fixtures import RepoFixture, tree_state
from tests.systura_viewer_barriers import cli_barrier


class EvidenceAgreementTests(RepoFixture):
    def test_target_revision_change_between_reads_disagrees(self):
        self.check_between_reads(True)

    def test_head_change_without_compared_value_change_agrees(self):
        self.check_between_reads(False)

    def test_full_refresh_replaces_disagreeing_evidence(self):
        self.check_between_reads(True, refresh=True)

    def check_between_reads(self, changed_revision, refresh=False):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        records = {'A': {}, 'B': {'links': [('Depends on', 'A@1', 'A')]}}
        self.repo.commit('committed active endpoints', records)
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        page = Path('viewer/index.html').read_text().replace('</body>', r"""
<script type="module">
const assert = (value, message) => { if (!value) throw Error(message); };
const byId = id => document.getElementById(id);
const wait = predicate => new Promise(resolve => {
  if (predicate()) return resolve();
  const observer = new MutationObserver(() => {
    if (predicate()) { observer.disconnect(); resolve(); }
  });
  observer.observe(document.body, {subtree: true, childList: true, attributes: true});
});
const ready = id => document.querySelector(`#${id}-observation [data-state="ready"]`);
const fields = container => Object.fromEntries([...container.querySelectorAll('dt')]
  .map(term => [term.textContent, term.nextElementSibling.textContent]));
let outcome;
try {
  await wait(() => ready('freshness'));
  [...document.querySelectorAll('#list button')]
    .find(button => button.textContent.startsWith('B:')).click();
  await wait(() => ready('detail-status'));
  const inspect = document.querySelector('#relationships [data-inspect-location]');
  const basisReady = () => byId('evidence-comparison').querySelector(
    '[data-role="basis-pane"] [data-state="ready"]');
  inspect.click();
  await wait(basisReady);
  const agreement = byId('evidence-agreement');
  const targetRow = [...agreement.querySelectorAll('h4')]
    .find(heading => heading.textContent === 'Target committed revision').parentElement;
  const statusPart = targetRow.querySelector('[data-read="status"]');
  const targetPart = targetRow.querySelector('[data-read="target"]');
  assert(statusPart.querySelector('p').textContent === '1', 'status retains earlier revision');
  assert(targetPart.querySelector('p').textContent === 'EXPECTED_REVISION', 'target has later revision');
  const heads = await (await fetch('/heads')).json();
  assert(heads.length === 2 && heads[0] !== heads[1], 'real commit between reads');
  assert(statusPart.textContent.includes(heads[0]) && !statusPart.textContent.includes(heads[1]),
    'status value keeps old HEAD provenance');
  assert(targetPart.textContent.includes(heads[1]) && !targetPart.textContent.includes(heads[0]),
    'target value keeps new HEAD provenance');
  assert(agreement.textContent.includes('EXPECTED_AGREEMENT'), 'agreement compares values not HEAD');
  assert(byId('evidence-comparison').querySelector('[data-role="current-target"] pre')
    .textContent.includes('Later committed target.'), 'current pane uses later literal text');
  const choices = byId('evidence-comparison').querySelectorAll('[data-role="basis-pane"] article button');
  for (const choice of choices) {
    choice.click();
    if (byId('evidence-comparison').querySelector('[data-role="retained-basis"] pre')
      .textContent.includes('Text.')) break;
  }
  assert(byId('evidence-comparison').querySelector('[data-role="retained-basis"] pre')
    .textContent.includes('Text.'), 'basis retains pinned content');
  RETRY_ACTION
  await wait(basisReady);
  assert(agreement.textContent.includes('Evidence reads agree on revisions and pin.'),
    'explicit retry gets agreeing observations');
  RETRY_COMPLETION
  outcome = 'PASS: app evidence attribution';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script></body>""")
        page = page.replace('RETRY_COMPLETION', "await wait(() => ready('freshness'));"
                            if refresh else '')
        page = page.replace('RETRY_ACTION', "byId('refresh').click();" if refresh
                            else 'inspect.click();')
        page = page.replace('EXPECTED_REVISION', '2' if changed_revision else '1')
        page = page.replace('EXPECTED_AGREEMENT', 'Evidence disagrees' if changed_revision
                            else 'Evidence reads agree on revisions and pin.').encode()
        heads = [head.strip()]
        checkpoints, errors, arguments = [], [], []

        class TestPageHandler(ViewerHandler):
            def do_POST(self):
                if self.path == '/test-result':
                    outcomes.append(self.rfile.read(int(self.headers['Content-Length'])).decode())
                    self.send_bytes(200, b'ok', 'text/plain')
                    completed.set()
                else:
                    super().do_POST()

            def do_GET(self):
                if self.path == '/heads':
                    self.send_bytes(200, json.dumps(heads).encode(), 'application/json')
                elif self.path == '/test-page':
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
                with tempfile.TemporaryDirectory() as profile, socket.socket() as listener:
                    listener.bind(('127.0.0.1', 0))
                    listener.listen()
                    listener.settimeout(15)
                    wrapper = Path(profile) / 'entry.py'
                    cli_barrier(wrapper, listener, report_arguments=True)
                    adapter.cli = wrapper

                    def entries():
                        try:
                            for index in range(18 if refresh else 13):
                                with listener.accept()[0] as connection:
                                    stream = connection.makefile('rb')
                                    stream.readline()
                                    args = json.loads(stream.readline())
                                    arguments.append(args)
                                    if index == 7:
                                        self.assertEqual(['node', '--state', 'head', '--content', '--', 'A'], args[2:])
                                        self.assertEqual(before, tree_state(self.repo.root))
                                        records['A'].update(revision=2 if changed_revision else 1,
                                                            body='Later committed target.')
                                        heads.append(self.repo.commit('between evidence reads', records).strip())
                                        checkpoints.append(tree_state(self.repo.root))
                                    connection.sendall(b'x')
                                    stream.close()
                        except Exception as error:
                            errors.append(str(error))

                    worker = threading.Thread(target=entries)
                    worker.start()
                    process = subprocess.Popen([
                        browser, '--headless', '--no-first-run',
                        '--disable-background-networking', f'--user-data-dir={profile}',
                        f'http://127.0.0.1:{server.server_port}/test-page',
                    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    try:
                        self.assertTrue(completed.wait(20), 'Browser did not report a result')
                        self.assertEqual(['PASS: app evidence attribution'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
                        worker.join(timeout=20)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual([], errors)
        self.assertFalse(worker.is_alive())
        self.assertEqual(['graph', 'validate', 'status', 'node', 'status']
                         + ['status', 'node', 'node', 'resolve']
                         + (['graph', 'node', 'status'] if refresh else [])
                         + ['status', 'node', 'node', 'resolve']
                         + (['validate', 'status'] if refresh else []),
                         [args[2] for args in arguments])
        self.assertEqual(checkpoints[0], tree_state(self.repo.root))
        self.assertEqual(heads[1], self.repo.git('rev-parse', 'HEAD').strip())
