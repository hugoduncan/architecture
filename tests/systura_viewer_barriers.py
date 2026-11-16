"""Test-owned entry barriers that always continue into the bundled CLI."""

from pathlib import Path
import os

from tests.systura_fixtures import REVIEW


def cli_barrier(path, listener):
    """Pause before the real CLI, reporting its process identity over a socket."""
    Path(path).write_text(
        'import os, socket, runpy\n'
        f'with socket.create_connection({listener.getsockname()!r}) as connection:\n'
        '    connection.sendall((str(os.getpid()) + "\\n").encode())\n'
        '    assert connection.recv(1) == b"x"\n'
        f'runpy.run_path({str(REVIEW)!r}, run_name="__main__")\n')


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
