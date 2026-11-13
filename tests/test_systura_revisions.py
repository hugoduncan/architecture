"""Behavior and real-filesystem tests for the isolated prototype."""

from copy import deepcopy
from pathlib import Path
import re
import tempfile
import unittest

from experiments.systura_revisions.compare import baseline, compare, scenario
from experiments.systura_revisions.model import assess, current, dependency_status, observe, report
from experiments.systura_revisions.storage import load, render, save_outputs


class RevisionModelTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        _, self.ledger = baseline(self.root, 'documents')
        self.records = load(self.root, 'documents')

    def test_unknown_completion_exposes_direct_and_indirect_review_needs(self):
        before = deepcopy(self.ledger)
        self.records['A']['body'] = 'Use TSV.'
        result = observe(self.records, self.ledger)
        issue = next(i for i in report(result) if i['source'] == 'B')
        self.assertEqual('needs-review', issue['status'])
        self.assertIn(['C', 'B', 'A'], issue['affected_paths'])
        self.assertEqual(before, self.ledger, 'observation must not mutate historical input')
        self.assertIn('Unknown', result['history']['A'][0]['record']['body'])

    def test_requirement_changes_create_versions_without_replacing_logical_identity(self):
        requirement = {
            'title': 'Retrieval requirement', 'status': 'active',
            'body': 'The reader must retrieve one definition independently.',
            'depends': [], 'replaces': [], 'support': {},
        }
        records = {'R': requirement}
        original = observe(records)
        for content in (
            'The reader must retrieve two definitions independently.',
            'The reader shall retrieve one definition independently.',
        ):
            with self.subTest(content=content):
                records['R']['body'] = content
                updated = observe(records, original)
                self.assertEqual({'R'}, set(updated['history']))
                self.assertEqual(2, current(updated, 'R')['revision'])
                self.assertEqual(original['history']['R'][0], updated['history']['R'][0])
                self.assertEqual(updated, observe(records, updated), 'unchanged observation is not a version')

    def test_unknown_resolution_requires_version_change_for_each_proposition_type(self):
        for ident, before, after in (
            ('R', 'Unknown: required outcome.', 'Must retrieve the selected record.'),
            ('D', 'Unknown: chosen alternative.', 'Use Markdown.'),
            ('Q', 'Unknown: assessment method.', 'Count tool-response tokens.'),
        ):
            with self.subTest(ident=ident):
                record = {'title': ident, 'status': 'active', 'body': before,
                          'depends': [], 'replaces': [], 'support': {}}
                original = observe({ident: record})
                record['body'] = after
                updated = observe({ident: record}, original)
                self.assertEqual({ident}, set(updated['history']))
                self.assertEqual(2, current(updated, ident)['revision'])
                self.assertEqual(before, updated['history'][ident][0]['record']['body'])

    def test_source_change_invalidates_its_assessment_and_downstream(self):
        self.records['B']['body'] = 'New reader obligation.'
        result = observe(self.records, self.ledger)
        self.assertEqual('needs-review', dependency_status(result, 'B', 'A'))
        self.assertEqual('needs-review', dependency_status(result, 'C', 'B'))

    def test_new_dependency_is_unassessed_and_removed_then_restored_is_not_current(self):
        self.records['B']['depends'] = ['U']
        changed = observe(self.records, self.ledger)
        self.assertEqual('unassessed', dependency_status(changed, 'B', 'U'))
        self.records['B']['depends'] = ['A']
        restored = observe(self.records, changed)
        self.assertEqual('needs-review', dependency_status(restored, 'B', 'A'))

    def test_lifecycle_restore_does_not_reuse_identical_content_revision(self):
        self.records['A']['status'] = 'retired'
        retired = observe(self.records, self.ledger)
        self.records['A']['status'] = 'active'
        restored = observe(self.records, retired)
        self.assertEqual(3, current(restored, 'A')['revision'])
        self.assertEqual(restored['history']['A'][0]['record'], current(restored, 'A')['record'])
        self.assertEqual('needs-review', dependency_status(restored, 'B', 'A'))

    def test_reassessment_preserves_content_and_other_outstanding_reviews(self):
        self.records['A']['body'] = 'Use TSV.'
        changed = observe(self.records, self.ledger)
        reviewed = assess(changed, 'B', 'A', 'valid', 'Compatible with TSV.')
        self.assertEqual(changed['history'], reviewed['history'])
        self.assertEqual('reviewed', dependency_status(reviewed, 'B', 'A'))
        self.assertEqual('needs-review', dependency_status(reviewed, 'H', 'A'))
        self.assertEqual('reviewed', dependency_status(reviewed, 'C', 'B'))
        self.assertFalse(any(i['source'] == 'B' for i in report(reviewed)))

    def test_invalid_assessment_is_not_reported_as_current_support(self):
        reviewed = assess(self.ledger, 'B', 'A', 'invalid', 'Choice incompatible.')
        self.assertEqual('invalid', dependency_status(reviewed, 'B', 'A'))
        self.assertIn(['C', 'B', 'A'], next(i for i in report(reviewed) if i['source'] == 'B')['affected_paths'])

    def test_cycle_traversal_terminates_without_inventing_validity(self):
        self.records['A']['depends'] = ['C']
        cyclic = observe(self.records, self.ledger)
        issues = report(cyclic)
        self.assertTrue(issues)
        for issue in issues:
            for path in issue['affected_paths']:
                self.assertEqual(len(path), len(set(path)))

    def test_unrelated_changes_leave_assessments_current(self):
        self.records['U']['body'] = 'Different.'
        changed = observe(self.records, self.ledger)
        self.assertEqual([], report(changed))
        self.assertEqual(current(self.ledger, 'A'), current(changed, 'A'))

    def test_missing_assessment_is_not_current(self):
        result = observe(self.records)
        self.assertEqual('unassessed', dependency_status(result, 'B', 'A'))

    def test_invalid_input_is_rejected_before_ledger_changes(self):
        for field, value in [('depends', ['missing']), ('depends', ['A', 'A']), ('status', 'maybe')]:
            records = deepcopy(self.records)
            records['B'][field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                observe(records, self.ledger)
        del self.records['U']
        with self.assertRaisesRegex(ValueError, 'retired, not deleted'):
            observe(self.records, self.ledger)
        with self.assertRaises(ValueError):
            assess(self.ledger, 'B', 'U', 'valid', 'Not a dependency.')
        with self.assertRaises(ValueError):
            assess(self.ledger, 'B', 'A', 'valid', '')


class AuthorityIntegrationTests(unittest.TestCase):
    def test_both_authorities_produce_identical_history_for_all_scenarios(self):
        evidence = compare()
        self.assertTrue(evidence['equivalent_ledgers'])
        self.assertEqual(20, len(evidence['results']))
        for result in evidence['results']:
            self.assertFalse(result['replacement_redirected_B'])
            if result['scenario'] in ('move', 'reassess'):
                self.assertEqual({}, result['new_revisions'])
            elif result['scenario'] == 'unrelated':
                self.assertEqual([], result['issues'])
            else:
                self.assertTrue(result['issues'])

    def test_current_links_follow_identity_while_assessment_links_pin_both_ends(self):
        for mode in ('documents', 'graph'):
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                _, ledger = scenario(root, mode, 'rename')
                views = render(ledger)
                self.assertIn('[A — Storage choice](A.md)', views['current/B.md'])
                self.assertIn('[B@1](history/B-r1.md)', views['assessments.md'])
                self.assertIn('[A@1](history/A-r1.md)', views['assessments.md'])
                self.assertIn('# A A', views['history/A-r1.md'])
                self.assertNotIn('(A.md)', views['history/B-r1.md'])
                save_outputs(root, ledger)
                for name, text in views.items():
                    for target in re.findall(r'\]\(([^)]+)\)', text):
                        self.assertTrue((root / 'views' / name).parent.joinpath(target).is_file())

    def test_support_content_is_snapshotted_and_changes_currency_in_both_forms(self):
        for mode in ('documents', 'graph'):
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as directory:
                _, ledger = scenario(Path(directory), mode, 'support')
                self.assertEqual('Storage semantics v1.\n', ledger['history']['A'][0]['record']['support']['support.txt'])
                self.assertEqual('Storage semantics v2.\n', current(ledger, 'A')['record']['support']['support.txt'])
                self.assertEqual('needs-review', dependency_status(ledger, 'B', 'A'))

    def test_duplicate_document_ids_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            baseline(root, 'documents')
            (root / 'documents' / 'duplicate.md').write_text((root / 'documents' / 'A.md').read_text())
            with self.assertRaisesRegex(ValueError, 'duplicate ID'):
                load(root, 'documents')


if __name__ == '__main__':
    unittest.main()
