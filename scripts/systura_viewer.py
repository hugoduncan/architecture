#!/usr/bin/env python3
"""Run the read-only Systura viewer on one loopback worktree."""

import argparse
from pathlib import Path
import sys

# Support direct invocation without installation or a configured PYTHONPATH.
if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.systura_viewer_http import ViewerServer
from scripts.systura_viewer_process import ReadAdapter, ReadFailure


def port_number(value):
    try:
        port = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError('Port must be an integer from 0 to 65535.') from exc
    if not 0 <= port <= 65535:
        raise argparse.ArgumentTypeError('Port must be an integer from 0 to 65535.')
    return port


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', required=True, help='Git worktree top level')
    parser.add_argument('--port', type=port_number, default=0, help='Loopback port (default: automatic)')
    parser.add_argument('--known-conflict', action='append', default=[], metavar='FILE',
                        help='Conflict input file (repeatable; relative to startup directory)')
    args = parser.parse_args(argv)
    adapter = None
    server = None
    try:
        adapter = ReadAdapter(args.root, known_conflicts=args.known_conflict)
        server = ViewerServer(adapter, args.port)
        print(f'http://127.0.0.1:{server.server_port}', flush=True)
        server.serve_forever()
    except KeyboardInterrupt:
        return 0
    except (ReadFailure, OSError) as exc:
        print(f'Systura viewer: {exc}', file=sys.stderr)
        return 2
    finally:
        # serve_forever has exited: close reads before releasing the listener.
        # Do not call shutdown here: it waits for a different serving thread.
        if adapter is not None:
            adapter.close()
        if server is not None:
            server.server_close()
    return 0


if __name__ == '__main__':
    sys.exit(main())
