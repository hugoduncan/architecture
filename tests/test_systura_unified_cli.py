"""Unified argument admission through real processes, without mocks."""

from contextlib import nullcontext
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts import systura_publish as publish
from tests.systura_fixtures import RepoFixture, tree_state
from tests.test_systura_protocol_scope import call

ENTRY = Path(__file__).resolve().parents[1] / 'scripts/systura.py'

# Raw argument arrays: no helper inserts selectors or normalizes help flags.
MALFORMED_HELP = [
    [*path, flag]
    for path in ([], ['decisions'], ['decisions', 'review'],
                 ['decisions', 'maintain'], ['decisions', 'relationships'],
                 ['decisions', 'review', 'graph'],
                 ['decisions', 'maintain', 'recover', '--apply'],
                 ['decisions', 'relationships', 'check'])
    for flag in ('--hel', '--he', '-hh', '-hfoo', '--help=true')
]


# Public help contract, kept independent of parser registration and formatting.
HELP_CONTENT = {
    '': ('Decisions operations', 'Entities and analysis are not implemented',
         '--root ROOT', '--known-conflict FILE'),
    ' decisions': ('review', 'maintain', 'relationships'),
    ' decisions review': ('current', 'resolve', 'history', 'status', 'find',
                         'node', 'graph', 'validate', 'pin', 'revision', 'init-marker'),
    ' decisions maintain': ('change', 'retire', 'restore', 'reindex', 'recover'),
    ' decisions relationships': ('check', 'build'),
    ' decisions review graph': ('--state {head,working}',),
    ' decisions review current': ('--state {head,working}', 'id'),
    ' decisions maintain recover': ('--apply',),
    ' decisions relationships build': ('--apply',),
    ' decisions relationships check': ('--state {head,working}',),
}


def assert_help(test, result, depth):
    test.assertEqual(0, result.returncode, result.stdout + result.stderr)
    test.assertEqual('', result.stderr)
    test.assertEqual('', result.git_trace)
    text = ' '.join(result.stdout.split())
    # The next usage item must be an option/choice, not another command word.
    # This distinguishes a parent's help from all of its descendants.
    test.assertRegex(text, '^' + re.escape('usage: systura.py' + depth)
                     + r' (?=\[|\{)', result.stdout)
    for guidance in HELP_CONTENT[depth]:
        test.assertRegex(text, r'(?<![\w-])' + re.escape(guidance)
                         + r'(?![\w-])', result.stdout)


