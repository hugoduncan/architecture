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


class EvidenceOrderingTests(RepoFixture):
    def test_close_discards_in_flight_status_and_drops_unsent_evidence(self):
        self.check_status_overlap('close')

    def test_same_key_inspect_supersedes_in_flight_status(self):
        self.check_status_overlap('same-key')

    def test_different_key_inspect_discards_in_flight_status(self):
        self.check_status_overlap('different-key')

    def test_different_key_inspect_clears_loaded_evidence_during_status(self):
        self.check_status_overlap('different-key', loaded=True)

    def test_different_key_inspect_clears_chosen_occurrence_during_status(self):
        self.check_status_overlap('different-key', loaded=True, choice=True)

    def test_same_key_inspect_retains_choice_after_replacement_completes(self):
        self.check_status_overlap('same-key', loaded=True, choice=True)

    def test_same_key_inspect_clears_choice_when_occurrence_set_changes(self):
        self.check_status_overlap('same-key', loaded=True, choice=True, changed_set=True)

    def test_refresh_retains_choice_after_evidence_reads_complete(self):
        self.check_status_overlap('same-key', loaded=True, choice=True, refresh=True)

    def check_status_overlap(self, action, loaded=False, choice=False, changed_set=False,
                             refresh=False):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('model', {'R1': {}, 'R2': {'links': [('Depends on', 'R1@1', 'R1')]}})
        if action == 'different-key':
            self.repo.commit('second edge', {
                'R1': {}, 'R2': {'links': [('Depends on', 'R1@1', 'R1')]},
                'R3': {'links': [('Depends on', 'R1@1', 'R1')]},
            })
        if choice:
            self.repo.commit('another exact basis at revision one', {
                'R1': {'body': 'Alternative retained basis.'},
                'R2': {'links': [('Depends on', 'R1@1', 'R1')]},
                'R3': {'links': [('Depends on', 'R1@1', 'R1')]},
            })
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        blocked = threading.Event()
        release = threading.Event()
        replacement_blocked = threading.Event()
        replacement_release = threading.Event()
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
  click('R2');
  await wait(() => ready('detail-status'));
  await fetch('/arm', {method: 'POST'});
  const inspect = document.querySelector('#detail [data-inspect-location]');
  inspect.click();
  assert((await fetch('/blocked', {method: 'POST'})).ok, 'CLI entry barrier');
  document.querySelector('#close-evidence').click();
  assert(document.querySelector('#evidence').hidden, 'Close hides evidence immediately');
  assert(document.activeElement === inspect, 'Close returns focus to Inspect');
  assert(!document.querySelector('#evidence-status-content').textContent, 'Close clears status');
  // A later model read proves the held response was consumed by the browser queue.
  click('R1');
  await fetch('/release', {method: 'POST'});
  await wait(() => ready('detail-status'));
  assert(document.querySelector('#detail').textContent.includes('R1'), 'new detail completes');
  assert(document.querySelector('#evidence').hidden, 'late status does not reopen evidence');
  assert(!document.querySelector('#evidence-status-content').textContent, 'late status discarded');
  assert(!document.querySelector('#evidence-source-content').textContent, 'no source evidence');
  assert(!document.querySelector('#evidence-agreement').textContent, 'no agreement after Close');
  outcome = 'PASS';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/result', {method: 'POST', body: outcome});
</script></body>""")
        if action == 'same-key':
            start = page.index("  document.querySelector('#close-evidence').click();")
            end = page.index("  outcome = 'PASS';", start)
            page = page[:start] + r"""
  inspect.click();
  assert(!document.querySelector('#evidence').hidden, 'same-key Inspect stays open');
  if (!document.querySelector('#evidence-source-content dl')) {
    assert(!document.querySelector('#evidence-status-content pre'),
      'no status fields before entry release');
  }
  await fetch('/release', {method: 'POST'});
  await wait(() => document.querySelector(
    '#evidence-comparison [data-role="basis-pane"] [data-state="ready"]'));
  assert(document.querySelector('#evidence-agreement').textContent.includes(
    'Evidence reads agree on revisions and pin.'), 'replacement evidence agrees');
  assert(document.querySelector('#evidence-source-content').textContent.includes('R2'),
    'replacement source completes');
  assert(document.querySelector('#evidence-comparison').textContent.includes('R1@1'),
    'replacement retained basis completes');
  document.querySelector('#close-evidence').click();
  assert(document.querySelector('#evidence').hidden, 'Close hides replacement evidence');
  assert(document.activeElement === inspect, 'Close restores latest Inspect focus');
