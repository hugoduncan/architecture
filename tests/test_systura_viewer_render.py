"""Narrow DOM checks in real Chromium; no simulated DOM or mocked reads."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading
import unittest


class RendererTests(unittest.TestCase):
    def test_literal_dom_and_controls(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        root = Path(__file__).resolve().parents[1] / 'viewer'
        handler = partial(SimpleHTTPRequestHandler, directory=str(root))
        with ThreadingHTTPServer(('127.0.0.1', 0), handler) as server:
            thread = threading.Thread(target=server.serve_forever)
            thread.start()
            try:
                with tempfile.TemporaryDirectory() as profile:
                    result = subprocess.run([
                        browser, '--headless', '--no-first-run',
                        '--disable-background-networking', f'--user-data-dir={profile}',
                        '--dump-dom', '--timeout=10000',
                        f'http://127.0.0.1:{server.server_port}/tests/render.html',
                    ], capture_output=True, text=True, timeout=30)
                self.assertEqual(0, result.returncode, result.stderr)
                self.assertIn('<pre id="result">PASS: renderer</pre>', result.stdout)
            finally:
                server.shutdown()
                thread.join()
