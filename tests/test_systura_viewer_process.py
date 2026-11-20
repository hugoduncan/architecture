"""Viewer process boundary tests using real Git and child processes."""

import copy
from concurrent.futures import ThreadPoolExecutor
import json
import os
import socket
from pathlib import Path
import sys
import tempfile
import threading
import time
import subprocess
import unittest

from scripts import systura_publish as publish
from scripts.systura_viewer_contract import IncompatibleOutput, decode
from scripts.systura_viewer_process import ReadAdapter, ReadFailure, ProcessRunner, canonical_root
from tests.systura_fixtures import RepoFixture, tree_state
from tests.systura_viewer_barriers import cli_barrier
from tests.systura_viewer_fixtures import write_known_conflict


class AdapterTests(RepoFixture):
    def setUp(self):
        super().setUp()
        self.repo.commit('model', {'R1': {'revision': 10**99 + 7},
                                   'R2': {'links': [('Depends on', 'R1@1', 'R1')]}})
        self.adapter = ReadAdapter(self.repo.root)
        self.addCleanup(self.adapter.close)

    def test_real_reads_and_literal_ids_preserve_repository(self):
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        graph = self.adapter.read('graph')
        detail = self.adapter.read('node', 'R1')
        self.assertEqual(graph['head'], detail['head'])
        self.assertEqual(10**99 + 7, detail['node']['revision'])
        self.assertEqual('R2', detail['incoming'][0]['source'])
        self.assertEqual([], detail['outgoing'])
        for ident in ('--help', 'decisions', 'entities', '../outside', 'x;echo', '$(echo)'):
            with self.subTest(ident=ident):
                self.assertEqual('unknown-id', self.adapter.read('node', ident)['error']['code'])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))

    def test_valid_conflict_input_is_interpreted_by_the_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            path = write_known_conflict(Path(directory) / 'conflicts.json',
                                        ident='R1', revision=10**99 + 7)
            original = path.read_bytes()
            adapter = ReadAdapter(self.repo.root, known_conflicts=[path])
            self.addCleanup(adapter.close)
            self.assertEqual('complete', adapter.read('graph')['scope'])
            for operation, options in [('history', {}),
                                       ('resolve', {'number': str(10**99 + 7)}),
                                       ('status', {})]:
                with self.subTest(operation=operation):
                    self.assertEqual('known-conflict',
                                     adapter.read(operation, 'R2' if operation == 'status' else 'R1',
                                                  **options)['error']['code'])
            self.assertEqual(original, path.read_bytes())

    def test_conflict_paths_are_ordered_global_options_for_every_read(self):
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        index = self.repo.git('ls-files', '--stage')
        with tempfile.TemporaryDirectory() as directory, socket.socket() as listener:
            first = Path(directory) / 'first missing.json'
            second = Path(directory) / 'second invalid.json'
            second.write_text('not JSON', encoding='utf-8')
            relative = os.path.relpath(first)
            adapter = ReadAdapter(self.repo.root, known_conflicts=[relative, second])
            self.addCleanup(adapter.close)
            listener.bind(('127.0.0.1', 0))
            listener.listen()
            listener.settimeout(10)
            adapter.cli = Path(directory) / 'entry.py'
            cli_barrier(adapter.cli, listener, report_arguments=True)
            reads = [('graph', None, {}), ('node', 'R1', {}),
                     ('validate', None, {}), ('status', 'R1', {}),
                     ('status', None, {'all_entries': True}),
                     ('history', 'R1', {}), ('resolve', 'R1', {'number': '1'})]
            with ThreadPoolExecutor(max_workers=1) as pool:
                for operation, ident, options in reads:
                    with self.subTest(operation=operation, options=options):
                        future = pool.submit(adapter.read, operation, ident, **options)
                        active, _ = listener.accept()
                        with active, active.makefile('rb') as stream:
                            active.settimeout(10)
                            pid = int(stream.readline())
                            arguments = json.loads(stream.readline())
                            self.assertEqual(
                                ['--root', str(adapter.root), '--known-conflict', str(first),
                                 '--known-conflict', str(second), 'decisions', 'review', operation], arguments[:9])
                            active.sendall(b'x')
                        result = future.result(timeout=10)
                        self.assertEqual('invalid-conflict', result['error']['code'])
                        with self.assertRaises(ProcessLookupError):
                            os.kill(pid, 0)
            self.assertEqual('not JSON', second.read_text(encoding='utf-8'))
            self.assertFalse(first.exists())
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
        self.assertEqual(index, self.repo.git('ls-files', '--stage'))

    def test_invalid_requests_and_nested_root(self):
        for operation, ident in [('write', None), ('graph', 'R1'), ('node', ''),
                                 ('node', 'a b'), ('node', '[R1]'), ('node', '\0')]:
            with self.subTest(operation=operation, ident=ident), self.assertRaises(ReadFailure):
                self.adapter.read(operation, ident)
        with self.assertRaises(ReadFailure):
            canonical_root(self.repo.root / 'systura')
        self.assertEqual(self.repo.root.resolve(), canonical_root(self.repo.root / '.'))


    def test_fixed_read_table_matches_real_cli(self):
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        index = self.repo.git('ls-files', '--stage')
        for state in ('working', 'head'):
            for operation, ident, options, args in [
                    ('graph', None, {}, []), ('validate', None, {}, []),
                    ('node', 'R1', {}, ['--content', '--', 'R1']),
                    ('status', 'R1', {}, ['--', 'R1']),
                    ('status', None, {'all_entries': True}, ['--all'])]:
                with self.subTest(operation=operation, state=state, options=options):
                    # The fixture has an unavailable R2 pin: status-all is an
                    # error observation, not an empty successful result.
                    expected = self.repo.cli(operation, '--state', state, *args,
                                             code=2 if options else 0)
                    self.assertEqual(expected, self.adapter.read(
                        operation, ident, state=state, **options))
        for operation, number, args in [
                ('history', None, ['--', 'R1']),
                ('resolve', str(10**99 + 7), ['--content', '--', f'R1@{10**99 + 7}'])]:
            self.assertEqual(self.repo.cli(operation, *args),
                             self.adapter.read(operation, 'R1', number=number))
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
        self.assertEqual(index, self.repo.git('ls-files', '--stage'))

    def test_invalid_parameters_are_rejected_before_process_admission(self):
        # A closed real runner reports stopped if validation admits any read.
        self.adapter.close()
        cases = [
            ('status', None, {}), ('status', 'R1', {'all_entries': True}),
            ('graph', None, {'all_entries': True}),
            ('status', None, {'all_entries': 'true'}),
            ('history', 'R1', {'state': 'working'}),
            ('resolve', 'R1', {'state': 'head', 'number': '1'}),
            ('node', 'R1', {'number': '1'}),
            ('graph', None, {'content': True}),
            ('history', 'R1', {'commit': 'HEAD'}),
        ]
        cases += [('graph', None, {'state': value})
                  for value in ('HEAD', '', 'retained', '--help', True)]
        cases += [('resolve', 'R1', {'number': value})
                  for value in (None, 1, True, '', '0', '01', '-1', '1.0',
                                '1;echo', '１', '1' * 101)]
        cases += [(operation, None, {}) for operation in
                  ('preview-pin', 'apply-pin', 'init-marker', 'find', 'current')]
        cases += [('history', ident, {}) for ident in ('', 'a b', '[R1]', '\0')]
        for operation, ident, options in cases:
            with self.subTest(operation=operation, ident=ident, options=options):
                with self.assertRaises(ReadFailure) as raised:
                    self.adapter.read(operation, ident, **options)
                self.assertEqual('invalid-request', raised.exception.code)

    def test_busy_reads_preserve_diagnostics_and_repository(self):
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        with publish.operation_lock(self.repo.root):
            for operation, ident in [('graph', None), ('node', 'R1')]:
                with self.subTest(operation=operation):
                    result = self.adapter.read(operation, ident)
                    self.assertEqual('writer-busy', result['error']['code'])
                    self.assertIsNone(result['scope'])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
        self.assertEqual('complete', self.adapter.read('graph')['scope'])

    def test_unfinished_journal_is_not_repaired_by_reads(self):
        journal = publish.journal_path(self.repo.root)
        journal.write_text('{}')
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        for operation, ident in [('graph', None), ('node', 'R1')]:
            with self.subTest(operation=operation):
                result = self.adapter.read(operation, ident)
                self.assertEqual('recovery-required', result['error']['code'])
                self.assertIsNone(result['scope'])
                self.assertEqual('{}', journal.read_text())
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))

    def blocked_cli(self, directory, listener):
        """Use a real socket barrier to observe a running child before shutdown."""
        self.adapter.cli = Path(directory) / 'blocked.py'
        cli_barrier(self.adapter.cli, listener)

    def test_successful_concurrent_reads_serialize(self):
        # Each child holds an exclusive OS lock through exit. An overlapping
        # child fails rather than waiting, so successful results prove exclusion.
        expected_graph = self.adapter.read('graph')
        expected_node = self.adapter.read('node', 'R1')
        before = tree_state(self.repo.root)
        with tempfile.TemporaryDirectory() as directory, socket.socket() as listener:
            listener.bind(('127.0.0.1', 0))
            listener.listen()
            listener.settimeout(5)
            cli = self.adapter.cli
            self.adapter.cli = Path(directory) / 'serialized.py'
            self.adapter.cli.write_text(
                'import fcntl, os, socket, subprocess, sys\n'
                f'guard = open({str(Path(directory) / "guard")!r}, "w")\n'
                'fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)\n'
                f's = socket.create_connection({listener.getsockname()!r})\n'
                's.sendall((str(os.getpid()) + "\\n").encode())\n'
                'assert s.recv(1) == b"x"\n'
                f'result = subprocess.run([sys.executable, {str(cli)!r}] + sys.argv[1:])\n'
                'sys.exit(result.returncode)\n')
            started = threading.Event()

            def read_node():
                started.set()
                return self.adapter.read('node', 'R1')

            with ThreadPoolExecutor(max_workers=2) as executor:
                graph = executor.submit(self.adapter.read, 'graph')
                first, _ = listener.accept()
                with first, first.makefile('rb') as stream:
                    first_pid = int(stream.readline())
                    node = executor.submit(read_node)
                    self.assertTrue(started.wait(5))
                    first.sendall(b'x')
                    self.assertEqual(expected_graph, graph.result(timeout=5))
                second, _ = listener.accept()
                with second, second.makefile('rb') as stream:
                    second_pid = int(stream.readline())
                    # The first child must be reaped before the next is admitted.
                    with self.assertRaises(ProcessLookupError):
                        os.kill(first_pid, 0)
                    second.sendall(b'x')
                    self.assertEqual(expected_node, node.result(timeout=5))
                with self.assertRaises(ProcessLookupError):
                    os.kill(second_pid, 0)
        self.assertEqual(before, tree_state(self.repo.root))

    def test_argument_barrier_releases_real_reads_in_order(self):
        before = tree_state(self.repo.root)
        with tempfile.TemporaryDirectory() as directory, socket.socket() as listener:
            listener.bind(('127.0.0.1', 0))
            listener.listen()
            listener.settimeout(5)
            self.adapter.cli = Path(directory) / 'arguments.py'
            cli_barrier(self.adapter.cli, listener, report_arguments=True)
            with ThreadPoolExecutor(max_workers=1) as executor:
                for operation, ident in [('graph', None), ('node', 'R1')]:
                    with self.subTest(operation=operation):
                        result = executor.submit(self.adapter.read, operation, ident)
                        connection, _ = listener.accept()
                        with connection, connection.makefile('rb') as stream:
                            pid = int(stream.readline())
                            arguments = json.loads(stream.readline())
                            expected = ['--root', str(self.repo.root.resolve()), 'decisions', 'review', operation,
                                        '--state', 'working']
                            if ident:
                                expected += ['--content', '--', ident]
                            self.assertEqual(expected, arguments)
                            self.assertFalse(result.done())
                            connection.sendall(b'x')
                            payload = result.result(timeout=5)
                            self.assertEqual('systura/2', payload['format'])
                            self.assertEqual('working', payload['state'])
                        with self.assertRaises(ProcessLookupError):
                            os.kill(pid, 0)
        self.assertEqual(before, tree_state(self.repo.root))

    def test_adapter_timeout_reaps_active_child(self):
        cli = self.adapter.cli
        with tempfile.TemporaryDirectory() as directory, socket.socket() as listener:
            listener.bind(('127.0.0.1', 0))
            listener.listen()
            listener.settimeout(5)
            self.blocked_cli(directory, listener)
            self.adapter.runner.timeout = 2
            with ThreadPoolExecutor(max_workers=1) as executor:
                read = executor.submit(self.adapter.read, 'graph')
                connection, _ = listener.accept()
                with connection, connection.makefile('rb') as stream:
                    pid = int(stream.readline())
                    with self.assertRaises(ReadFailure) as raised:
                        read.result(timeout=5)
                    self.assertEqual('timeout', raised.exception.code)
                    self.assertEqual(b'', stream.read())
                with self.assertRaises(ProcessLookupError):
                    os.kill(pid, 0)

        self.adapter.cli = cli
        self.assertEqual('complete', self.adapter.read('graph')['scope'])

    def test_adapter_shutdown_reaps_child_and_rejects_waiting_reads(self):
        with tempfile.TemporaryDirectory() as directory, socket.socket() as listener:
            listener.bind(('127.0.0.1', 0))
            listener.listen()
            listener.settimeout(5)
            self.blocked_cli(directory, listener)
            with ThreadPoolExecutor(max_workers=2) as executor:
                active = executor.submit(self.adapter.read, 'graph')
                connection, _ = listener.accept()
                with connection, connection.makefile('rb') as stream:
                    pid = int(stream.readline())
                    waiting = executor.submit(self.adapter.read, 'node', 'R1')
                    self.adapter.close()
                    for read in (active, waiting):
                        with self.assertRaises(ReadFailure) as raised:
                            read.result(timeout=5)
                        self.assertEqual('stopped', raised.exception.code)
                    self.assertEqual(b'', stream.read())
                with self.assertRaises(ProcessLookupError):
                    os.kill(pid, 0)
            # Closing twice is safe; no new child can be admitted afterwards.
            self.adapter.close()
            with self.assertRaises(ReadFailure) as raised:
                self.adapter.read('graph')
            self.assertEqual('stopped', raised.exception.code)

    def test_missing_cli_is_distinct_from_process_exit(self):
        self.adapter.cli = self.repo.root / 'absent-cli.py'
        with self.assertRaises(ReadFailure) as raised:
            self.adapter.read('graph')
        self.assertEqual('unavailable-cli', raised.exception.code)

    def test_wire_values_must_satisfy_read_contract(self):
        # Malformed wire values belong at the pure contract boundary.
        graph = self.adapter.read('graph')
        cases = [('malformed JSON', b'{', 0),
                 ('invalid UTF-8', b'\xff', 0),
                 ('exit mismatch', json.dumps(graph).encode(), 2)]
        for field, value in [('format', 'systura/1'), ('nodes', {}),
                             ('diagnostics', None)]:
            changed = copy.deepcopy(graph)
            changed[field] = value
            cases.append((field, json.dumps(changed).encode(), 0))
        for field in ('scope', 'edges'):
            changed = copy.deepcopy(graph)
            del changed[field]
            cases.append(('absent ' + field, json.dumps(changed).encode(), 0))
        changed = copy.deepcopy(graph)
        changed['nodes'][0]['revision'] = True
        cases.append(('boolean revision', json.dumps(changed).encode(), 0))
        for label, output, status in cases:
            with self.subTest(case=label), self.assertRaises(IncompatibleOutput):
                decode(output, operation='graph', repository=self.repo.root,
                       returncode=status)