""" + page[end:]
        if action == 'different-key':
            start = page.index("  document.querySelector('#close-evidence').click();")
            end = page.index("  outcome = 'PASS';", start)
            page = page[:start] + r"""
  const replacement = [...document.querySelectorAll('#freshness-content [data-inspect-location]')]
    .find(control => JSON.parse(control.dataset.edgeKey).source === 'R3');
  replacement.click();
  assert(!document.querySelector('#evidence').hidden, 'replacement stays open');
  assert(!document.querySelector('#evidence-status-content pre'), 'old status removed immediately');
  assert(!document.querySelector('#evidence-source-content dl'), 'old source removed immediately');
  await fetch('/release', {method: 'POST'});
  assert((await fetch('/replacement-blocked', {method: 'POST'})).ok, 'replacement CLI barrier');
  // Sending the replacement proves the old response was consumed. Its distinct
  // R2 status must not appear while the new R3 status is still held.
  assert(!document.querySelector('#evidence-status-content pre'), 'late old status discarded');
  assert(!document.querySelector('#evidence-source-content dl'), 'no obsolete endpoint result');
  await fetch('/replacement-release', {method: 'POST'});
  await wait(() => document.querySelector(
    '#evidence-comparison [data-role="basis-pane"] [data-state="ready"]'));
  assert(document.querySelector('#evidence-agreement').textContent.includes(
    'Evidence reads agree on revisions and pin.'), 'new edge agrees');
  assert(document.querySelector('#evidence-source-content').textContent.includes('R3'),
    'new source completes');
  assert(!document.querySelector('#evidence-status-content').textContent.includes('R2'),
    'status belongs only to new edge');
  document.querySelector('#close-evidence').click();
  assert(document.querySelector('#evidence').hidden, 'Close hides new evidence');
  const currentControl = [...document.querySelectorAll('#freshness-content [data-inspect-location]')]
    .find(control => JSON.parse(control.dataset.edgeKey).source === 'R3');
  assert(document.activeElement === currentControl, 'Close finds latest opening location and edge');
""" + page[end:]
        if loaded:
            page = page.replace("  await fetch('/arm', {method: 'POST'});", r"""
  document.querySelector('#detail [data-inspect-location]').click();
  await wait(() => document.querySelector(
    '#evidence-comparison [data-role="basis-pane"] [data-state="ready"]'));
  assert(document.querySelector('#evidence-source-content').textContent.includes('R2'),
    'old source loaded before overlap');
  assert(document.querySelector('#evidence-comparison [data-role="basis-pane"]').textContent
    .includes('R1@1'), 'old basis loaded before overlap');
  await fetch('/arm', {method: 'POST'});
""")
            page = page.replace("  const replacement =", r"""
  assert(document.querySelector('#evidence-source-content').textContent.includes('R2'),
    'same-key repeat retains old source while waiting');
  assert(document.querySelector('#evidence-comparison [data-role="basis-pane"]').textContent
    .includes('R1@1'), 'same-key repeat retains old basis while waiting');
  const replacement =""")
            if action == 'different-key':
                page = page.replace("  await fetch('/release', {method: 'POST'});", r"""
  assert(!document.querySelector('#evidence-comparison [data-role="basis-pane"]').textContent
    .includes('R1@1'), 'different key clears loaded basis immediately');
  await fetch('/release', {method: 'POST'});
""")
            page = page.replace("  await fetch('/replacement-release', {method: 'POST'});", r"""
  assert(!document.querySelector('#evidence-comparison [data-role="basis-pane"]').textContent
    .includes('R1@1'), 'late response cannot restore removed basis');
  await fetch('/replacement-release', {method: 'POST'});
""")
        if choice:
            page = page.replace("  await fetch('/arm', {method: 'POST'});", r"""
  const basis = document.querySelector('#evidence-comparison [data-role="basis-pane"]');
  const choices = basis.querySelectorAll('article button');
  assert(choices.length === 2, 'two real retained occurrences');
  assert(!basis.querySelector('[data-role="retained-basis"]'), 'no default choice');
  choices[1].click();
  const chosenText = basis.querySelector('[data-role="retained-basis"] pre').textContent;
  assert(basis.querySelectorAll('button[aria-pressed="true"]').length === 1,
    'one explicit choice');
  await fetch('/arm', {method: 'POST'});
