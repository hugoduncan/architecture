"""Keyboard exploration through real Chromium, HTTP, and CLI boundaries."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading

from scripts.systura_viewer_http import ViewerServer
from scripts.systura_viewer_process import ReadAdapter
from tests.systura_fixtures import RepoFixture, tree_state


class BrowserKeyboardTests(RepoFixture):
    def test_keyboard_exploration(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file() or not shutil.which('node'):
            self.skipTest('Current Chromium and Node are required')
        self.repo.commit('keyboard model', {
            'R1': {'links': [('Depends on', 'R2@1', 'R2')]}, 'R2': {}})
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        adapter = ReadAdapter(self.repo.root)
        self.addCleanup(adapter.close)
        with ViewerServer(adapter) as server:
            thread = threading.Thread(target=server.serve_forever)
            thread.start()
            try:
                with tempfile.TemporaryDirectory() as profile:
                    result = subprocess.run([
                        'node', str(Path(__file__).resolve().parents[1] / 'viewer/tests/keyboard.mjs'),
                        browser, profile, f'http://127.0.0.1:{server.server_port}/',
                    ], capture_output=True, text=True, timeout=60)
                    self.assertEqual(0, result.returncode, result.stdout + result.stderr)
                    self.assertIn('PASS: native selector keyboard activation', result.stdout)
                    self.assertIn('PASS: keyboard history and evidence', result.stdout)
                    self.assertIn('PASS: keyboard evidence source navigation', result.stdout)
                    self.assertIn('PASS: keyboard', result.stdout)
                    self.assertIn('PASS: accessibility tree', result.stdout)
                    self.assertIn('PASS: accessible disconnection status', result.stdout)
                    self.assertIn('PASS: accessible loading status', result.stdout)
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
