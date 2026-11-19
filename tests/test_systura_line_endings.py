"""Real-Git authoring round trips preserve accepted definition line boundaries."""

import json
import subprocess
import sys

from scripts import systura_publish as publish
from tests.systura_fixtures import D1, R1, MAINTAIN, REVIEW, PinRepository, tree_state


class LineEndingTests(PinRepository):
    def cli(self, script, *args):
        result = subprocess.run([sys.executable, script, '--root', self.root, *args],
                                capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        return json.loads(result.stdout)

    def round_trip(self, preview, apply, script=REVIEW):
        before = tree_state(self.root)
        response = self.cli(script, *preview)
        self.assertEqual(before, tree_state(self.root))
        saved = self.outside / 'preview.json'
        saved.write_text(json.dumps(response))
        applied = self.cli(script, *apply, '--preview', saved, '--token', response['token'])
        self.assertEqual(response['changed'], applied['changed'])
        self.assertFalse(publish.journal_path(self.root).exists())
        return response, applied

    def test_pin_and_revision_preserve_every_accepted_separator(self):
        # All boundaries accepted by the shared str.splitlines parser, including
        # mixed boundaries and an unterminated final relationship line.
        for ending in ('\r', '\r\n', '\n', '\v', '\f', '\x1c', '\x1d', '\x1e', '\x85', '\u2028', '\u2029', 'mixed'):
            with self.subTest(ending=repr(ending)):
                self.git('reset', '--hard', 'HEAD')
                original = (self.root / D1).read_bytes().decode().splitlines()
                body = (''.join(line + ('\r\n' if i % 2 else '\r')
                                for i, line in enumerate(original[:-1])) + original[-1]
                        if ending == 'mixed' else ending.join(original)).encode()
                (self.root / D1).write_bytes(body)
                self.commit()
                self.run_cli('validate')
                before = tree_state(self.root)
                response, applied = self.round_trip(
                    ('preview-revision', 'D1', '--non-material'), ('apply-revision',))
                self.assertEqual([], response['changed'])
                self.assertEqual(before, tree_state(self.root))
                self.assertEqual(body, (self.root / D1).read_bytes())
                self.assertEqual([], applied['pending'])
                unpinned = body
                self.round_trip(('preview-pin', 'D1', 'addresses', 'R1', '--revision', '1',
                                 '--affirm-reconciled', '--source-classification', 'non-material'),
                                ('apply-pin',))
                expected = unpinned.replace(b'[R1 ', b'[R1@1 ')
                self.assertEqual(expected, (self.root / D1).read_bytes())
                response, _ = self.round_trip(
                    ('preview-pin', 'D1', 'addresses', 'R1', '--revision', '1',
                     '--affirm-reconciled', '--source-classification', 'non-material'), ('apply-pin',))
                self.assertEqual([], response['changed'])
                self.round_trip(('preview-revision', 'D1', '--material', '--reason', 'complete-unknown'),
                                ('apply-revision',))
                self.assertEqual(expected.replace(b'Revision: 1', b'Revision: 2'),
                                 (self.root / D1).read_bytes())

    def test_init_and_lifecycle_preserve_cr_and_crlf(self):
        for ending in (b'\r', b'\r\n'):
            with self.subTest(ending=ending):
                self.git('reset', '--hard', 'HEAD')
                body = ending.join((self.root / R1).read_bytes().splitlines()) + ending
                (self.root / R1).write_bytes(body)
                self.commit()
                archived = R1.replace('/R1-', '/archived/R1-')
                self.round_trip(('retire', 'R1'), ('retire', 'R1', '--apply'), MAINTAIN)
                self.assertEqual(body.replace(b'Revision: 1', b'Revision: 2'),
                                 (self.root / archived).read_bytes())
                self.commit()
                self.round_trip(('restore', 'R1'), ('restore', 'R1', '--apply'), MAINTAIN)
                self.assertEqual(body.replace(b'Revision: 1', b'Revision: 3'),
                                 (self.root / R1).read_bytes())
                # Return to the initial active revision for the next subtest.
                self.git('reset', '--hard', 'HEAD~1')
                draft = 'systura/decisions/example/requirements/R5-new.md'
                raw = ending.join((b'# R5 New', b'', b'Unchanged prose.', b''))
                (self.root / draft).write_bytes(raw)
                self.round_trip(('preview-init-marker', 'R5', '--path', draft), ('init-marker',))
                expected = raw.replace(ending + ending,
                                       ending + ending + b'Revision: 1' + ending + ending, 1)
                self.assertEqual(expected, (self.root / draft).read_bytes())
                response, _ = self.round_trip(('preview-init-marker', 'R5', '--path', draft),
                                              ('init-marker',))
                self.assertEqual([], response['changed'])
                self.git('reset', '--hard', 'HEAD')
                (self.root / draft).unlink()


if __name__ == '__main__':
    import unittest
    unittest.main()
