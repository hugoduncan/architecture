"""Navigation/index maintenance through real files and Git fixtures."""

import json
from pathlib import Path
import subprocess
import unittest

from test_systura_review import GitFixture
from scripts import systura_catalog as catalog
from scripts.systura_maintain import plan, recover, parse
from scripts.systura_publish import capture, journal_path, encode, writer_lock
from scripts.systura_navigation import rewrite

CLI = Path(__file__).resolve().parents[1] / 'scripts' / 'systura_maintain.py'


def snapshot(root):
    """Maintenance's manifest-bound working inputs (path -> exact bytes)."""
    root, head = catalog.repository(root)
    navigation = catalog.markdown_paths(root)
    return capture(root, head, navigation=navigation)[1].files


class MaintenanceTests(GitFixture):
    def write_records(self):
        """Numbered fixture: every definition carries `Revision: 1` below its heading."""
        super().write_records()
        for ident in self.records:
            path = self.root / self.path(ident)
            heading, rest = path.read_text().split('\n', 1)
            path.write_text(f'{heading}\n\nRevision: 1\n{rest}')

    def test_title_change_repairs_typed_labels_including_retired_sources(self):
        self.records['B']['retired'] = True
        self.write_records()
        before = snapshot(self.root)
        after = plan(before, 'change', 'A', title='New obligation title')
        self.assertIn(b'# A New obligation title', after[self.path('A')])
        self.assertIn('[A — New obligation title]'.encode(), after[self.path('B')])
        self.assertEqual(b'A\texample\tNew obligation title\tsystura/example/requirements/A-record.md\n',
                         after['systura/requirements-index.tsv'].splitlines(keepends=True)[0])
        self.assertEqual(before, snapshot(self.root), 'preview must not write')
        result = self.apply_cli('change', 'A', '--title', 'New obligation title', '--non-material')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertEqual(after, snapshot(self.root))

    def test_retirement_rebases_incoming_outgoing_and_external_navigation(self):
        self.records['A']['depends'] = ['U']
        self.write_records()
        external = self.root / 'notes.md'
        external.write_text('[A](systura/example/requirements/A-record.md#subject)\n'
                            'Historical `A@abcdef` stays.\n')
        before = snapshot(self.root)
        after = plan(before, 'retire', 'A')
        moved = 'systura/example/requirements/archived/A-record.md'
        self.assertNotIn(self.path('A'), after)
        self.assertIn(b'(../U-record.md)', after[moved])
        self.assertIn(b'(archived/A-record.md)', after[self.path('B')])
        self.assertIn(b'(systura/example/requirements/archived/A-record.md#subject)', after['notes.md'])
        self.assertIn(b'`A@abcdef`', after['notes.md'])
        restored = plan(after, 'restore', 'A')
        self.assertEqual(before[self.path('A')], restored[self.path('A')])
        self.assertEqual(before['notes.md'], restored['notes.md'])

    def test_move_rebases_self_links_and_preserves_ordinary_label(self):
        name = self.path('A')
        p = self.root / name
        p.write_text(p.read_text() + '\n[Self](A-record.md#subject)\n')
        (self.root / 'notes.md').write_text('[Custom label](systura/example/requirements/A-record.md)\n')
        after = plan(snapshot(self.root), 'change', 'A', path='systura/example/requirements/A-renamed.md')
        self.assertIn(b'[Self](A-renamed.md#subject)', after['systura/example/requirements/A-renamed.md'])
        self.assertIn(b'[Custom label]', after['notes.md'])

    def test_reindex_repairs_authoritative_title_and_new_definitions(self):
        path = self.root / self.path('A')
        path.write_text(path.read_text().replace('# A A', '# A Updated'))
        new = self.root / 'systura/example/requirements/N-new.md'
        new.write_text('# N New\n\nRevision: 1\n\nNew obligation.\n')
        after = plan(snapshot(self.root), 'reindex')
        result = parse(after)
        self.assertEqual('Updated', result.records['A'].title)
        self.assertEqual(1, result.records['N'].revision)
        self.assertIn(b'B\tdepends-on\tA\n', result.tsv())

    def test_reindex_rejects_unnumbered_new_definition(self):
        (self.root / 'systura/example/requirements/N-new.md').write_text('# N New\n\nDraft.\n')
        before = snapshot(self.root)
        with self.assertRaisesRegex(ValueError, 'missing revision marker'):
            plan(before, 'reindex')
        self.assertEqual(before, snapshot(self.root))

    def test_change_rejects_malformed_marker_in_input_catalog(self):
        path = self.root / self.path('U')
        path.write_text(path.read_text().replace('Revision: 1', 'Revision: 01'))
        with self.assertRaisesRegex(ValueError, 'malformed revision marker'):
            plan(snapshot(self.root), 'change', 'A', title='New')

    def test_reindex_manual_move_uses_old_index_to_repair_links(self):
        old = self.root / self.path('A')
        new = old.with_name('A-renamed.md')
        old.rename(new)
        after = plan(snapshot(self.root), 'reindex')
        self.assertIn(b'(A-renamed.md)', after[self.path('B')])
        self.assertIn(b'A-renamed.md', after['systura/requirements-index.tsv'])

    def test_index_cannot_silently_drop_deleted_ids(self):
        (self.root / self.path('A')).unlink()
        with self.assertRaisesRegex(ValueError, 'disappeared'):
            plan(snapshot(self.root), 'reindex')

    def test_invalid_destinations_titles_and_collisions_are_rejected(self):
        before = snapshot(self.root)
        for path in ('../escape.md', 'systura/other/requirements/A-record.md',
                     'systura/example/decisions/A-record.md',
                     'systura/example/requirements/archived/A-record.md'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                plan(before, 'change', 'A', path=path)
        for title in ('', 'bad\ttitle', '[unsafe]'):
            with self.subTest(title=title), self.assertRaises(ValueError):
                plan(before, 'change', 'A', title=title)
        duplicate = dict(before)
        duplicate['systura/example/requirements/A-other.md'] = b'# Z Another\n'
        with self.assertRaises(ValueError):
            plan(duplicate, 'change', 'A', path='systura/example/requirements/A-other.md')

    def test_reference_style_affected_links_fail_without_writing(self):
        (self.root / 'notes.md').write_text('[named]: systura/example/requirements/A-record.md\n')
        before = snapshot(self.root)
        with self.assertRaisesRegex(ValueError, 'outside supported'):
            plan(before, 'retire', 'A')
        self.assertEqual(before, snapshot(self.root))

    def test_fenced_inline_code_and_historical_references_are_preserved(self):
        text = ('[A — A](A-record.md)\n`[A — A](A-record.md)`\n'
                '```markdown\n[A — A](A-record.md)\n```\nA@abcdef\n')
        changed = rewrite(text, 'docs/B.md', 'docs/B.md', {'docs/A-record.md': 'docs/archived/A-record.md'},
                          {'docs/A-record.md': ('A', 'New')})
        self.assertTrue(changed.startswith('[A — New](archived/A-record.md)'))
        self.assertIn('`[A — A](A-record.md)`', changed)
        self.assertIn('```markdown\n[A — A](A-record.md)\n```', changed)
        self.assertTrue(changed.endswith('A@abcdef\n'))

    def test_assessment_json_and_generated_links_do_not_redirect_replacements(self):
        directory = self.root / 'systura' / 'assessments'
        directory.mkdir()
        event = directory / 'fixture.json'
        event.write_text('{"source":"A@abcdef","path":"A-record.md"}')
        original = event.read_bytes()
        result = self.apply_cli('retire', 'A')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertEqual(original, event.read_bytes())
        self.assertIn(b'B\tdepends-on\tA\n', (self.root / 'systura/relationships-index.tsv').read_bytes())

    def test_changed_preconditions_abort_apply(self):
        original = (self.root / self.path('A')).read_bytes()
        response, saved = self.preview('change', 'A', '--title', 'New', '--non-material')
        (self.root / 'concurrent.md').write_text('new work')
        result = self.run_cli('change', 'A', '--title', 'New', '--non-material',
                              '--apply', '--preview', str(saved), '--token', response['token'])
        self.assertEqual('stale-preview', self.error_code(result))
        self.assertFalse(journal_path(self.root).exists())
        self.assertEqual(original, (self.root / self.path('A')).read_bytes())

    def test_recovery_restores_partial_transaction_but_refuses_later_edits(self):
        before = snapshot(self.root)
        after = plan(before, 'change', 'A', title='New')
        changed = [name for name in before.keys() | after.keys() if before.get(name) != after.get(name)]
        payload = {name: {'before': encode(before.get(name)), 'after': encode(after.get(name))} for name in changed}
        journal_path(self.root).write_text(json.dumps(payload))
        target = self.root / self.path('A')
        target.write_bytes(after[self.path('A')])
        recover(self.root)
        self.assertEqual(before, snapshot(self.root))
        journal_path(self.root).write_text(json.dumps(payload))
        target.write_text('later unrelated edits')
        with self.assertRaisesRegex(ValueError, 'later edits'):
            recover(self.root)
        self.assertTrue(journal_path(self.root).exists())
        self.assertEqual('later unrelated edits', target.read_text())

    def test_ignored_canonical_definitions_are_not_silently_omitted(self):
        (self.root / '.gitignore').write_text('systura/example/requirements/N-new.md\n')
        (self.root / 'systura/example/requirements/N-new.md').write_text('# N New\n\nRevision: 1\n')
        after = plan(snapshot(self.root), 'reindex')
        self.assertIn(b'N\texample\tNew', after['systura/requirements-index.tsv'])

    def test_reindex_refuses_type_reassignment(self):
        old = self.root / self.path('A')
        new = self.root / 'systura/example/decisions/A-record.md'
        new.parent.mkdir(parents=True)
        old.rename(new)
        with self.assertRaisesRegex(ValueError, 'entity/type'):
            plan(snapshot(self.root), 'reindex')

    def test_new_destination_appearing_after_plan_is_not_overwritten(self):
        name = 'systura/example/requirements/A-new.md'
        response, saved = self.preview('change', 'A', '--path', name, '--non-material')
        (self.root / name).write_text('User content')
        result = self.run_cli('change', 'A', '--path', name, '--non-material',
                              '--apply', '--preview', str(saved), '--token', response['token'])
        self.assertEqual(2, result.returncode, result.stdout)
        self.assertFalse(journal_path(self.root).exists())
        self.assertEqual('User content', (self.root / name).read_text())

    def test_version_pinned_markdown_citation_is_not_retargeted(self):
        text = '[A@abcdef](A-record.md)\n[A](A-record.md)\n'
        actual = rewrite(text, 'docs/B.md', 'docs/B.md',
                         {'docs/A-record.md': 'docs/archived/A-record.md'}, {})
        self.assertTrue(actual.startswith('[A@abcdef](A-record.md)'))
        self.assertIn('[A](archived/A-record.md)', actual)

    def test_pinned_labels_keep_number_while_title_and_path_are_repaired(self):
        moves = {'docs/A-record.md': 'docs/archived/A-record.md'}
        titles = {'docs/A-record.md': ('A', 'New')}
        text = ('- Depends on: [A@3 — Old](A-record.md)\n'
                '- Depends on: [A — Old](A-record.md)\n'
                '[A@3](A-record.md) and [Custom](A-record.md#x)\n'
                '[AB@3 — Old](A-record.md)\n')
        actual = rewrite(text, 'docs/B.md', 'docs/B.md', moves, titles)
        self.assertEqual('- Depends on: [A@3 — New](archived/A-record.md)\n'
                         '- Depends on: [A — New](archived/A-record.md)\n'
                         '[A@3](A-record.md) and [Custom](archived/A-record.md#x)\n'
                         '[AB@3 — Old](archived/A-record.md)\n', actual)

    def test_archived_source_pins_survive_target_rename(self):
        actual = rewrite('- Depends on: [A@2 — Old](../A-record.md)\n',
                         'docs/archived/B.md', 'docs/archived/B.md',
                         {'docs/A-record.md': 'docs/A-renamed.md'},
                         {'docs/A-record.md': ('A', 'New')})
        self.assertEqual('- Depends on: [A@2 — New](../A-renamed.md)\n', actual)

    def test_recovery_rejects_absolute_and_git_metadata_paths(self):
        for name in (str(self.root / 'notes.md'), '.git/config'):
            with self.subTest(name=name):
                journal_path(self.root).write_text(json.dumps({name: {'before': None, 'after': None}}))
                with self.assertRaisesRegex(ValueError, 'unsafe'):
                    recover(self.root)
                journal_path(self.root).unlink()

    def test_corrupt_index_cannot_redirect_another_logical_target(self):
        index = self.root / 'systura/requirements-index.tsv'
        index.write_text(index.read_text().replace('A-record.md', 'U-record.md'))
        (self.root / 'notes.md').write_text('[U](systura/example/requirements/U-record.md)\n')
        before = snapshot(self.root)
        with self.assertRaisesRegex(ValueError, 'ownership|different definition'):
            plan(before, 'reindex')
        self.assertEqual(before, snapshot(self.root))

    def test_angle_bracket_destination_rejected_without_corruption(self):
        path = self.root / self.path('A')
        path.write_text(path.read_text() + '\n[U](<U-record.md>)\n')
        before = snapshot(self.root)
        with self.assertRaisesRegex(ValueError, 'unsupported'):
            plan(before, 'retire', 'A')
        self.assertEqual(before, snapshot(self.root))

    def test_multibacktick_code_and_external_fragment_links_stay_literal(self):
        text = '``literal ` [U](U-record.md)``\n[Web](https://example.com) [Section](#subject)\n'
        actual = rewrite(text, 'docs/A.md', 'docs/archived/A.md', {'docs/A.md': 'docs/archived/A.md'}, {})
        self.assertEqual(text, actual)

    def test_recovery_cannot_interrupt_live_transaction_owner(self):
        before = snapshot(self.root)
        after = plan(before, 'change', 'A', title='New')
        payload = {name: {'before': encode(before.get(name)), 'after': encode(after.get(name))}
                   for name in before.keys() | after.keys() if before.get(name) != after.get(name)}
        journal_path(self.root).write_text(json.dumps(payload))
        with writer_lock(self.root):
            result = subprocess.run(['python3', str(CLI), '--root', str(self.root), 'recover', '--apply'],
                                    capture_output=True, text=True)
            self.assertEqual(2, result.returncode)
            self.assertEqual('writer-busy', json.loads(result.stdout)['error']['code'])
            self.assertTrue(journal_path(self.root).exists())
        recover(self.root)
        self.assertEqual(before, snapshot(self.root))

    def test_unsupported_local_destinations_fail_instead_of_changing_meaning(self):
        for destination in ('U-record.md?view=1', '%55-record.md', 'U%2drecord.md'):
            with self.subTest(destination=destination), self.assertRaisesRegex(ValueError, 'unsupported relative'):
                rewrite(f'[U]({destination})\n', 'docs/A.md', 'docs/archived/A.md',
                        {'docs/A.md': 'docs/archived/A.md'}, {})

    def test_unmatched_runs_and_multiline_code_spans_preserve_examples(self):
        for text in ('`` unmatched `literal [U](U-record.md)`\n',
                     '`literal\n[U](U-record.md)\n`\n',
                     '``literal `\n[U](U-record.md)``\n'):
            with self.subTest(text=text):
                self.assertEqual(text, rewrite(text, 'docs/A.md', 'docs/archived/A.md',
                                              {'docs/A.md': 'docs/archived/A.md'}, {}))

    def test_backticks_cannot_hide_links_across_paragraph_boundaries(self):
        text = '`unmatched opener\n\n[U](U-record.md)\n\nunmatched closer`\n'
        actual = rewrite(text, 'docs/A.md', 'docs/archived/A.md',
                         {'docs/A.md': 'docs/archived/A.md'}, {})
        self.assertIn('[U](../U-record.md)', actual)

    def run_cli(self, *args):
        return subprocess.run(['python3', str(CLI), '--root', str(self.root), *args],
                              capture_output=True, text=True)

    def preview(self, *args):
        """Run a preview, save its response, return (response, saved path)."""
        result = self.run_cli(*args)
        self.assertEqual(0, result.returncode, result.stdout)
        response = json.loads(result.stdout)
        saved = self.root.parent / f'preview-{id(response)}.json'
        saved.write_text(result.stdout)
        self.addCleanup(saved.unlink, missing_ok=True)
        return response, saved

    def apply_cli(self, *args):
        response, saved = self.preview(*args)
        return self.run_cli(*args, '--apply', '--preview', str(saved), '--token', response['token'])

    def error_code(self, result):
        self.assertEqual(2, result.returncode, result.stdout)
        return json.loads(result.stdout)['error']['code']

    def commit_records(self):
        self.git('add', '-A')
        self.git('commit', '-q', '--allow-empty', '-m', 'Numbered records')

    def test_cli_preview_apply_and_idempotent_reindex(self):
        before = snapshot(self.root)
        response, saved = self.preview('change', 'A', '--title', 'New', '--non-material')
        self.assertEqual(('preview', False), (response['effect'], response['applied']))
        self.assertEqual({'id': 'A', 'title': 'New', 'non-material': True},
                         response['request']['operation']['arguments'])
        self.assertEqual(before, snapshot(self.root))
        result = self.run_cli('change', 'A', '--title', 'New', '--non-material',
                              '--apply', '--preview', str(saved), '--token', response['token'])
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertEqual(('write', True), (json.loads(result.stdout)['effect'], json.loads(result.stdout)['applied']))
        self.assertIn(b'# A New', (self.root / self.path('A')).read_bytes())
        self.assertEqual([], json.loads(self.run_cli('reindex', '--non-material').stdout)['changed'])

    def test_preview_and_apply_emit_working_catalog_diagnostics(self):
        review = CLI.parent / 'systura_review.py'

        def validate():
            run = subprocess.run(['python3', str(review), '--root', str(self.root),
                                  'validate', '--state', 'working'], capture_output=True, text=True)
            self.assertEqual(0, run.returncode, run.stdout)
            return json.loads(run.stdout)['diagnostics']

        expected = validate()
        self.assertEqual(['incomplete-pin'] * 2, [d['code'] for d in expected])
        response, saved = self.preview('change', 'A', '--title', 'New', '--non-material')
        self.assertEqual(expected, response['diagnostics'])
        self.assertEqual(expected, self.preview('reindex', '--non-material')[0]['diagnostics'])
        result = self.run_cli('change', 'A', '--title', 'New', '--non-material',
                              '--apply', '--preview', str(saved), '--token', response['token'])
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertEqual(validate(), json.loads(result.stdout)['diagnostics'])

    def test_preview_reports_pre_write_pending_and_apply_post_write(self):
        self.commit_records()
        for args in (('change', 'A', '--title', 'New', '--non-material'), ('retire', 'A')):
            with self.subTest(args=args):
                response, saved = self.preview(*args)
                self.assertEqual([], response['pending'])
                result = self.run_cli(*args, '--apply', '--preview', str(saved),
                                      '--token', response['token'])
                self.assertEqual(0, result.returncode, result.stdout)
                self.assertEqual(['A', 'B'], json.loads(result.stdout)['pending'])
                self.git('reset', '-q', '--hard')
                self.git('clean', '-qfd')

    def test_proposal_parses_each_working_byte_set_once(self):
        from scripts import systura_maintain as maintain
        self.commit_records()
        root, head = catalog.repository(self.root)
        parsed, prepared = [], []
        originals = catalog.parse_catalog, catalog.prepare_reindex

        def parse_catalog(snapshot, *rest, **options):
            if snapshot.state == 'working':
                parsed.append(tuple(sorted(snapshot.files.items())))
            return originals[0](snapshot, *rest, **options)

        def prepare_reindex(snapshot):
            prepared.append(tuple(sorted(snapshot.files.items())))
            return originals[1](snapshot)

        catalog.parse_catalog, catalog.prepare_reindex = parse_catalog, prepare_reindex
        try:
            for name, arguments in (('change', {'id': 'A', 'title': 'New', 'non-material': True}),
                                    ('retire', {'id': 'A'}), ('reindex', {'non-material': True})):
                with self.subTest(operation=name):
                    parsed.clear()
                    prepared.clear()
                    maintain.proposal(root, head, {'name': name, 'arguments': arguments, 'conflicts': []})
                    self.assertEqual(len(parsed), len(set(parsed)))
                    self.assertEqual(2 if name != 'reindex' else 1, len(parsed))
                    self.assertEqual(1, len(prepared))
        finally:
            catalog.parse_catalog, catalog.prepare_reindex = originals

    def test_apply_refuses_changed_inputs_arguments_and_token(self):
        response, saved = self.preview('change', 'A', '--title', 'New', '--non-material')
        token = response['token']
        apply = ['--apply', '--preview', str(saved), '--token']
        self.assertEqual('stale-preview', self.error_code(
            self.run_cli('change', 'A', '--title', 'Other', '--non-material', *apply, token)))
        self.assertEqual('stale-preview', self.error_code(
            self.run_cli('change', 'A', '--title', 'New', '--non-material', *apply, '0' * 64)))
        (self.root / 'concurrent.md').write_text('new work')
        before = snapshot(self.root)
        self.assertEqual('stale-preview', self.error_code(
            self.run_cli('change', 'A', '--title', 'New', '--non-material', *apply, token)))
        self.assertEqual(before, snapshot(self.root))
        self.assertFalse(journal_path(self.root).exists())

    def test_cli_usage_errors_exit_2_without_writes(self):
        before = snapshot(self.root)
        for args in (('change', 'A', '--title', 'New'), ('change', 'A', '--non-material'),
                     ('reindex',), ('recover',), ('retire', 'A', '--apply'),
                     ('--apply', 'change', 'A', '--title', 'New', '--non-material')):
            with self.subTest(args=args):
                self.assertEqual('usage', self.error_code(self.run_cli(*args)))
        self.assertEqual('invalid-maintenance', self.error_code(self.run_cli('restore', 'A')))
        self.assertEqual(before, snapshot(self.root))

    def test_retire_and_restore_allocate_lifecycle_revisions_through_commits(self):
        self.commit_records()
        archived = 'systura/example/requirements/archived/A-record.md'
        response, _ = self.preview('retire', 'A')
        self.assertEqual([{'id': 'A', 'retained': [1], 'index': [1], 'working': [1]}],
                         response['request']['capture']['allocations'])
        result = self.apply_cli('retire', 'A')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertIn(b'\nRevision: 2\n', (self.root / archived).read_bytes())
        self.assertIn(b'\nRevision: 1\n', (self.root / self.path('B')).read_bytes(),
                      'repaired sources retain their numbers')
        refused = self.run_cli('restore', 'A')
        self.assertEqual('invalid-maintenance', self.error_code(refused))
        self.assertIn('commit the pending transition', refused.stdout)
        self.commit_records()
        result = self.apply_cli('restore', 'A')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertIn(b'\nRevision: 3\n', (self.root / self.path('A')).read_bytes())

    def test_lifecycle_allocation_exceeds_retained_revisions(self):
        self.commit_records()
        p = self.root / self.path('A')
        p.write_text(p.read_text().replace('Revision: 1', 'Revision: 4'))
        self.commit_records()
        p.write_text(p.read_text().replace('Revision: 4', 'Revision: 2'))
        self.commit_records()  # a lower current marker cannot reuse retained 4
        result = self.run_cli('retire', 'A')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertIn('+Revision: 5', ''.join(json.loads(result.stdout)['diffs'].values()))

    def edit(self, ident, old, new):
        p = self.root / self.path(ident)
        p.write_text(p.read_text().replace(old, new))

    def assert_reindex_rejected(self, state, pattern):
        before = snapshot(self.root)
        result = self.run_cli('reindex', '--non-material')
        self.assertEqual('invalid-catalog', self.error_code(result))
        error = json.loads(result.stdout)['error']
        self.assertEqual(state, error['detail']['input_state'], result.stdout)
        self.assertRegex(error['message'], pattern)
        self.assertEqual(before, snapshot(self.root))
        self.assertFalse(journal_path(self.root).exists())

    def test_reindex_manual_title_preparation(self):
        self.edit('A', '# A A', '# A Updated')
        response, _ = self.preview('reindex', '--non-material')
        self.assertEqual(['A'], response['pending'], 'pre-repair: only the edited target')
        result = self.apply_cli('reindex', '--non-material')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertEqual(['A', 'B'], json.loads(result.stdout)['pending'],
                         'post-write: repaired source label is pending too')
        self.assertIn('[A — Updated]', (self.root / self.path('B')).read_text())
        self.assertIn('Revision: 1', (self.root / self.path('B')).read_text())

    def test_reindex_numbered_unindexed_addition(self):
        new = self.root / 'systura/example/requirements/N-new.md'
        new.write_text('# N New\n\nRevision: 1\n\nNew obligation.\n')
        response, _ = self.preview('reindex', '--non-material')
        self.assertEqual(['N'], response['pending'])
        new.write_text('# N New\n\nRevision: 2\n\nNew obligation.\n')
        self.assert_reindex_rejected('working', 'must start at Revision: 1')

    def test_reindex_rejects_retained_id_reuse(self):
        self.git('rm', '-q', self.path('U'))
        rows = self.root / 'systura/requirements-index.tsv'
        rows.write_text(''.join(l for l in rows.read_text().splitlines(keepends=True) if not l.startswith('U\t')))
        self.commit_records()
        (self.root / self.path('U')).write_text('# U Reused\n\nRevision: 1\n\nOther.\n')
        self.assert_reindex_rejected('working', 'retained ID')

    def test_reindex_staged_drift_rejected(self):
        self.edit('A', '# A A', '# A Updated')
        self.git('add', self.path('A'))
        self.assert_reindex_rejected('index', 'heading does not match')

    def test_reindex_coherent_staged_edit_contributes_pending(self):
        self.edit('U', 'Unrelated.', 'Unrelated, edited.')
        self.git('add', self.path('U'))
        self.edit('A', '# A A', '# A Updated')
        response, _ = self.preview('reindex', '--non-material')
        self.assertEqual(['A', 'U'], response['pending'])

    def test_reindex_malformed_marker_rejected(self):
        for old, new in (('Revision: 1', 'Revision: 01'), ('Revision: 1\n', ''),
                         ('Revision: 1\n', 'Revision: 1\n\nRevision: 2\n')):
            with self.subTest(new=new):
                self.edit('A', old, new)
                self.edit('A', '# A A', '# A Updated')
                self.assert_reindex_rejected('working', 'revision marker')
                self.git('checkout', '-q', '--', self.path('A'))

    def test_reindex_prior_ownership_rejected(self):
        rows = self.root / 'systura/requirements-index.tsv'
        original = rows.read_text()
        cases = (
            (original + 'X\tbad\n', 'malformed index row'),
            (original.replace('B\texample\tB\t', 'A\texample\tB\t'), 'duplicate index ID'),
            (original.replace('U-record.md', 'B-record.md'), 'ownership|duplicate'),
            (''.join(l for l in original.splitlines(keepends=True) if not l.startswith('U\t')),
             'lost its prior index row'),
        )
        for content, pattern in cases:
            with self.subTest(pattern=pattern):
                rows.write_text(content)
                self.assert_reindex_rejected('working', pattern)
        rows.write_text(original)
        archived = self.root / 'systura/example/requirements/archived'
        archived.mkdir()
        (self.root / self.path('U')).rename(archived / 'U-record.md')
        self.assert_reindex_rejected('working', 'use retire/restore')

    def test_reindex_pending_projection(self):
        rows = self.root / 'systura/requirements-index.tsv'
        rows.write_text(rows.read_text().replace('U\texample\tU\t', 'U\texample\tStale\t'))
        (self.root / 'systura/relationships-index.tsv').write_text('')
        response, _ = self.preview('reindex', '--non-material')
        self.assertEqual(['U'], response['pending'], 'stale row only; TSV drift adds no IDs')
        result = self.apply_cli('reindex', '--non-material')
        self.assertEqual([], json.loads(result.stdout)['pending'])

    def test_reindex_manual_move_preparation(self):
        self.records['C']['retired'] = True
        self.records['C']['depends'] = ['A']
        self.write_records()
        self.commit_records()
        old = self.root / self.path('A')
        old.rename(old.with_name('A-renamed.md'))
        response, _ = self.preview('reindex', '--non-material')
        self.assertEqual(['A'], response['pending'])
        result = self.apply_cli('reindex', '--non-material')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertIn('(A-renamed.md)', (self.root / self.path('B')).read_text())
        self.assertIn('(../A-renamed.md)', (self.root / self.path('C')).read_text(),
                      'archived incoming source repaired')
        self.assertIn('A-renamed.md', (self.root / 'systura/requirements-index.tsv').read_text())
        self.assertEqual([], json.loads(self.run_cli('reindex', '--non-material').stdout)['changed'])

    def test_reindex_complete_proposal_required(self):
        self.edit('A', '# A A', '# A Updated')
        dep = '- Depends on: [A — A](A-record.md)\n'
        cases = (
            ('B', dep, dep + '- Depends on: [Z — Z](Z-record.md)\n', 'unknown target ID Z'),
            ('B', dep, dep + dep, 'duplicate relationship'),
            ('B', dep, dep.replace('A — A', 'A@0 — A'), 'pin|malformed'),
            ('B', dep, dep + '- Refines: [A — A](A-record.md)\n', ''),
        )
        notes = self.root / 'notes.md'
        for ident, old, new, pattern in cases:
            with self.subTest(new=new):
                original = (self.root / self.path(ident)).read_bytes()
                self.edit(ident, old, new)
                if not pattern:  # Refines cycle: A refines B refines A
                    self.edit('A', 'Unknown: obligation.\n', 'Unknown: obligation.\n\n'
                              '## Relationships\n\n- Refines: [B — B](B-record.md)\n')
                    pattern = 'cycle'
                self.assert_reindex_rejected('working', pattern)
                (self.root / self.path(ident)).write_bytes(original)
                self.edit('A', '\n## Relationships\n\n- Refines: [B — B](B-record.md)\n', '')
        notes.write_text('[named]: systura/example/requirements/A-record.md\n')
        old = self.root / self.path('A')
        old.rename(old.with_name('A-renamed.md'))
        before = snapshot(self.root)
        result = self.run_cli('reindex', '--non-material')
        self.assertRegex(json.loads(result.stdout)['error']['message'], 'outside supported')
        self.assertEqual(2, result.returncode)
        self.assertEqual(before, snapshot(self.root))

    def test_reindex_capture_and_idempotence(self):
        self.edit('A', '# A A', '# A Updated')
        rows = self.root / 'systura/requirements-index.tsv'
        mutations = (
            lambda: rows.write_text(rows.read_text().replace('U\texample\tU\t', 'U\texample\tX\t')),
            lambda: self.edit('U', 'Unrelated.', 'Unrelated, again.'),
            lambda: self.git('add', self.path('U')),
            lambda: self.git('commit', '-q', '--allow-empty', '-m', 'ref moves'),
        )
        for mutate in mutations:
            with self.subTest(mutate=mutate):
                response, saved = self.preview('reindex', '--non-material')
                mutate()
                before = snapshot(self.root)
                result = self.run_cli('reindex', '--non-material', '--apply', '--preview',
                                      str(saved), '--token', response['token'])
                self.assertEqual('stale-preview', self.error_code(result))
                self.assertEqual(before, snapshot(self.root))
        (self.root / 'unrelated.txt').write_text('keep')
        index_before = self.git('ls-files', '-s')
        result = self.apply_cli('reindex', '--non-material')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertEqual('keep', (self.root / 'unrelated.txt').read_text())
        self.assertEqual(index_before, self.git('ls-files', '-s'))
        again = json.loads(self.run_cli('reindex', '--non-material').stdout)
        self.assertEqual(([], []), (again['changed'], again['request']['capture']['allocations']))

    def test_reindex_idempotent_after_prepared_lifecycle_transition(self):
        self.commit_records()
        self.assertEqual(0, self.apply_cli('retire', 'A').returncode)
        again = json.loads(self.run_cli('reindex', '--non-material').stdout)
        self.assertEqual([], again['changed'])

    def test_revision_rejected_for_non_lifecycle_operation(self):
        with self.assertRaisesRegex(ValueError, 'only retire/restore'):
            plan(snapshot(self.root), 'change', 'A', title='New', revision=2)


    # Remaining maintenance guards exercised only through the token CLI.

    def tree_state(self):
        """Exact working bytes (symlinks as link text) plus index entries."""
        files = {str(p.relative_to(self.root)): (p.readlink() if p.is_symlink() else p.read_bytes())
                 for p in self.root.rglob('*') if '.git' not in p.parts and (p.is_symlink() or p.is_file())}
        return files, self.git('ls-files', '-s')

    def assert_rejected(self, args, code, pattern=None):
        before = self.tree_state()
        result = self.run_cli(*args)
        self.assertEqual(code, self.error_code(result))
        if pattern:
            self.assertRegex(json.loads(result.stdout)['error']['message'], pattern)
        self.assertEqual(before, self.tree_state())
        self.assertFalse(journal_path(self.root).exists())

    def test_cli_old_index_repair_rebases_links_and_is_idempotent(self):
        old = self.root / self.path('B')
        old.rename(old.with_name('B-moved.md'))
        result = self.apply_cli('reindex', '--non-material')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertIn('(B-moved.md)', (self.root / self.path('C')).read_text())
        self.assertIn('B-moved.md', (self.root / 'systura/requirements-index.tsv').read_text())
        repeat, _ = self.preview('reindex', '--non-material')
        self.assertEqual([], repeat['changed'])

    def test_cli_change_rejects_collisions_and_invalid_destinations(self):
        for path in (self.path('B'), '../escape.md',
                     'systura/example/decisions/A-record.md'):
            with self.subTest(path=path):
                self.assert_rejected(('change', 'A', '--path', path, '--non-material'),
                                     'invalid-maintenance')

    def test_cli_malformed_catalog_rejected(self):
        self.edit('A', 'Revision: 1', 'Revision: one')
        self.assert_rejected(('change', 'A', '--title', 'New', '--non-material'),
                             'invalid-catalog')

    def test_cli_missing_old_path_rejected(self):
        (self.root / self.path('U')).unlink()
        self.assert_rejected(('reindex', '--non-material'), 'invalid-catalog')
        self.assert_rejected(('change', 'U', '--title', 'New', '--non-material'),
                             'invalid-catalog')

    def test_cli_symlinked_definition_rejected(self):
        target = self.root / self.path('U')
        moved = self.root.parent / f'outside-{id(self)}.md'
        target.rename(moved)
        self.addCleanup(moved.unlink, missing_ok=True)
        target.symlink_to(moved)
        self.assert_rejected(('reindex', '--non-material'), 'invalid-catalog', 'symlink')
        self.assert_rejected(('change', 'A', '--title', 'New', '--non-material'),
                             'invalid-catalog')


    def conflict_file(self, ident, revision):
        path = self.root.parent / f'conflicts-{id(self)}-{ident}-{revision}.json'
        path.write_text(json.dumps({'format': 'systura-conflicts/1', 'conflicts': [
            {'id': ident, 'revision': revision, 'note': 'materially different meanings'}]}))
        self.addCleanup(path.unlink, missing_ok=True)
        return str(path)

    def test_cli_lifecycle_blocks_any_conflict_for_allocated_id(self):
        self.commit_records()
        self.assert_rejected(('--known-conflict', self.conflict_file('A', 7), 'retire', 'A'),
                             'known-conflict')
        result = self.run_cli('--known-conflict', self.conflict_file('B', 7), 'retire', 'A')
        self.assertEqual(0, result.returncode, result.stdout)

    def test_cli_change_and_reindex_block_rewritten_definition_conflicts(self):
        blocked = self.conflict_file('A', 1)
        self.assert_rejected(('--known-conflict', blocked, 'change', 'A', '--title', 'New',
                              '--non-material'), 'known-conflict')
        other = self.conflict_file('A', 2)
        result = self.run_cli('--known-conflict', other, 'change', 'A', '--title', 'New',
                              '--non-material')
        self.assertEqual(0, result.returncode, result.stdout)
        self.edit('A', '# A A', '# A Updated')
        self.assert_rejected(('--known-conflict', blocked, 'reindex', '--non-material'),
                             'known-conflict')
        unrelated = self.run_cli('--known-conflict', self.conflict_file('U', 1),
                                 'reindex', '--non-material')
        self.assertEqual(0, unrelated.returncode, unrelated.stdout)


if __name__ == '__main__':
    unittest.main()
