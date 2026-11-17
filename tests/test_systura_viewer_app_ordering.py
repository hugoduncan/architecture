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


class AppOrderingTests(RepoFixture):
    def test_selection_drops_unsent_detail_behind_refresh(self):
        self.check_selection_overlap('refresh')

    def test_selection_discards_obsolete_sent_detail(self):
        self.check_selection_overlap('select')

    def check_selection_overlap(self, action):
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
  PREPARE
  const observed = [];
  const observer = new MutationObserver(() => {
    const heading = document.querySelector('#detail h2');
    if (heading) observed.push(heading.textContent);
  });
  observer.observe(document.querySelector('#detail'), {subtree: true, childList: true});
  await fetch('/arm', {method: 'POST'});
  ACTION
  assert((await fetch('/blocked', {method: 'POST'})).ok, 'CLI entry barrier');
  click('R2');
  assert(!document.querySelector('#detail h2'), 'old detail removed immediately');
  assert(document.querySelector('#detail-node-observation').textContent.includes('Waiting for earlier reads.'), 'new detail waits');
  await fetch('/release', {method: 'POST'});
  await wait(() => ready('detail-status'));
  assert(document.querySelector('#detail h2').textContent === 'R2', 'replacement detail');
  assert(!observed.includes('R1'), 'obsolete detail never displayed');
  assert(ready('structural') && ready('freshness'), 'findings completed');
  observer.disconnect();
  outcome = 'PASS';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/result', {method: 'POST', body: outcome});
</script></body>""")
        page = (page.replace('PREPARE', "click('R1'); await wait(() => ready('detail-status'));"
                             if action == 'refresh' else '')
                .replace('ACTION', "document.querySelector('#refresh').click();"
                         if action == 'refresh' else "click('R1');").encode())
        initial_reads = [
            '/api/graph?state=working', '/api/validate?state=working',
            '/api/status?all=true&state=working',
        ] + ([ '/api/node?id=R1&state=working', '/api/status?id=R1&state=working']
             if action == 'refresh' else [])
        expected_reads = ([
            '/api/graph?state=working', '/api/validate?state=working',
            '/api/status?all=true&state=working',
        ] if action == 'refresh' else ['/api/node?id=R1&state=working']) + [
            '/api/node?id=R2&state=working', '/api/status?id=R2&state=working',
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
        expected_operations = (['graph', 'validate', 'status', 'node', 'status']
                               if action == 'refresh' else ['node', 'node', 'status'])
        self.assertEqual(["graph", "validate", "status"]
                         + (["node", "status"] if action == "refresh" else [])
                         + expected_operations, [args[2] for args in arguments])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
