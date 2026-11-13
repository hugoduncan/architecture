"""Real Git integration tests for production version/assessment tooling; no mocks."""

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from scripts.systura_versions import Repository
from scripts import systura_assessments as assessments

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

    def assess(self, source='B', target='A', outcome='valid'):
        return assessments.record(Repository(self.root), self.ref(source), self.ref(target),
                                  outcome, 'Explicit fixture review.')

    def report(self):
        return assessments.report(Repository(self.root))

    def status(self, source='B', target='A'):
        return next(item for item in self.report()['dependencies']
                    if (item['source'], item['target']) == (source, target))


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


class AssessmentTests(GitFixture):
    def test_unknown_resolution_invalidates_basis_and_exposes_downstream_path(self):
        self.assess()
        self.assess('C', 'B')
        before_b = self.ref('B')
        self.records['A']['body'] = 'Retrieve the definition.'
        self.write_records()
        self.commit('Resolve unknown')
        item = self.status()
        self.assertEqual('needs-review', item['status'])
        self.assertIn(['C', 'B', 'A'], item['affected_paths'])
        self.assess()
        self.assertEqual('reviewed', self.status()['status'])
        self.assertEqual(before_b, self.ref('B'))
        self.assertEqual(3, self.report()['assessment_count'])

    def test_pending_endpoints_cannot_be_assessed(self):
        self.records['A']['body'] = 'Pending.'
        self.write_records()
        self.assertEqual('pending', self.status()['status'])
        with self.assertRaisesRegex(ValueError, 'pending'):
            self.assess()
        self.assertEqual([], list((self.root / 'systura' / 'assessments').glob('*.json')))

    def test_stale_references_and_undeclared_dependencies_are_rejected(self):
        old = self.ref('A')
        self.records['A']['body'] = 'Resolved.'
        self.write_records()
        self.commit('Change')
        with self.assertRaisesRegex(ValueError, 'current committed'):
            assessments.record(Repository(self.root), self.ref('B'), old, 'valid', 'stale')
        with self.assertRaisesRegex(ValueError, 'declare'):
            self.assess('B', 'U')

    def test_attachment_only_changes_leave_versions_and_assessments_unchanged(self):
        attachment = self.root / 'systura/example/attachments/report.md'
        attachment.parent.mkdir(parents=True)
        attachment.write_text('Initial supporting measurement.\n')
        self.records['A']['body'] += '\n\nEvidence: [Report](../attachments/report.md)'
        self.write_records()
        self.commit('Attach evidence without delegating obligation')
        reference = self.ref('A')
        self.assess()
        self.commit('Retain explicit review')
        attachment.write_text('New measurement contradicts the earlier evidence.\n')
        self.assertFalse(Repository(self.root).current('A')['pending'])
        self.assertEqual('reviewed', self.status()['status'])
        self.commit('Update evidence only')
        self.assertEqual(reference, self.ref('A'))
        self.assertEqual('reviewed', self.status()['status'])
        self.assess(outcome='invalid')
        self.assertEqual(reference, self.ref('A'))
        self.assertEqual('invalid', self.status()['status'])
        self.commit('Record adverse evidence judgment')
        attachment.unlink()
        self.commit('Remove separate evidence')
        self.assertEqual(reference, self.ref('A'))
        self.assertEqual('invalid', self.status()['status'])

    def test_attachment_link_edits_and_evidence_driven_resolution_still_revise_definition(self):
        before = self.ref('A')
        self.records['A']['body'] += '\n\nEvidence: [Report](../attachments/report.md)'
        self.write_records()
        self.commit('Add link in definition')
        with_link = self.ref('A')
        self.assertNotEqual(before, with_link)
        self.records['A']['body'] = self.records['A']['body'].replace('Unknown: obligation.', 'Retrieve a definition.')
        self.write_records()
        self.commit('Resolve obligation from evidence')
        self.assertNotEqual(with_link, self.ref('A'))

    def test_assessment_commit_and_unrelated_changes_do_not_revise_endpoints(self):
        before = self.ref('B')
        self.assess()
        self.commit('Assessment evidence')
        self.records['U']['body'] = 'New unrelated obligation.'
        self.write_records()
        self.commit('Unrelated requirement')
        self.assertEqual(before, self.ref('B'))
        self.assertEqual('reviewed', self.status()['status'])

    def test_invalid_outcome_is_visible_and_new_review_supersedes_without_deleting(self):
        first = self.assess(outcome='invalid')
        self.assertEqual('invalid', self.status()['status'])
        second = self.assess()
        self.assertEqual([first['id']], second['supersedes'])
        self.assertEqual(2, len(assessments.load(Repository(self.root))))
        self.assertEqual('reviewed', self.status()['status'])

    def test_removed_and_restored_dependency_does_not_inherit_old_review(self):
        self.assess()
        self.records['B']['depends'] = []
        self.write_records()
        self.commit('Remove dependency')
        self.assertIn(['B', 'A'], self.report()['inactive_assessed_or_committed_edges'])
        self.records['B']['depends'] = ['A']
        self.write_records()
        self.commit('Restore dependency')
        self.assertEqual('needs-review', self.status()['status'])

    def test_retired_target_is_explicit_and_restore_requires_new_review(self):
        self.assess()
        self.records['A']['retired'] = True
        self.write_records()
        self.commit('Retire')
        self.assertEqual('retired', self.status()['target_status'])
        self.assertEqual('needs-review', self.status()['status'])
        self.assess()
        self.records['A']['retired'] = False
        self.write_records()
        self.commit('Restore')
        self.assertEqual('needs-review', self.status()['status'])

    def test_conflicting_tips_require_explicit_reassessment(self):
        first = self.assess()
        path = self.root / 'systura' / 'assessments' / 'parallel.json'
        other = dict(first, id='parallel', outcome='invalid')
        path.write_text(json.dumps(other))
        self.assertEqual('conflicting-assessments', self.status()['status'])
        result = self.assess()
        self.assertEqual(sorted([first['id'], 'parallel']), result['supersedes'])
        self.assertEqual('reviewed', self.status()['status'])

    def test_cycles_terminate_and_do_not_invent_assessments(self):
        self.records['A']['depends'] = ['C']
        self.write_records()
        self.commit('Cycle')
        for item in self.report()['dependencies']:
            self.assertEqual('unassessed', item['status'])
            for path in item['affected_paths']:
                self.assertEqual(len(path), len(set(path)))

    def test_malformed_records_and_canonical_mismatch_fail_closed(self):
        event = self.assess()
        path = self.root / 'systura' / 'assessments' / (event['id'] + '.json')
        event['source']['commit'] = 'wrong'
        path.write_text(json.dumps(event))
        with self.assertRaisesRegex(ValueError, 'identity mismatch'):
            self.report()
        path.write_text('{}')
        with self.assertRaises(ValueError):
            self.report()

    def test_writer_lock_blocks_publication_without_overwriting(self):
        directory = self.root / 'systura' / 'assessments'
        directory.mkdir()
        (directory / '.write-lock').write_text('')
        with self.assertRaisesRegex(ValueError, 'lock exists'):
            self.assess()
        self.assertEqual([], list(directory.glob('*.json')))

    def test_clean_requires_committed_assessment_evidence(self):
        self.assess()
        self.assess('C', 'B')
        self.assertTrue(self.report()['assessment_changes_pending'])
        self.assertFalse(self.report()['clean'])
        self.commit('Retain review evidence')
        self.assertTrue(self.report()['clean'])

    def test_committed_assessment_mutation_or_deletion_is_rejected(self):
        event = self.assess()
        self.commit('Retain review evidence')
        path = self.root / 'systura' / 'assessments' / (event['id'] + '.json')
        original = path.read_text()
        event['note'] = 'Rewrite the earlier review.'
        path.write_text(json.dumps(event))
        with self.assertRaisesRegex(ValueError, 'immutable'):
            self.report()
        path.write_text(original)
        path.unlink()
        with self.assertRaisesRegex(ValueError, 'immutable'):
            self.report()

    def test_assessment_predecessor_cycle_is_rejected(self):
        event = self.assess()
        event['supersedes'] = [event['id']]
        path = self.root / 'systura' / 'assessments' / (event['id'] + '.json')
        path.write_text(json.dumps(event))
        with self.assertRaisesRegex(ValueError, 'cycle'):
            self.report()

    def test_deleted_definition_is_a_structural_error_not_a_clean_report(self):
        (self.root / self.path('A')).unlink()
        with self.assertRaisesRegex(ValueError, 'missing historical definition'):
            self.report()

    def test_replacement_does_not_redirect_or_approve_dependencies(self):
        self.assess()
        self.records['N'] = {'body': 'Replacement.', 'depends': [], 'retired': False}
        self.records['A']['retired'] = True
        self.write_records()
        path = self.root / self.path('N')
        path.write_text(path.read_text() + '\n## Relationships\n\n'
                        '- Replaces: [A — A](archived/A-record.md)\n')
        self.commit('Replace A')
        self.assertEqual('A', self.status()['target'])
        self.assertEqual('needs-review', self.status()['status'])

    def test_committing_assessment_rewrite_or_deletion_does_not_revive_old_validity(self):
        self.assess()
        invalid = self.assess(outcome='invalid')
        self.commit('Retain invalid outcome')
        path = self.root / 'systura' / 'assessments' / (invalid['id'] + '.json')
        invalid['outcome'] = 'valid'
        path.write_text(json.dumps(invalid))
        self.commit('Illicit rewrite')
        with self.assertRaisesRegex(ValueError, 'rewritten'):
            self.report()
        self.git('reset', '--hard', 'HEAD~1')
        path.unlink()
        self.commit('Illicit deletion')
        with self.assertRaisesRegex(ValueError, 'deleted'):
            self.report()

    def test_merge_dropping_second_parent_assessment_is_rejected(self):
        branch = self.git('branch', '--show-current')
        self.git('checkout', '-qb', 'review-branch')
        self.assess(outcome='invalid')
        self.commit('Branch assessment')
        self.git('checkout', branch)
        self.git('merge', '-s', 'ours', '--no-ff', '-qm', 'Drop branch evidence', 'review-branch')
        with self.assertRaisesRegex(ValueError, 'dropped'):
            self.report()

    def test_ignored_assessment_additions_are_not_durable(self):
        for ignore in (self.root / '.gitignore', self.root / '.git' / 'info' / 'exclude'):
            with self.subTest(ignore=ignore):
                ignore.write_text('systura/assessments/\n')
                self.assess()
                self.assess('C', 'B')
                self.assertTrue(self.report()['assessment_changes_pending'])
                self.assertFalse(self.report()['clean'])

    def test_cli_reports_json_and_exit_status(self):
        def cli(*args):
            return subprocess.run(['python3', str(CLI), '--root', str(self.root), *args],
                                  capture_output=True, text=True)
        self.assertEqual(0, cli('resolve', self.ref('A'), '--content').returncode)
        pending = cli('check')
        self.assertEqual(1, pending.returncode)
        self.assertFalse(json.loads(pending.stdout)['clean'])
        reviewed = cli('assess', self.ref('B'), self.ref('A'), '--outcome', 'valid', '--note', 'Reviewed.')
        self.assertEqual(0, reviewed.returncode, reviewed.stderr)
        self.assertEqual('valid', json.loads(reviewed.stdout)['outcome'])
        bad = cli('resolve', 'A@HEAD')
        self.assertEqual(2, bad.returncode)
        self.assertIn('error', json.loads(bad.stderr))


if __name__ == '__main__':
    unittest.main()