class UnifiedAdmissionTests(unittest.TestCase):
    def call(self, words):
        with tempfile.TemporaryDirectory() as directory:
            trace = Path(directory) / 'trace'
            result = subprocess.run([sys.executable, str(ENTRY), *words], cwd=directory,
                                    env={**os.environ, 'GIT_TRACE': str(trace)},
                                    capture_output=True, text=True, timeout=10)
            result.git_trace = trace.read_text() if trace.exists() else ''
            return result

    def test_help_selects_leading_path_without_git(self):
        cases = [
            ([], ''),
            (['decisions'], ' decisions'),
            (['decisions', 'review'], ' decisions review'),
            (['decisions', 'review', 'graph'], ' decisions review graph'),
            (['--root', 'review', 'decisions', 'maintain'], ' decisions maintain'),
            (['--root=review', '--known-conflict=maintain', '--known-conflict',
              'relationships', 'decisions'], ' decisions'),
            (['decisions', 'unknown', 'review'], ' decisions'),
            (['decisions', 'review', 'unknown', 'graph'], ' decisions review'),
            (['--bad', 'decisions', 'review'], ''),
            (['decisions', '--root', '/tmp', 'review'], ' decisions'),
            (['--root'], ''),
            (['decisions', 'review', 'graph', '--bad'], ' decisions review graph'),
            (['decisions', '--', 'review', 'graph'], ' decisions'),
        ]
        for flag in ('-h', '--help'):
            for words, depth in cases:
                # A leading help flag still permits recognition of later selectors.
                with self.subTest(words=words, flag=flag):
                    result = self.call([flag, *words])
                    assert_help(self, result, depth)
            for words, depth in [(['decisions', flag, 'review'], ' decisions review'),
                                 (['--root', flag, 'decisions', 'review'], '')]:
                result = self.call(words)
                assert_help(self, result, depth)

    def test_help_documents_public_commands_and_arguments(self):
        for depth in HELP_CONTENT:
            with self.subTest(depth=depth):
                result = self.call([*depth.split(), '--help'])
                assert_help(self, result, depth)

    def test_invalid_execution_never_admits_repository(self):
        for words in ([], ['decisions'], ['decisions', 'review'], ['entities'], ['analysis'],
                      ['decisions', 'graph'], ['decisions', 'maintenance', 'reindex'],
                      ['decisions', '--root', '.', 'review', 'graph'],
                      ['decisions', 'review', 'status'],
                      ['decisions', 'maintain', 'recover'],
                      ['decisions', 'relationships', 'check', '--apply']):
            with self.subTest(words=words):
                result = self.call(words)
                self.assertEqual(2, result.returncode)
                self.assertEqual('', result.git_trace)
                self.assertEqual('', result.stderr)
                body = json.loads(result.stdout)
                self.assertEqual(('systura/2', 'usage', None),
                                 (body['format'], body['error']['code'], body['repository']))

    def test_malformed_help_never_admits_repository(self):
        for words in MALFORMED_HELP:
            with self.subTest(words=words):
                result = self.call(words)
                self.assertEqual(2, result.returncode, result.stdout)
                self.assertEqual('', result.stderr)
                self.assertEqual('', result.git_trace)
                body = json.loads(result.stdout)
                self.assertEqual(('systura/2', 'usage', None),
                                 (body['format'], body['error']['code'], body['repository']))

    def test_valid_paths_and_literal_help_operand_reach_git(self):
        for words in (['review', 'graph'], ['maintain', 'recover', '--apply'],
                      ['relationships', 'check'], ['review', 'current', '--', '--help']):
            with self.subTest(words=words):
                result = self.call(['decisions', *words])
                self.assertEqual(2, result.returncode)
                self.assertIn('rev-parse', result.git_trace)
                self.assertEqual('systura/2', json.loads(result.stdout)['format'])

    def test_exact_help_examples_and_global_boundaries(self):
        cases = [
            ('--help decisions review graph', ' decisions review graph'),
            ('decisions --help review', ' decisions review'),
            ('--root review decisions maintain --help', ' decisions maintain'),
            ('--root=review --known-conflict=maintain --known-conflict relationships decisions -h', ' decisions'),
            ('decisions unknown review --help', ' decisions'),
            ('decisions review unknown graph --help', ' decisions review'),
            ('--bad decisions review --help', ''),
            ('decisions --root /tmp review --help', ' decisions'),
            ('--root --help decisions review', ''),
            ('decisions review graph --bad --help', ' decisions review graph'),
            ('decisions --help -- review graph', ' decisions'),
            ('--known-conflict --help decisions', ''),
            ('--root=review --root maintain decisions relationships --help', ' decisions relationships'),
            ('decisions maintain recover --help', ' decisions maintain recover'),
            ('decisions relationships build --help', ' decisions relationships build'),
        ]
        for command, depth in cases:
            for flag in ('-h', '--help'):
                words = [flag if word in ('-h', '--help') else word
                         for word in command.split()]
                with self.subTest(words=words):
                    result = self.call(words)
                    assert_help(self, result, depth)

    def test_raw_rejection_matrix(self):
        commands = [
            'review graph', 'graph', 'unknown decisions review graph',
            'decisions unknown', 'decisions review unknown',
            'decisions maintain unknown', 'decisions relationships unknown',
            'decisions entities', 'decisions analysis',
            'decisions systura_review current D1',
            'decisions review graph --root .',
            'decisions maintain reindex --known-conflict missing',
            '--root', '--known-conflict',
            'decisions review current', 'decisions review graph --state invalid',
            'decisions review status D1 --all',
            'decisions review revision D1 --material',
            'decisions review revision D1 --non-material --reason edit',
            'decisions review resolve invalid',
            'decisions review resolve D1@1 --commit abc',
            'decisions review pin D1 Addresses R1 --revision 0',
            'decisions maintain recover',
            'decisions relationships build --unknown',
        ]
        for command in commands:
            with self.subTest(command=command):
                result = self.call(command.split())
                self.assertEqual(2, result.returncode, result.stdout)
                self.assertEqual('', result.stderr)
                self.assertEqual('', result.git_trace)
                body = json.loads(result.stdout)
                self.assertEqual(('systura/2', 'usage', None),
                                 (body['format'], body['error']['code'], body['repository']))




