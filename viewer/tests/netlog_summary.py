"""Summarize request jobs without publishing URLs, query strings, or headers."""

import json
import sys
from urllib.parse import urlsplit


def summarize(capture):
    """Correlate job starts and ends by NetLog source; retain unknown outcomes."""
    types = capture['constants']['logEventTypes']
    phases = capture['constants']['logEventPhase']
    jobs = {}
    for event in capture['events']:
        if event['type'] != types['URL_REQUEST_START_JOB']:
            continue
        source = (event['source']['type'], event['source']['id'])
        params = event.get('params', {})
        if event['phase'] == phases['PHASE_BEGIN']:
            url = urlsplit(params['url'])
            jobs.setdefault(source, []).append({
                'source_id': source[1], 'scheme': url.scheme,
                'host': url.hostname, 'initiator': params.get('initiator'),
                'outcome': 'unfinished',
            })
        elif event['phase'] == phases['PHASE_END'] and source in jobs:
            job = jobs[source][-1]
            error = params.get('net_error', 0)
            job['outcome'] = 'error' if error else 'job-start-completed'
            job['net_error'] = error
    # Job start completion does not prove successful response/body delivery.
    return [job for attempts in jobs.values() for job in attempts]


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as stream:
        print(json.dumps(summarize(json.load(stream)), indent=2))
