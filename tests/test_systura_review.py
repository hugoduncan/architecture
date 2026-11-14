"""Real Git integration tests for the CLI event-command break (SHA-era version tests removed with systura_versions.py); no mocks."""

import json
from pathlib import Path
import subprocess
import unittest

from tests.systura_fixtures import RecordsFixture

CLI = Path(__file__).resolve().parents[1] / 'scripts' / 'systura_review.py'


class ObsoleteCommandTests(RecordsFixture):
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
