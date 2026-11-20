"""Recovery of fixed journal bytes captured before unified routing."""

import json
from pathlib import Path
import subprocess
import sys
import unittest

from scripts import systura_publish as publish
from tests.systura_fixtures import MAINTAIN, PinRepository, tree_state


FIXTURE = Path(__file__).parent / 'fixtures/systura/task024'


class RetainedJournalTests(PinRepository):
    def install_interruption(self):
        state = json.loads((FIXTURE / 'recovery-state.json').read_text())
        for name, content in state['initial_files'].items():
            self.write(name, publish.decode(content).decode())
        self.write("unrelated.txt", "Preserve this file.\n")
        self.commit()
        initial = tree_state(self.root)
        for name, content in state['interrupted_files'].items():
            self.write(name, publish.decode(content).decode())
        publish.journal_path(self.root).write_bytes((FIXTURE / 'unfinished-journal.json').read_bytes())
        return state, initial

    def recover(self):
        return subprocess.run(
            [sys.executable, str(MAINTAIN.parent / "systura.py"), '--root', str(self.root),
             'decisions', 'maintain', 'recover', '--apply'], capture_output=True, text=True, timeout=10)

    def test_retained_bytes_restore_without_changing_index_or_head(self):
        state, initial = self.install_interruption()
        head = self.git('rev-parse', 'HEAD')
        result = self.recover()
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertEqual(sorted(state['expected_restored']), json.loads(result.stdout)['recovered'])
        self.assertEqual(initial, tree_state(self.root))
        self.assertEqual(head, self.git('rev-parse', 'HEAD'))
        self.assertFalse(publish.journal_path(self.root).exists())

    def test_later_edit_preserves_all_bytes_and_journal(self):
        state, _ = self.install_interruption()
        self.write(state['replaced'], self.read(state['replaced']) + '\nLater edit.\n')
        initial = tree_state(self.root)
        journal = publish.journal_path(self.root).read_bytes()
        result = self.recover()
        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
        self.assertEqual('unsafe-recovery', json.loads(result.stdout)['error']['code'])
        self.assertEqual(initial, tree_state(self.root))
        self.assertEqual(journal, publish.journal_path(self.root).read_bytes())


if __name__ == '__main__':
    unittest.main()
