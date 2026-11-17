"""Fixed read-only HTTP boundary for the loopback viewer."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from scripts.systura_viewer_contract import IncompatibleOutput, browser_value
from scripts.systura_viewer_http_policy import rejection
from scripts.systura_viewer_process import ReadFailure


_ASSET_ROOT = Path(__file__).resolve().parent.parent / 'viewer'
_ASSETS = {
    '/': ('index.html', 'text/html; charset=utf-8'),
    '/viewer.css': ('viewer.css', 'text/css; charset=utf-8'),
    '/app.mjs': ('app.mjs', 'text/javascript; charset=utf-8'),
    '/presentation.mjs': ('presentation.mjs', 'text/javascript; charset=utf-8'),
    '/render.mjs': ('render.mjs', 'text/javascript; charset=utf-8'),
    '/reads.mjs': ('reads.mjs', 'text/javascript; charset=utf-8'),
    '/driver.mjs': ('driver.mjs', 'text/javascript; charset=utf-8'),
    '/queue.mjs': ('queue.mjs', 'text/javascript; charset=utf-8'),
    '/basis.mjs': ('basis.mjs', 'text/javascript; charset=utf-8'),
    '/changes.mjs': ('changes.mjs', 'text/javascript; charset=utf-8'),
    '/regions.mjs': ('regions.mjs', 'text/javascript; charset=utf-8'),
}


class ViewerServer(ThreadingHTTPServer):
    """Bind one adapter to loopback; the caller owns adapter shutdown."""

    def __init__(self, adapter, port=0):
        self.adapter = adapter
        super().__init__(('127.0.0.1', port), ViewerHandler)


class ViewerHandler(BaseHTTPRequestHandler):
    """Reject untrusted headers before parsing or dispatching fixed reads."""

    def log_message(self, format, *args):
        # Avoid logging authored IDs or attacker-controlled request text.
        pass

    def respond(self, status, payload):
        body = json.dumps(browser_value(payload), ensure_ascii=True).encode('utf-8')
        self.send_bytes(status, body, 'application/json; charset=utf-8')

    def send_bytes(self, status, body, content_type):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Connection', 'close')
        self.end_headers()
        self.close_connection = True
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def fail(self, status, code, message):
        self.respond(status, {'error': {'code': code, 'message': message}})

    def do_GET(self):
        asset = _ASSETS.get(self.path)
        reason = rejection(self.headers, self.server.server_port, api=asset is None)
        if reason:
            self.fail(403, 'forbidden', reason)
            return
        if asset is not None:
            filename, content_type = asset
            try:
                body = (_ASSET_ROOT / filename).read_bytes()
            except OSError:
                self.fail(503, 'asset-unavailable', 'Packaged asset is unavailable.')
            else:
                self.send_bytes(200, body, content_type)
            return
        try:
            target = urlsplit(self.path)
            if target.scheme or target.netloc or target.fragment:
                raise ValueError('Expected a local read route.')
            params = parse_qs(target.query, keep_blank_values=True,
                              strict_parsing=True, errors='strict', max_num_fields=2)
            operation = target.path.removeprefix('/api/')
            fields = set(params)
            allowed = {
                'graph': ({'state'}, set()),
                'validate': ({'state'}, set()),
                'node': ({'id', 'state'}, {'id'}),
                'status': ({'id', 'all', 'state'}, set()),
                'history': ({'id'}, {'id'}),
                'resolve': ({'id', 'revision'}, {'id', 'revision'}),
            }
            if not target.path.startswith('/api/') or operation not in allowed:
                self.fail(404, 'unknown-route', 'Unknown read route.')
                return
            permitted, required = allowed[operation]
            if (not required <= fields or not fields <= permitted or
                    any(len(values) != 1 for values in params.values())):
                raise ValueError('Invalid read parameters.')
            if operation == 'status' and (
                    ('id' in fields) == ('all' in fields) or
                    ('all' in fields and params['all'] != ['true'])):
                raise ValueError('Status requires an ID or all=true.')
            ident = params.get('id', [None])[0]
            options = {}
            if 'state' in fields:
                options['state'] = params['state'][0]
            if 'revision' in fields:
                options['number'] = params['revision'][0]
            if 'all' in fields:
                options['all_entries'] = True
        except (ValueError, UnicodeError):
            self.fail(400, 'invalid-request', 'Invalid read route or parameters.')
            return
        try:
            result = self.server.adapter.read(operation, ident, **options)
        except ReadFailure as exc:
            self.fail(400 if exc.code == 'invalid-request' else 503, exc.code, str(exc))
        except IncompatibleOutput as exc:
            self.fail(502, 'incompatible-output', str(exc))
        else:
            # CLI error envelopes retain their original diagnostics and provenance.
            self.respond(200, result)

    def reject_method(self):
        reason = rejection(self.headers, self.server.server_port, api=True)
        self.fail(403 if reason else 405, 'forbidden' if reason else 'method-not-allowed',
                  reason or 'Only GET reads are supported.')

    do_POST = do_PUT = do_PATCH = do_DELETE = do_OPTIONS = do_HEAD = reject_method
