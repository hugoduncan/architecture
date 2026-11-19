"""Navigation/index maintenance through real files and Git fixtures."""

import json
import os
from pathlib import Path
import subprocess
import unittest

from scripts.systura_publish import journal_path, encode, operation_lock
from tests.systura_fixtures import RecordsFixture, tree_state

CLI = Path(__file__).resolve().parents[1] / 'scripts' / 'systura_maintain.py'


class MaintenanceFixture(RecordsFixture):
    def run_cli(self, *args, timeout=None):
        result = subprocess.run(['python3', str(CLI), '--root', str(self.root), *args],
                                capture_output=True, text=True, timeout=timeout)
        if result.stdout.startswith('{'):
            self.assertEqual('systura/2', json.loads(result.stdout)['format'])
        return result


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


    def edit(self, ident, old, new):
        p = self.root / self.path(ident)
        p.write_text(p.read_text().replace(old, new))


    def assert_reindex_rejected(self, state, pattern):
        before = tree_state(self.root)
        result = self.run_cli('reindex', '--non-material')
        self.assertEqual('invalid-catalog', self.error_code(result))
        error = json.loads(result.stdout)['error']
        self.assertEqual(state, error['detail']['input_state'], result.stdout)
        self.assertRegex(error['message'], pattern)
        self.assertEqual(before, tree_state(self.root))
        self.assertFalse(journal_path(self.root).exists())


    def assert_rejected(self, args, code, pattern=None):
        before = tree_state(self.root)
        result = self.run_cli(*args)
        self.assertEqual(code, self.error_code(result))
        if pattern:
            self.assertRegex(json.loads(result.stdout)['error']['message'], pattern)
        self.assertEqual(before, tree_state(self.root))
        self.assertFalse(journal_path(self.root).exists())


    def conflict_file(self, ident, revision):
        path = self.root.parent / f'conflicts-{id(self)}-{ident}-{revision}.json'
        path.write_text(json.dumps({'format': 'systura-conflicts/1', 'conflicts': [
            {'id': ident, 'revision': revision, 'note': 'materially different meanings'}]}))
        self.addCleanup(path.unlink, missing_ok=True)
        return str(path)


    def review_cli(self, *args):
        run = subprocess.run(['python3', str(CLI.parent / 'systura_review.py'),
                              '--root', str(self.root), *args], capture_output=True, text=True)
        self.assertEqual(0, run.returncode, run.stdout)
        return json.loads(run.stdout)

    def statuses(self):
        return {(e['source'], e['target'], e['pin']): e['status']
                for e in self.review_cli('status', '--all')['dependencies']}


