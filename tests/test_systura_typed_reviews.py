"""Typed review acceptance against real Git, files and CLI; no mocked results."""

import json
import os
from pathlib import Path
import subprocess
import sys

from test_systura_review import GitFixture, CLI
from scripts.systura_versions import Repository
from scripts import systura_assessments as assessments


class TypedFixture(GitFixture):
    def setUp(self):
        super().setUp()
        self.records.update({
            'D': dict(body='Choice.', depends=['A'], addresses=['A'], retired=False, kind='decisions'),
            'E': dict(body='Other choice.', depends=[], addresses=['A'], retired=True, kind='decisions'),
        })
        self.write_records()
        self.commit('Add dual relations and retired addressing decision')

    def path(self, ident):
        record = self.records[ident]
        archive = 'archived/' if record['retired'] else ''
        return (f"systura/example/{record.get('kind', 'requirements')}/{archive}"
                f"{ident}-{record.get('slug', 'record')}.md")

    def write_records(self):
        base = self.root / 'systura'
        for kind in ('requirements', 'decisions'):
            for path in base.glob(f'example/{kind}/**/*.md'):
                path.unlink()
        rows = {(kind, retired): [] for kind in ('requirements', 'decisions') for retired in (False, True)}
        for ident, record in self.records.items():
            path = self.root / self.path(ident)
            path.parent.mkdir(parents=True, exist_ok=True)
            title = record.get('title', ident)
            text = f"# {ident} {title}\n\n{record['body']}\n\n## Relationships\n\n"
            for key, label in (('depends', 'Depends on'), ('addresses', 'Addresses')):
                for target in record.get(key, []):
                    link = os.path.relpath(self.root / self.path(target), path.parent)
                    text += f"- {label}: [{target} — {self.records[target].get('title', target)}]({link})\n"
            path.write_text(text)
            rows[record.get('kind', 'requirements'), record['retired']].append(
                f'{ident}\texample\t{title}\t{self.path(ident)}\n')
        for (kind, retired), values in rows.items():
            path = base / ('archived' if retired else '') / f'{kind}-index.tsv'
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(''.join(values))

    def review(self, source='D', target='A', relation='addresses', outcome='appropriate'):
        return assessments.record(Repository(self.root), self.ref(source), self.ref(target),
                                  outcome, 'Hypothetical fixture judgment.', relation)

    def typed_report(self):
        return assessments.relation_report(Repository(self.root))

    def item(self, source='D', relation='addresses', target='A'):
        key = 'reconsiderations' if relation == 'addresses' else 'dependencies'
        return next(item for item in self.typed_report()[key]
                    if (item['source'], item['target']) == (source, target))

    def event_path(self, event):
        return self.root / 'systura/assessments' / (event['id'] + '.json')

    def save(self, event):
        self.event_path(event).write_text(json.dumps(event))

    def cli(self, *args, code=0):
        result = subprocess.run([sys.executable, str(CLI), '--root', str(self.root), *args],
                                capture_output=True, text=True, cwd=self.temporary.name)
        self.assertEqual(code, result.returncode, result.stdout + result.stderr)
        return json.loads(result.stdout or result.stderr)


