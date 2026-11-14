"""Real Git integration tests for production version tooling and the CLI event-command break; no mocks."""

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from scripts.systura_versions import Repository

CLI = Path(__file__).resolve().parents[1] / 'scripts' / 'systura_review.py'


class GitFixture(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.git('init', '-q')
        self.git('config', 'user.name', 'Systura test')
        self.git('config', 'user.email', 'test@example.invalid')
        self.git('config', 'commit.gpgsign', 'false')
        self.records = {
            'A': {'body': 'Unknown: obligation.', 'depends': [], 'retired': False},
            'B': {'body': 'Reader.', 'depends': ['A'], 'retired': False},
            'C': {'body': 'Consumer.', 'depends': ['B'], 'retired': False},
            'U': {'body': 'Unrelated.', 'depends': [], 'retired': False},
        }
        self.write_records()
        self.initial = self.commit('Initial requirements')

    def git(self, *args, input=None):
        return subprocess.check_output(['git', '-C', str(self.root), *args],
                                       input=input, text=True, stderr=subprocess.PIPE).strip()

    def path(self, ident):
        archive = 'archived/' if self.records[ident]['retired'] else ''
        return f'systura/example/requirements/{archive}{ident}-record.md'

    def write_records(self):
        base = self.root / 'systura'
        for path in base.glob('example/requirements/**/*.md'):
            path.unlink()
        active, retired = [], []
        for ident, record in self.records.items():
            path = self.root / self.path(ident)
            path.parent.mkdir(parents=True, exist_ok=True)
            text = f"# {ident} {ident}\n\n{record['body']}\n"
            if record['depends']:
                text += '\n## Relationships\n\n'
                for target in record['depends']:
                    link = os.path.relpath(self.root / self.path(target), path.parent)
                    text += f'- Depends on: [{target} — {target}]({link})\n'
            path.write_text(text)
            row = f'{ident}\texample\t{ident}\t{self.path(ident)}\n'
            (retired if record['retired'] else active).append(row)
        base.mkdir(exist_ok=True)
        (base / 'requirements-index.tsv').write_text(''.join(active))
        (base / 'archived').mkdir(exist_ok=True)
        (base / 'archived' / 'requirements-index.tsv').write_text(''.join(retired))

    def commit(self, message):
        self.git('add', '--all')
        self.git('commit', '-qm', message)
        return self.git('rev-parse', 'HEAD')

    def ref(self, ident):
        return Repository(self.root).current(ident)['reference']


class VersionTests(GitFixture):
    def test_compact_reference_resolves_and_unrelated_commit_does_not_change_version(self):
        reference = self.ref('A')
        (self.root / 'unrelated.txt').write_text('other')
        unrelated = self.commit('Unrelated')
        repo = Repository(self.root)
        self.assertEqual(self.initial, repo.resolve(reference)['commit'])
        self.assertEqual(reference, repo.current('A')['reference'])
        with self.assertRaisesRegex(ValueError, 'does not change'):
            repo.resolve('A@' + unrelated)

    def test_retirement_and_identical_restore_resolve_from_historical_indexes(self):
        original = self.ref('A')
        self.records['A']['retired'] = True
        self.write_records()
        retired = self.commit('Retire A')
        self.records['A']['retired'] = False
        self.write_records()
        restored = self.commit('Restore A')
        repo = Repository(self.root)
        self.assertNotIn('/archived/', repo.resolve(original)['path'])
        self.assertIn('/archived/', repo.resolve('A@' + retired)['path'])
        self.assertEqual(restored, repo.current('A')['commit'])
        self.assertEqual(repo.resolve(original)['body'], repo.resolve('A@' + restored)['body'])

    def test_pending_worktree_staged_and_new_records_are_detected(self):
        self.records['A']['body'] = 'Resolved obligation.'
        self.write_records()
        self.assertTrue(Repository(self.root).current('A')['pending'])
        self.git('add', '--all')
        self.git('checkout', 'HEAD', '--', '.')  # restore both then stage a different version
        self.write_records()
        self.git('add', '--all')
        self.git('restore', '--worktree', '--source=HEAD', '--', 'systura')
        self.assertTrue(Repository(self.root).current('A')['pending'], 'staged-only edits must count')
        self.git('reset', '--hard', 'HEAD')
        self.records['N'] = {'body': 'New.', 'depends': [], 'retired': False}
        self.write_records()
        current = Repository(self.root).current('N')
        self.assertTrue(current['pending'])
        self.assertIsNone(current['commit'])

    def test_rejects_tags_branches_blobs_and_malformed_or_missing_references(self):
        self.git('tag', '-a', 'reviewed', '-m', 'tag')
        tag = self.git('rev-parse', 'reviewed')
        blob = self.git('rev-parse', 'HEAD:' + self.path('A'))
        for suffix in ('HEAD', 'reviewed', 'HEAD~1', tag, blob, 'f' * 64):
            with self.subTest(suffix=suffix), self.assertRaises(ValueError):
                Repository(self.root).resolve('A@' + suffix)
        with self.assertRaises(ValueError):
            Repository(self.root).resolve('missing@' + self.initial)

    def test_ambiguous_object_prefix_fails_instead_of_selecting_commit(self):
        prefix = self.initial[:1]
        for number in range(256):
            blob = self.git('hash-object', '-w', '--stdin', input=f'ambiguity fixture {number}')
            if blob.startswith(prefix):
                break
        else:
            self.fail('could not construct one-digit ambiguity')
        with self.assertRaisesRegex(ValueError, 'ambiguous'):
            Repository(self.root).resolve('A@' + prefix)

    def test_id_containing_at_uses_final_separator(self):
        self.records['X@Y'] = {'body': 'At sign.', 'depends': [], 'retired': False}
        self.write_records()
        sha = self.commit('Add at ID')
        self.assertEqual('X@Y', Repository(self.root).resolve('X@Y@' + sha)['id'])

    def test_historical_missing_duplicate_and_mismatched_indexes_fail(self):
        index = self.root / 'systura' / 'requirements-index.tsv'
        original = index.read_text()
        for bad in (original + original.splitlines()[0] + '\n',
                    original.replace('A\texample\tA\t', 'A\texample\tWrong\t'),
                    original.replace('A-record.md', 'A-missing.md')):
            with self.subTest(bad=bad):
                index.write_text(bad)
                sha = self.commit('Invalid historical index')
                with self.assertRaises(ValueError):
                    Repository(self.root).resolve('A@' + sha)
                index.write_text(original)
                self.commit('Repair index')

    def test_merge_is_transition_against_first_parent(self):
        branch = self.git('branch', '--show-current')
        self.git('checkout', '-qb', 'change')
        self.records['A']['body'] = 'Changed on branch.'
        self.write_records()
        branch_sha = self.commit('Branch change')
        self.git('checkout', branch)
        self.git('merge', '--no-ff', '-qm', 'Merge change', 'change')
        merge = self.git('rev-parse', 'HEAD')
        repo = Repository(self.root)
        self.assertEqual(merge, repo.current('A')['commit'])
        self.assertEqual(branch_sha, repo.resolve('A@' + branch_sha)['commit'])

    def test_staged_only_new_proposition_returns_pending_identity(self):
        self.records['N'] = {'body': 'New.', 'depends': [], 'retired': False}
        self.write_records()
        self.git('add', '--all')
        del self.records['N']
        self.write_records()
        current = Repository(self.root).current('N')
        self.assertEqual('N', current['id'])
        self.assertTrue(current['pending'])
        self.assertIsNone(current['reference'])

    def test_historical_relationship_errors_are_not_accepted_by_resolver(self):
        original = (self.root / self.path('B')).read_text()
        for invalid in (original.replace('Depends on:', 'Unsupported:'),
                        original.replace('[A — A]', '[A — Wrong]'),
                        original.replace('A-record.md', 'missing.md')):
            with self.subTest(invalid=invalid):
                (self.root / self.path('B')).write_text(invalid)
                sha = self.commit('Invalid relationship')
                with self.assertRaises(ValueError):
                    Repository(self.root).resolve('B@' + sha)
                (self.root / self.path('B')).write_text(original)
                self.commit('Repair relationship')

    def test_grafted_history_is_rejected(self):
        path = self.root / '.git' / 'info' / 'grafts'
        path.write_text(self.initial + '\n')
        with self.assertRaisesRegex(ValueError, 'grafts'):
            Repository(self.root)

    def test_shallow_history_is_rejected(self):
        (self.root / '.git' / 'shallow').write_text(self.initial + '\n')
        with self.assertRaisesRegex(ValueError, 'shallow'):
            Repository(self.root)



class ObsoleteCommandTests(GitFixture):
    def test_former_event_commands_are_usage_errors_and_leave_historical_json_untouched(self):
        events = self.root / 'systura' / 'assessments'
        events.mkdir()
        old = events / 'old.json'
        old.write_bytes(b'{"malformed": historical\n')
        self.commit('Historical event')
        before = self.git('status', '--porcelain', '--untracked-files=all')
        for argv in (['assess', 'B@1', 'A@1', '--outcome', 'valid', '--note', 'n'],
                     ['check'], ['report'], ['history'], ['resolve', f'A@{self.initial}']):
            with self.subTest(argv=argv):
                run = subprocess.run(['python3', str(CLI), '--root', str(self.root), *argv],
                                     capture_output=True, text=True)
                self.assertEqual(2, run.returncode, run.stdout)
                self.assertIn(json.loads(run.stdout)['error']['code'], ('usage', 'invalid-reference'))
                self.assertEqual(b'{"malformed": historical\n', old.read_bytes())
                self.assertEqual(['old.json'], sorted(p.name for p in events.iterdir()))
                self.assertEqual(before, self.git('status', '--porcelain', '--untracked-files=all'))


if __name__ == '__main__':
    unittest.main()
