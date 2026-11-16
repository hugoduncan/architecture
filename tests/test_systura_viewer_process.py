"""Viewer process boundary tests using real Git and child processes."""

import os
from pathlib import Path
import sys
import tempfile
import unittest

from scripts import systura_publish as publish
from scripts.systura_viewer_process import ReadAdapter, ReadFailure, ProcessRunner, canonical_root
from tests.systura_fixtures import RepoFixture, tree_state


class AdapterTests(RepoFixture):
    def setUp(self):
        super().setUp()
        self.repo.commit('model', {'R1': {'revision': 10**99 + 7},
                                   'R2': {'links': [('Depends on', 'R1@1', 'R1')]}})
        self.adapter = ReadAdapter(self.repo.root)
        self.addCleanup(self.adapter.close)

    def test_real_reads_and_literal_ids_preserve_repository(self):
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        graph = self.adapter.read('graph')
        detail = self.adapter.read('node', 'R1')
        self.assertEqual(graph['head'], detail['head'])
        self.assertEqual(10**99 + 7, detail['node']['revision'])
        self.assertEqual('R2', detail['incoming'][0]['source'])
        self.assertEqual([], detail['outgoing'])
        for ident in ('--help', '../outside', 'x;echo', '$(echo)'):
            with self.subTest(ident=ident):
                self.assertEqual('unknown-id', self.adapter.read('node', ident)['error']['code'])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))

    def test_invalid_requests_and_nested_root(self):
        for operation, ident in [('write', None), ('graph', 'R1'), ('node', ''),
                                 ('node', 'a b'), ('node', '[R1]'), ('node', '\0')]:
            with self.subTest(operation=operation, ident=ident), self.assertRaises(ReadFailure):
                self.adapter.read(operation, ident)
        with self.assertRaises(ReadFailure):
            canonical_root(self.repo.root / 'systura')
        self.assertEqual(self.repo.root.resolve(), canonical_root(self.repo.root / '.'))


    def test_busy_reads_preserve_diagnostics_and_repository(self):
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        with publish.operation_lock(self.repo.root):
            for operation, ident in [('graph', None), ('node', 'R1')]:
                with self.subTest(operation=operation):
                    result = self.adapter.read(operation, ident)
                    self.assertEqual('writer-busy', result['error']['code'])
                    self.assertIsNone(result['scope'])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
        self.assertEqual('complete', self.adapter.read('graph')['scope'])

    def test_unfinished_journal_is_not_repaired_by_reads(self):
        journal = publish.journal_path(self.repo.root)
        journal.write_text('{}')
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        for operation, ident in [('graph', None), ('node', 'R1')]:
            with self.subTest(operation=operation):
                result = self.adapter.read(operation, ident)
                self.assertEqual('recovery-required', result['error']['code'])
                self.assertIsNone(result['scope'])
                self.assertEqual('{}', journal.read_text())
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))


class RunnerTests(unittest.TestCase):
    def test_timeout_reaps_child_and_does_not_retry(self):
        with tempfile.TemporaryDirectory() as directory:
            marker = Path(directory) / 'pid'
            runner = ProcessRunner(timeout=0.5)
            self.addCleanup(runner.close)
            program = ('import os,time,pathlib; '
                       f'pathlib.Path({str(marker)!r}).write_text(str(os.getpid())); '
                       'time.sleep(60)')
            with self.assertRaises(ReadFailure) as raised:
                runner.run([sys.executable, '-c', program])
            self.assertEqual('timeout', raised.exception.code)
            with self.assertRaises(ProcessLookupError):
                os.kill(int(marker.read_text()), 0)

    def test_missing_executable_and_closed_admission(self):
        runner = ProcessRunner()
        with self.assertRaises(ReadFailure) as raised:
            runner.run(['/no/such/viewer-executable'])
        self.assertEqual('unavailable-cli', raised.exception.code)
        runner.close()
        with self.assertRaises(ReadFailure) as raised:
            runner.run([sys.executable, '-c', 'pass'])
        self.assertEqual('stopped', raised.exception.code)
