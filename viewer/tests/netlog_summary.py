"""Summarize request jobs without publishing URLs, query strings, or headers."""

import json
import sys
from urllib.parse import urlsplit


def summarize_coverage(capture):
    """Report capture event coverage without inferring complete network capture."""
    known = set(capture['constants']['logEventTypes'].values())
    unknown = {}
    counts = {}
    for event in capture['events']:
        kind = event['type']
        counts[kind] = counts.get(kind, 0) + 1
        if kind not in known:
            unknown[kind] = unknown.get(kind, 0) + 1
    return {
        'event_count': len(capture['events']),
        'known_event_types': [
            {'type': kind, 'name': name, 'count': counts[kind]}
            for name, kind in capture['constants']['logEventTypes'].items()
            if kind in counts],
        'unknown_event_types': [
            {'type': kind, 'count': count} for kind, count in unknown.items()],
    }


def summarize(capture):
    """Correlate job starts and ends by NetLog source; retain unknown outcomes."""
    types = capture['constants']['logEventTypes']
    phases = capture['constants']['logEventPhase']
    request_type = types.get('URL_REQUEST_START_JOB')
    if request_type is None:
        return []
    jobs = {}
    for event in capture['events']:
        if event['type'] != request_type:
            continue
        source = (event['source']['type'], event['source']['id'])
        params = event.get('params', {})
        if event['phase'] == phases['PHASE_BEGIN']:
            # Captures can omit URL parameters; keep the job without inventing
            # an authority or discarding its later error evidence.
            try:
                url = urlsplit(params.get('url', ''))
                scheme, host, port = url.scheme, url.hostname, url.port
            except ValueError:
                # Malformed authorities must not hide the job or its outcome.
                # Do not include the parser error: it can contain private text.
                scheme, host, port = '', None, None
            jobs.setdefault(source, []).append({
                'source_type': source[0], 'source_id': source[1],
                'scheme': scheme,
                'host': host,
                'port': port,
                'begin_time': event.get('time'), 'end_time': None,
                'outcome': 'unfinished',
            })
        elif event['phase'] == phases['PHASE_END'] and source in jobs:
            job = jobs[source][-1]
            # An unmatched repeated end must not rewrite an observed outcome.
            if job['outcome'] != 'unfinished':
                continue
            error = params.get('net_error', 0)
            job['outcome'] = 'error' if error else 'job-start-completed'
            job['net_error'] = error
            job['end_time'] = event.get('time')
    # Job start completion does not prove successful response/body delivery.
    return [job for attempts in jobs.values() for job in attempts]


def summarize_connections(capture):
    """Expose network-event evidence, not a verdict about wire traffic.

    Keep phases and source identities for manual correlation. Only selected
    endpoint/error fields are emitted; resolver results can come from a cache.
    """
    names = {value: name for name, value in
             capture['constants']['logEventTypes'].items()}
    phases = {value: name for name, value in
              capture['constants']['logEventPhase'].items()}
    fields = ('host', 'hostname', 'address', 'address_list', 'ip_endpoint',
              'remote_address', 'net_error', 'is_speculative',
              'source_dependency', 'is_preconnect', 'cached', 'ipv6_available',
              'byte_count')
    rows = []
    for event in capture['events']:
        name = names.get(event['type'], '')
        if not any(token in name for token in
                   ('CONNECT', 'RESOLVER', 'DNS', 'QUIC', 'HTTP_STREAM',
                    'BYTES_SENT', 'BYTES_RECEIVED')):
            continue
        params = event.get('params', {})
        rows.append({
            'event': name,
            'phase': phases.get(event['phase'], str(event['phase'])),
            'time': event.get('time'),
            'source': {key: event['source'][key] for key in ('type', 'id')},
            'evidence': {key: ({field: params[key][field]
                                for field in ('type', 'id')}
                               if key == 'source_dependency' else params[key])
                         for key in fields if key in params},
        })
    return rows


def summarize_transfer_sources(capture):
    """Group transfer and connection evidence by exact source type and ID.

    Include connection-only sources so denied probes remain visible. Do not
    follow dependencies: a shared resolver is not a socket destination.
    """
    sources = {}
    for row in summarize_connections(capture):
        name = row['event']
        transfer = 'BYTES_SENT' in name or 'BYTES_RECEIVED' in name
        if not transfer and 'CONNECT' not in name:
            continue
        identity = row['source']
        key = (identity['type'], identity['id'])
        group = sources.setdefault(key, {
            'source': {'type': key[0], 'id': key[1]},
            'connections': [], 'transfers': [],
        })
        evidence = {key: row[key] for key in ('event', 'phase', 'time', 'evidence')}
        group['transfers' if transfer else 'connections'].append(evidence)
    return list(sources.values())


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as stream:
        capture = json.load(stream)
        print(json.dumps({'coverage': summarize_coverage(capture),
                          'request_jobs': summarize(capture),
                          'network_events': summarize_connections(capture),
                          'transfer_sources': summarize_transfer_sources(capture)},
                         indent=2))
