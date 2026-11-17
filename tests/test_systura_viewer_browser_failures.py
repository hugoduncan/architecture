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

    def test_missing_conflict_input_refresh_and_explicit_recovery(self):
        self.check_failed_refresh('invalid-conflict')

    def test_initial_failures_and_explicit_recovery(self):
        for error_code in ('writer-busy', 'recovery-required', 'invalid-conflict',
                           'unavailable-cli', 'timeout', 'disconnected'):
            with self.subTest(error_code=error_code):
                self.check_failed_refresh(error_code, initial=True)

    def test_initial_detail_failures_and_explicit_recovery(self):
        for error_code in ('writer-busy', 'recovery-required', 'invalid-conflict',
                           'unavailable-cli', 'timeout', 'disconnected'):
            with self.subTest(error_code=error_code):
                self.check_failed_refresh(error_code, initial_detail=True)

    def test_history_failures_and_explicit_recovery(self):
        for retained in (False, True):
            for error_code in ('writer-busy', 'recovery-required', 'invalid-conflict',
                               'unavailable-cli', 'timeout', 'disconnected'):
                with self.subTest(error_code=error_code, retained=retained):
                    self.check_failed_refresh(error_code, history=True, retained=retained)

    def test_historical_text_failures_and_explicit_recovery(self):
        for retained in (False, True):
            for error_code in ('writer-busy', 'recovery-required', 'invalid-conflict',
                               'unavailable-cli', 'timeout', 'disconnected'):
                with self.subTest(error_code=error_code, retained=retained):
                    self.check_failed_refresh(error_code, historical_text=True, retained=retained)

    def test_evidence_failures_and_explicit_recovery(self):
        for retained in (False, True):
            for error_code in ('writer-busy', 'recovery-required', 'invalid-conflict',
                               'unavailable-cli', 'timeout', 'disconnected'):
                with self.subTest(error_code=error_code, retained=retained):
                    self.check_failed_refresh(error_code, evidence=True, retained=retained)

    def test_basis_disconnection_and_explicit_recovery(self):
        for retained in (False, True):
            with self.subTest(retained=retained):
                self.check_failed_refresh('disconnected', evidence=True,
                                          retained=retained, basis_only=True)

    def test_basis_busy_and_explicit_recovery(self):
        for retained in (False, True):
            with self.subTest(retained=retained):
                self.check_failed_refresh('writer-busy', evidence=True,
                                          retained=retained, basis_only=True)

    def test_basis_unfinished_journal_and_explicit_recovery(self):
        for retained in (False, True):
            with self.subTest(retained=retained):
                self.check_failed_refresh('recovery-required', evidence=True,
                                          retained=retained, basis_only=True)

    def test_basis_missing_conflict_and_explicit_recovery(self):
        for retained in (False, True):
            with self.subTest(retained=retained):
                self.check_failed_refresh('invalid-conflict', evidence=True,
                                          retained=retained, basis_only=True)

    def test_basis_catalog_failure_and_explicit_recovery(self):
        for retained in (False, True):
            with self.subTest(retained=retained):
                self.check_failed_refresh('invalid-catalog', evidence=True,
                                          retained=retained, basis_only=True)

    def test_basis_service_failures_and_explicit_recovery(self):
        for error_code in ('unavailable-cli', 'timeout'):
            for retained in (False, True):
                with self.subTest(error_code=error_code, retained=retained):
                    self.check_failed_refresh(error_code, evidence=True,
                                              retained=retained, basis_only=True)

    def test_catalog_failures_and_explicit_recovery(self):
        cases = [{}, {'initial': True}, {'initial_detail': True}]
        for region in ('history', 'historical_text', 'evidence'):
            for retained in (False, True):
                cases.append({region: True, 'retained': retained})
        for options in cases:
            with self.subTest(options=options):
                self.check_failed_refresh('invalid-catalog', **options)

    def test_incompatible_output_and_explicit_recovery(self):
        cases = [({}, 'retained model'), ({'initial': True}, 'initial model'),
                 ({'initial_detail': True}, 'initial detail')]
        for region in ('history', 'historical_text', 'evidence'):
            for retained in (False, True):
                cases.append(({region: True, 'retained': retained},
                              f'{region} retained={retained}'))
        for retained in (False, True):
            cases.append(({'evidence': True, 'basis_only': True, 'retained': retained},
                          f'basis retained={retained}'))
        for options, label in cases:
            with self.subTest(region=label):
                self.check_failed_refresh('incompatible-output', **options)

    def check_failed_refresh(self, error_code, initial=False, initial_detail=False,
                             history=False, retained=False, historical_text=False, evidence=False, basis_only=False):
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
        catalog = self.repo.root / 'systura/requirements-index.tsv'
        catalog_text = catalog.read_text()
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
  const regions = ['graph', 'detail-node', 'detail-status', 'structural', 'freshness'];
  const observation = id => doc.querySelector(`#${id}-observation`);
  const state = (id, value) => observation(id).querySelector(`[data-state="${value}"]`);
  await until(() => state('freshness', 'ready'));
  const control = async phase => {
    const response = await fetch('/test-cli/' + phase, {method: 'POST'});
    assert(response.ok, 'CLI configuration change');
  };
  doc.querySelector('#list button').click();
  await until(() => state('detail-status', 'ready'));
  const list = doc.querySelector('#list').textContent;
  const detail = doc.querySelector('#detail').textContent;
  const provenance = regions.map(id => observation(id).querySelector('details').textContent);
  await control('remove');
  doc.querySelector('#refresh').click();
  await until(() => state('freshness', 'failed'));
  const cliFailure = ['writer-busy', 'recovery-required', 'invalid-conflict', 'invalid-catalog'].includes('EXPECTED_ERROR');
  regions.forEach((id, index) => {
    const panel = state(id, 'failed');
    assert(panel, id + ' failed');
    assert(panel.textContent.includes('EXPECTED_ERROR'), id + ' error code');
    assert(panel.textContent.includes('Retained result is stale.'), id + ' stale label');
    assert(panel.textContent.includes('Retained result state: working'), id + ' retained state');
    const disclosures = [...panel.querySelectorAll('details')];
    assert(disclosures.at(-1).textContent === provenance[index], id + ' retained provenance');
    assert(disclosures.length === (cliFailure ? 2 : 1), id + ' no invented failure provenance');
    if (!cliFailure) assert(panel.textContent.includes('Reported state: unavailable (service failure).'),
      id + ' service failure label');
  });
  assert(doc.querySelector('#list').textContent === list, 'failed read retains list');
  assert(doc.querySelector('#detail').textContent === detail, 'same identity retains detail');
  await control('restore');
  regions.forEach(id => assert(state(id, 'failed'), id + ' restoration alone does not retry'));
  doc.querySelector('#refresh').click();
  await until(() => state('freshness', 'ready'));
  regions.forEach(id => {
    assert(state(id, 'ready'), id + ' explicit recovery');
    assert(!observation(id).textContent.includes('Retained result is stale.'), id + ' current result');
  });
  assert(doc.querySelector('#list').textContent === list, 'recovered list');
  outcome = 'PASS: browser reads';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script>'''.replace(b'EXPECTED_ERROR', error_code.encode('ascii'))

        if initial:
            page = page.replace(b'<iframe src="/" id="app">', b'<iframe id="app">')
            page = page.replace(
                b"await new Promise(resolve => frame.addEventListener('load', resolve));",
                b"""await fetch('/test-cli/remove', {method: 'POST'});
await new Promise(resolve => {
  frame.addEventListener('load', resolve, {once: true});
  frame.src = '/';
});""")
            start = page.index(b"  const regions =")
            end = page.index(b"  outcome = 'PASS: browser reads';")
            page = page[:start] + b"""
  const regions = ['graph', 'structural', 'freshness'];
  const observation = id => doc.querySelector(`#${id}-observation`);
  const state = (id, value) => observation(id).querySelector(`[data-state="${value}"]`);
  await until(() => state('freshness', 'failed'));
  const cliFailure = ['writer-busy', 'recovery-required', 'invalid-conflict', 'invalid-catalog'].includes('EXPECTED_ERROR');
  regions.forEach(id => {
    const panel = state(id, 'failed');
    assert(panel, id + ' initial failure');
    assert(panel.textContent.includes('EXPECTED_ERROR'), id + ' error code');
    assert(!panel.textContent.includes('Retained result'), id + ' no invented retained result');
    assert(panel.querySelectorAll('details').length === (cliFailure ? 1 : 0),
      id + ' only real failure provenance');
    if (!cliFailure) assert(panel.textContent.includes('Reported state: unavailable (service failure).'),
      id + ' service failure label');
  });
  assert(!doc.querySelector('#list button'), 'no invented proposition');
  assert(!doc.querySelector('#detail pre'), 'no invented definition');
  const response = await fetch('/test-cli/restore', {method: 'POST'});
  assert(response.ok, 'restore dependency');
  regions.forEach(id => assert(state(id, 'failed'), id + ' restoration does not retry'));
  doc.querySelector('#refresh').click();
  await until(() => state('freshness', 'ready'));
  regions.forEach(id => assert(state(id, 'ready'), id + ' explicit recovery'));
  assert(doc.querySelector('#list button'), 'recovery supplies propositions');
""".replace(b'EXPECTED_ERROR', error_code.encode('ascii')) + page[end:]

        if initial_detail:
            start = page.index(b"  doc.querySelector('#list button').click();")
            end = page.index(b"  outcome = 'PASS: browser reads';")
            page = page[:start] + b"""
  const modelRegions = ['graph', 'structural', 'freshness'];
  const modelObservations = modelRegions.map(id => observation(id).textContent);
  const list = doc.querySelector('#list').textContent;
  await control('remove');
  doc.querySelector('#list button').click();
  await until(() => state('detail-status', 'failed'));
  const cliFailure = ['writer-busy', 'recovery-required', 'invalid-conflict', 'invalid-catalog'].includes('EXPECTED_ERROR');
  const detailRegions = ['detail-node', 'detail-status'];
  detailRegions.forEach(id => {
    const panel = state(id, 'failed');
    assert(panel, id + ' initial failure');
    assert(panel.textContent.includes('EXPECTED_ERROR'), id + ' error code');
    assert(!panel.textContent.includes('Retained result'), id + ' no invented retained result');
    assert(panel.querySelectorAll('details').length === (cliFailure ? 1 : 0),
      id + ' only real failure provenance');
    if (!cliFailure) assert(panel.textContent.includes('Reported state: unavailable (service failure).'),
      id + ' service failure label');
  });
  assert(!doc.querySelector('#detail pre'), 'no invented definition');
  assert(doc.querySelector('#list').textContent === list, 'model list unchanged');
  modelRegions.forEach((id, index) => {
    assert(state(id, 'ready'), id + ' remains ready');
    assert(observation(id).textContent === modelObservations[index], id + ' observation unchanged');
  });
  await control('restore');
  detailRegions.forEach(id => assert(state(id, 'failed'), id + ' restoration does not retry'));
  doc.querySelector('#refresh').click();
  await until(() => state('freshness', 'ready') && state('detail-status', 'ready'));
  detailRegions.forEach(id => assert(state(id, 'ready'), id + ' explicit recovery'));
  assert(doc.querySelector('#detail pre'), 'recovery supplies definition');
""".replace(b'EXPECTED_ERROR', error_code.encode('ascii')) + page[end:]

        if history or historical_text:
            start = page.index(b"  const list = doc.querySelector('#list').textContent;")
            end = page.index(b"  outcome = 'PASS: browser reads';")
            page = page[:start] + b"""
  const modelObservations = regions.map(id => observation(id).textContent);
  doc.querySelector('#retained-history').open = true;
  const load = () => doc.querySelector('#load-history').click();
  const content = () => doc.querySelector('#history-content').innerHTML;
  const retained = RETAINED;
  let previousContent, previousProvenance;
  if (retained) {
    load();
    await until(() => state('history', 'ready'));
    previousContent = content();
    previousProvenance = observation('history').querySelector('details').textContent;
  }
  await control('remove');
  load();
  await until(() => state('history', 'failed'));
  const panel = state('history', 'failed');
  const cliFailure = ['writer-busy', 'recovery-required', 'invalid-conflict', 'invalid-catalog'].includes('EXPECTED_ERROR');
  assert(panel.textContent.includes('EXPECTED_ERROR'), 'history error code');
  assert(panel.textContent.includes('Requested state: retained'), 'requested retained state');
  const disclosures = [...panel.querySelectorAll('details')];
  assert(disclosures.length === Number(cliFailure) + Number(retained), 'only actual provenance');
  if (retained) {
    assert(content() === previousContent, 'history content retained');
    assert(panel.textContent.includes('Retained result is stale.'), 'stale history label');
    assert(panel.textContent.includes('Retained result state: retained'), 'retained content state');
    assert(disclosures.at(-1).textContent === previousProvenance, 'retained provenance unchanged');
  } else {
    assert(!doc.querySelector('#history-content article'), 'no invented occurrence');
    assert(!panel.textContent.includes('Retained result'), 'no invented retained result');
  }
  if (!cliFailure) assert(panel.textContent.includes('Reported state: unavailable (service failure).'),
    'service failure has no invented CLI state');
  regions.forEach((id, index) => assert(observation(id).textContent === modelObservations[index],
    id + ' independent observation unchanged'));
  await control('restore');
  assert(state('history', 'failed'), 'restoration alone does not retry');
  load();
  await until(() => state('history', 'ready'));
  assert(doc.querySelector('#history-content article'), 'explicit recovery supplies occurrences');
  assert(!observation('history').textContent.includes('Retained result is stale.'), 'recovered current result');
""".replace(b'EXPECTED_ERROR', error_code.encode('ascii')).replace(
                b'RETAINED', b'true' if retained else b'false') + page[end:]

        if historical_text:
            # Use the same retained-read assertions for resolve, but load its real
            # history control first and keep that independent observation intact.
            start = page.index(b"  const modelObservations =")
            end = page.index(b"  outcome = 'PASS: browser reads';")
            scenario = page[start:end].replace(b"'history'", b"'historical-text'").replace(
                b"#history-content", b"#historical-text-content")
            scenario = scenario.replace(
                b"  const modelObservations = regions.map(id => observation(id).textContent);",
                b"""  doc.querySelector('#load-history').click();
  await until(() => state('history', 'ready'));
  regions.push('history');
  const modelObservations = regions.map(id => observation(id).textContent);""")
            scenario = scenario.replace(
                b"const load = () => doc.querySelector('#load-history').click();",
                b"const load = () => doc.querySelector('#history-content button').click();")
            page = page[:start] + scenario + page[end:]

        if evidence:
            start = page.index(b"  const list = doc.querySelector('#list').textContent;")
            end = page.index(b"  outcome = 'PASS: browser reads';")
            page = page[:start] + b"""
  const modelObservations = regions.map(id => observation(id).textContent);
  const inspect = () => doc.querySelector('#detail [data-inspect-location]').click();
  const parts = [
    [doc.querySelector('#evidence-status-observation'), doc.querySelector('#evidence-status-content')],
    [doc.querySelector('#evidence-source-observation'), doc.querySelector('#evidence-source-content')],
    [...doc.querySelector('[data-role="current-pane"]').children].slice(1),
    [...doc.querySelector('[data-role="basis-pane"]').children].slice(1),
  ];
  const frameState = (index, value) => parts[index][0].querySelector(`[data-state="${value}"]`);
  const retained = RETAINED;
  let content, provenance;
  if (retained) {
    inspect();
    await until(() => frameState(3, 'ready'));
    content = parts.map(part => part[1].textContent);
    provenance = parts.map(part => part[0].querySelector('details').textContent);
  }
  await control('remove');
  inspect();
  await until(() => frameState(2, 'failed'));
  const cliFailure = ['writer-busy', 'recovery-required', 'invalid-conflict', 'invalid-catalog'].includes('EXPECTED_ERROR');
  parts.slice(0, 3).forEach((part, index) => {
    const panel = frameState(index, 'failed');
    assert(panel && panel.textContent.includes('EXPECTED_ERROR'), 'evidence error ' + index);
    const disclosures = [...panel.querySelectorAll('details')];
    assert(disclosures.length === Number(cliFailure) + Number(retained), 'actual provenance ' + index);
    if (retained) {
      assert(part[1].textContent === content[index], 'retained evidence content ' + index);
      assert(panel.textContent.includes('Retained result is stale.'), 'stale evidence ' + index);
      assert(disclosures.at(-1).textContent === provenance[index], 'retained provenance ' + index);
    } else {
      assert(!part[1].querySelector('pre'), 'no invented evidence fields ' + index);
      assert(!panel.textContent.includes('Retained result'), 'no invented retained result ' + index);
    }
    if (!cliFailure) assert(panel.textContent.includes('Reported state: unavailable (service failure).'),
      'no invented CLI state ' + index);
  });
  assert(doc.querySelector('#evidence-agreement').textContent.includes('Evidence incomplete'),
    'failed status cannot use retained agreement inputs');
  if (retained) {
    assert(parts[3][1].textContent === content[3], 'skipped basis retains text');
    assert(parts[3][0].textContent.includes('Retained result is stale.'), 'skipped basis stale');
    assert(parts[3][0].querySelector('details').textContent === provenance[3], 'basis provenance unchanged');
  } else {
    assert(!parts[3][0].querySelector('[data-state]'), 'skipped basis has no read frame');
    assert(!parts[3][1].querySelector('pre'), 'no invented basis');
  }
  regions.forEach((id, index) => assert(observation(id).textContent === modelObservations[index],
    id + ' independent observation unchanged'));
  await control('restore');
  assert(frameState(2, 'failed'), 'restoration alone does not retry');
  inspect();
  await until(() => frameState(3, 'ready'));
  parts.forEach((part, index) => assert(frameState(index, 'ready'), 'explicit recovery ' + index));
  assert(doc.querySelector('#evidence-agreement').textContent.includes('Evidence reads agree'),
    'recovery uses new successful evidence');
""".replace(b'EXPECTED_ERROR', error_code.encode('ascii')).replace(
                b'RETAINED', b'true' if retained else b'false') + page[end:]

        if basis_only:
            start = page.index(b"  await until(() => frameState(2, 'failed'));")
            end = page.index(b"  regions.forEach((id, index) => assert(observation(id).textContent === modelObservations[index],", start)
            page = page[:start] + b"""
  await until(() => frameState(3, 'failed'));
  parts.slice(0, 3).forEach((part, index) => {
    assert(frameState(index, 'ready'), 'successful evidence input ' + index);
    assert(part[1].textContent.includes(index === 0 ? 'fresh' : 'R'), 'real evidence fields ' + index);
  });
  assert(doc.querySelector('#evidence-agreement').textContent.includes('Evidence reads agree'),
    'basis failure does not change agreement rows');
  const panel = frameState(3, 'failed');
  assert(panel.textContent.includes('EXPECTED_ERROR'), 'basis failure code');
  const cliFailure = ['writer-busy', 'recovery-required', 'invalid-conflict', 'invalid-catalog'].includes('EXPECTED_ERROR');
  assert(panel.textContent.includes('Requested state: retained'), 'basis requested state');
  assert(panel.textContent.includes('EXPECTED_ERROR' === 'invalid-catalog' ? 'Reported state: working' : cliFailure ? 'Reported state: null' :
    'Reported state: unavailable (service failure).'), 'actual basis failure state: ' + panel.textContent);
  assert(panel.querySelectorAll('details').length === Number(retained) + Number(cliFailure),
    'only actual basis provenance');
  if (retained) {
    assert(parts[3][1].textContent === content[3], 'failed basis retains literal text');
    assert(panel.textContent.includes('Retained result is stale.'), 'basis stale label');
    assert([...panel.querySelectorAll('details')].at(-1).textContent === provenance[3], 'basis retained provenance');
  } else {
    assert(!parts[3][1].querySelector('pre'), 'no invented basis text');
    assert(!panel.textContent.includes('Retained result'), 'no invented retained basis');
  }
""".replace(b'EXPECTED_ERROR', error_code.encode('ascii')) + page[end:]
            page = page.replace(b"assert(frameState(2, 'failed'), 'restoration alone does not retry');",
                                b"assert(frameState(3, 'failed'), 'restoration alone does not retry');")

        if error_code == 'invalid-catalog':
            # Check each failed region before fixture restoration. HEAD endpoint
            # and retained requests must not hide the CLI's working catalog state.
            check = b"""
  doc.querySelectorAll('[data-state="failed"]').forEach(panel => {
    assert(panel.textContent.includes('Reported state: working'),
      'catalog failure reports working state: ' + panel.textContent);
  });
"""
            if initial:
                page = page.replace(b"  const response = await fetch('/test-cli/restore'",
                                    check + b"  const response = await fetch('/test-cli/restore'")
            else:
                page = page.replace(b"  await control('restore');",
                                    check + b"  await control('restore');")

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
                        self.assertEqual(['PASS: browser reads'], outcomes)
                    finally:
                        process.terminate()
                        process.wait(timeout=10)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
