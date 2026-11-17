"""App control overlap at real CLI entry, without replacement read results."""

import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import threading

from scripts.systura_viewer_http import ViewerHandler, ViewerServer
from scripts.systura_viewer_process import ReadAdapter
from tests.systura_fixtures import RepoFixture, tree_state
from tests.systura_viewer_barriers import cli_barrier


class HistoryOrderingTests(RepoFixture):
    def test_refresh_stales_queued_history(self):
        self.check_history_overlap('queued')

    def test_refresh_stales_in_flight_history(self):
        self.check_history_overlap('sent')

    def test_refresh_stales_queued_historical_text(self):
        self.check_history_overlap('queued', historical_text=True)

    def test_refresh_stales_in_flight_historical_text(self):
        self.check_history_overlap('sent', historical_text=True)

    def check_history_overlap(self, action, historical_text=False):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('model', {'R1': {}, 'R2': {}})
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        blocked = threading.Event()
        release = threading.Event()
        completed = threading.Event()
        outcomes, reads, arguments, errors = [], [], [], []
        armed = threading.Event()
        page = Path('viewer/index.html').read_text().replace('</body>', r"""
<script type="module">
const assert = (value, message) => { if (!value) throw Error(message); };
const wait = predicate => new Promise(resolve => {
  if (predicate()) return resolve();
  const observer = new MutationObserver(() => {
    if (predicate()) { observer.disconnect(); resolve(); }
  });
  observer.observe(document.body, {subtree: true, childList: true, attributes: true});
});
const ready = id => document.querySelector(`#${id}-observation [data-state="ready"]`);
const click = id => [...document.querySelectorAll('#list button')]
  .find(button => button.textContent.startsWith(id + ':')).click();
let outcome;
try {
  await wait(() => ready('freshness'));
  click('R1');
  await wait(() => ready('detail-status'));
  document.querySelector('#retained-history summary').click();
  PREPARE_HISTORY
  await fetch('/arm', {method: 'POST'});
  ACTION
  assert((await fetch('/blocked', {method: 'POST'})).ok, 'CLI entry barrier');
  QUEUE_HISTORY
  document.querySelector('#refresh').click();
  assert(!document.querySelector('#history-content article'), 'no premature history result');
  await fetch('/release', {method: 'POST'});
  await wait(() => ready('freshness') &&
    document.querySelector('#history-observation [data-state="stale"]'));
  assert(document.querySelector('#history-content article'), 'late history remains available');
  assert(document.querySelector('#history-observation').textContent.includes('Retained result state: retained'),
    'late history retains its own provenance');
  assert(!ready('history'), 'Refresh prevents a ready late history result');
  document.querySelector('#load-history').click();
  await wait(() => ready('history'));
  assert(document.querySelector('#history-content article'), 'explicit reload restores ready history');
  outcome = 'PASS';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/result', {method: 'POST', body: outcome});
</script></body>""")
        load = ("document.querySelector('#history-content button').click();"
                if historical_text else "document.querySelector('#load-history').click();")
        if historical_text:
            page = page.replace('#history-content article', '#historical-text-content article')
            page = page.replace('#history-observation', '#historical-text-observation')
            page = page.replace("ready('history')", "ready('historical-text')")
            page = page.replace("document.querySelector('#load-history').click();", load)
        page = page.replace('PREPARE_HISTORY',
                            "document.querySelector('#load-history').click();"
                            "await wait(() => ready('history'));" if historical_text else '')
        page = (page.replace('ACTION', "click('R1');" if action == 'queued'
                             else load)
                .replace('QUEUE_HISTORY', load
                         if action == 'queued' else '').encode())
        initial_reads = [
            '/api/graph?state=working', '/api/validate?state=working',
            '/api/status?all=true&state=working',
            '/api/node?id=R1&state=working', '/api/status?id=R1&state=working',
        ]
        if historical_text:
            initial_reads.append('/api/history?id=R1')
        retained_read = ('/api/resolve?id=R1&revision=1' if historical_text
                         else '/api/history?id=R1')
        expected_reads = ([ '/api/node?id=R1&state=working'] if action == 'queued' else []) + [
            retained_read, '/api/graph?state=working',
            '/api/node?id=R1&state=working', '/api/status?id=R1&state=working',
            '/api/validate?state=working', '/api/status?all=true&state=working',
            retained_read,
        ]

        class Handler(ViewerHandler):
            def do_GET(self):
                if self.path == '/test':
                    self.send_bytes(200, page, 'text/html')
                else:
                    if self.path.startswith('/api/'):
                        reads.append(self.path)
                    super().do_GET()

            def do_POST(self):
                if self.path == '/arm':
                    armed.set()
                    self.send_bytes(200, b'', 'text/plain')
                elif self.path == '/blocked':
                    self.send_bytes(200 if blocked.wait(10) else 500, b'', 'text/plain')
                elif self.path == '/release':
                    # No later request may reach HTTP while the first CLI is held.
                    if reads != initial_reads + expected_reads[:1]:
                        errors.append('concurrent browser sends: ' + repr(reads))
                    release.set()
                    self.send_bytes(200, b'', 'text/plain')
                elif self.path == '/result':
                    outcomes.append(self.rfile.read(int(self.headers['Content-Length'])).decode())
                    self.send_bytes(200, b'', 'text/plain')
                    completed.set()
                else:
                    super().do_POST()

        with tempfile.TemporaryDirectory() as temporary, socket.socket() as listener:
            listener.bind(('127.0.0.1', 0))
            listener.listen()
            listener.settimeout(15)
            wrapper = Path(temporary) / 'entry.py'
            cli_barrier(wrapper, listener, report_arguments=True)

            def entries():
                try:
                    for index in range(len(initial_reads) + len(expected_reads)):
                        with listener.accept()[0] as connection:
                            stream = connection.makefile('rb')
                            stream.readline()  # PID precedes the argument record.
                            arguments.append(json.loads(stream.readline()))
                            if index == len(initial_reads):
                                if not armed.is_set():
                                    raise AssertionError("Overlap read started before control action")
                                blocked.set()
                                if not release.wait(15):
                                    raise TimeoutError('Entry was not released')
                            connection.sendall(b'x')
                            stream.close()
                except Exception as error:
                    errors.append(str(error))

            adapter = ReadAdapter(self.repo.root)
            adapter.cli = wrapper
            worker = threading.Thread(target=entries)
            worker.start()
            with ViewerServer(adapter) as server:
                server.RequestHandlerClass = Handler
                serving = threading.Thread(target=server.serve_forever)
                serving.start()
                process = subprocess.Popen([
                    browser, '--headless', '--no-first-run', '--disable-background-networking',
                    f'--user-data-dir={temporary}/profile',
                    f'http://127.0.0.1:{server.server_port}/test',
                ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                try:
                    self.assertTrue(completed.wait(25), 'Browser did not report')
                    self.assertEqual(['PASS'], outcomes)
                finally:
                    release.set()
                    process.terminate()
                    process.wait(timeout=10)
                    adapter.close()
                    server.shutdown()
                    serving.join()
                    worker.join(timeout=20)
            self.assertFalse(worker.is_alive())
        self.assertEqual([], errors)
        self.assertEqual(initial_reads + expected_reads, reads)
        expected_operations = (['node'] if action == 'queued' else []) + [
            'history', 'graph', 'node', 'status', 'validate', 'status', 'history']
        if historical_text:
            expected_operations = ['resolve' if op == 'history' else op
                                   for op in expected_operations]
        self.assertEqual(['graph', 'validate', 'status', 'node', 'status']
                         + (['history'] if historical_text else []) + expected_operations, [args[2] for args in arguments])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
