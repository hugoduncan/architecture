"""All public operation paths against real Git fixtures; no prefix adapters or mocks."""

import json
from pathlib import Path

from scripts import systura_publish as publish
import subprocess
import sys

from tests.systura_fixtures import CLEAN, D1, PinRepository, SCRIPTS, tree_state


class UnifiedOperationTests(PinRepository):
    def public(self, words, scope, effect):
        result = subprocess.run(
            [sys.executable, str(SCRIPTS / 'systura.py'), '--root', str(self.root), *words],
            cwd=self.outside, capture_output=True, text=True, timeout=15)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertEqual('', result.stderr)
        body = json.loads(result.stdout)
        self.assertEqual(('systura/2', scope, effect),
                         (body['format'], body['scope'], body['effect']))
        self.assertIsNone(body.get('error'), body)
        return body

    def test_read_operation_paths(self):
        cases = [
            (['decisions', 'review', 'current', 'D1'], 'current', 'node'),
            (['decisions', 'review', 'resolve', 'D1@1'], 'resolve', 'occurrences'),
            (['decisions', 'review', 'history', 'D1'], 'history', 'occurrences'),
            (['decisions', 'review', 'status', '--all'], 'relationship-freshness', 'dependencies'),
            (['decisions', 'review', 'find', 'D1', '--id'], 'find', 'results'),
            (['decisions', 'review', 'node', 'D1'], 'node', 'node'),
            (['decisions', 'review', 'graph'], 'complete', 'nodes'),
            (['decisions', 'review', 'validate'], 'validate', 'node_count'),
            (['decisions', 'relationships', 'check'], 'relationship-index', 'index_matches'),
        ]
        before = tree_state(self.root)
        for words, scope, field in cases:
            with self.subTest(words=words):
                body = self.public(words, scope, 'read')
                self.assertTrue(body[field], body)
        self.assertEqual(before, tree_state(self.root))

    def test_authoring_and_maintenance_preview_paths(self):
        cases = [
            (['decisions', 'review', 'pin', *CLEAN], 'pin'),
            (['decisions', 'review', 'revision', 'D1', '--non-material'], 'revision'),
            (['decisions', 'maintain', 'change', 'D1', '--title', 'Changed title',
              '--non-material'], 'change'),
            (['decisions', 'maintain', 'retire', 'D1'], 'retire'),
            (['decisions', 'maintain', 'reindex', '--non-material'], 'reindex'),
            (['decisions', 'relationships', 'build'], 'build'),
        ]
        before = tree_state(self.root)
        for words, scope in cases:
            with self.subTest(words=words):
                body = self.public(words, scope, 'preview')
                self.assertEqual(scope, body['operation']['name'])
                self.assertIn('changed', body)
        self.assertEqual(before, tree_state(self.root))

    def test_restore_path_with_committed_retired_record(self):
        self.public(['decisions', 'maintain', 'retire', 'D1', '--apply'], 'retire', 'write')
        self.commit()
        before = tree_state(self.root)
        body = self.public(['decisions', 'maintain', 'restore', 'D1'], 'restore', 'preview')
        self.assertEqual('restore', body['operation']['name'])
        self.assertIn(D1, body['changed'])
        self.assertEqual(before, tree_state(self.root))

    def test_init_marker_path_with_new_draft(self):
        path = 'systura/decisions/example/requirements/R5-new.md'
        self.write(path, '# R5 New requirement\n\n## Subject\n\nDraft.\n')
        before = tree_state(self.root)
        body = self.public(['decisions', 'review', 'init-marker', 'R5', '--path', path],
                           'init-marker', 'preview')
        self.assertIn(path, body['changed'])
        self.assertEqual(before, tree_state(self.root))

    def test_recovery_path_with_retained_journal(self):
        fixture = Path(__file__).parent / 'fixtures/systura/task024'
        state = json.loads((fixture / 'recovery-state.json').read_text())
        for name, content in state['initial_files'].items():
            self.write(name, publish.decode(content).decode())
        self.git('add', '-A')
        self.git('commit', '--allow-empty', '-qm', 'Retained recovery baseline')
        before = tree_state(self.root)
        for name, content in state['interrupted_files'].items():
            self.write(name, publish.decode(content).decode())
        journal = publish.journal_path(self.root)
        journal.write_bytes((fixture / 'unfinished-journal.json').read_bytes())
        body = self.public(['decisions', 'maintain', 'recover', '--apply'],
                           'recovery', 'recovery')
        self.assertEqual(sorted(state['expected_restored']), body['recovered'])
        self.assertEqual(before, tree_state(self.root))
        self.assertFalse(journal.exists())

    def test_literal_operands_and_global_values(self):
        before = tree_state(self.root)
        for operand in ('D1', '--help', '-h', '--option-like-id', 'review', 'maintain',
                        'relationships'):
            with self.subTest(operand=operand):
                result = subprocess.run(
                    [sys.executable, str(SCRIPTS / 'systura.py'),
                     '--root=ignored', '--root', str(self.root),
                     'decisions', 'review', 'current', '--', operand],
                    cwd=self.outside, capture_output=True, text=True, timeout=15)
                self.assertEqual('', result.stderr)
                body = json.loads(result.stdout)
                self.assertEqual('systura/2', body['format'])
                if operand == 'D1':
                    self.assertEqual(0, result.returncode, body)
                    self.assertEqual('D1', body['node']['id'])
                else:
                    self.assertEqual(2, result.returncode, body)
                    self.assertEqual('unknown-id', body['error']['code'])
                    self.assertIn(operand + ': unknown ID', body['error']['message'])
        self.assertEqual(before, tree_state(self.root))

    def test_repeated_conflict_globals_resolve_relative_to_caller(self):
        before = tree_state(self.root)
        for filename, ident in (('review', 'D1'), ('maintain', 'R1')):
            (self.outside / filename).write_text(json.dumps({
                'format': 'systura-conflicts/1',
                'conflicts': [{'id': ident, 'revision': 1, 'note': 'Caller assertion'}]}))
        for ident in ('D1', 'R1'):
            with self.subTest(ident=ident):
                result = subprocess.run(
                    [sys.executable, str(SCRIPTS / 'systura.py'), '--root', str(self.root),
                     '--known-conflict=review', '--known-conflict', 'maintain',
                     'decisions', 'review', 'resolve', ident + '@1'],
                    cwd=self.outside, capture_output=True, text=True, timeout=15)
                self.assertEqual(2, result.returncode, result.stdout)
                self.assertEqual('', result.stderr)
                body = json.loads(result.stdout)
                self.assertEqual('known-conflict', body['error']['code'])
                self.assertEqual(ident, body['error']['detail']['id'])
        self.assertEqual(before, tree_state(self.root))
