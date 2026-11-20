"""Explicit protocol grammar and pre-admission behavior; real processes, no mocks."""

import json
import subprocess
import sys
import tempfile
import unittest

from scripts import systura_maintain, systura_publish as publish
from scripts import systura_relationships, systura_review
from tests.systura_fixtures import MAINTAIN, RELATIONSHIPS, REVIEW, RepoFixture, tree_state

ENTRIES = ((REVIEW, systura_review, 'graph'),
           (MAINTAIN, systura_maintain, 'recover'),
           (RELATIONSHIPS, systura_relationships, 'check'))


def invalid(operation):
    return ([], [operation], ['entities', operation], ['unknown', operation],
            [operation, 'decisions'], ['--protocol', 'decisions', operation],
            ['decisions', 'unknown'], ['decisions', '--root', '.', operation],
            ['decisions', operation, '--known-conflict', 'absent'])


def call(script, root, args):
    return subprocess.run([sys.executable, str(script), '--root', str(root), *args],
                          cwd=root, capture_output=True, text=True, timeout=10)


class ProtocolGrammarTests(unittest.TestCase):
    def test_rejects_unscoped_and_invalid_requests_outside_git(self):
        with tempfile.TemporaryDirectory() as root:
            for script, _, operation in ENTRIES:
                for args in invalid(operation):
                    with self.subTest(script=script.name, args=args):
                        result = call(script, root, args)
                        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
                        body = json.loads(result.stdout)
                        self.assertEqual(('systura/2', 'usage', None),
                                         (body['format'], body['error']['code'], body['repository']))
                        self.assertEqual('', result.stderr)

    def test_help_precedes_validation_but_not_delimiter(self):
        with tempfile.TemporaryDirectory() as root:
            for script, _, operation in ENTRIES:
                for flag in ('-h', '--help'):
                    for args in ([flag], ['decisions', flag], ['decisions', operation, flag],
                                 ['entities', 'bad', flag]):
                        result = call(script, root, args)
                        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
                        self.assertIn('[GLOBAL_OPTIONS] decisions OPERATION', result.stdout)
                        self.assertIn('not implemented', result.stdout)
                result = call(script, root, ['decisions', operation, '--', '--help'])
                self.assertEqual(2, result.returncode)
                json.loads(result.stdout)

    def test_globals_and_literal_operands_are_preserved(self):
        for _, module, operation in ENTRIES:
            args = module.arguments(['--root', '/tmp', '--known-conflict', 'a',
                                     '--known-conflict', 'b', 'decisions', operation,
                                     *(['--apply'] if operation == 'recover' else [])])
            self.assertEqual(['a', 'b'], args.known_conflict)
            self.assertEqual('/tmp', str(args.root))
            self.assertEqual(operation, getattr(args, 'command', getattr(args, 'operation', None)))
        for literal in ('decisions', 'entities', '--help'):
            for module, operation in ((systura_review, 'node'), (systura_maintain, 'retire')):
                args = module.arguments(['decisions', operation, '--', literal])
                self.assertEqual(literal, args.id)


class ProtocolAdmissionTests(RepoFixture):
    def test_usage_and_help_precede_locks_journals_and_conflict_reads(self):
        root = self.repo.root
        self.repo.commit('model', {'R1': {'title': 'Need'}})
        (root / 'malformed.json').write_text('{')
        before = tree_state(root)
        journal = publish.journal_path(root)
        lock = journal.with_suffix('.lock')
        self.assertFalse(lock.exists())
        for script, _, operation in ENTRIES:
            self.assertEqual('usage', json.loads(call(script, root, [operation]).stdout)['error']['code'])
        self.assertFalse(lock.exists())
        journal.write_bytes(b'invalid journal')
        with publish.operation_lock(root):
            identity = (lock.stat().st_dev, lock.stat().st_ino)
            for script, _, operation in ENTRIES:
                for args in invalid(operation):
                    for conflict in ('absent', 'malformed.json'):
                        result = call(script, root, ['--known-conflict', str(root / conflict), *args])
                        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
                        self.assertEqual('usage', json.loads(result.stdout)['error']['code'])
                for flag in ('-h', '--help'):
                    result = call(script, root, ['--known-conflict', str(root / 'absent'), 'entities', flag])
                    self.assertEqual(0, result.returncode)
            self.assertEqual(identity, (lock.stat().st_dev, lock.stat().st_ino))
        self.assertEqual(b'invalid journal', journal.read_bytes())
        self.assertEqual(before, tree_state(root))
