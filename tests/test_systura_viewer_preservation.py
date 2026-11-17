"""All public viewer reads preserve ordinary and linked Git worktrees."""

import http.client
import json
from pathlib import Path
import tempfile
import threading

from scripts.systura_viewer_http import ViewerServer
from scripts.systura_viewer_process import ReadAdapter
from tests.systura_fixtures import RepoFixture, git_in, tree_state


class ReadPreservationTests(RepoFixture):
    def test_all_reads_preserve_ordinary_and_linked_worktrees(self):
        self.repo.commit('linked evidence', {
            'R1': {'links': [('Depends on', 'R2@1', 'R2')]}, 'R2': {}})
        with tempfile.TemporaryDirectory() as directory:
            linked = Path(directory) / 'linked'
            self.repo.git('worktree', 'add', '--detach', str(linked), 'HEAD')
            try:
                for root in (self.repo.root, linked):
                    with self.subTest(worktree=str(root)):
                        self.check_reads_preserve(root)
            finally:
                self.repo.git('worktree', 'remove', '--force', str(linked))

    def check_reads_preserve(self, root):
        # Keep staged, unstaged, and untracked bytes distinct in both worktrees.
        note = root / 'local-notes.txt'
        note.write_text('staged\n')
        git_in(root, 'add', 'local-notes.txt')
        note.write_text('unstaged\n')
        (root / 'untracked.txt').write_bytes(b'local\x00bytes\xff')
        index_path = Path(git_in(root, 'rev-parse', '--path-format=absolute',
                                 '--git-path', 'index').strip())
        before = tree_state(root)
        index = index_path.read_bytes()
        head = git_in(root, 'rev-parse', 'HEAD')
        adapter = ReadAdapter(root)
        try:
            with ViewerServer(adapter) as server:
                thread = threading.Thread(target=server.serve_forever)
                thread.start()
                try:
                    routes = []
                    for state in ('working', 'head'):
                        for route in ('graph', 'validate', 'node?id=R1',
                                      'status?id=R1', 'status?all=true'):
                            separator = '&' if '?' in route else '?'
                            routes.append((route + separator + 'state=' + state, state))
                    routes.extend((('history?id=R2', 'retained'),
                                   ('resolve?id=R2&revision=1', 'retained')))
                    for route, state in routes:
                        with self.subTest(route=route):
                            connection = http.client.HTTPConnection(
                                '127.0.0.1', server.server_port, timeout=15)
                            try:
                                connection.request('GET', '/api/' + route,
                                                   headers={'Sec-Fetch-Site': 'same-origin'})
                                response = connection.getresponse()
                                result = json.loads(response.read())
                                self.assertEqual(200, response.status, result)
                                self.assertEqual(state, result['state'])
                            finally:
                                connection.close()
                finally:
                    server.shutdown()
                    thread.join()
        finally:
            adapter.close()
        self.assertEqual(before, tree_state(root))
        self.assertEqual(index, index_path.read_bytes())
        self.assertEqual(head, git_in(root, 'rev-parse', 'HEAD'))