""")
            page = page.replace('  const replacement =', r"""
  assert(basis.querySelector('[data-role="retained-basis"] pre').textContent === chosenText,
    'same-key repeat retains explicit choice while status is held');
  const replacement =""")
            if action == 'different-key':
                page = page.replace("  await fetch('/release', {method: 'POST'});", r"""
  assert(!basis.querySelector('[data-role="retained-basis"]'), 'different key clears choice');
  await fetch('/release', {method: 'POST'});
""")
            page = page.replace("  await fetch('/replacement-release', {method: 'POST'});", r"""
  assert(!basis.querySelector('[data-role="retained-basis"]'), 'late response cannot restore choice');
  await fetch('/replacement-release', {method: 'POST'});
""")
            page = page.replace("  assert(!document.querySelector('#evidence-status-content').textContent.includes('R2'),", r"""
  assert(basis.querySelectorAll('article button').length === 2,
    'replacement basis lists both occurrences');
  assert(!basis.querySelector('[data-role="retained-basis"]')
    && !basis.querySelector('button[aria-pressed="true"]'),
    'new edge does not inherit earlier edge choice');
  assert(!document.querySelector('#evidence-status-content').textContent.includes('R2'),""")
        if action == 'same-key' and choice:
            page = page.replace("  inspect.click();\n  assert", r"""
  assert(basis.querySelector('[data-role="retained-basis"] pre').textContent === chosenText,
    'held same-key read retains chosen text');
  inspect.click();
  assert""")
            page = page.replace("  document.querySelector('#close-evidence').click();", r"""
  assert(basis.querySelectorAll('article button').length === 2,
    'completed retry keeps both occurrences');
  assert(basis.querySelectorAll('button[aria-pressed="true"]').length === 1,
    'completed same-key retry retains explicit choice');
  assert(basis.querySelector('[data-role="retained-basis"] pre').textContent === chosenText,
    'completed retry retains the exact chosen content');
  document.querySelector('#close-evidence').click();
""")
        if changed_set:
            page = page.replace("  await fetch('/release', {method: 'POST'});", """
  assert((await fetch('/change-occurrences', {method: 'POST'})).ok,
    'external commit adds a retained occurrence while status is held');
  await fetch('/release', {method: 'POST'});
""")
            start = page.index("  assert(basis.querySelectorAll('article button').length === 2,\n    'completed retry")
            end = page.index("  document.querySelector('#close-evidence').click();", start)
            page = page[:start] + r"""
  assert(basis.querySelectorAll('article button').length === 3,
    'retry sees the changed retained occurrence set');
  assert(!basis.querySelector('button[aria-pressed="true"]')
    && !basis.querySelector('[data-role="retained-basis"]'),
    'changed occurrence set clears choice and exact content without a default');
  basis.querySelectorAll('article button')[0].click();
  assert(basis.querySelectorAll('button[aria-pressed="true"]').length === 1
    && basis.querySelector('[data-role="retained-basis"] pre'),
    'a new explicit choice shows exact content');
""" + page[end:]
        if refresh:
            page = page.replace("  inspect.click();", "  document.querySelector('#refresh').click();", 1)
            page = page.replace("  inspect.click();\n  assert", "  assert")
            page = page.replace("  await fetch('/release', {method: 'POST'});", r"""
  assert(basis.querySelector('[data-state="stale"]'), 'Refresh marks retained basis stale');
  assert(basis.textContent.includes('Waiting for earlier reads.'),
    'basis waits behind held evidence status');
  assert(basis.querySelector('[data-role="retained-basis"] pre').textContent === chosenText,
    'Refresh retains chosen basis while status is held');
  await fetch('/release', {method: 'POST'});
""")
            page = page.replace("  document.querySelector('#close-evidence').click();", """
  await wait(() => ready('freshness'));
  document.querySelector('#close-evidence').click();
""")
            page = page.replace("assert(document.activeElement === inspect,", "assert(document.activeElement === document.querySelector('#detail [data-inspect-location]'),")
        page = page.encode()
        initial_reads = [
            '/api/graph?state=working', '/api/validate?state=working',
            '/api/status?all=true&state=working',
            '/api/node?id=R2&state=working', '/api/status?id=R2&state=working',
        ]
        if loaded:
            initial_reads += [
                '/api/status?id=R2&state=working',
                '/api/node?id=R2&state=head', '/api/node?id=R1&state=head',
                '/api/resolve?id=R1&revision=1',
            ]
        expected_reads = [
            '/api/status?id=R2&state=working',
            '/api/node?id=R1&state=working', '/api/status?id=R1&state=working',
        ]

        if action == 'same-key':
            expected_reads = [
                '/api/status?id=R2&state=working',
                '/api/status?id=R2&state=working',
                '/api/node?id=R2&state=head', '/api/node?id=R1&state=head',
                '/api/resolve?id=R1&revision=1',
            ]

        if action == 'different-key':
            expected_reads = [
                '/api/status?id=R2&state=working',
                '/api/status?id=R3&state=working',
                '/api/node?id=R3&state=head', '/api/node?id=R1&state=head',
                '/api/resolve?id=R1&revision=1',
            ]

        if refresh:
            expected_reads = [
                '/api/graph?state=working',
                '/api/node?id=R2&state=working', '/api/status?id=R2&state=working',
                '/api/status?id=R2&state=working',
                '/api/node?id=R2&state=head', '/api/node?id=R1&state=head',
                '/api/resolve?id=R1&revision=1',
                '/api/validate?state=working', '/api/status?all=true&state=working',
            ]
        held_offset = 3 if refresh else 0
        repository = self.repo
        checkpoints = []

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
                elif self.path == '/change-occurrences':
                    checkpoints.append((tree_state(repository.root), repository.git('rev-parse', 'HEAD')))
                    repository.commit('third retained state at revision one', {
                        'R1': {'body': 'Third retained basis.'},
                        'R2': {'links': [('Depends on', 'R1@1', 'R1')]},
                        'R3': {'links': [('Depends on', 'R1@1', 'R1')]},
                    })
                    checkpoints.append((tree_state(repository.root), repository.git('rev-parse', 'HEAD')))
                    self.send_bytes(200, b'', 'text/plain')
                elif self.path == '/blocked':
                    self.send_bytes(200 if blocked.wait(10) else 500, b'', 'text/plain')
                elif self.path == '/release':
                    # No later request may reach HTTP while the first CLI is held.
                    if reads != initial_reads + expected_reads[:held_offset + 1]:
                        errors.append('concurrent browser sends: ' + repr(reads))
                    release.set()
                    self.send_bytes(200, b'', 'text/plain')
                elif self.path == '/replacement-blocked':
                    self.send_bytes(200 if replacement_blocked.wait(10) else 500, b'', 'text/plain')
                elif self.path == '/replacement-release':
                    replacement_release.set()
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
                            if index == len(initial_reads) + held_offset:
                                if not armed.is_set():
                                    raise AssertionError("Overlap read started before control action")
                                blocked.set()
                                if not release.wait(15):
                                    raise TimeoutError('Entry was not released')
                            if action == 'different-key' and index == len(initial_reads) + 1:
                                replacement_blocked.set()
                                if not replacement_release.wait(15):
                                    raise TimeoutError('Replacement entry was not released')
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
                    replacement_release.set()
                    process.terminate()
                    process.wait(timeout=10)
                    adapter.close()
                    server.shutdown()
                    serving.join()
                    worker.join(timeout=20)
            self.assertFalse(worker.is_alive())
        self.assertEqual([], errors)
        self.assertEqual(initial_reads + expected_reads, reads)
        commands = (['status', 'node', 'status'] if action == 'close' else
                    ['status', 'status', 'node', 'node', 'resolve'])
        if refresh:
            commands = ['graph', 'node', 'status', 'status', 'node', 'node',
                        'resolve', 'validate', 'status']
        initial_commands = ['graph', 'validate', 'status', 'node', 'status']
        if loaded:
            initial_commands += ['status', 'node', 'node', 'resolve']
        self.assertEqual(initial_commands + commands,
                         [args[2] for args in arguments])
        if changed_set:
            self.assertEqual((before, head), checkpoints[0])
            self.assertNotEqual(head, checkpoints[1][1])
            before, head = checkpoints[1]
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