class UnifiedBarrierAdmissionTests(RepoFixture):
    def test_help_and_rejection_precede_repository_barriers(self):
        root = self.repo.root
        self.repo.commit('model', {'R1': {'title': 'Need'}})
        (root / 'systura/decisions/relationships-index.tsv').write_text('')
        (root / 'malformed.json').write_text('{')
        before = tree_state(root)
        journal = publish.journal_path(root)
        lock = journal.with_suffix('.lock')
        for barrier in ('none', 'lock', 'journal', 'both'):
            with self.subTest(barrier=barrier):
                if barrier in ('journal', 'both'):
                    journal.write_bytes(b'invalid journal')
                guard = publish.operation_lock(root) if barrier in ('lock', 'both') else nullcontext()
                with guard:
                    for conflict in ('absent', 'malformed.json'):
                        flags = ['--known-conflict', str(root / conflict)]
                        # The full spelling/depth matrix runs outside Git. Here,
                        # sample each group at the repository admission boundary.
                        for words in (
                                ['decisions', 'review', 'graph', '--hel'],
                                ['decisions', 'maintain', 'recover', '--apply', '-hh'],
                                ['decisions', 'relationships', 'check', '--help=true'],
                                ['decisions', 'review', 'status'],
                                ['decisions', 'maintain', 'recover'],
                                ['decisions', 'relationships', 'check', '--apply']):
                            with self.subTest(words=words, conflict=conflict):
                                result = call(ENTRY, root, [*flags, *words])
                                self.assertEqual(2, result.returncode, result.stdout)
                                self.assertEqual('', result.stderr)
                                self.assertEqual('', result.git_trace)
                                body = json.loads(result.stdout)
                                self.assertEqual(('systura/2', 'usage', None),
                                                 (body['format'], body['error']['code'], body['repository']))
                        for words in (['decisions', 'review'],
                                      ['decisions', 'maintain', 'recover'],
                                      ['decisions', 'relationships', 'check']):
                            for flag in ('-h', '--help'):
                                arguments = [*words, flag]
                                with self.subTest(words=arguments, conflict=conflict):
                                    result = call(ENTRY, root, [*flags, *arguments])
                                    assert_help(self, result, ' ' + ' '.join(words))
                    if barrier == 'none':
                        self.assertFalse(lock.exists())
                    for words in (['review', 'graph'], ['maintain', 'reindex', '--non-material'],
                                  ['relationships', 'check']):
                        with self.subTest(words=['decisions', *words], conflict=None):
                            result = call(ENTRY, root, ['decisions', *words])
                            self.assertIn('rev-parse', result.git_trace)
                            body = json.loads(result.stdout)
                            if barrier == 'none':
                                self.assertEqual(0, result.returncode, body)
                            else:
                                self.assertEqual(2, result.returncode, body)
                                expected = 'writer-busy' if barrier in ('lock', 'both') else 'recovery-required'
                                self.assertEqual(expected, body['error']['code'])
                if journal.exists():
                    self.assertEqual(b'invalid journal', journal.read_bytes())
                    journal.unlink()
                self.assertEqual(before, tree_state(root))
