"""State-based checks for the opt-in capture summary, without browser mocks."""

import unittest
from viewer.tests.netlog_summary import summarize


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