class ChangeLifecycleTests(MaintenanceFixture):
    def test_title_change_repairs_typed_labels_including_retired_sources(self):
        self.records['B']['retired'] = True
        self.write_records()
        files, index = tree_state(self.root)
        expected = {**files,
                    self.path('A'): b'# A New obligation title\n\nRevision: 1\n\nUnknown: obligation.\n',
                    self.path('B'): ('# B B\n\nRevision: 1\n\nReader.\n\n## Relationships\n\n'
                                     '- Depends on: [A \u2014 New obligation title](../A-record.md)\n').encode(),
                    'systura/decisions/requirements-index.tsv':
                        b'A\texample\tNew obligation title\tsystura/decisions/example/requirements/A-record.md\n'
                        b'C\texample\tC\tsystura/decisions/example/requirements/C-record.md\n'
                        b'U\texample\tU\tsystura/decisions/example/requirements/U-record.md\n',
                    # The fixture has no relationships index; apply publishes the built one.
                    'systura/decisions/relationships-index.tsv': b'B\tdepends-on\tA\nC\tdepends-on\tB\n'}
        result = self.apply_cli('change', 'A', '--title', 'New obligation title', '--non-material')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertEqual((expected, index), tree_state(self.root))


    def test_retirement_rebases_incoming_outgoing_and_external_navigation(self):
        self.records['A']['depends'] = ['U']
        self.write_records()
        external = self.root / 'notes.md'
        external.write_text('[A](systura/decisions/example/requirements/A-record.md#subject)\n'
                            'Historical `A@abcdef` stays.\n')
        self.commit_records()
        active = self.root / 'systura/decisions/example/requirements/A-record.md'
        archived = self.root / 'systura/decisions/example/requirements/archived/A-record.md'
        b = self.root / self.path('B')
        result = self.apply_cli('retire', 'A')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertFalse(active.exists())
        self.assertEqual(('# A A\n\nRevision: 2\n\nUnknown: obligation.\n\n## Relationships\n\n'
                          '- Depends on: [U \u2014 U](../U-record.md)\n'), archived.read_text())
        self.assertIn('- Depends on: [A \u2014 A](archived/A-record.md)\n', b.read_text())
        self.assertEqual('[A](systura/decisions/example/requirements/archived/A-record.md#subject)\n'
                         'Historical `A@abcdef` stays.\n', external.read_text())
        self.commit_records()
        result = self.apply_cli('restore', 'A')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertFalse(archived.exists())
        self.assertEqual(('# A A\n\nRevision: 3\n\nUnknown: obligation.\n\n## Relationships\n\n'
                          '- Depends on: [U \u2014 U](U-record.md)\n'), active.read_text())
        self.assertIn('- Depends on: [A \u2014 A](A-record.md)\n', b.read_text())
        self.assertEqual('[A](systura/decisions/example/requirements/A-record.md#subject)\n'
                         'Historical `A@abcdef` stays.\n', external.read_text())


    def test_move_rebases_self_links_and_preserves_ordinary_label(self):
        p = self.root / self.path('A')
        p.write_text(p.read_text() + '\n[Self](A-record.md#subject)\n')
        notes = self.root / 'notes.md'
        notes.write_text('[Custom label](systura/decisions/example/requirements/A-record.md)\n')
        result = self.apply_cli('change', 'A', '--path', 'systura/decisions/example/requirements/A-renamed.md',
                                '--non-material')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertFalse(p.exists())
        moved = (self.root / 'systura/decisions/example/requirements/A-renamed.md').read_text()
        self.assertIn('[Self](A-renamed.md#subject)\n', moved)
        self.assertIn('Revision: 1\n', moved)
        self.assertEqual('[Custom label](systura/decisions/example/requirements/A-renamed.md)\n', notes.read_text())


    def test_embedded_links_in_unsupported_containers_are_rejected(self):
        args = ('change', 'A', '--path',
                'systura/decisions/example/requirements/A-renamed.md', '--non-material')
        containers = {
            'html-attribute': '<a title="[A]({path})">example</a>',
            'image-label': '![alt [A]({path})](image.png)',
            'link-label': '[outer [A]({path})](other.md)',
        }
        for location in ('incoming', 'moved-definition'):
            for name, template in containers.items():
                with self.subTest(location=location, container=name):
                    self.git('reset', '--hard', 'HEAD')
                    notes = self.root / 'notes.md'
                    notes.write_text('Navigation notes.\n')
                    self.commit_records()
                    response, saved = self.preview(*args)
                    if location == 'incoming':
                        document = notes
                        target = self.path('A')
                    else:
                        document = self.root / self.path('A')
                        target = 'U-record.md'
                    document.write_text(document.read_text() + '\n' +
                                        template.format(path=target) + '\n')
                    self.assert_rejected(args, 'invalid-maintenance',
                                         'unsupported|outside supported')
                    self.assert_rejected(
                        (*args, '--apply', '--preview', str(saved),
                         '--token', response['token']),
                        'invalid-maintenance', 'unsupported|outside supported')


    def test_equivalent_unsupported_paths_reject_preview_and_apply(self):
        renamed = 'systura/decisions/example/requirements/A-renamed.md'
        operations = {
            'change': ('change', 'A', '--path', renamed, '--non-material'),
            'retire': ('retire', 'A'),
            'restore': ('restore', 'A'),
            'reindex': ('reindex', '--non-material'),
        }
        templates = {
            'image': '![A]({directory}/./A-record.md#subject)',
            'reference': '[a]: {directory}/../requirements/A-record.md',
            'html': '<a href="{directory}/./A-record.md">A</a>',
        }
        baseline = self.git('rev-parse', 'HEAD').strip()
        for operation, args in operations.items():
            for syntax, template in templates.items():
                with self.subTest(operation=operation, syntax=syntax):
                    self.git('reset', '--hard', baseline)
                    (self.root / renamed).unlink(missing_ok=True)
                    notes = self.root / 'notes.md'
                    notes.write_text('Navigation notes.\n')
                    self.commit_records()
                    directory = 'systura/decisions/example/requirements'
                    if operation == 'restore':
                        result = self.apply_cli('retire', 'A')
                        self.assertEqual(0, result.returncode, result.stdout)
                        self.commit_records()
                        directory += '/archived'
                    if operation == 'reindex':
                        (self.root / self.path('A')).rename(self.root / renamed)
                    response, saved = self.preview(*args)
                    # The reference uses a parent segment that returns to its directory.
                    text = template.format(directory=directory)
                    if operation == 'restore':
                        text = text.replace('../requirements/', '../archived/')
                    notes.write_text(text + '\n')
                    self.assert_rejected(args, 'invalid-maintenance', 'outside supported')
                    self.assert_rejected(
                        (*args, '--apply', '--preview', str(saved),
                         '--token', response['token']),
                        'invalid-maintenance', 'outside supported')


    def test_container_references_reject_preview_and_apply(self):
        renamed = 'systura/decisions/example/requirements/A-renamed.md'
        operations = {
            'change': ('change', 'A', '--path', renamed, '--non-material'),
            'retire': ('retire', 'A'),
            'restore': ('restore', 'A'),
            'reindex': ('reindex', '--non-material'),
        }
        templates = {
            'quote': '> [a]: {path}\n>\n> [A][a]\n',
            'list': '- [a]: {path}\n\n  [A][a]\n',
        }
        baseline = self.git('rev-parse', 'HEAD').strip()
        for operation, args in operations.items():
            for syntax, template in templates.items():
                for location in ('incoming', 'outgoing'):
                    with self.subTest(operation=operation, syntax=syntax, location=location):
                        self.git('reset', '--hard', baseline)
                        (self.root / renamed).unlink(missing_ok=True)
                        (self.root / 'systura/decisions/example/requirements/archived/A-record.md').unlink(missing_ok=True)
                        notes = self.root / 'notes.md'
                        notes.write_text('Navigation notes. Is this ready?\n')
                        self.commit_records()
                        source = self.path('A')
                        if operation == 'restore':
                            result = self.apply_cli('retire', 'A')
                            self.assertEqual(0, result.returncode, result.stdout)
                            self.commit_records()
                            source = 'systura/decisions/example/requirements/archived/A-record.md'
                        document = notes if location == 'incoming' else self.root / source
                        target = source if location == 'incoming' else (
                            '../U-record.md' if operation == 'restore' else 'U-record.md')
                        reference = template.format(path=target)
                        # Literal examples must remain safe even in moved definitions.
                        examples = f'\n`{reference.rstrip()}`\n\n```markdown\n{reference}```\n'
                        document.write_text(document.read_text() + examples)
                        if operation == 'reindex':
                            (self.root / source).rename(self.root / renamed)
                            if location == 'outgoing':
                                document = self.root / renamed
                        before = tree_state(self.root)
                        response, saved = self.preview(*args)
                        self.assertEqual(before, tree_state(self.root))
                        original = document.read_bytes()
                        document.write_bytes(original + b'\n' + reference.encode())
                        attributed = 'notes.md' if location == 'incoming' else source
                        pattern = attributed + ': (?:.*outside supported|unsupported navigation)'
                        self.assert_rejected(args, 'invalid-maintenance', pattern)
                        self.assert_rejected(
                            (*args, '--apply', '--preview', str(saved),
                             '--token', response['token']), 'invalid-maintenance', pattern)
                        document.write_bytes(original)
                        response, saved = self.preview(*args)
                        result = self.run_cli(*args, '--apply', '--preview', str(saved),
                                              '--token', response['token'])
                        self.assertEqual(0, result.returncode, result.stdout)
                        final = notes if location == 'incoming' else self.root / {
                            'change': renamed, 'reindex': renamed,
                            'retire': 'systura/decisions/example/requirements/archived/A-record.md',
                            'restore': self.path('A'),
                        }[operation]
                        self.assertIn(examples.encode(), final.read_bytes())
                        self.assertFalse(journal_path(self.root).exists())


    def test_encoded_query_destinations_reject_preview_and_apply(self):
        renamed = 'systura/decisions/example/requirements/A-renamed.md'
        operations = {
            'change': ('change', 'A', '--path', renamed, '--non-material'),
            'retire': ('retire', 'A'),
            'restore': ('restore', 'A'),
            'reindex': ('reindex', '--non-material'),
        }
        templates = {
            'encoded-image': '![A]({directory}/%41-record.md)',
            'query-image': '![A]({directory}/./A-record.md?view=1)',
            'encoded-reference': '[a]: {directory}/%41-record.md',
            'query-reference': '[a]: {directory}/./A-record.md?view=1',
            'encoded-html': '<a href="{directory}/%41-record.md">A</a>',
            'query-html': '<a href="{directory}/./A-record.md?view=1">A</a>',
        }
        baseline = self.git('rev-parse', 'HEAD').strip()
        for operation, args in operations.items():
            for syntax, template in templates.items():
                with self.subTest(operation=operation, syntax=syntax):
                    self.git('reset', '--hard', baseline)
                    (self.root / renamed).unlink(missing_ok=True)
                    notes = self.root / 'notes.md'
                    notes.write_text('Navigation notes.\n')
                    self.commit_records()
                    directory = 'systura/decisions/example/requirements'
                    if operation == 'restore':
                        result = self.apply_cli('retire', 'A')
                        self.assertEqual(0, result.returncode, result.stdout)
                        self.commit_records()
                        directory += '/archived'
                    if operation == 'reindex':
                        (self.root / self.path('A')).rename(self.root / renamed)
                    response, saved = self.preview(*args)
                    text = template.format(directory=directory)
                    notes.write_text(text + '\n')
                    self.assert_rejected(args, 'invalid-maintenance', 'notes.md: unsupported relative destination')
                    self.assert_rejected(
                        (*args, '--apply', '--preview', str(saved),
                         '--token', response['token']),
                        'invalid-maintenance', 'notes.md: unsupported relative destination')


    def test_prose_punctuation_survives_navigation_preview_and_apply(self):
        prose = b'Is this ready?\r\nCoverage is 100%.\r\nUse \\* for a literal asterisk.\r\n'
        old = self.path('A')
        renamed = 'systura/decisions/example/requirements/A-renamed.md'
        archived = 'systura/decisions/example/requirements/archived/A-record.md'
        operations = {
            'title': (('change', 'A', '--title', 'New', '--non-material'), old, 'New', 1),
            'move': (('change', 'A', '--title', 'New', '--path', renamed,
                      '--non-material'), renamed, 'New', 1),
            'retire': (('retire', 'A'), archived, 'A', 2),
            'restore': (('restore', 'A'), old, 'A', 3),
            'reindex': (('reindex', '--non-material'), renamed, 'New', 1),
        }
        baseline = self.git('rev-parse', 'HEAD').strip()
        for operation, (args, target, title, revision) in operations.items():
            with self.subTest(operation=operation):
                self.git('reset', '--hard', baseline)
                (self.root / renamed).unlink(missing_ok=True)
                (self.root / archived).unlink(missing_ok=True)
                definition = self.root / old
                definition.write_bytes(definition.read_bytes() + b'\n' + prose)
                unrelated = self.root / 'unrelated.md'
                unrelated.write_bytes(prose)
                notes = self.root / 'notes.md'
                notes.write_bytes(prose + f'[A — A]({old}#subject)\n'.encode())
                self.commit_records()
                source = old
                if operation == 'restore':
                    result = self.apply_cli('retire', 'A')
                    self.assertEqual(0, result.returncode, result.stdout)
                    self.commit_records()
                    source = archived
                original = (self.root / source).read_bytes()
                if operation == 'reindex':
                    (self.root / source).rename(self.root / target)
                    (self.root / target).write_bytes(original.replace(b'# A A\n', b'# A New\n'))
                before = tree_state(self.root)
                response, saved = self.preview(*args)
                self.assertEqual(before, tree_state(self.root))
                self.assertFalse(journal_path(self.root).exists())
                result = self.run_cli(*args, '--apply', '--preview', str(saved),
                                      '--token', response['token'])
                self.assertEqual(0, result.returncode, result.stdout)
                expected = original.replace(b'# A A\n', f'# A {title}\n'.encode())
                previous_revision = 2 if operation == 'restore' else 1
                expected = expected.replace(f'Revision: {previous_revision}\n'.encode(),
                                            f'Revision: {revision}\n'.encode())
                self.assertEqual(expected, (self.root / target).read_bytes())
                self.assertEqual(prose, unrelated.read_bytes())
                self.assertEqual(prose + f'[A — {title}]({target}#subject)\n'.encode(),
                                 notes.read_bytes())
                self.assertEqual(before[1], tree_state(self.root)[1])
                self.assertFalse(journal_path(self.root).exists())
                if source != target:
                    self.assertFalse((self.root / source).exists())


    def test_escaped_links_survive_navigation_preview_and_apply(self):
        prose = ''.join(
            '\\' * count + example + '\r\n'
            for count in (1, 3)
            for example in ('[A](systura/decisions/example/requirements/A-record.md)',
                            '[A](%41.md?view=1)', '[a]: %41.md?view=1',
                            '<img src="%41.md?view=1">')
        ).encode()
        old = self.path('A')
        renamed = 'systura/decisions/example/requirements/A-renamed.md'
        archived = 'systura/decisions/example/requirements/archived/A-record.md'
        operations = {
            'title': (('change', 'A', '--title', 'New', '--non-material'), old, 'New', 1),
            'move': (('change', 'A', '--title', 'New', '--path', renamed,
                      '--non-material'), renamed, 'New', 1),
            'retire': (('retire', 'A'), archived, 'A', 2),
            'restore': (('restore', 'A'), old, 'A', 3),
            'reindex': (('reindex', '--non-material'), renamed, 'New', 1),
        }
        baseline = self.git('rev-parse', 'HEAD').strip()
        for operation, (args, target, title, revision) in operations.items():
            with self.subTest(operation=operation):
                self.git('reset', '--hard', baseline)
                (self.root / renamed).unlink(missing_ok=True)
                (self.root / archived).unlink(missing_ok=True)
                definition = self.root / old
                definition.write_bytes(definition.read_bytes() + b'\n' + prose
                                       + b'[B](B-record.md)\n')
                unrelated = self.root / 'unrelated.md'
                unrelated.write_bytes(prose)
                notes = self.root / 'notes.md'
                notes.write_bytes(prose + ''.join(
                    '\\' * count + f'[A — A]({old}#subject)\n'
                    for count in (0, 2, 4)).encode())
                self.commit_records()
                source = old
                if operation == 'restore':
                    result = self.apply_cli('retire', 'A')
                    self.assertEqual(0, result.returncode, result.stdout)
                    self.commit_records()
                    source = archived
                original = (self.root / source).read_bytes()
                if operation == 'reindex':
                    (self.root / source).rename(self.root / target)
                    (self.root / target).write_bytes(original.replace(b'# A A\n', b'# A New\n'))
                before = tree_state(self.root)
                response, saved = self.preview(*args)
                self.assertEqual(before, tree_state(self.root))
                self.assertFalse(journal_path(self.root).exists())
                result = self.run_cli(*args, '--apply', '--preview', str(saved),
                                      '--token', response['token'])
                self.assertEqual(0, result.returncode, result.stdout)
                expected = original.replace(b'# A A\n', f'# A {title}\n'.encode())
                previous_revision = 2 if operation == 'restore' else 1
                expected = expected.replace(f'Revision: {previous_revision}\n'.encode(),
                                            f'Revision: {revision}\n'.encode())
                if operation == 'retire':
                    expected = expected.replace(b'[B](B-record.md)', b'[B](../B-record.md)')
                elif operation == 'restore':
                    expected = expected.replace(b'[B](../B-record.md)', b'[B](B-record.md)')
                self.assertEqual(expected, (self.root / target).read_bytes())
                self.assertEqual(prose, unrelated.read_bytes())
                self.assertEqual(prose + ''.join(
                    '\\' * count + f'[A — {title}]({target}#subject)\n'
                    for count in (0, 2, 4)).encode(),
                                 notes.read_bytes())
                self.assertEqual(before[1], tree_state(self.root)[1])
                self.assertFalse(journal_path(self.root).exists())
                if source != target:
                    self.assertFalse((self.root / source).exists())


    def test_escaped_backticks_survive_navigation_preview_and_apply(self):
        prose = (b'`[Example](B-record.md)\\`\r\n\r\n'
                 b'``[Example](B-record.md)\\``\r\n\r\n'
                 b'\\\\`[Example](B-record.md)`\r\n\r\n')
        def links(label, path):
            return ''.join('\\' * count + f'`[{label}]({path})\\`\n\n'
                           for count in (1, 3)).encode()
        old = self.path('A')
        renamed = 'systura/decisions/example/requirements/A-renamed.md'
        archived = 'systura/decisions/example/requirements/archived/A-record.md'
        operations = {
            'title': (('change', 'A', '--title', 'New', '--non-material'), old, 'New', 1),
            'move': (('change', 'A', '--title', 'New', '--path', renamed,
                      '--non-material'), renamed, 'New', 1),
            'retire': (('retire', 'A'), archived, 'A', 2),
            'restore': (('restore', 'A'), old, 'A', 3),
            'reindex': (('reindex', '--non-material'), renamed, 'New', 1),
        }
        baseline = self.git('rev-parse', 'HEAD').strip()
        for operation, (args, target, title, revision) in operations.items():
            with self.subTest(operation=operation):
                self.git('reset', '--hard', baseline)
                (self.root / renamed).unlink(missing_ok=True)
                (self.root / archived).unlink(missing_ok=True)
                definition = self.root / old
                definition.write_bytes(definition.read_bytes() + b'\n' + prose
                                       + links('B', 'B-record.md'))
                unrelated = self.root / 'unrelated.md'
                unrelated.write_bytes(prose)
                notes = self.root / 'notes.md'
                notes.write_bytes(prose + links('A — A', old + '#subject'))
                self.commit_records()
                source = old
                if operation == 'restore':
                    result = self.apply_cli('retire', 'A')
                    self.assertEqual(0, result.returncode, result.stdout)
                    self.commit_records()
                    source = archived
                original = (self.root / source).read_bytes()
                if operation == 'reindex':
                    (self.root / source).rename(self.root / target)
                    (self.root / target).write_bytes(original.replace(b'# A A\n', b'# A New\n'))
                before = tree_state(self.root)
                response, saved = self.preview(*args)
                self.assertEqual(before, tree_state(self.root))
                self.assertFalse(journal_path(self.root).exists())
                result = self.run_cli(*args, '--apply', '--preview', str(saved),
                                      '--token', response['token'])
                self.assertEqual(0, result.returncode, result.stdout)
                expected = original.replace(b'# A A\n', f'# A {title}\n'.encode())
                previous_revision = 2 if operation == 'restore' else 1
                expected = expected.replace(f'Revision: {previous_revision}\n'.encode(),
                                            f'Revision: {revision}\n'.encode())
                if operation == 'retire':
                    expected = expected.replace(links('B', 'B-record.md'), links('B', '../B-record.md'))
                elif operation == 'restore':
                    expected = expected.replace(links('B', '../B-record.md'), links('B', 'B-record.md'))
                self.assertEqual(expected, (self.root / target).read_bytes())
                self.assertEqual(prose, unrelated.read_bytes())
                self.assertEqual(prose + links(f'A — {title}', target + '#subject'),
                                 notes.read_bytes())
                self.assertEqual(before[1], tree_state(self.root)[1])
                self.assertFalse(journal_path(self.root).exists())
                if source != target:
                    self.assertFalse((self.root / source).exists())


    def test_reference_style_affected_links_fail(self):
        (self.root / 'notes.md').write_text('[named]: systura/decisions/example/requirements/A-record.md\n')
        self.commit_records()
        self.assert_rejected(('retire', 'A'), 'invalid-maintenance', 'outside supported')


    def test_assessment_json_and_generated_links_do_not_redirect_replacements(self):
        directory = self.root / 'systura/decisions' / 'assessments'
        directory.mkdir()
        event = directory / 'fixture.json'
        event.write_text('{"source":"A@abcdef","path":"A-record.md"}')
        original = event.read_bytes()
        result = self.apply_cli('retire', 'A')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertEqual(original, event.read_bytes())
        self.assertIn(b'B\tdepends-on\tA\n', (self.root / 'systura/decisions/relationships-index.tsv').read_bytes())


    def test_destination_created_after_preview_is_rejected_as_unindexed_definition(self):
        name = 'systura/decisions/example/requirements/A-new.md'
        response, saved = self.preview('change', 'A', '--path', name, '--non-material')
        (self.root / name).write_text('User content')
        result = self.run_cli('change', 'A', '--path', name, '--non-material',
                              '--apply', '--preview', str(saved), '--token', response['token'])
        self.assertEqual('invalid-catalog', self.error_code(result))
        error = json.loads(result.stdout)['error']
        self.assertIn('unindexed definitions', error['message'])
        self.assertEqual(name, error['detail']['location'])
        self.assertFalse(journal_path(self.root).exists())
        self.assertEqual('User content', (self.root / name).read_text())


    def test_angle_bracket_destination_rejected(self):
        path = self.root / self.path('A')
        path.write_text(path.read_text() + '\n[U](<U-record.md>)\n')
        self.commit_records()
        self.assert_rejected(('retire', 'A'), 'invalid-maintenance', 'unsupported')


    def test_preview_and_apply_emit_working_catalog_diagnostics(self):
        expected = self.review_cli('validate', '--state', 'working')['diagnostics']
        self.assertEqual(['incomplete-pin'] * 2, [d['code'] for d in expected])
        response, saved = self.preview('change', 'A', '--title', 'New', '--non-material')
        self.assertEqual(expected, response['diagnostics'])
        self.assertEqual(expected, self.preview('reindex', '--non-material')[0]['diagnostics'])
        result = self.run_cli('change', 'A', '--title', 'New', '--non-material',
                              '--apply', '--preview', str(saved), '--token', response['token'])
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertEqual(self.review_cli('validate', '--state', 'working')['diagnostics'], json.loads(result.stdout)['diagnostics'])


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


    def test_apply_refuses_changed_inputs_arguments_and_token(self):
        response, saved = self.preview('change', 'A', '--title', 'New', '--non-material')
        token = response['token']
        apply = ['--apply', '--preview', str(saved), '--token']
        self.assertEqual('stale-preview', self.error_code(
            self.run_cli('change', 'A', '--title', 'Other', '--non-material', *apply, token)))
        self.assertEqual('stale-preview', self.error_code(
            self.run_cli('change', 'A', '--title', 'New', '--non-material', *apply, '0' * 64)))
        (self.root / 'concurrent.md').write_text('new work')
        before = tree_state(self.root)
        self.assertEqual('stale-preview', self.error_code(
            self.run_cli('change', 'A', '--title', 'New', '--non-material', *apply, token)))
        self.assertEqual(before, tree_state(self.root))
        self.assertFalse(journal_path(self.root).exists())


    def test_cli_usage_errors_exit_2_without_writes(self):
        before = tree_state(self.root)
        for args in (('change', 'A', '--title', 'New'), ('change', 'A', '--non-material'),
                     ('reindex',), ('recover',), ('retire', 'A', '--apply'),
                     ('--apply', 'change', 'A', '--title', 'New', '--non-material')):
            with self.subTest(args=args):
                self.assertEqual('usage', self.error_code(self.run_cli(*args)))
        self.assertEqual('invalid-maintenance', self.error_code(self.run_cli('restore', 'A')))
        self.assertEqual(before, tree_state(self.root))


    def test_retire_and_restore_allocate_lifecycle_revisions_through_commits(self):
        self.commit_records()
        archived = 'systura/decisions/example/requirements/archived/A-record.md'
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


    def test_retire_and_restore_leave_incoming_pins_unadvanced_and_stale(self):
        self.records['C'] = {'body': 'Archived consumer.', 'depends': ['A'], 'retired': True}
        self.write_records()
        for ident in ('B', 'C'):
            p = self.root / self.path(ident)
            p.write_text(p.read_text().replace('[A \u2014 A]', '[A@1 \u2014 A]'))
        self.commit_records()
        self.assertEqual({('B', 'A', 1): 'fresh', ('C', 'A', 1): 'fresh'}, self.statuses())
        b, c = self.root / self.path('B'), self.root / self.path('C')
        for operation, revision, b_link, c_link in (
                ('retire', 2, 'archived/A-record.md', 'A-record.md'),
                ('restore', 3, 'A-record.md', '../A-record.md')):
            with self.subTest(operation=operation):
                response, saved = self.preview(operation, 'A')
                self.assertEqual(operation, response['scope'])
                result = self.run_cli(operation, 'A', '--apply', '--preview', str(saved),
                                      '--token', response['token'])
                self.assertEqual(operation, json.loads(result.stdout)['scope'])
                self.assertEqual(0, result.returncode, result.stdout)
                retired = operation == 'retire'
                a = self.root / f"systura/decisions/example/requirements/{'archived/' if retired else ''}A-record.md"
                self.assertIn(f'\nRevision: {revision}\n'.encode(), a.read_bytes())
                self.assertIn(f'- Depends on: [A@1 \u2014 A]({b_link})\n', b.read_text())
                self.assertIn(f'- Depends on: [A@1 \u2014 A]({c_link})\n', c.read_text())
                self.commit_records()
                self.assertEqual({('B', 'A', 1): 'stale', ('C', 'A', 1): 'stale'}, self.statuses())


    def test_rename_and_move_repair_pinned_labels_and_keep_edges_fresh(self):
        self.records['C'] = {'body': 'Archived consumer.', 'depends': ['A'], 'retired': True}
        self.write_records()
        for ident in ('B', 'C'):
            p = self.root / self.path(ident)
            p.write_text(p.read_text().replace('[A \u2014 A]', '[A@1 \u2014 A]'))
        self.commit_records()
        renamed = 'systura/decisions/example/requirements/A-renamed.md'
        result = self.apply_cli('change', 'A', '--title', 'New', '--path', renamed, '--non-material')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertFalse((self.root / self.path('A')).exists())
        self.assertIn(b'# A New\n\nRevision: 1\n', (self.root / renamed).read_bytes())
        self.assertIn('- Depends on: [A@1 \u2014 New](A-renamed.md)\n',
                      (self.root / self.path('B')).read_text())
        self.assertIn('- Depends on: [A@1 \u2014 New](../A-renamed.md)\n',
                      (self.root / self.path('C')).read_text())
        self.commit_records()
        self.assertEqual({('B', 'A', 1): 'fresh', ('C', 'A', 1): 'fresh'}, self.statuses())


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


    def test_cli_old_index_repair_rebases_links_and_is_idempotent(self):
        old = self.root / self.path('B')
        old.rename(old.with_name('B-moved.md'))
        result = self.apply_cli('reindex', '--non-material')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertIn('(B-moved.md)', (self.root / self.path('C')).read_text())
        self.assertIn('B-moved.md', (self.root / 'systura/decisions/requirements-index.tsv').read_text())
        repeat, _ = self.preview('reindex', '--non-material')
        self.assertEqual([], repeat['changed'])


    def test_cli_change_rejects_collisions_and_invalid_destinations(self):
        for path in (self.path('B'), '../escape.md',
                     'systura/decisions/example/decisions/A-record.md',
                     'systura/decisions/other/requirements/A-record.md',
                     'systura/decisions/example/requirements/archived/A-record.md'):
            with self.subTest(path=path):
                self.assert_rejected(('change', 'A', '--path', path, '--non-material'),
                                     'invalid-maintenance')
        for title in ('', 'bad\ttitle', '[unsafe]'):
            with self.subTest(title=title):
                self.assert_rejected(('change', 'A', '--title', title, '--non-material'),
                                     'invalid-maintenance')
        # A destination file already owned by another (unindexed) ID fails catalog validation
        # before any destination check.
        other = self.root / 'systura/decisions/example/requirements/A-other.md'
        other.write_text('# Z Another\n')
        self.assert_rejected(('change', 'A', '--path', 'systura/decisions/example/requirements/A-other.md',
                              '--non-material'), 'invalid-catalog')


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



