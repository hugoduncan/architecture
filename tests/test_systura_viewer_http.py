"""Live HTTP tests with real sockets, repositories, and child processes."""

import http.client
import json
import threading

from scripts.systura_viewer_http import ViewerServer
from scripts.systura_viewer_process import ReadAdapter
from tests.systura_fixtures import RepoFixture, tree_state
from tests.systura_viewer_barriers import git_trace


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

    def test_extended_reads_preserve_scopes_states_and_exact_revisions(self):
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        for state in ('working', 'head'):
            for route, scope in (('graph', 'complete'), ('validate', 'validate'),
                                 ('node?id=R1', 'node'),
                                 ('status?id=R1', 'relationship-freshness'),
                                 ('status?all=true', 'relationship-freshness')):
                separator = '&' if '?' in route else '?'
                with self.subTest(route=route, state=state):
                    code, result = self.request('/api/' + route + separator + 'state=' + state)
                    self.assertEqual(200, code)
                    self.assertEqual(scope, result['scope'])
                    self.assertEqual(state, result['state'])
        for route, scope in (('history?id=R1', 'history'),
                             ('resolve?id=R1&revision=' + str(10**99 + 7), 'resolve')):
            code, result = self.request('/api/' + route)
            self.assertEqual(200, code)
            self.assertEqual(scope, result['scope'])
            self.assertEqual('retained', result['state'])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))

    def test_extended_parameter_rejections_precede_process_admission(self):
        # A closed real runner makes any accidentally admitted read fail as 503.
        self.adapter.close()
        routes = ('graph?state=', 'validate?state=retained',
                  'graph?state=head&state=working', 'status', 'status?all=false',
                  'status?id=R1&all=true', 'status?all=true&all=true',
                  'status?id=', 'history?id=R1&state=head',
                  'resolve?id=R1', 'resolve?id=R1&revision=0',
                  'resolve?id=R1&revision=01', 'resolve?id=R1&revision=-1',
                  'resolve?id=R1&revision=' + '1' * 101,
                  'resolve?id=R1&commit=HEAD', 'history?id=R1&known-conflict=x',
                  'validate?root=/', 'apply-pin?id=R1')
        for route in routes:
            with self.subTest(route=route):
                self.assertIn(self.request('/api/' + route)[0], (400, 404))
        for route in ('validate', 'status?all=true', 'history?id=R1',
                      'resolve?id=R1&revision=1'):
            for method in ('POST', 'PUT', 'PATCH', 'DELETE', 'OPTIONS'):
                self.assertEqual(405, self.request('/api/' + route, method=method)[0])
            self.assertEqual(403, self.request('/api/' + route,
                                             [('Host', self.host)])[0])
        self.assertEqual(503, self.request('/api/graph')[0])

    def test_new_read_injection_and_write_routes_precede_process_admission(self):
        # A closed runner is a real admission sentinel: valid reads return 503.
        # Invalid inputs must fail earlier, without invoking any CLI command.
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        self.adapter.close()
        for value in ('%00', '%ff', 'a%20b', 'R1%0A--root', 'R1%09--help'):
            for route in ('status?id=', 'history?id=', 'resolve?revision=1&id='):
                with self.subTest(route=route, value=value):
                    self.assertEqual(400, self.request('/api/' + route + value)[0])
        for value in ('1%3Becho', '%24%28echo%29', '--help', '1%0A2',
                      '1%26root%3D%2F', '%00', '%ff', '1.0', '1e2'):
            with self.subTest(revision=value):
                self.assertEqual(400, self.request(
                    '/api/resolve?id=R1&revision=' + value)[0])
        for route in ('graph', 'validate', 'node?id=R1', 'status?id=R1',
                      'status?all=true'):
            separator = '&' if '?' in route else '?'
            for value in ('head%3Becho', '--help', '%00', '%ff', 'HEAD'):
                with self.subTest(route=route, state=value):
                    self.assertEqual(400, self.request(
                        '/api/' + route + separator + 'state=' + value)[0])
        for route in ('validate', 'status?all=true', 'history?id=R1',
                      'resolve?id=R1&revision=1'):
            separator = '&' if '?' in route else '?'
            for extra in ('command=apply-pin', 'root=%2F', 'known-conflict=x',
                          'commit=HEAD', 'write=true'):
                with self.subTest(route=route, extra=extra):
                    self.assertEqual(400, self.request(
                        '/api/' + route + separator + extra)[0])
        for operation in ('apply-pin', 'confirm', 'record', 'revise', 'retire',
                          'restore', 'reindex', 'recover', 'write'):
            with self.subTest(operation=operation):
                self.assertEqual(404, self.request('/api/' + operation)[0])
                for method in ('POST', 'PUT', 'PATCH', 'DELETE'):
                    self.assertEqual(405, self.request(
                        '/api/' + operation, method=method)[0])
        for route in ('graph', 'validate', 'node?id=R1', 'status?id=R1',
                      'status?all=true', 'history?id=R1',
                      'resolve?id=R1&revision=1'):
            self.assertEqual(503, self.request('/api/' + route)[0])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))

    def test_header_rejections_start_no_child(self):
        marker = self.repo.root / '.git' / 'viewer-git-trace'
        git_trace(self, marker)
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
        marker.unlink(missing_ok=True)
        for headers in cases:
            with self.subTest(headers=headers):
                status, body = self.request(headers=headers)
                self.assertEqual(403, status)
                self.assertEqual({'error'}, set(body))
                self.assertFalse(marker.exists())
        self.assertEqual(before, tree_state(self.repo.root))
        # Positive control: an admitted bundled CLI read executes Git.
        self.assertEqual(200, self.request()[0])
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
        marker = self.repo.root / '.git' / 'viewer-git-trace'
        git_trace(self, marker)
        before = tree_state(self.repo.root)
        marker.unlink(missing_ok=True)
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
        self.assertEqual(200, self.request()[0])
        self.assertTrue(marker.exists())

    def test_field_edge_whitespace_and_case_are_accepted(self):
        status, graph = self.request(headers=[
            ('hOsT', '\t' + self.host + ' '),
            ('sec-fetch-site', ' same-origin\t'),
            ('ORIGIN', ' http://' + self.host + '\t')])
        self.assertEqual(200, status)
        self.assertEqual('complete', graph['scope'])

    def test_packaged_assets_allow_initial_navigation_but_not_repository_paths(self):
        marker = self.repo.root / '.git' / 'viewer-git-trace'
        git_trace(self, marker)
        before = tree_state(self.repo.root)
        marker.unlink(missing_ok=True)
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
                     '/%76iewer.css', '/../viewer/index.html', '/systura/decisions/requirements-index.tsv'):
            with self.subTest(path=path):
                self.assertEqual(404, self.request(path)[0])
        self.assertEqual(403, self.request('/api/graph', navigation)[0])
        self.assertFalse(marker.exists())
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(200, self.request()[0])
        self.assertTrue(marker.exists())
