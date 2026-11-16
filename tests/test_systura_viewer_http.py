"""Live HTTP tests with real sockets, repositories, and child processes."""

import http.client
import json
import threading

from scripts.systura_viewer_http import ViewerServer
from scripts.systura_viewer_process import ReadAdapter
from tests.systura_fixtures import RepoFixture, tree_state


class HttpTests(RepoFixture):
    def setUp(self):
        super().setUp()
        self.repo.commit('model', {'R1': {'revision': 10**99 + 7}})
        self.adapter = ReadAdapter(self.repo.root)
        self.server = ViewerServer(self.adapter)
        self.thread = threading.Thread(target=self.server.serve_forever)
        self.thread.start()
        self.addCleanup(self.stop)
        self.host = f'127.0.0.1:{self.server.server_port}'

    def stop(self):
        self.server.shutdown()
        self.adapter.close()
        self.server.server_close()
        self.thread.join(timeout=5)

    def request(self, path='/api/graph', headers=None, method='GET', raw=False):
        connection = http.client.HTTPConnection('127.0.0.1', self.server.server_port, timeout=5)
        try:
            connection.putrequest(method, path, skip_host=True, skip_accept_encoding=True)
            for key, value in (headers if headers is not None else
                               [('Host', self.host), ('Sec-Fetch-Site', 'same-origin')]):
                connection.putheader(key, value)
            connection.endheaders()
            response = connection.getresponse()
            body = response.read()
            self.assertEqual('no-store', response.getheader('Cache-Control'))
            self.assertFalse(any(key.lower().startswith('access-control-')
                                 for key, value in response.getheaders()))
            if raw:
                return response.status, body, response.getheader('Content-Type')
            return response.status, json.loads(body)
        finally:
            connection.close()

    def test_real_reads_and_exact_transport_preserve_repository(self):
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        for origin in ([], [('Origin', f'http://{self.host}')]):
            status, graph = self.request(headers=[('Host', self.host),
                                                  ('Sec-Fetch-Site', 'same-origin')] + origin)
            self.assertEqual(200, status)
            self.assertEqual('complete', graph['scope'])
        status, detail = self.request('/api/node?id=R1')
        self.assertEqual(200, status)
        self.assertEqual(str(10**99 + 7), detail['node']['revision'])
        status, missing = self.request('/api/node?id=--help')
        self.assertEqual('unknown-id', missing['error']['code'])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))

    def test_header_rejections_start_no_child(self):
        marker = self.repo.root / 'child-started'
        script = self.repo.root / 'sentinel.py'
        script.write_text(f'from pathlib import Path\nPath({str(marker)!r}).touch()\n')
        self.adapter.cli = script
        base = [('Host', self.host), ('Sec-Fetch-Site', 'same-origin')]
        port = self.server.server_port
        cases = []
        for host in ('localhost', '127.0.0.1', self.host + '0', 'user@' + self.host,
                     self.host + ',' + self.host, '', f'[::1]:{port}',
                     f'127.1:{port}', f'2130706433:{port}', f'127.0.0.1.:{port}',
                     f'127.0.0.1:0{port}', f'127.0.0.1:+{port}',
                     'http://' + self.host, self.host + '/'):
            cases.append([('Host', host), base[1]])
        cases += [[base[1]], base + [base[0]], base + [('host', self.host)]]
        metadata = [[], [base[1], ('sec-fetch-site', 'same-origin')]]
        metadata += [[('Sec-Fetch-Site', site)] for site in
                     ('none', 'same-site', 'cross-site', 'Same-Origin',
                      'same-origin, same-origin', '')]
        for fields in metadata:
            for origin in ([], [('Origin', 'http://' + self.host)],
                           [('Origin', 'http://example.org')]):
                cases.append([base[0]] + fields + origin)
        for origin in ('', 'http://localhost:' + str(port),
                       f'http://127.0.0.1:0{port}', 'null', 'https://' + self.host, 'http://example.com',
                       'http://' + self.host + '/', 'http://' + self.host + '0',
                       'http://' + self.host + ' http://' + self.host):
            cases.append(base + [('Origin', origin)])
        cases.append(base + [('Origin', 'http://' + self.host),
                             ('origin', 'http://' + self.host)])
        cases.append([base[0], ('Referer', 'http://' + self.host + '/')])
        cases.append([base[1], ('X-Forwarded-Host', self.host)])
        before = tree_state(self.repo.root)
        for headers in cases:
            with self.subTest(headers=headers):
                status, body = self.request(headers=headers)
                self.assertEqual(403, status)
                self.assertEqual({'error'}, set(body))
                self.assertFalse(marker.exists())
        self.assertEqual(before, tree_state(self.repo.root))
        # Positive control proves the sentinel detects an admitted child.
        self.assertEqual(502, self.request()[0])
        self.assertTrue(marker.exists())

    def test_fixed_routes_and_methods(self):
        before = tree_state(self.repo.root)
        for path in ('/api/graph?root=/', '/api/graph?id=R1', '/api/node?id=R1&id=R1',
                     '/api/node', '/api/node?id=R1&command=write', '/../../etc/passwd',
                     '/%2e%2e/etc/passwd', '/api/node?id=%00', '/api/node?id=a%20b'):
            with self.subTest(path=path):
                self.assertIn(self.request(path)[0], (400, 404))
        for method in ('POST', 'PUT', 'PATCH', 'DELETE', 'OPTIONS'):
            with self.subTest(method=method):
                self.assertEqual(405, self.request(method=method)[0])
        for ident in ('..%2Foutside', 'x%3Becho', '%24%28echo%29', '--root',
                      '%26touch%3B', '%252e%252e%252foutside'):
            self.assertEqual('unknown-id', self.request('/api/node?id=' + ident)[1]['error']['code'])

        self.assertEqual(before, tree_state(self.repo.root))

    def test_rejected_routes_and_mutations_start_no_child(self):
        marker = self.repo.root / 'route-child-started'
        script = self.repo.root / 'route-sentinel.py'
        script.write_text(f'from pathlib import Path\nPath({str(marker)!r}).touch()\n')
        self.adapter.cli = script
        before = tree_state(self.repo.root)
        for path in ('/api/graph?root=/', '/api/graph?command=write',
                     '/api/node?id=R1&id=R2', '/api/node?id=R1&root=/',
                     '/api/node?id=', '/api/node?id=%00', '/api/node?id=%ff',
                     '/api/node?id=a%20b', '/api/node?id=R1&x=1&y=2',
                     '/../../etc/passwd', '/%2e%2e/etc/passwd',
                     'http://example.org/api/graph', '/api/graph#fragment'):
            with self.subTest(path=path):
                self.assertIn(self.request(path)[0], (400, 404))
                self.assertFalse(marker.exists())
        for method in ('POST', 'PUT', 'PATCH', 'DELETE', 'OPTIONS'):
            with self.subTest(method=method):
                self.assertEqual(405, self.request(method=method)[0])
                self.assertFalse(marker.exists())
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(502, self.request()[0])
        self.assertTrue(marker.exists())

    def test_field_edge_whitespace_and_case_are_accepted(self):
        status, graph = self.request(headers=[
            ('hOsT', '\t' + self.host + ' '),
            ('sec-fetch-site', ' same-origin\t'),
            ('ORIGIN', ' http://' + self.host + '\t')])
        self.assertEqual(200, status)
        self.assertEqual('complete', graph['scope'])

    def test_packaged_assets_allow_initial_navigation_but_not_repository_paths(self):
        marker = self.repo.root / 'asset-child-started'
        script = self.repo.root / 'asset-sentinel.py'
        script.write_text(f'from pathlib import Path\nPath({str(marker)!r}).touch()\n')
        self.adapter.cli = script
        before = tree_state(self.repo.root)
        navigation = [('Host', self.host), ('Sec-Fetch-Site', 'none')]
        for path, content_type, text in (
                ('/', 'text/html; charset=utf-8', b'Systura viewer'),
                ('/viewer.css', 'text/css; charset=utf-8', b'focus-visible')):
            with self.subTest(path=path):
                status, body, actual_type = self.request(path, navigation, raw=True)
                self.assertEqual(200, status)
                self.assertEqual(content_type, actual_type)
                self.assertIn(text, body)
                self.assertEqual(403, self.request(path, [], raw=True)[0])
                self.assertEqual(403, self.request(path, navigation + [('Host', self.host)],
                                                   raw=True)[0])
                self.assertEqual(405, self.request(path, method='POST')[0])
        for path in ('/index.html', '/tests/example.html', '/viewer.css?root=/',
                     '/%76iewer.css', '/../viewer/index.html', '/systura/requirements-index.tsv'):
            with self.subTest(path=path):
                self.assertEqual(404, self.request(path)[0])
        self.assertEqual(403, self.request('/api/graph', navigation)[0])
        self.assertFalse(marker.exists())
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(502, self.request()[0])
        self.assertTrue(marker.exists())