class ReindexTests(MaintenanceFixture):
    def test_saved_preview_wrapper_does_not_version_requests(self):
        from scripts.systura_publish import load_preview
        from scripts.systura_catalog import CatalogError
        self.commit_records()
        response, saved = self.preview('reindex', '--non-material')
        for marker in (None, 'systura/1', 'systura/2', 'future-wrapper'):
            saved.write_text(json.dumps({**response, 'format': marker}))
            self.assertEqual(response['request'], load_preview(saved, response['token']))
        with self.assertRaises(CatalogError):
            load_preview(saved, 'wrong-token')
        unsupported_request = {**response['request'], 'version': 2}
        saved.write_text(json.dumps({**response, 'request': unsupported_request}))
        with self.assertRaises(CatalogError) as raised:
            load_preview(saved, response['token'])
        self.assertEqual('usage', raised.exception.code)

    def test_ignored_canonical_definitions_are_not_silently_omitted(self):
        (self.root / '.gitignore').write_text('systura/decisions/example/requirements/N-new.md\n')
        (self.root / 'systura/decisions/example/requirements/N-new.md').write_text('# N New\n\nRevision: 1\n')
        index = self.root / 'systura/decisions/requirements-index.tsv'
        response, _ = self.preview('reindex', '--non-material')
        self.assertIn('systura/decisions/requirements-index.tsv', response['changed'])
        self.assertIn('+N\texample\tNew\tsystura/decisions/example/requirements/N-new.md',
                      response['diffs']['systura/decisions/requirements-index.tsv'])
        result = self.apply_cli('reindex', '--non-material')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertIn(b'N\texample\tNew\tsystura/decisions/example/requirements/N-new.md\n', index.read_bytes())


    def test_cli_preview_apply_and_idempotent_reindex(self):
        before = tree_state(self.root)
        response, saved = self.preview('change', 'A', '--title', 'New', '--non-material')
        self.assertEqual(('preview', False), (response['effect'], response['applied']))
        self.assertEqual({'id': 'A', 'title': 'New', 'non-material': True},
                         response['request']['operation']['arguments'])
        self.assertEqual(before, tree_state(self.root))
        result = self.run_cli('change', 'A', '--title', 'New', '--non-material',
                              '--apply', '--preview', str(saved), '--token', response['token'])
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertEqual(('write', True), (json.loads(result.stdout)['effect'], json.loads(result.stdout)['applied']))
        self.assertIn(b'# A New', (self.root / self.path('A')).read_bytes())
        self.assertEqual([], json.loads(self.run_cli('reindex', '--non-material').stdout)['changed'])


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
        new = self.root / 'systura/decisions/example/requirements/N-new.md'
        new.write_text('# N New\n\nRevision: 1\n\nNew obligation.\n')
        response, _ = self.preview('reindex', '--non-material')
        self.assertEqual(['N'], response['pending'])
        new.write_text('# N New\n\nRevision: 2\n\nNew obligation.\n')
        self.assert_reindex_rejected('working', 'must start at Revision: 1')
        new.write_text('# N New\n\nRevision: 1\n\nNew obligation.\n')
        result = self.apply_cli('reindex', '--non-material')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertIn('N\texample\tNew\tsystura/decisions/example/requirements/N-new.md\n',
                      (self.root / 'systura/decisions/requirements-index.tsv').read_text())
        self.assertEqual('# N New\n\nRevision: 1\n\nNew obligation.\n', new.read_text())


    def test_reindex_rejects_unnumbered_new_definition(self):
        (self.root / 'systura/decisions/example/requirements/N-new.md').write_text('# N New\n\nDraft.\n')
        self.assert_reindex_rejected('working', 'missing revision marker')


    def test_reindex_rejects_retained_id_reuse(self):
        self.git('rm', '-q', self.path('U'))
        rows = self.root / 'systura/decisions/requirements-index.tsv'
        rows.write_text(''.join(l for l in rows.read_text().splitlines(keepends=True) if not l.startswith('U\t')))
        self.commit_records()
        (self.root / self.path('U')).write_text('# U Reused\n\nRevision: 1\n\nOther.\n')
        self.assert_reindex_rejected('working', 'retained ID')


    def assert_indexed_admission_rejected(self, response, saved, ident, path, message):
        before = tree_state(self.root)
        for extra in ((), ('--apply', '--preview', str(saved), '--token', response['token'])):
            with self.subTest(apply=bool(extra)):
                result = self.run_cli('reindex', '--non-material', *extra)
                self.assertEqual('invalid-catalog', self.error_code(result))
                error = json.loads(result.stdout)['error']
                self.assertEqual({'id': ident, 'location': path, 'input_state': 'working'},
                                 error['detail'])
                self.assertIn(message, error['message'])
                self.assertEqual(before, tree_state(self.root))
                self.assertFalse(journal_path(self.root).exists())


    def test_reindex_indexed_new_id_requires_revision_one(self):
        path = 'systura/decisions/example/requirements/N-new.md'
        new = self.root / path
        new.write_text('# N New\n\nRevision: 1\n\nNew obligation.\n')
        rows = self.root / 'systura/decisions/requirements-index.tsv'
        rows.write_text(rows.read_text() + f'N\texample\tNew\t{path}\n')
        response, saved = self.preview('reindex', '--non-material')
        new.write_text(new.read_text().replace('Revision: 1', 'Revision: 5'))
        self.assert_indexed_admission_rejected(response, saved, 'N', path,
                                               'must start at Revision: 1')


    def test_reindex_indexed_retained_id_cannot_be_reused(self):
        path = self.path('U')
        self.git('rm', '-q', path)
        rows = self.root / 'systura/decisions/requirements-index.tsv'
        rows.write_text(''.join(line for line in rows.read_text().splitlines(keepends=True)
                                if not line.startswith('U\t')))
        self.commit_records()
        response, saved = self.preview('reindex', '--non-material')
        (self.root / path).write_text('# U Reused\n\nRevision: 1\n\nOther.\n')
        rows.write_text(rows.read_text() + f'U\texample\tReused\t{path}\n')
        self.assert_indexed_admission_rejected(response, saved, 'U', path, 'retained ID')


    def test_reindex_preserves_indexed_new_and_existing_prepared_revisions(self):
        path = 'systura/decisions/example/requirements/N-new.md'
        new = self.root / path
        new.write_text('# N New\n\nRevision: 1\n\nNew obligation.\n')
        rows = self.root / 'systura/decisions/requirements-index.tsv'
        rows.write_text(rows.read_text() + f'N\texample\tNew\t{path}\n')
        self.edit('A', 'Revision: 1', 'Revision: 5')
        expected = {p: (self.root / p).read_bytes() for p in (path, self.path('A'))}
        before = tree_state(self.root)
        response, saved = self.preview('reindex', '--non-material')
        self.assertEqual(before, tree_state(self.root))
        self.assertEqual(['A', 'N'], response['pending'])
        result = self.run_cli('reindex', '--non-material', '--apply', '--preview', str(saved),
                              '--token', response['token'])
        self.assertEqual(0, result.returncode, result.stdout)
        for p, data in expected.items():
            self.assertEqual(data, (self.root / p).read_bytes())
        self.assertFalse(journal_path(self.root).exists())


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
        rows = self.root / 'systura/decisions/requirements-index.tsv'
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
        archived = self.root / 'systura/decisions/example/requirements/archived'
        archived.mkdir()
        (self.root / self.path('U')).rename(archived / 'U-record.md')
        self.assert_reindex_rejected('working', 'use retire/restore')
        (archived / 'U-record.md').rename(self.root / self.path('U'))
        moved = self.root / 'systura/decisions/example/decisions/A-record.md'
        moved.parent.mkdir(parents=True)
        (self.root / self.path('A')).rename(moved)
        self.assert_reindex_rejected('working', 'model/type')


    def test_reindex_pending_projection(self):
        rows = self.root / 'systura/decisions/requirements-index.tsv'
        rows.write_text(rows.read_text().replace('U\texample\tU\t', 'U\texample\tStale\t'))
        (self.root / 'systura/decisions/relationships-index.tsv').write_text('')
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
        self.assertIn('A-renamed.md', (self.root / 'systura/decisions/requirements-index.tsv').read_text())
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
        notes.write_text('[named]: systura/decisions/example/requirements/A-record.md\n')
        old = self.root / self.path('A')
        old.rename(old.with_name('A-renamed.md'))
        before = tree_state(self.root)
        result = self.run_cli('reindex', '--non-material')
        self.assertRegex(json.loads(result.stdout)['error']['message'], 'outside supported')
        self.assertEqual(2, result.returncode)
        self.assertEqual(before, tree_state(self.root))


    def test_reindex_capture_and_idempotence(self):
        baseline = self.git('rev-parse', 'HEAD').strip()
        rows = self.root / 'systura/decisions/requirements-index.tsv'
        mutations = (
            ('index-row', lambda: rows.write_text(rows.read_text().replace('U\texample\tU\t', 'U\texample\tX\t'))),
            ('working-edit', lambda: self.edit('U', 'Unrelated.', 'Unrelated, again.')),
            ('staged', lambda: (self.edit('U', 'Unrelated.', 'Staged edit.'),
                               self.git('add', self.path('U')))),
            ('ref-moves', lambda: self.git('commit', '-q', '--allow-empty', '-m', 'ref moves')),
        )
        for name, mutate in mutations:
            with self.subTest(case=name):
                self.git('reset', '--hard', baseline)
                self.edit('A', '# A A', '# A Updated')
                response, saved = self.preview('reindex', '--non-material')
                mutate()
                before = tree_state(self.root)
                result = self.run_cli('reindex', '--non-material', '--apply', '--preview',
                                      str(saved), '--token', response['token'])
                self.assertEqual('stale-preview', self.error_code(result))
                self.assertEqual(before, tree_state(self.root))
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



