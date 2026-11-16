"""Pure HTTP admission rules for the loopback viewer.

Headers must retain all occurrences (for example, HTTPMessage from the standard
library server). These rules do not authenticate programs on the local machine.
"""


def browser_origin(port):
    """Return the browser-serialized origin for the actual listening port."""
    if type(port) is not int or not 1 <= port <= 65535:
        raise ValueError('Expected an actual listening port from 1 to 65535.')
    return 'http://127.0.0.1' + ('' if port == 80 else f':{port}')


def _values(headers, name):
    return [value.strip(' \t') for value in headers.get_all(name, [])]


def rejection(headers, port, *, api):
    """Return a public rejection reason, or None when headers permit a read.

    The caller must reject failures with 403 before CLI dispatch, and separately
    enforce the fixed GET route/asset allowlist. Never derive port from headers.
    """
    origin = browser_origin(port)
    hosts = _values(headers, 'Host')
    allowed_hosts = {f'127.0.0.1:{port}'}
    if port == 80:
        allowed_hosts.add('127.0.0.1')
    if len(hosts) != 1 or hosts[0] not in allowed_hosts:
        return 'Rejected Host.'
    if not api:
        return None
    if _values(headers, 'Sec-Fetch-Site') != ['same-origin']:
        return 'Required same-origin fetch metadata.'
    origins = _values(headers, 'Origin')
    if origins and origins != [origin]:
        return 'Rejected Origin.'
    return None
