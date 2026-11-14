"""Real Git integration tests for the CLI event-command break (SHA-era version tests removed with systura_versions.py); no mocks."""

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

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