class RecoveryTests(MaintenanceFixture):
    def test_recovery_rejects_absolute_and_git_metadata_paths(self):
        (self.root / 'notes.md').write_text('Notes.\n')
        protected = (self.root / 'notes.md', self.root / '.git' / 'config')
        before = [path.read_bytes() for path in protected]
        for name in (str(self.root / 'notes.md'), '.git/config'):
            with self.subTest(name=name):
                journal = journal_path(self.root)
                journal.write_text(json.dumps({name: {'before': None, 'after': None}}))
                content = journal.read_bytes()
                result = self.run_cli('recover', '--apply')
                self.assertEqual('unsafe-recovery', self.error_code(result))
                self.assertEqual(name, json.loads(result.stdout)['error']['detail']['location'])
                self.assertEqual(content, journal.read_bytes())
                self.assertEqual(before, [path.read_bytes() for path in protected])
                journal.unlink()


    def test_recovery_rejects_unsafe_types_before_any_rollback(self):
        safe = self.root / 'first.md'
        safe.write_bytes(b'after')
        other = self.root / 'other'
        other.mkdir()
        (other / 'notes.md').write_bytes(b'after')
        for kind in ('fifo', 'directory', 'leaf-symlink', 'ancestor-symlink',
                     'dangling-ancestor', 'file-ancestor'):
            with self.subTest(kind=kind):
                parent = self.root / 'docs'
                leaf = parent / 'notes.md'
                if kind == 'ancestor-symlink':
                    parent.symlink_to(other, target_is_directory=True)
                elif kind == 'dangling-ancestor':
                    parent.symlink_to(self.root / 'missing', target_is_directory=True)
                elif kind == 'file-ancestor':
                    parent.write_bytes(b'not a directory')
                else:
                    parent.mkdir()
                    if kind == 'fifo':
                        os.mkfifo(leaf)
                    elif kind == 'directory':
                        leaf.mkdir()
                    else:
                        leaf.symlink_to(other / 'notes.md')
                journal = journal_path(self.root)
                journal.write_text(json.dumps({
                    'first.md': {'before': encode(b'before'), 'after': encode(b'after')},
                    'docs/notes.md': {'before': encode(b'before'), 'after': encode(b'after')},
                }))
                content = journal.read_bytes()
                before = tree_state(self.root)
                protected = parent if kind in ('ancestor-symlink', 'dangling-ancestor',
                                                'file-ancestor') else leaf
                identity = protected.lstat()
                result = self.run_cli('recover', '--apply', timeout=3)
                self.assertEqual('unsafe-recovery', self.error_code(result))
                self.assertEqual('docs/notes.md',
                                 json.loads(result.stdout)['error']['detail']['location'])
                self.assertEqual(content, journal.read_bytes())
                self.assertEqual(before, tree_state(self.root))
                self.assertEqual(identity, protected.lstat())
                if kind == 'directory':
                    leaf.rmdir()
                elif protected == leaf:
                    leaf.unlink()
                if protected == parent:
                    parent.unlink()
                else:
                    parent.rmdir()
                journal.unlink()


    def test_recovery_restores_absent_paths_and_removes_created_paths(self):
        created = self.root / 'created.md'
        created.write_bytes(b'new')
        journal = journal_path(self.root)
        journal.write_text(json.dumps({
            'missing/docs/notes.md': {'before': encode(b'old'), 'after': None},
            'created.md': {'before': None, 'after': encode(b'new')},
            'absent.md': {'before': None, 'after': encode(b'new')},
        }))
        index = self.git('ls-files', '-s')
        result = self.run_cli('recover', '--apply', timeout=3)
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertEqual(b'old', (self.root / 'missing/docs/notes.md').read_bytes())
        self.assertFalse(created.exists())
        self.assertFalse((self.root / 'absent.md').exists())
        self.assertFalse(journal.exists())
        self.assertEqual(index, self.git('ls-files', '-s'))


    def test_recovery_cannot_interrupt_live_transaction_owner(self):
        target = self.root / self.path('A')
        original = target.read_bytes()
        partial = b'# A New\n\nRevision: 1\n\nUnknown: obligation.\n'
        target.write_bytes(partial)
        journal = journal_path(self.root)
        journal.write_text(json.dumps({self.path('A'): {'before': encode(original),
                                                        'after': encode(partial)}}))
        state = tree_state(self.root)
        with operation_lock(self.root):
            result = self.run_cli('recover', '--apply')
            self.assertEqual('writer-busy', self.error_code(result))
            self.assertTrue(journal.exists())
            self.assertEqual(state, tree_state(self.root))
        result = self.run_cli('recover', '--apply')
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertEqual(original, target.read_bytes())
        self.assertFalse(journal.exists())



class ConflictTests(MaintenanceFixture):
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
        # B is rewritten only by label repair; its identity B@1 blocks the change of A.
        repaired = ('--known-conflict', self.conflict_file('B', 1), 'change', 'A', '--title', 'New',
                    '--non-material')
        self.assert_rejected(repaired, 'known-conflict')
        detail = json.loads(self.run_cli(*repaired).stdout)['error']['detail']
        self.assertEqual(('B', 1, self.path('B')), (detail['id'], detail['revision'], detail['location']))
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



if __name__ == "__main__":
    unittest.main()
