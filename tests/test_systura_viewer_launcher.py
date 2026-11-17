"""Foreground launcher checks with real processes and loopback sockets."""

import http.client
import os
from pathlib import Path
import selectors
import signal
import shutil
import socket
import subprocess
import sys
import tempfile

from tests.systura_fixtures import RepoFixture, tree_state
from tests.systura_viewer_barriers import cli_barrier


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

    def test_conflict_files_do_not_block_startup_and_are_relative_to_cwd(self):
        self.repo.commit('model', {'R1': {}})
        before = tree_state(self.repo.root)
        with tempfile.TemporaryDirectory() as directory:
            cwd = Path(directory)
            (cwd / 'invalid.json').write_text('not JSON', encoding='utf-8')
            for filename in ('missing.json', 'invalid.json'):
                with self.subTest(filename=filename):
                    child = subprocess.Popen(
                        [sys.executable, str(LAUNCHER), '--root', str(self.repo.root),
                         '--known-conflict', filename, '--known-conflict', 'other.json'],
                        cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                    try:
                        with selectors.DefaultSelector() as ready:
                            ready.register(child.stdout, selectors.EVENT_READ)
                            self.assertTrue(ready.select(timeout=10))
                        url = child.stdout.readline().strip()
                        self.assertRegex(url, r'^http://127\.0\.0\.1:[1-9][0-9]*$')
                        connection = http.client.HTTPConnection(
                            '127.0.0.1', int(url.rsplit(':', 1)[1]), timeout=10)
                        try:
                            connection.request('GET', '/api/graph',
                                               headers={'Sec-Fetch-Site': 'same-origin'})
                            response = connection.getresponse()
                            body = response.read().decode()
                            self.assertIn('invalid-conflict', body)
                            self.assertIn(str(cwd / filename), body)
                        finally:
                            connection.close()
                        child.send_signal(signal.SIGINT)
                        stdout, stderr = child.communicate(timeout=10)
                        self.assertEqual(0, child.returncode, stderr)
                        self.assertEqual('', stdout)
                        self.assertEqual('', stderr)
                    finally:
                        if child.poll() is None:
                            child.kill()
                        child.communicate(timeout=5)
        self.assertEqual(before, tree_state(self.repo.root))

    def test_ctrl_c_during_http_read_reaps_bundled_child(self):
        # A disposable checkout supplies a real child held at a socket barrier.
        # Exercise the unchanged launcher, HTTP handler, and process adapter.
        self.repo.commit('model', {'R1': {}})
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        index = self.repo.git('ls-files', '--stage')
        with tempfile.TemporaryDirectory() as directory, socket.socket() as barrier:
            checkout = Path(directory)
            scripts = checkout / 'scripts'
            scripts.mkdir()
            for source in LAUNCHER.parent.glob('systura_viewer*.py'):
                shutil.copy2(source, scripts / source.name)
            barrier.bind(('127.0.0.1', 0))
            barrier.listen()
            barrier.settimeout(10)
            cli_barrier(scripts / 'systura_review.py', barrier)
            service = subprocess.Popen(
                [sys.executable, str(scripts / LAUNCHER.name), '--root', str(self.repo.root)],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            connection = None
            active_pid = None
            try:
                with selectors.DefaultSelector() as ready:
                    ready.register(service.stdout, selectors.EVENT_READ)
                    self.assertTrue(ready.select(timeout=10), 'Launcher did not print a URL')
                url = service.stdout.readline().strip()
                self.assertRegex(url, r'^http://127\.0\.0\.1:[1-9][0-9]*$')
                port = int(url.rsplit(':', 1)[1])
                connection = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
                connection.request('GET', '/api/graph', headers={'Sec-Fetch-Site': 'same-origin'})
                active, _ = barrier.accept()
                with active, active.makefile('rb') as stream:
                    active.settimeout(10)
                    active_pid = int(stream.readline())
                    service.send_signal(signal.SIGINT)
                    stdout, stderr = service.communicate(timeout=10)
                    self.assertEqual(0, service.returncode, stderr)
                    self.assertEqual('', stdout)
                    self.assertEqual('', stderr)
                    self.assertEqual(b'', stream.read())
                with self.assertRaises(ProcessLookupError):
                    os.kill(active_pid, 0)
                active_pid = None
                with socket.socket() as probe:
                    self.assertNotEqual(0, probe.connect_ex(('127.0.0.1', port)))
                self.assertEqual(before, tree_state(self.repo.root))
                self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
                self.assertEqual(index, self.repo.git('ls-files', '--stage'))
            finally:
                if connection is not None:
                    connection.close()
                if service.poll() is None:
                    service.kill()
                service.communicate(timeout=5)
                if active_pid is not None:
                    try:
                        os.kill(active_pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
