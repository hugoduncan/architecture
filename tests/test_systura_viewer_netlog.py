"""State-based checks for the opt-in capture summary, without browser mocks."""

import unittest
from viewer.tests.netlog_summary import summarize, summarize_connections, summarize_transfer_sources, summarize_coverage


class NetLogSummaryTests(unittest.TestCase):
    def test_malformed_authorities_preserve_jobs_and_errors_without_private_text(self):
        for url in ('http://127.0.0.1:secret/private',
                    'http://127.0.0.1:99999/private',
                    'http://[broken/private'):
            with self.subTest(url=url):
                capture = {
                    'constants': {'logEventTypes': {'URL_REQUEST_START_JOB': 1},
                                  'logEventPhase': {'PHASE_BEGIN': 1, 'PHASE_END': 2}},
                    'events': [
                        {'type': 1, 'phase': 1, 'source': {'type': 1, 'id': 7},
                         'params': {'url': url}},
                        {'type': 1, 'phase': 2, 'source': {'type': 1, 'id': 7},
                         'params': {'net_error': -10}},
                    ],
                }
                rows = summarize(capture)
                self.assertEqual(len(rows), 1)
                self.assertEqual((rows[0]['scheme'], rows[0]['host'], rows[0]['port']),
                                 ('', None, None))
                self.assertEqual(rows[0]['outcome'], 'error')
                self.assertEqual(rows[0]['net_error'], -10)
                self.assertNotIn('private', str(rows))
                self.assertNotIn('secret', str(rows))

    def test_correlates_interleaved_sources_and_preserves_unknown_outcomes(self):
        def event(source, phase, params):
            return {'type': 1, 'phase': phase,
                    'source': {'type': 1, 'id': source}, 'params': params}

        capture = {
            'constants': {'logEventTypes': {'URL_REQUEST_START_JOB': 1},
                          'logEventPhase': {'PHASE_BEGIN': 1, 'PHASE_END': 2}},
            'events': [
                event(1, 1, {'url': 'https://example.org/private?secret=value',
                             'initiator': 'https://example.org/initiator?token=hidden'}),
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
        self.assertNotIn('initiator', str(result))
        self.assertNotIn('hidden', str(result))

    def test_request_times_preserve_exact_values_and_matched_end(self):
        def event(phase, time=None):
            row = {'type': 1, 'phase': phase,
                   'source': {'type': 1, 'id': 7},
                   'params': {'url': 'http://127.0.0.1/'}}
            if time is not None:
                row['time'] = time
            return row

        capture = {
            'constants': {'logEventTypes': {'URL_REQUEST_START_JOB': 1},
                          'logEventPhase': {'PHASE_BEGIN': 1, 'PHASE_END': 2}},
            'events': [event(1, '9007199254740993001'),
                       event(2, '9007199254740993002'),
                       event(2, '9007199254740993003'), event(1)],
        }
        rows = summarize(capture)
        self.assertEqual(
            [(row['begin_time'], row['end_time']) for row in rows],
            [('9007199254740993001', '9007199254740993002'), (None, None)])
        self.assertEqual(rows[1]['outcome'], 'unfinished')

    def test_request_jobs_expose_full_source_identity(self):
        def event(source_type, phase, params):
            return {'type': 1, 'phase': phase,
                    'source': {'type': source_type, 'id': 7}, 'params': params}

        capture = {
            'constants': {'logEventTypes': {'URL_REQUEST_START_JOB': 1},
                          'logEventPhase': {'PHASE_BEGIN': 1, 'PHASE_END': 2}},
            'events': [
                event(4, 1, {'url': 'https://example.org/'}),
                event(5, 1, {'url': 'http://127.0.0.1/'}),
                event(5, 2, {}),
                event(4, 2, {'net_error': -10}),
            ],
        }
        rows = summarize(capture)
        self.assertEqual(
            [(row['source_type'], row['source_id'], row['net_error'])
             for row in rows],
            [(4, 7, -10), (5, 7, 0)])

    def test_unmatched_end_does_not_replace_a_completed_attempt(self):
        def event(phase, params):
            return {'type': 1, 'phase': phase,
                    'source': {'type': 1, 'id': 7}, 'params': params}

        capture = {
            'constants': {'logEventTypes': {'URL_REQUEST_START_JOB': 1},
                          'logEventPhase': {'PHASE_BEGIN': 1, 'PHASE_END': 2}},
            'events': [
                event(2, {}),
                event(1, {'url': 'https://example.org/first'}),
                event(2, {'net_error': -10}),
                event(2, {}),
                event(1, {'url': 'http://127.0.0.1/retry'}),
                event(2, {}),
            ],
        }
        rows = summarize(capture)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]['outcome'], 'error')
        self.assertEqual(rows[0]['net_error'], -10)
        self.assertEqual(rows[1]['outcome'], 'job-start-completed')
        self.assertEqual(rows[1]['net_error'], 0)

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

    def test_preconnect_dependencies_and_probe_cache_are_visible_without_urls(self):
        capture = {
            'constants': {'logEventTypes': {'HTTP_STREAM_JOB_CONTROLLER': 1,
                          'HOST_RESOLVER_MANAGER_IPV6_REACHABILITY_CHECK': 2},
                          'logEventPhase': {'PHASE_BEGIN': 1}},
            'events': [
                {'type': 1, 'phase': 1, 'source': {'type': 32, 'id': 16},
                 'params': {'is_preconnect': True,
                            'source_dependency': {'type': 17, 'id': 18},
                            'url': 'https://example.org/private?secret=value'}},
                {'type': 2, 'phase': 1, 'source': {'type': 5, 'id': 19},
                 'params': {'cached': True, 'ipv6_available': False}},
            ],
        }
        rows = summarize_connections(capture)
        self.assertEqual(rows[0]['evidence'], {
            'is_preconnect': True, 'source_dependency': {'type': 17, 'id': 18}})
        self.assertEqual(rows[1]['evidence'], {
            'cached': True, 'ipv6_available': False})
        self.assertNotIn('secret', str(rows))
        self.assertNotIn('example.org', str(rows))

    def test_socket_transfer_counts_do_not_expose_payload_or_imply_wire_delivery(self):
        capture = {
            'constants': {'logEventTypes': {'UDP_BYTES_SENT': 1,
                          'SOCKET_BYTES_RECEIVED': 2},
                          'logEventPhase': {'PHASE_NONE': 0}},
            'events': [
                {'type': 1, 'phase': 0, 'source': {'type': 4, 'id': 7},
                 'params': {'byte_count': 42, 'bytes': 'private payload',
                            'address': '203.0.113.1:443'}},
                {'type': 2, 'phase': 0, 'source': {'type': 4, 'id': 8},
                 'params': {'byte_count': 84, 'bytes': 'secret response'}},
            ],
        }
        rows = summarize_connections(capture)
        self.assertEqual([row['event'] for row in rows],
                         ['UDP_BYTES_SENT', 'SOCKET_BYTES_RECEIVED'])
        self.assertEqual(rows[0]['evidence'],
                         {'address': '203.0.113.1:443', 'byte_count': 42})
        self.assertEqual(rows[1]['evidence'], {'byte_count': 84})
        self.assertEqual(rows[0]['source'], {'type': 4, 'id': 7})
        self.assertNotIn('payload', str(rows))
        self.assertNotIn('secret', str(rows))
        self.assertNotIn('outcome', rows[0])

    def test_transfer_sources_use_type_and_id_and_keep_unmatched_evidence(self):
        def event(kind, source_type, source_id, params):
            return {'type': kind, 'phase': 0,
                    'source': {'type': source_type, 'id': source_id},
                    'params': params}

        capture = {
            'constants': {'logEventTypes': {'SOCKET_CONNECT': 1,
                          'SOCKET_BYTES_SENT': 2, 'UDP_CONNECT': 3},
                          'logEventPhase': {'PHASE_NONE': 0}},
            'events': [
                event(2, 4, 7, {'byte_count': 42, 'bytes': 'secret'}),
                event(3, 5, 7, {'address': '[2001:db8::1]:443', 'net_error': -10}),
                event(1, 4, 7, {'address': '127.0.0.1:1234'}),
                event(2, 4, 8, {'byte_count': 12}),
            ],
        }
        groups = summarize_transfer_sources(capture)
        self.assertEqual(len(groups), 3)
        self.assertEqual(groups[0]['source'], {'type': 4, 'id': 7})
        self.assertEqual(groups[0]['connections'][0]['evidence'],
                         {'address': '127.0.0.1:1234'})
        self.assertEqual(groups[0]['transfers'][0]['evidence'], {'byte_count': 42})
        self.assertEqual(groups[1]['transfers'], [])
        self.assertEqual(groups[1]['connections'][0]['evidence']['net_error'], -10)
        self.assertEqual(groups[2]['connections'], [])
        self.assertNotIn('secret', str(groups))

    def test_source_metadata_is_limited_to_correlation_identity(self):
        capture = {
            'constants': {'logEventTypes': {'SOCKET_CONNECT': 1},
                          'logEventPhase': {'PHASE_BEGIN': 1}},
            'events': [
                {'type': 1, 'phase': 1,
                 'source': {'type': 4, 'id': 7,
                            'url': 'https://example.org/private?secret=value'},
                 'params': {'source_dependency': {
                     'type': 5, 'id': 8, 'extra': 'private metadata'}}},
            ],
        }
        rows = summarize_connections(capture)
        self.assertEqual(rows[0]['source'], {'type': 4, 'id': 7})
        self.assertEqual(rows[0]['evidence'], {
            'source_dependency': {'type': 5, 'id': 8}})
        self.assertNotIn('private', str(rows))
        self.assertNotIn('secret', str(summarize_transfer_sources(capture)))

    def test_request_ports_distinguish_local_services_without_exposing_credentials(self):
        capture = {
            'constants': {'logEventTypes': {'URL_REQUEST_START_JOB': 1},
                          'logEventPhase': {'PHASE_BEGIN': 1, 'PHASE_END': 2}},
            'events': [
                {'type': 1, 'phase': 1, 'source': {'type': 1, 'id': index},
                 'params': {'url': url}}
                for index, url in enumerate([
                    'http://user:secret@127.0.0.1:1234/private?token=hidden',
                    'http://127.0.0.1:5678/',
                    'http://[::1]:1234/',
                    'https://example.org/',
                ])
            ],
        }
        rows = summarize(capture)
        self.assertEqual([(row['host'], row['port']) for row in rows], [
            ('127.0.0.1', 1234), ('127.0.0.1', 5678),
            ('::1', 1234), ('example.org', None),
        ])
        for sensitive in ('user', 'secret', 'private', 'hidden'):
            self.assertNotIn(sensitive, str(rows))

    def test_connection_times_remain_exact_and_missing_times_remain_unknown(self):
        capture = {
            'constants': {'logEventTypes': {'SOCKET_CONNECT': 1,
                          'SOCKET_BYTES_SENT': 2},
                          'logEventPhase': {'PHASE_NONE': 0}},
            'events': [
                {'type': 1, 'phase': 0, 'time': '9007199254740993',
                 'source': {'type': 4, 'id': 7}},
                {'type': 2, 'phase': 0, 'time': '9007199254740994',
                 'source': {'type': 4, 'id': 7}, 'params': {'byte_count': 42}},
                {'type': 2, 'phase': 0, 'source': {'type': 4, 'id': 8}},
            ],
        }
        rows = summarize_connections(capture)
        self.assertEqual([row['time'] for row in rows],
                         ['9007199254740993', '9007199254740994', None])
        groups = summarize_transfer_sources(capture)
        self.assertEqual(groups[0]['connections'][0]['time'], '9007199254740993')
        self.assertEqual(groups[0]['transfers'][0]['time'], '9007199254740994')
        self.assertIsNone(groups[1]['transfers'][0]['time'])


    def test_coverage_exposes_unknown_types_without_copying_event_data(self):
        capture = {
            'constants': {'logEventTypes': {'SOCKET_CONNECT': 1}},
            'events': [
                {'type': 1},
                {'type': 99, 'params': {'secret': 'private payload'}},
                {'type': 99},
                {'type': 100},
            ],
        }
        self.assertEqual(summarize_coverage(capture), {
            'event_count': 4,
            'known_event_types': [
                {'type': 1, 'name': 'SOCKET_CONNECT', 'count': 1}],
            'unknown_event_types': [
                {'type': 99, 'count': 2}, {'type': 100, 'count': 1}],
        })
        self.assertEqual(summarize_coverage({
            'constants': capture['constants'], 'events': [],
        }), {'event_count': 0, 'known_event_types': [], 'unknown_event_types': []})

    def test_coverage_includes_known_events_outside_the_network_filter(self):
        capture = {
            'constants': {'logEventTypes': {
                'SOCKET_CONNECT': 1, 'UNFILTERED_EVENT': 2, 'ABSENT': 3},
                'logEventPhase': {'PHASE_NONE': 0}},
            'events': [
                {'type': 2, 'phase': 0, 'params': {'payload': 'secret'}},
                {'type': 2, 'phase': 0},
            ],
        }
        self.assertEqual(summarize_connections(capture), [])
        self.assertEqual(summarize_coverage(capture), {
            'event_count': 2,
            'known_event_types': [
                {'type': 2, 'name': 'UNFILTERED_EVENT', 'count': 2}],
            'unknown_event_types': [],
        })

    def test_connection_only_capture_has_no_request_jobs(self):
        capture = {
            'constants': {'logEventTypes': {'UDP_CONNECT': 1},
                          'logEventPhase': {'PHASE_NONE': 0}},
            'events': [
                {'type': 1, 'phase': 0, 'source': {'type': 4, 'id': 7},
                 'params': {'address': '[2001:db8::1]:443', 'net_error': -10}},
            ],
        }
        self.assertEqual(summarize(capture), [])
        self.assertEqual(summarize_connections(capture)[0]['evidence'], {
            'address': '[2001:db8::1]:443', 'net_error': -10})
        self.assertEqual(summarize_coverage(capture)['event_count'], 1)
        self.assertEqual(summarize({
            'constants': capture['constants'], 'events': [],
        }), [])

    def test_request_without_url_retains_unknown_authority_and_error(self):
        capture = {
            'constants': {'logEventTypes': {'URL_REQUEST_START_JOB': 1},
                          'logEventPhase': {'PHASE_BEGIN': 1, 'PHASE_END': 2}},
            'events': [
                {'type': 1, 'phase': 1, 'source': {'type': 4, 'id': 7}},
                {'type': 1, 'phase': 2, 'source': {'type': 4, 'id': 7},
                 'params': {'net_error': -10}},
            ],
        }
        rows = summarize(capture)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['scheme'], '')
        self.assertIsNone(rows[0]['host'])
        self.assertIsNone(rows[0]['port'])
        self.assertEqual(rows[0]['outcome'], 'error')
        self.assertEqual(rows[0]['net_error'], -10)
        self.assertEqual(rows[0]['source_id'], 7)
