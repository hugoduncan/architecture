"""Explicit protocol grammar and pre-admission behavior; real processes, no mocks."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts import systura, systura_publish as publish
from tests.systura_fixtures import SCRIPTS, RepoFixture, tree_state

ENTRIES = (('review', ('graph',)),
           ('maintain', ('recover', '--apply')),
           ('relationships', ('check',)))


def invalid(group, operation):
    return ([], [*operation], ['entities', *operation], ['unknown', *operation],
            [*operation, 'decisions'], ['--protocol', 'decisions', *operation],
            ['decisions', 'unknown'], ['decisions', group, '--root', '.', *operation],
            ['decisions', group, *operation, '--known-conflict', 'absent'])


def call(script, root, args):
    with tempfile.TemporaryDirectory() as trace_dir:
        trace = Path(trace_dir) / 'git.trace'
        result = subprocess.run(
            [sys.executable, str(script), '--root', str(root), *args],
            cwd=root, capture_output=True, text=True, timeout=10,
            env={**os.environ, 'GIT_TRACE': str(trace)})
        result.git_trace = trace.read_text() if trace.exists() else ''
        return result


class ProtocolGrammarTests(unittest.TestCase):
    def test_rejects_unscoped_and_invalid_requests_outside_git(self):
        with tempfile.TemporaryDirectory() as root:
            for group, operation in ENTRIES:
                for args in invalid(group, operation):
                    with self.subTest(group=group, args=args):
                        result = call(SCRIPTS / "systura.py", root, args)
                        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
                        self.assertEqual('', result.git_trace, args)
                        body = json.loads(result.stdout)
                        self.assertEqual(('systura/2', 'usage', None),
                                         (body['format'], body['error']['code'], body['repository']))
                        self.assertEqual('', result.stderr)

    def test_valid_scoped_requests_invoke_git(self):
        with tempfile.TemporaryDirectory() as root:
            for group, operation in ENTRIES:
                with self.subTest(group=group):
                    args = ['decisions', group, *operation]
                    result = call(SCRIPTS / "systura.py", root, args)
                    self.assertEqual(2, result.returncode)
                    self.assertEqual('usage', json.loads(result.stdout)['error']['code'])
                    self.assertIn('rev-parse', result.git_trace)

    def test_recover_requires_apply_after_valid_protocol(self):
        with tempfile.TemporaryDirectory() as root:
            result = call(SCRIPTS / "systura.py", root, ['decisions', 'maintain', 'recover'])
            self.assertEqual(2, result.returncode)
            self.assertEqual('usage', json.loads(result.stdout)['error']['code'])
            self.assertIn('--apply', result.stdout)
            self.assertEqual('', result.git_trace)

    def test_help_precedes_validation_but_not_delimiter(self):
        with tempfile.TemporaryDirectory() as root:
            for group, operation in ENTRIES:
                for flag in ('-h', '--help'):
                    for args in ([flag], ['decisions', flag], ['decisions', group, *operation, flag],
                                 ['entities', 'bad', flag]):
                        result = call(SCRIPTS / "systura.py", root, args)
                        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
                        self.assertEqual('', result.git_trace, args)
                        self.assertIn('usage: systura.py', result.stdout)
                        self.assertEqual('', result.stderr)
                result = call(SCRIPTS / "systura.py", root, ['decisions', group, *operation, '--', '--help'])
                self.assertEqual(2, result.returncode)
                json.loads(result.stdout)

    def test_globals_and_literal_operands_are_preserved(self):
        for group, operation in ENTRIES:
            args = systura.arguments(['--root', '/tmp', '--known-conflict', 'a',
                                     '--known-conflict', 'b', 'decisions', group, *operation])
            self.assertEqual(['a', 'b'], args.known_conflict)
            self.assertEqual('/tmp', str(args.root))
            self.assertEqual(operation[0], getattr(args, 'command', getattr(args, 'operation', None)))
        for literal in ('decisions', 'entities', '--help'):
            for group, operation in (('review', 'node'), ('maintain', 'retire')):
                args = systura.arguments(['decisions', group, operation, '--', literal])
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
        for group, operation in ENTRIES:
            result = call(SCRIPTS / "systura.py", root, operation)
            self.assertEqual('usage', json.loads(result.stdout)['error']['code'])
            self.assertEqual('', result.git_trace)
        self.assertFalse(lock.exists())
        journal.write_bytes(b'invalid journal')
        with publish.operation_lock(root):
            identity = (lock.stat().st_dev, lock.stat().st_ino)
            for group, operation in ENTRIES:
                for args in invalid(group, operation):
                    for conflict in ('absent', 'malformed.json'):
                        result = call(SCRIPTS / "systura.py", root, ['--known-conflict', str(root / conflict), *args])
                        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
                        self.assertEqual('usage', json.loads(result.stdout)['error']['code'])
                        self.assertEqual('', result.git_trace, args)
                for flag in ('-h', '--help'):
                    result = call(SCRIPTS / "systura.py", root, ['--known-conflict', str(root / 'absent'), 'entities', flag])
                    self.assertEqual(0, result.returncode)
                    self.assertEqual('', result.git_trace)
            self.assertEqual(identity, (lock.stat().st_dev, lock.stat().st_ino))
        self.assertEqual(b'invalid journal', journal.read_bytes())
        self.assertEqual(before, tree_state(root))
