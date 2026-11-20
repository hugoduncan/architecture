"""Retained capability modules are not alternate public entries."""

import importlib
import tempfile
from pathlib import Path

from tests.systura_fixtures import RepoFixture, tree_state
from tests.test_systura_protocol_scope import call

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'


class LegacyEntryTests(RepoFixture):
    def test_retained_modules_reject_direct_execution_without_git(self):
        with tempfile.TemporaryDirectory() as outside:
            repo = self.repo
            before = tree_state(repo.root)
            for group, operation in (('review', ['graph']),
                                     ('maintain', ['recover', '--apply']),
                                     ('relationships', ['build', '--apply'])):
                script = SCRIPTS / f'systura_{group}.py'
                self.assertTrue(script.is_file())  # Retained, not missing-file rejection.
                for root in (Path(outside), repo.root):
                    for words in ([], ['--help'], operation, ['decisions', *operation]):
                        with self.subTest(group=group, root=root, words=words):
                            result = call(script, root, words)
                            self.assertNotEqual(0, result.returncode)
                            self.assertEqual('', result.stdout)
                            self.assertIn('Internal capability module', result.stderr)
                            self.assertEqual('', result.git_trace)
            self.assertEqual(before, tree_state(repo.root))

    def test_imports_expose_capabilities_without_legacy_entry_functions(self):
        for group in ('review', 'maintain', 'relationships'):
            with self.subTest(group=group):
                module = importlib.import_module(f'scripts.systura_{group}')
                self.assertFalse(hasattr(module, 'main'))
                self.assertFalse(hasattr(module, 'arguments'))
                self.assertTrue(callable(module.register_commands))
                self.assertTrue(callable(module.run))
