"""Real Chromium fetches through the production HTTP and CLI boundaries."""

import json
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
from tests.systura_viewer_fixtures import with_rendered_visibility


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

    def test_missing_conflict_input_refresh_and_explicit_recovery(self):
        self.check_failed_refresh('invalid-conflict')

    def test_initial_failures_and_explicit_recovery(self):
        for error_code in ('writer-busy', 'recovery-required', 'invalid-conflict',
                           'unavailable-cli', 'timeout', 'disconnected'):
            with self.subTest(error_code=error_code):
                self.check_failed_refresh(error_code, scenario='initialModel')

    def test_initial_detail_failures_and_explicit_recovery(self):
        for error_code in ('writer-busy', 'recovery-required', 'invalid-conflict',
                           'unavailable-cli', 'timeout', 'disconnected'):
            with self.subTest(error_code=error_code):
                self.check_failed_refresh(error_code, scenario='initialDetail')

    def test_history_failures_and_explicit_recovery(self):
        for retained in (False, True):
            for error_code in ('writer-busy', 'recovery-required', 'invalid-conflict',
                               'unavailable-cli', 'timeout', 'disconnected'):
                with self.subTest(error_code=error_code, retained=retained):
                    self.check_failed_refresh(error_code, scenario='history', retained=retained)

    def test_historical_text_failures_and_explicit_recovery(self):
        for retained in (False, True):
            for error_code in ('writer-busy', 'recovery-required', 'invalid-conflict',
                               'unavailable-cli', 'timeout', 'disconnected'):
                with self.subTest(error_code=error_code, retained=retained):
                    self.check_failed_refresh(error_code, scenario='historicalText', retained=retained)

    def test_evidence_failures_and_explicit_recovery(self):
        for retained in (False, True):
            for error_code in ('writer-busy', 'recovery-required', 'invalid-conflict',
                               'unavailable-cli', 'timeout', 'disconnected'):
                with self.subTest(error_code=error_code, retained=retained):
                    self.check_failed_refresh(error_code, scenario='evidence', retained=retained)

    def test_basis_disconnection_and_explicit_recovery(self):
        for retained in (False, True):
            with self.subTest(retained=retained):
                self.check_failed_refresh('disconnected', scenario='basis', retained=retained)

    def test_basis_busy_and_explicit_recovery(self):
        for retained in (False, True):
            with self.subTest(retained=retained):
                self.check_failed_refresh('writer-busy', scenario='basis', retained=retained)

    def test_basis_unfinished_journal_and_explicit_recovery(self):
        for retained in (False, True):
            with self.subTest(retained=retained):
                self.check_failed_refresh('recovery-required', scenario='basis', retained=retained)

    def test_basis_missing_conflict_and_explicit_recovery(self):
        for retained in (False, True):
            with self.subTest(retained=retained):
                self.check_failed_refresh('invalid-conflict', scenario='basis', retained=retained)

    def test_basis_catalog_failure_and_explicit_recovery(self):
        for retained in (False, True):
            with self.subTest(retained=retained):
                self.check_failed_refresh('invalid-catalog', scenario='basis', retained=retained)

    def test_basis_service_failures_and_explicit_recovery(self):
        for error_code in ('unavailable-cli', 'timeout'):
            for retained in (False, True):
                with self.subTest(error_code=error_code, retained=retained):
                    self.check_failed_refresh(error_code, scenario='basis', retained=retained)

    def test_catalog_failures_and_explicit_recovery(self):
        cases = [('retainedModel', False), ('initialModel', False), ('initialDetail', False)]
        cases += [(region, retained) for region in ('history', 'historicalText', 'evidence')
                  for retained in (False, True)]
        for scenario, retained in cases:
            with self.subTest(scenario=scenario, retained=retained):
                self.check_failed_refresh('invalid-catalog', scenario, retained)

    def test_incompatible_output_and_explicit_recovery(self):
        cases = [('retainedModel', False), ('initialModel', False), ('initialDetail', False)]
        cases += [(region, retained) for region in ('history', 'historicalText', 'evidence', 'basis')
                  for retained in (False, True)]
        for scenario, retained in cases:
            with self.subTest(scenario=scenario, retained=retained):
                self.check_failed_refresh('incompatible-output', scenario, retained)

    def check_failed_refresh(self, error_code, scenario="retainedModel", retained=False):
        evidence = scenario in ("evidence", "basis")
        basis_only = scenario == "basis"
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('model', {'R1': {'links': [('Depends on', 'R2@1', 'R2')]}
                                 if evidence else {}, 'R2': {}})
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        completed = threading.Event()
        outcomes = []
        disconnected = threading.Event()
        basis_failure = threading.Event()
        held_lock = ExitStack()
        self.addCleanup(held_lock.close)
        journal = publish.journal_path(self.repo.root)
        catalog = self.repo.root / 'systura/decisions/requirements-index.tsv'
        catalog_text = catalog.read_text()
        config = json.dumps({'scenario': scenario, 'errorCode': error_code, 'retained': retained})
        scenarios = Path(__file__).with_name('systura_viewer_failure_scenarios.mjs').read_text()
        page = with_rendered_visibility(
            '<!doctype html><iframe id="app"></iframe><script type="module">'
            + f'const {{scenario, errorCode, retained}} = {config};\n'
            + scenarios + '</script>').encode()

        class TestPageHandler(ViewerHandler):
            def do_POST(self):
                if self.path == '/test-cli/remove':
                    if basis_only and error_code in ('writer-busy', 'recovery-required',
                                                     'unavailable-cli', 'timeout', 'invalid-conflict', 'invalid-catalog', 'incompatible-output'):
                        basis_failure.set()
                    elif error_code == 'writer-busy':
                        held_lock.enter_context(publish.operation_lock(adapter.root))
                    elif error_code == 'recovery-required':
                        journal.write_text('{}')
                    elif error_code == 'invalid-conflict':
                        conflict.unlink()
                    elif error_code == 'invalid-catalog':
                        catalog.write_text('malformed index\n')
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
                    basis_failure.clear()
                    held_lock.close()
                    if error_code == 'recovery-required':
                        # Only the fixture removes its journal; viewer reads must
                        # leave the unfinished publication untouched.
                        if journal.read_text() != '{}':
                            self.send_bytes(500, b'journal changed', 'text/plain')
                            return
                        journal.unlink()
                    if error_code == 'invalid-catalog':
                        if catalog.read_text() != 'malformed index\n':
                            self.send_bytes(500, b'catalog changed', 'text/plain')
                            return
                        catalog.write_text(catalog_text)
                    if error_code == 'invalid-conflict':
                        conflict.write_text(conflict_text)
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
                if basis_failure.is_set() and self.path.startswith('/api/resolve?'):
                    basis_failure.clear()
                    if error_code == 'writer-busy':
                        held_lock.enter_context(publish.operation_lock(adapter.root))
                    elif error_code == 'recovery-required':
                        journal.write_text('{}')
                    elif error_code == 'invalid-conflict':
                        conflict.unlink()
                    elif error_code == 'invalid-catalog':
                        catalog.write_text('malformed index\n')
                    else:
                        adapter.cli = failed_cli
                        if error_code == 'timeout':
                            adapter.runner.timeout = 0.5
                # Close real API connections without an HTTP response. Keep the
                # test control channel available for deterministic reconnection.
                if (disconnected.is_set() and self.path.startswith('/api/')
                        and (not basis_only or self.path.startswith('/api/resolve?'))):
                    self.close_connection = True
                    return
                if self.path == '/test-page':
                    self.send_bytes(200, page, 'text/html; charset=utf-8')
                else:
                    super().do_GET()

        conflict = self.repo.root.parent / 'viewer-conflicts.json'
        conflict_text = '{"format": "systura-conflicts/1", "conflicts": []}'
        conflict.write_text(conflict_text)
        adapter = ReadAdapter(self.repo.root, known_conflicts=[conflict]
                              if error_code == 'invalid-conflict' else [])
        cli = adapter.cli
        # Missing dependency state, not a replacement executable.
        failure_directory = tempfile.TemporaryDirectory()
        self.addCleanup(failure_directory.cleanup)
        failed_cli = Path(failure_directory.name) / 'cli.py'
        if error_code == 'incompatible-output':
            # Exercise the real CLI's successful non-JSON help output. This entry
            # changes argv, not stdout or HTTP responses; decode must reject it.
            failed_cli.write_text(
                'import runpy, sys\n'
                f'sys.path.insert(0, {str(cli.parent)!r})\n'
                f'sys.argv = [{str(cli)!r}, "--help"]\n'
                f'runpy.run_path({str(cli)!r}, run_name="__main__")\n')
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
                        self.assertEqual(['PASS: browser reads'], outcomes,
                                         '\n'.join(outcomes))
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
