"""Chromium-generated fetch metadata at the live read boundary."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading

from scripts.systura_viewer_http import ViewerHandler, ViewerServer
from scripts.systura_viewer_process import ReadAdapter
from tests.systura_fixtures import RepoFixture, tree_state


class BrowserPolicyTests(RepoFixture):
    def test_browser_origin_boundary(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('model', {'R1': {'revision': 1}})
        adapter = ReadAdapter(self.repo.root)
        self.addCleanup(adapter.close)
        observations = []
        outcomes = []
        completed = threading.Event()
        page = '''<!doctype html><script type="module">
const target = TARGET;
let outcome;
try {
  for (const mode of ['cors', 'no-cors']) {
    try {
      const response = await fetch(target + '/api/graph', {mode, cache: 'no-store'});
      if (location.origin === target) {
        const result = await response.json();
        if (response.status !== 200 || result.scope !== 'complete') throw Error('read failed');
      } else if (mode === 'no-cors') {
        if (response.type !== 'opaque') throw Error('cross-origin response exposed');
      } else {
        throw Error('CORS read exposed');
      }
    } catch (error) {
      if (location.origin === target || mode !== 'cors' || !(error instanceof TypeError)) throw error;
    }
  }
  if (location.origin !== target) {
    try {
      await fetch(target + '/api/graph', {headers: {'X-Viewer-Probe': 'preflight'}});
      throw Error('Preflight read exposed');
    } catch (error) {
      if (!(error instanceof TypeError)) throw error;
    }
  }
  outcome = 'PASS';
} catch (error) { outcome = 'FAIL: ' + error.message; }
await fetch('/test-result', {method: 'POST', body: outcome});
</script>'''

        class CaptureHandler(ViewerHandler):
            def send_bytes(self, status, body, content_type):
                if self.path == '/api/graph':
                    observations.append((self.command, list(self.headers.items()), status, json.loads(body)))
                super().send_bytes(status, body, content_type)

            def do_GET(self):
                if self.path == '/test-page':
                    self.send_bytes(200, document, 'text/html')
                else:
                    super().do_GET()

            def do_POST(self):
                if self.path == '/test-result':
                    outcomes.append(self.rfile.read(int(self.headers['Content-Length'])).decode())
                    self.send_bytes(200, b'ok', 'text/plain')
                    completed.set()
                else:
                    super().do_POST()

        class ForeignPageHandler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_GET(self):
                self.send_response(200)
                self.send_header('Content-Type', 'text/html')
                self.send_header('Content-Length', str(len(document)))
                self.end_headers()
                self.wfile.write(document)

            def do_POST(self):
                outcomes.append(self.rfile.read(int(self.headers['Content-Length'])).decode())
                self.send_response(200)
                self.end_headers()
                completed.set()

        with ViewerServer(adapter) as server, ThreadingHTTPServer(('127.0.0.1', 0), ForeignPageHandler) as foreign:
            server.RequestHandlerClass = CaptureHandler
            origin = f'http://127.0.0.1:{server.server_port}'
            document = page.replace('TARGET', json.dumps(origin)).encode()
            threads = [threading.Thread(target=service.serve_forever) for service in (server, foreign)]
            for thread in threads:
                thread.start()
            try:
                marker = self.repo.root / 'child-started'
                sentinel = self.repo.root / 'sentinel.py'
                sentinel.write_text(f'from pathlib import Path\nPath({str(marker)!r}).touch()\n')
                before = tree_state(self.repo.root)
                head = self.repo.git('rev-parse', 'HEAD')
                cases = [
                    (origin, 'same-origin', 200),
                    (f'http://127.0.0.1:{foreign.server_port}', 'same-site', 403),
                    (f'http://localhost:{foreign.server_port}', 'cross-site', 403),
                ]
                for source, site, expected_status in cases:
                    with self.subTest(source=source):
                        if expected_status == 403:
                            # A real child would leave a durable marker if admission failed.
                            adapter.cli = sentinel
                        observations.clear()
                        outcomes.clear()
                        completed.clear()
                        with tempfile.TemporaryDirectory() as profile:
                            process = subprocess.Popen([
                                browser, '--headless', '--no-first-run',
                                '--disable-background-networking', f'--user-data-dir={profile}',
                                source + '/test-page',
                            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                            try:
                                self.assertTrue(completed.wait(20), 'Browser did not report a result')
                                self.assertEqual(['PASS'], outcomes)
                            finally:
                                process.terminate()
                                process.wait(timeout=10)
                        self.assertEqual(2 if expected_status == 200 else 3, len(observations))
                        for index, (method, fields, status, body) in enumerate(observations):
                            self.assertEqual('OPTIONS' if index == 2 else 'GET', method)
                            headers = {key.lower(): value for key, value in fields}
                            self.assertEqual(site, headers['sec-fetch-site'])
                            self.assertEqual(expected_status, status)
                            self.assertEqual(f'127.0.0.1:{server.server_port}', headers['host'])
                            if expected_status == 200 or index == 1:
                                self.assertNotIn('origin', headers)
                            else:
                                self.assertEqual(source, headers['origin'])
                            if index == 2:
                                self.assertEqual('GET', headers['access-control-request-method'])
                                self.assertEqual('x-viewer-probe', headers['access-control-request-headers'])
                            if expected_status == 403:
                                self.assertEqual({'error'}, set(body))
                                self.assertEqual('forbidden', body['error']['code'])
                        self.assertFalse(marker.exists(), 'Rejected reads started a CLI child')
                        self.assertEqual(before, tree_state(self.repo.root))
                        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
            finally:
                for service in (server, foreign):
                    service.shutdown()
                for thread in threads:
                    thread.join()

    def test_direct_api_navigation_is_rejected_before_cli_execution(self):
        browser = (os.environ.get('CHROMIUM') or shutil.which('chromium')
                   or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
        if not Path(browser).is_file():
            self.skipTest('Set CHROMIUM to a current Chromium executable')
        self.repo.commit('model', {'R1': {'revision': 1}})
        marker = self.repo.root / 'child-started'
        sentinel = self.repo.root / 'sentinel.py'
        sentinel.write_text(f'from pathlib import Path\nPath({str(marker)!r}).touch()\n')
        adapter = ReadAdapter(self.repo.root)
        adapter.cli = sentinel
        self.addCleanup(adapter.close)
        observations = []

        class NavigationHandler(ViewerHandler):
            def send_bytes(self, status, body, content_type):
                if self.path.startswith('/api/'):
                    observations.append((list(self.headers.items()), status, json.loads(body)))
                super().send_bytes(status, body, content_type)

        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        with ViewerServer(adapter) as server:
            server.RequestHandlerClass = NavigationHandler
            thread = threading.Thread(target=server.serve_forever)
            thread.start()
            try:
                for route in ('/api/graph', '/api/node?id=R1'):
                    with self.subTest(route=route), tempfile.TemporaryDirectory() as profile:
                        observations.clear()
                        result = subprocess.run([
                            browser, '--headless', '--no-first-run', '--dump-dom',
                            '--disable-background-networking', f'--user-data-dir={profile}',
                            f'http://127.0.0.1:{server.server_port}{route}',
                        ], capture_output=True, text=True, timeout=30)
                        self.assertEqual(0, result.returncode, result.stderr)
                        self.assertIn('forbidden', result.stdout)
                        self.assertEqual(1, len(observations))
                        fields, status, body = observations[0]
                        headers = {key.lower(): value for key, value in fields}
                        self.assertEqual('none', headers['sec-fetch-site'])
                        self.assertEqual('navigate', headers['sec-fetch-mode'])
                        self.assertEqual('document', headers['sec-fetch-dest'])
                        self.assertNotIn('origin', headers)
                        self.assertEqual(403, status)
                        self.assertEqual({'error'}, set(body))
                        self.assertEqual('forbidden', body['error']['code'])
                        self.assertFalse(marker.exists(), 'Navigation started a CLI child')
                        self.assertEqual(before, tree_state(self.repo.root))
                        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
            finally:
                server.shutdown()
                thread.join()
