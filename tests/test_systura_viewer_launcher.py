"""Foreground launcher checks with real processes and loopback sockets."""

import http.client
from pathlib import Path
import selectors
import signal
import socket
import subprocess
import sys

from tests.systura_fixtures import RepoFixture, tree_state


LAUNCHER = Path(__file__).resolve().parents[1] / 'scripts' / 'systura_viewer.py'


class LauncherTests(RepoFixture):
    def invoke(self, *args):
        return subprocess.run([sys.executable, str(LAUNCHER), *map(str, args)],
                              cwd=self.repo.root, capture_output=True, text=True, timeout=10)

    def test_configuration_errors_are_clear(self):
        for args, message in [([], '--root'),
                              (['--root', self.repo.root / 'absent'], 'top level'),
                              (['--root', self.repo.root, '--port', '-1'], '0 to 65535'),
                              (['--root', self.repo.root, '--port', '65536'], '0 to 65535'),
                              (['--root', self.repo.root, '--port', 'abc'], '0 to 65535'),
                              (['--root', self.repo.root, '--host', '0.0.0.0'], 'unrecognized')]:
            with self.subTest(args=args):
                result = self.invoke(*args)
                self.assertEqual(2, result.returncode)
                self.assertIn(message, result.stderr)
                self.assertEqual('', result.stdout)

    def test_port_conflict_fails_without_printing_url(self):
        with socket.socket() as occupied:
            occupied.bind(('127.0.0.1', 0))
            occupied.listen()
            result = self.invoke('--root', self.repo.root, '--port', occupied.getsockname()[1])
        self.assertEqual(2, result.returncode)
        self.assertIn('Systura viewer:', result.stderr)
        self.assertEqual('', result.stdout)

    def test_foreground_url_serves_assets_and_ctrl_c_closes_listener(self):
        self.repo.commit('model', {'R1': {}})
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        alias = self.repo.root.parent / (self.repo.root.name + '-alias')
        alias.symlink_to(self.repo.root, target_is_directory=True)
        self.addCleanup(alias.unlink)
        child = subprocess.Popen([sys.executable, str(LAUNCHER), '--root', str(alias)],
                                 cwd=self.repo.root, stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE, text=True)
        try:
            with selectors.DefaultSelector() as ready:
                ready.register(child.stdout, selectors.EVENT_READ)
                self.assertTrue(ready.select(timeout=10), 'Launcher did not print a URL')
            url = child.stdout.readline().strip()
            self.assertRegex(url, r'^http://127\.0\.0\.1:[1-9][0-9]*$')
            port = int(url.rsplit(':', 1)[1])
            connection = http.client.HTTPConnection('127.0.0.1', port, timeout=5)
            try:
                connection.request('GET', '/')
                response = connection.getresponse()
                self.assertEqual(200, response.status)
                self.assertIn(b'Systura', response.read())
            finally:
                connection.close()
            child.send_signal(signal.SIGINT)
            stdout, stderr = child.communicate(timeout=10)
            self.assertEqual(0, child.returncode, stderr)
            self.assertEqual('', stdout)
            self.assertEqual('', stderr)
            with socket.socket() as probe:
                self.assertNotEqual(0, probe.connect_ex(('127.0.0.1', port)))
            self.assertEqual(before, tree_state(self.repo.root))
            self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
        finally:
            if child.poll() is None:
                child.kill()
            child.communicate(timeout=5)