class RunnerTests(unittest.TestCase):
    # These programs are workloads for the generic subprocess runner, not CLI
    # substitutes: they exercise real process trees, pipe handles, and signals.
    def test_real_interpreter_failure_preserves_exit_and_stderr(self):
        runner = ProcessRunner()
        self.addCleanup(runner.close)
        code, stdout, stderr = runner.run([sys.executable, '--not-a-python-option'])
        self.assertNotEqual(0, code)
        self.assertEqual(b'', stdout)
        self.assertIn(b'unknown option', stderr.lower())

    def test_timeout_reaps_child_and_does_not_retry(self):
        with tempfile.TemporaryDirectory() as directory:
            marker = Path(directory) / 'pid'
            runner = ProcessRunner(timeout=0.5)
            self.addCleanup(runner.close)
            program = ('import os,time,pathlib; '
                       f'pathlib.Path({str(marker)!r}).write_text(str(os.getpid())); '
                       'time.sleep(60)')
            with self.assertRaises(ReadFailure) as raised:
                runner.run([sys.executable, '-c', program])
            self.assertEqual('timeout', raised.exception.code)
            with self.assertRaises(ProcessLookupError):
                os.kill(int(marker.read_text()), 0)

    def test_process_tree_timeout_and_shutdown(self):
        for shutdown in (False, True):
            for redirected in (False, True):
                with self.subTest(shutdown=shutdown, redirected=redirected), socket.socket() as listener:
                    listener.bind(('127.0.0.1', 0))
                    listener.listen()
                    listener.settimeout(5)
                    runner = ProcessRunner(timeout=1)
                    self.addCleanup(runner.close)
                    descendant = (
                        'import os,socket,time; '
                        f's=socket.create_connection({listener.getsockname()!r}); '
                        's.sendall((str(os.getpid())+"\\n").encode()); time.sleep(60)')
                    program = (
                        'import subprocess,sys,time; '
                        f'p=subprocess.Popen([sys.executable,"-c",{descendant!r}]'
                        + (',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL' if redirected else '')
                        + '); time.sleep(60)')
                    with ThreadPoolExecutor(max_workers=1) as executor:
                        started = time.monotonic()
                        read = executor.submit(runner.run, [sys.executable, '-c', program])
                        connection, _ = listener.accept()
                        with connection, connection.makefile('rb') as stream:
                            pid = int(stream.readline())
                            if shutdown:
                                runner.close()
                            with self.assertRaises(ReadFailure) as raised:
                                read.result(timeout=3)
                            self.assertEqual('stopped' if shutdown else 'timeout', raised.exception.code)
                            self.assertLess(time.monotonic() - started, 3)
                            connection.settimeout(2)
                            self.assertEqual(b'', stream.read())
                        # Orphan reaping is OS-owned; a zombie cannot run operations.
                        deadline = time.monotonic() + 2
                        while True:
                            state = subprocess.run(['ps', '-o', 'stat=', '-p', str(pid)],
                                                   capture_output=True, text=True).stdout.strip()
                            if not state or state.startswith('Z'):
                                break
                            self.assertLess(time.monotonic(), deadline, 'descendant still running')
                            time.sleep(0.01)
                        if not shutdown:
                            self.assertEqual((0, b'next\n', b''), runner.run(
                                [sys.executable, '-c', 'print("next")']))

    def test_missing_executable_and_closed_admission(self):
        runner = ProcessRunner()
        with self.assertRaises(ReadFailure) as raised:
            runner.run(['/no/such/viewer-executable'])
        self.assertEqual('unavailable-cli', raised.exception.code)
        runner.close()
        with self.assertRaises(ReadFailure) as raised:
            runner.run([sys.executable, '-c', 'pass'])
        self.assertEqual('stopped', raised.exception.code)
