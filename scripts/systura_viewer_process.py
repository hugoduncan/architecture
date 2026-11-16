"""Bounded public CLI reads for the local viewer; no model interpretation."""

from pathlib import Path
import re
import os
import signal
import subprocess
import sys
import threading

from scripts.systura_viewer_contract import decode


class ReadFailure(RuntimeError):
    """A process or configuration failure, distinct from a CLI error envelope."""

    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def canonical_root(root):
    """Require a Git worktree top level; resolve filesystem aliases."""
    path = Path(root).resolve()
    try:
        result = subprocess.run(['git', '-C', str(path), 'rev-parse', '--show-toplevel'],
                                capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ReadFailure('invalid-root', str(exc)) from exc
    if result.returncode or Path(result.stdout.strip()).resolve() != path:
        raise ReadFailure('invalid-root', 'Select a Git worktree top level.')
    return path


class ProcessRunner:
    """Serialize children, bound execution, and close admission before shutdown."""

    def __init__(self, timeout=30):
        self.timeout = timeout
        self._serial = threading.Lock()
        self._state = threading.Lock()
        self._child = None
        self._closed = False

    @staticmethod
    def _kill_group(child):
        # The CLI and its Git children share a new session/process group.
        # Kill the group even if its leader has already exited.
        try:
            os.killpg(child.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass

    def close(self):
        """Stop admission and terminate the active CLI process group."""
        with self._state:
            self._closed = True
            if self._child is not None:
                self._kill_group(self._child)
                self._child.wait(timeout=1)

    def run(self, arguments):
        with self._serial:
            with self._state:
                if self._closed:
                    raise ReadFailure('stopped', 'Viewer reads have stopped.')
                try:
                    child = subprocess.Popen(arguments, stdout=subprocess.PIPE,
                                             stderr=subprocess.PIPE, start_new_session=True)
                except OSError as exc:
                    raise ReadFailure('unavailable-cli', str(exc)) from exc
                self._child = child
            try:
                try:
                    stdout, stderr = child.communicate(timeout=self.timeout)
                except subprocess.TimeoutExpired as exc:
                    self._kill_group(child)
                    # Never wait indefinitely for inherited pipe handles.
                    child.wait(timeout=1)
                    raise ReadFailure('timeout', 'CLI read exceeded its deadline.') from exc
                with self._state:
                    if self._closed:
                        raise ReadFailure('stopped', 'Viewer reads have stopped.')
                return child.returncode, stdout, stderr
            finally:
                with self._state:
                    self._kill_group(child)
                    child.wait(timeout=1)
                    child.stdout.close()
                    child.stderr.close()
                    self._child = None


class ReadAdapter:
    """Execute only the bundled graph and node working-state reads."""

    def __init__(self, root):
        self.root = canonical_root(root)
        self.runner = ProcessRunner()
        self.cli = Path(__file__).resolve().with_name('systura_review.py')

    def close(self):
        self.runner.close()

    def read(self, operation, ident=None):
        if operation not in ('graph', 'node'):
            raise ReadFailure('invalid-request', 'Unsupported read operation.')
        if operation == 'node':
            if not isinstance(ident, str) or not re.fullmatch(r'[^\s\[\]\x00]+', ident):
                raise ReadFailure('invalid-request', 'Invalid proposition ID.')
        elif ident is not None:
            raise ReadFailure('invalid-request', 'Graph does not accept an ID.')
        if not self.cli.is_file():
            raise ReadFailure('unavailable-cli', 'Bundled CLI is missing.')
        arguments = [sys.executable, str(self.cli), '--root', str(self.root),
                     operation, '--state', 'working']
        if operation == 'node':
            arguments += ['--content', '--', ident]
        code, stdout, stderr = self.runner.run(arguments)
        if code not in (0, 2):
            raise ReadFailure('process-exit', f'CLI exited with status {code}: '
                              + stderr.decode('utf-8', errors='replace'))
        return decode(stdout, operation=operation, repository=self.root,
                      ident=ident, returncode=code)
