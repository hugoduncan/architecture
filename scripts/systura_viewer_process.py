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
    """Execute only the fixed public CLI read table."""

    def __init__(self, root, *, known_conflicts=()):
        self.root = canonical_root(root)
        # Make paths absolute without inspecting conflict files or resolving links.
        self.known_conflicts = tuple(os.path.abspath(path) for path in known_conflicts)
        self.runner = ProcessRunner()
        self.cli = Path(__file__).resolve().with_name('systura.py')

    def close(self):
        self.runner.close()

    def read(self, operation, ident=None, *, state=None, number=None, all_entries=False,
             **unsupported):
        model_read = operation in ('graph', 'node', 'validate', 'status')
        retained_read = operation in ('history', 'resolve')
        if unsupported or not (model_read or retained_read):
            raise ReadFailure('invalid-request', 'Unsupported read operation or parameter.')
        if type(all_entries) is not bool or (all_entries and operation != 'status'):
            raise ReadFailure('invalid-request', 'Only status accepts all entries.')
        needs_id = operation in ('node', 'history', 'resolve') or (
            operation == 'status' and not all_entries)
        if needs_id:
            if not isinstance(ident, str) or not re.fullmatch(r'[^\s\[\]\x00]+', ident):
                raise ReadFailure('invalid-request', 'Invalid proposition ID.')
        elif ident is not None:
            raise ReadFailure('invalid-request', 'This read does not accept an ID.')
        if retained_read:
            if state is not None:
                raise ReadFailure('invalid-request', 'Retained reads do not accept state.')
            requested_state = 'retained'
        else:
            requested_state = 'working' if state is None else state
            if requested_state not in ('working', 'head'):
                raise ReadFailure('invalid-request', 'Invalid read state.')
        if operation == 'resolve':
            if not isinstance(number, str) or not re.fullmatch(r'[1-9][0-9]{0,99}', number):
                raise ReadFailure('invalid-request', 'Invalid revision number.')
        elif number is not None:
            raise ReadFailure('invalid-request', 'Only resolve accepts a revision.')
        if not self.cli.is_file():
            raise ReadFailure('unavailable-cli', 'Bundled CLI is missing.')
        arguments = [sys.executable, str(self.cli), '--root', str(self.root)]
        for path in self.known_conflicts:
            arguments += ['--known-conflict', path]
        arguments += ['decisions', 'review', operation]
        if model_read:
            if all_entries:
                arguments += ['--all']
            arguments += ['--state', requested_state]
        if operation in ('node', 'resolve'):
            arguments += ['--content']
        if needs_id:
            arguments += ['--', f'{ident}@{number}' if operation == 'resolve' else ident]
        code, stdout, stderr = self.runner.run(arguments)
        if code not in (0, 2):
            raise ReadFailure('process-exit', f'CLI exited with status {code}: '
                              + stderr.decode('utf-8', errors='replace'))
        return decode(stdout, operation=operation, repository=self.root,
                      ident=ident, returncode=code, state=requested_state,
                      number=int(number) if number is not None else None)
