"""Opt-in acceptance: run from repository root with PYTHONPATH=. and bytecode disabled."""

from pathlib import Path
import subprocess, tempfile, threading
from scripts.systura_viewer_http import ViewerServer
from scripts.systura_viewer_process import ReadAdapter
from tests.systura_fixtures import tree_state
root = Path.cwd()
adapter = ReadAdapter(root)
# Imports can create bytecode; snapshot after imports and before reads.
before = tree_state(root)
head = subprocess.check_output(['git', 'rev-parse', 'HEAD'])
index = (root / '.git/index').read_bytes()
try:
    with ViewerServer(adapter) as server:
        thread = threading.Thread(target=server.serve_forever)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as profile:
                result = subprocess.run(['node', 'viewer/tests/repository-offline.mjs', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', profile, f'http://127.0.0.1:{server.server_port}/'], capture_output=True, text=True, timeout=40)
                print(result.stdout, result.stderr)
                assert result.returncode == 0
        finally:
            server.shutdown()
            thread.join()
finally:
    adapter.close()
assert before == tree_state(root), 'Working tree or index entries changed'
assert head == subprocess.check_output(['git', 'rev-parse', 'HEAD'])
assert index == (root / '.git/index').read_bytes()
print('PASS: working tree bytes, Git index bytes/entries, HEAD unchanged')
