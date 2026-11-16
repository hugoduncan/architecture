"""State-based checks for the opt-in capture summary, without browser mocks."""

import unittest
from viewer.tests.netlog_summary import summarize, summarize_connections


class NetLogSummaryTests(unittest.TestCase):
    def test_correlates_interleaved_sources_and_preserves_unknown_outcomes(self):
        def event(source, phase, params):
            return {'type': 1, 'phase': phase,
                    'source': {'type': 1, 'id': source}, 'params': params}

        capture = {
            'constants': {'logEventTypes': {'URL_REQUEST_START_JOB': 1},
                          'logEventPhase': {'PHASE_BEGIN': 1, 'PHASE_END': 2}},
            'events': [
                event(1, 1, {'url': 'https://example.org/private?secret=value'}),
                event(2, 1, {'url': 'http://127.0.0.1:1234/api/graph'}),
                event(1, 2, {'net_error': -10}),
                event(2, 2, {}),
                event(1, 1, {'url': 'https://example.org/retry'}),
            ],
        }
        result = summarize(capture)
        self.assertEqual([row['outcome'] for row in result],
                         ['error', 'unfinished', 'job-start-completed'])
        self.assertEqual(result[0]['net_error'], -10)
        self.assertEqual(result[0]['host'], 'example.org')
        self.assertEqual(result[2]['host'], '127.0.0.1')
        self.assertNotIn('secret', str(result))
        self.assertNotIn('/private', str(result))

    def test_connection_and_resolver_evidence_retains_errors_without_success_claims(self):
        capture = {
            'constants': {'logEventTypes': {'UDP_CONNECT': 1,
                          'HOST_RESOLVER_SYSTEM_TASK': 2, 'UNRELATED': 3},
                          'logEventPhase': {'PHASE_BEGIN': 1, 'PHASE_END': 2}},
            'events': [
                {'type': 1, 'phase': 1, 'source': {'type': 4, 'id': 7},
                 'params': {'address': '203.0.113.1:443', 'headers': 'secret'}},
                {'type': 1, 'phase': 2, 'source': {'type': 4, 'id': 7},
                 'params': {'net_error': -10}},
                {'type': 2, 'phase': 2, 'source': {'type': 5, 'id': 8},
                 'params': {'address_list': ['203.0.113.1'], 'aliases': ['private']}},
                {'type': 3, 'phase': 2, 'source': {'type': 5, 'id': 9}},
            ],
        }
        rows = summarize_connections(capture)
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0]['evidence'], {'address': '203.0.113.1:443'})
        self.assertEqual(rows[1]['evidence'], {'net_error': -10})
        self.assertEqual(rows[0]['source'], rows[1]['source'])
        self.assertEqual(rows[2]['evidence'], {'address_list': ['203.0.113.1']})
        self.assertNotIn('secret', str(rows))
        self.assertNotIn('private', str(rows))
        self.assertNotIn('outcome', rows[2])