class TypedReviewTests(TypedFixture):
    def test_dual_streams_mixed_schema_history_and_no_implicit_approval(self):
        dependency = self.review(relation='depends-on', outcome='valid')
        # Construct genuinely committed legacy bytes, including noncanonical formatting.
        dependency.pop('relation')
        dependency['schema'] = 1
        path = self.event_path(dependency)
        original = (json.dumps(dependency, indent=4) + '\n').encode()
        path.write_bytes(original)
        self.commit('Retain schema-1 dependency evidence')
        index = self.git('write-tree')
        head = self.git('rev-parse', 'HEAD')
        self.assertEqual('unassessed', self.item()['status'])
        address = self.review()
        self.assertEqual([], address['supersedes'])
        newer = self.review(relation='depends-on', outcome='invalid')
        self.assertEqual([dependency['id']], newer['supersedes'])
        self.assertEqual(2, newer['schema'])
        self.assertEqual('invalid', self.item(relation='depends-on')['status'])
        self.assertEqual('reviewed', self.item()['status'])
        self.assertEqual([address['id']], self.item()['uncommitted_assessments'])
        self.assertTrue(self.typed_report()['assessment_changes_pending'])
        history = assessments.load(Repository(self.root))
        self.assertEqual(dependency, history[dependency['id']])
        self.assertNotIn('relation', history[dependency['id']])
        self.assertEqual(original, path.read_bytes())
        self.assertEqual(index, self.git('write-tree'))
        self.assertEqual(head, self.git('rev-parse', 'HEAD'))
        self.commit('Retain schema-2 reviews')
        self.assertEqual(original, path.read_bytes())
        self.assertEqual([], self.item()['uncommitted_assessments'])

    def test_cross_relation_missing_cross_stream_and_cyclic_predecessors_rejected(self):
        dep = self.review(relation='depends-on', outcome='valid')
        addr = self.review()
        other = self.review(source='E')
        for event, predecessor in ((addr, dep['id']), (dep, addr['id']),
                                   (addr, other['id']), (addr, 'missing'), (addr, addr['id'])):
            with self.subTest(event=event['id'], predecessor=predecessor):
                bad = dict(event, supersedes=[predecessor])
                self.save(bad)
                with self.assertRaises(ValueError):
                    self.typed_report()
                self.save(event)

    def test_invalid_schema_relation_outcome_and_historical_assertion_rejected(self):
        event = self.review()
        for changes in ({'schema': 3}, {'schema': True}, {'relation': 'affects'},
                        {'relation': []}, {'outcome': 'valid'}, {'note': ''}):
            with self.subTest(changes=changes):
                self.save(dict(event, **changes))
                with self.assertRaises(ValueError):
                    self.typed_report()
        self.save(event)
        # E only declares Addresses: reinterpretation as Depends on is invalid historically.
        other = self.review(source='E')
        self.save(dict(other, relation='depends-on', outcome='valid'))
        with self.assertRaisesRegex(ValueError, 'declare relation'):
            self.typed_report()

    def test_requirement_changes_reconsider_all_sources_without_rewriting_decision(self):
        self.review()
        self.review(source='E')
        self.review(relation='depends-on', outcome='valid')
        self.commit('Retain reviews')
        decision_bytes = (self.root / self.path('D')).read_bytes()
        decision_ref = self.ref('D')
        for body in ('Resolved obligation.', 'Resolved obligation with corrected wording.'):
            self.records['A']['body'] = body
            self.write_records()
            self.commit('Requirement version')
            for source in ('D', 'E'):
                self.assertEqual('needs-reconsideration', self.item(source)['status'])
            self.assertEqual('retired', self.item('E')['source_status'])
            self.review()
            self.assertEqual('reviewed', self.item()['status'])
            self.assertEqual('needs-reconsideration', self.item('E')['status'])
            self.assertEqual('needs-review', self.item(relation='depends-on')['status'])
            self.assertEqual(decision_ref, self.ref('D'))
            self.assertEqual(decision_bytes, (self.root / self.path('D')).read_bytes())
            self.review(source='E')
            self.commit('Retain confirmations')

    def test_decision_title_path_retirement_and_identical_restoration_change_basis(self):
        self.review()
        self.commit('Review')
        changes = [('body', 'Changed choice.'), ('title', 'Renamed choice'),
                   ('slug', 'moved'), ('retired', True), ('retired', False)]
        for key, value in changes:
            with self.subTest(key=key, value=value):
                previous = self.ref('D')
                self.records['D'][key] = value
                self.write_records()
                self.commit('Change decision state')
                self.assertNotEqual(previous, self.ref('D'))
                self.assertEqual('needs-reconsideration', self.item()['status'])
                self.review()
                self.commit('Retain review')
        self.records['A']['retired'] = True
        self.write_records()
        self.commit('Retire target')
        self.assertEqual('retired', self.item()['target_status'])
        self.assertEqual('needs-reconsideration', self.item()['status'])

    def test_unrelated_reviews_commits_and_stale_cache_do_not_change_currency(self):
        self.review()
        reference = self.ref('D')
        self.review(source='E')
        self.records['U']['body'] = 'Unrelated correction.'
        self.write_records()
        (self.root / 'systura/relationships.tsv').write_text('not authoritative\n')
        self.commit('Unrelated and evidence changes')
        self.assertEqual(reference, self.ref('D'))
        self.assertEqual('reviewed', self.item()['status'])

    def test_removed_retargeted_and_never_assessed_edges_remain_discoverable(self):
        event = self.review()
        self.commit('Retain review')
        self.records['D']['addresses'] = ['U']
        self.records['E']['addresses'] = []  # committed but never assessed
        self.write_records()
        self.commit('Retarget and remove')
        report = self.typed_report()
        self.assertIn(['D', 'addresses', 'A'], report['inactive_reconsiderations'])
        self.assertIn(['E', 'addresses', 'A'], report['inactive_reconsiderations'])
        self.assertEqual('unassessed', self.item(target='U')['status'])
        self.assertEqual(event, assessments.load(Repository(self.root))[event['id']])
        self.records['D']['addresses'] = ['A']
        self.write_records()
        self.commit('Restore relation')
        self.assertEqual('needs-reconsideration', self.item()['status'])

    def test_pending_staged_new_deleted_and_malformed_endpoints_publish_nothing(self):
        source, target = self.ref('D'), self.ref('A')
        baseline = set((self.root / 'systura/assessments').glob('*.json'))
        for state in ('dirty', 'staged', 'new', 'deleted', 'malformed'):
            with self.subTest(state=state):
                if state in ('dirty', 'staged'):
                    self.records['A']['body'] = 'Pending requirement.'
                    self.write_records()
                    if state == 'staged':
                        self.git('add', '--all')
                        self.git('restore', '--worktree', '--source=HEAD', '--', 'systura')
                    self.assertEqual('pending', self.item()['status'])
                elif state == 'new':
                    self.records['N'] = dict(body='New.', depends=[], retired=False)
                    self.records['D']['addresses'].append('N')
                    self.write_records()
                    self.assertIsNone(self.item(target='N')['target_ref'])
                elif state == 'deleted':
                    (self.root / self.path('A')).unlink()
                else:
                    (self.root / self.path('A')).write_text('# Wrong heading\n')
                self.cli('assess', source, target, '--relation', 'addresses',
                         '--outcome', 'appropriate', '--note', 'Fixture.', code=2)
                self.assertEqual(baseline, set((self.root / 'systura/assessments').glob('*.json')))
                self.git('reset', '--hard', 'HEAD')
                if state == 'new':
                    (self.root / self.path('N')).unlink()
                    del self.records['N']
                    self.records['D']['addresses'] = ['A']
                self.records['A']['body'] = 'Unknown: obligation.'

    def test_conflicts_precedence_and_per_stream_supersession(self):
        dependency = self.review(relation='depends-on', outcome='valid')
        address = self.review(outcome='not-appropriate')
        self.assertEqual('not-appropriate', self.item()['status'])
        self.save(dict(address, id='parallel', outcome='appropriate'))
        self.assertEqual('conflicting-assessments', self.item()['status'])
        self.assertEqual('reviewed', self.item(relation='depends-on')['status'])
        self.records['A']['body'] = 'Pending.'
        self.write_records()
        self.assertEqual('pending', self.item()['status'])
        self.commit('Changed basis with conflict')
        self.assertEqual('conflicting-assessments', self.item()['status'])
        new = self.review()
        self.assertEqual(sorted([address['id'], 'parallel']), new['supersedes'])
        self.assertNotIn(dependency['id'], new['supersedes'])
        self.assertEqual('needs-review', self.item(relation='depends-on')['status'])
        self.assertEqual('reviewed', self.item()['status'])

    def test_report_contract_paths_and_dependency_check_compatibility(self):
        self.records['A']['depends'] = ['C']
        self.write_records()
        self.commit('Dependency cycle')
        report = self.cli('report')
        self.assertNotIn('clean', report)
        self.assertEqual('relation-aware-reviews', report['scope'])
        self.assertEqual('unresolved', report['retired_source_governance_blocking'])
        for item in report['dependencies']:
            for path in item['affected_paths']:
                self.assertEqual(len(path), len(set(path)))
                self.assertNotIn('E', path, 'Addresses-only E cannot enter dependency paths')
        for item in report['reconsiderations']:
            self.assertNotIn('affected_paths', item)
            self.assertEqual({'source', 'relation', 'target', 'status', 'source_status', 'target_status',
                              'source_ref', 'target_ref', 'assessments', 'uncommitted_assessments'}, set(item))
        check = self.cli('check', code=1)
        self.assertEqual({'scope', 'head', 'pending', 'assessment_changes_pending', 'assessment_count',
                          'dependencies', 'inactive_assessed_or_committed_edges', 'clean'}, set(check))
        self.assertEqual('depends-on', check['scope'])
        for item in check['dependencies']:
            self.assertEqual({'source', 'target', 'status', 'source_status', 'target_status',
                              'assessments', 'affected_paths'}, set(item))
            self.review(item['source'], item['target'], 'depends-on', 'valid')
        self.commit('Retain dependency evidence only')
        self.assertTrue(self.cli('check')['clean'])
        self.assertTrue(all(i['status'] == 'unassessed' for i in self.cli('report')['reconsiderations']))
        self.review()
        self.assertFalse(self.cli('check', code=1)['clean'], 'all-event evidence pending guard remains')
        self.event_path(self.review(source='E')).write_text('{}')
        self.cli('report', code=2)
        self.cli('check', code=2)

    def test_cli_all_commands_and_invalid_requests_before_publication(self):
        # Event-era SHA current/resolve/history CLI was replaced by numbered reads (task 012 S2).
        self.cli('history', code=2)
        default = self.cli('assess', self.ref('D'), self.ref('A'), '--outcome', 'valid', '--note', 'Fixture.')
        self.assertEqual((2, 'depends-on'), (default['schema'], default['relation']))
        for outcome in ('appropriate', 'not-appropriate'):
            result = self.cli('assess', self.ref('D'), self.ref('A'), '--relation', 'addresses',
                              '--outcome', outcome, '--note', 'Fixture.')
            self.assertEqual(outcome, result['outcome'])
        before = assessments.load(Repository(self.root))
        for relation, outcome, target in (('bad', 'valid', 'A'), ('addresses', 'valid', 'A'),
                                          ('depends-on', 'appropriate', 'A'), ('addresses', 'bad', 'A'),
                                          ('addresses', 'appropriate', 'U')):
            self.assertIn('error', self.cli('assess', self.ref('D'), self.ref(target), '--relation', relation,
                                           '--outcome', outcome, '--note', 'Fixture.', code=2))
        self.assertEqual(before, assessments.load(Repository(self.root)))
        self.cli('resolve', 'D@HEAD', code=2)

    def test_addresses_branch_merge_conflict_and_dropped_evidence(self):
        branch = self.git('branch', '--show-current')
        self.git('checkout', '-qb', 'review-branch')
        first = self.review()
        self.commit('Branch Addresses review')
        self.git('checkout', branch)
        second = self.review(outcome='not-appropriate')
        self.commit('Other Addresses review')
        self.git('merge', '--no-ff', '-qm', 'Retain both tips', 'review-branch')
        self.assertEqual('conflicting-assessments', self.item()['status'])
        self.assertEqual(sorted([first['id'], second['id']]), self.review()['supersedes'])
        self.git('reset', '--hard', 'HEAD~1')
        # Remove untracked resolution event before the deliberately evidence-dropping merge.
        for path in (self.root / 'systura/assessments').glob('*.json'):
            if path.stem != second['id']:
                path.unlink()
        self.git('merge', '-s', 'ours', '--no-ff', '-qm', 'Drop evidence', 'review-branch')
        with self.assertRaisesRegex(ValueError, 'dropped'):
            self.typed_report()

    def test_addresses_rewrite_deletion_and_byte_only_mutation_fail_closed(self):
        event = self.review()
        self.commit('Retain Addresses evidence')
        path = self.event_path(event)
        original = path.read_bytes()
        path.write_bytes(original.replace(b'\n', b'\r\n'))
        with self.assertRaisesRegex(ValueError, 'immutable'):
            self.typed_report()
        path.write_bytes(original)
        self.save(dict(event, note='Illicit rewrite.'))
        self.commit('Rewrite evidence')
        with self.assertRaisesRegex(ValueError, 'rewritten'):
            self.typed_report()
        self.git('reset', '--hard', 'HEAD~1')
        path.unlink()
        self.commit('Delete evidence')
        with self.assertRaisesRegex(ValueError, 'deleted'):
            self.typed_report()

    def test_publication_collision_partial_file_and_process_lock_interruption(self):
        event = self.review()
        path = self.event_path(event)
        original = path.read_bytes()
        directory = path.parent
        partial = directory / 'tmp-interrupted'
        partial.write_text('{partial')
        with assessments.locked(directory):
            with self.assertRaises(FileExistsError):
                assessments.publish(directory, dict(event, note='Must not overwrite.'))
        self.assertEqual(original, path.read_bytes())
        self.assertEqual({path.name, partial.name}, {p.name for p in directory.iterdir()})
        # A process dying while owning the real exclusive lock leaves it for inspection.
        program = ('import os; from pathlib import Path; from scripts.systura_assessments import locked; '
                   f'\nwith locked(Path({str(directory)!r})): os._exit(17)')
        result = subprocess.run([sys.executable, '-c', program], cwd=CLI.parents[1])
        self.assertEqual(17, result.returncode)
        with self.assertRaisesRegex(ValueError, 'lock exists'):
            self.review()
        self.assertEqual(original, path.read_bytes())
        (directory / '.write-lock').unlink()
        self.assertEqual(event, assessments.load(Repository(self.root))[event['id']])
