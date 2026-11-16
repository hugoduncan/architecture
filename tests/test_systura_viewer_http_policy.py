"""Admission values tested with real standard-library HTTP header parsing."""

from http.client import parse_headers
from io import BytesIO
import unittest

from scripts.systura_viewer_http_policy import browser_origin, rejection


def headers(fields):
    wire = ''.join(f'{name}: {value}\r\n' for name, value in fields) + '\r\n'
    return parse_headers(BytesIO(wire.encode('ascii')))


class AdmissionTests(unittest.TestCase):
    def check(self, fields, allowed, *, port=8123, api=True):
        result = rejection(headers(fields), port, api=api)
        if allowed:
            self.assertIsNone(result, fields)
        else:
            self.assertIsNotNone(result, fields)

    def test_normal_fetch_and_matching_origin(self):
        base = [('Host', '127.0.0.1:8123'), ('Sec-Fetch-Site', 'same-origin')]
        self.check(base, True)
        self.check(base + [('Origin', 'http://127.0.0.1:8123')], True)
        self.check([('hOsT', '\t127.0.0.1:8123 '),
                    ('sec-fetch-site', ' same-origin\t'),
                    ('ORIGIN', ' http://127.0.0.1:8123\t')], True)

    def test_host_variants(self):
        invalid = ['', 'localhost:8123', '[::1]:8123', '127.1:8123',
                   '2130706433:8123', '127.0.0.1.:8123', 'user@127.0.0.1:8123',
                   '127.0.0.1:8124', '127.0.0.1:08123', '127.0.0.1',
                   '127.0.0.1:8123,127.0.0.1:8123', '127.0.0.1:+8123',
                   'http://127.0.0.1:8123', '127.0.0.1:8123/']
        variants = [[], [('Host', '127.0.0.1:8123'), ('host', '127.0.0.1:8123')]]
        variants += [[('Host', value)] for value in invalid]
        for fields in variants:
            for api in (False, True):
                with self.subTest(fields=fields, api=api):
                    self.check(fields + [('Sec-Fetch-Site', 'same-origin')], False, api=api)

    def test_origin_variants(self):
        base = [('Host', '127.0.0.1:8123'), ('Sec-Fetch-Site', 'same-origin')]
        for value in ('', 'null', 'https://127.0.0.1:8123', 'http://localhost:8123',
                      'http://example.org', 'http://127.0.0.1:8124',
                      'http://127.0.0.1:8123/', 'http://127.0.0.1:08123',
                      'http://127.0.0.1:8123 http://example.org'):
            with self.subTest(value=value):
                self.check(base + [('Origin', value)], False)
        self.check(base + [('Origin', 'http://127.0.0.1:8123')]*2, False)

    def test_fetch_metadata_cannot_be_overridden_by_origin(self):
        variants = [[], [('Sec-Fetch-Site', 'same-origin')]*2]
        variants += [[('Sec-Fetch-Site', value)] for value in
                     ('', 'none', 'same-site', 'cross-site', 'Same-Origin',
                      'same-origin, same-origin')]
        for fields in variants:
            for origin in ([], [('Origin', 'http://127.0.0.1:8123')],
                           [('Origin', 'http://example.org')]):
                with self.subTest(fields=fields, origin=origin):
                    self.check([('Host', '127.0.0.1:8123')] + fields + origin, False)

    def test_default_port_serialization(self):
        self.assertEqual('http://127.0.0.1', browser_origin(80))
        self.assertEqual('http://127.0.0.1:8123', browser_origin(8123))
        for host in ('127.0.0.1', '127.0.0.1:80'):
            base = [('Host', host), ('Sec-Fetch-Site', 'same-origin')]
            self.check(base, True, port=80)
            self.check(base + [('Origin', 'http://127.0.0.1')], True, port=80)
            self.check(base + [('Origin', 'http://127.0.0.1:80')], False, port=80)
        for port in (0, -1, 65536, True, '80'):
            with self.subTest(port=port), self.assertRaises(ValueError):
                browser_origin(port)

    def test_asset_navigation_needs_only_valid_host(self):
        self.check([('Host', '127.0.0.1:8123'), ('Sec-Fetch-Site', 'none')],
                   True, api=False)
        # Forwarded headers and Referer never replace trusted request metadata.
        self.check([('X-Forwarded-Host', '127.0.0.1:8123')], False, api=False)
        self.check([('Host', '127.0.0.1:8123'),
                    ('Referer', 'http://127.0.0.1:8123/')], False)
