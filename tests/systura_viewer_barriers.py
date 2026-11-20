"""Test-owned entry barriers that always continue into the bundled CLI."""

from pathlib import Path
import os

from tests.systura_fixtures import SCRIPTS


def cli_barrier(path, listener, *, report_arguments=False):
    """Pause before the real CLI; optionally send argv as a second JSON line."""
    Path(path).write_text(
        'import json, os, socket, runpy, sys\n'
        f'with socket.create_connection({listener.getsockname()!r}) as connection:\n'
        '    connection.sendall((str(os.getpid()) + "\\n").encode())\n'
        + ('    connection.sendall((json.dumps(sys.argv[1:]) + "\\n").encode())\n'
           if report_arguments else '')
        + '    assert connection.recv(1) == b"x"\n'
        f'sys.path.insert(0, {str(SCRIPTS)!r})\n'
        f'runpy.run_path({str(SCRIPTS / "systura.py")!r}, run_name="__main__")\n')


def git_trace(test, path):
    """Observe real Git execution, without replacing the CLI or Git."""
    previous = os.environ.get('GIT_TRACE')
    os.environ['GIT_TRACE'] = str(path)

    def restore():
        if previous is None:
            os.environ.pop('GIT_TRACE', None)
        else:
            os.environ['GIT_TRACE'] = previous
    test.addCleanup(restore)
