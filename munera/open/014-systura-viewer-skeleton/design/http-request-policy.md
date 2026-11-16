# HTTP request policy

## Canonical authority

Let `P` be the actual listening port. Print and use the origin
`http://127.0.0.1:P`; for port 80, its serialized browser origin is
`http://127.0.0.1` (no default port). The UI uses relative API URLs.

For every asset and API request, require exactly one Host field. Accept only
`127.0.0.1:P`, with `P` in ordinary decimal notation without leading zeroes. Also
accept `127.0.0.1` when `P` is 80; reject a missing port otherwise. Reject all other
values, including `localhost`, IPv6, alternate numeric address forms, trailing
dots, user information, other ports, and comma-separated or duplicate values.
Normal HTTP field-edge whitespace is removed before comparison. Do not use Host
or forwarded headers to choose the allowed origin or the repository. Do not
redirect rejected authorities to the accepted one.

## Read API admission

After Host validation, admit a fixed read route only with GET and all these checks:

- Require exactly one `Sec-Fetch-Site` field with value `same-origin`.
  Reject absent, `none`, `same-site`, `cross-site`, or malformed values. Thus
  same-site requests from another port are not admitted as same-origin.
- Origin may be absent. If present, require exactly one field whose value equals
  the serialized browser origin above. Reject `null`, another scheme/host/port,
  multiple origins, duplicate fields, and malformed values. An allowed Origin
  does not override a failed fetch-metadata check.

Perform these checks before starting any CLI operation. Return an explicit HTTP
403 for Host or origin/fetch-metadata rejection, with no repository data. Send no
CORS permission headers; do not admit cross-origin preflight. Unsupported methods
and routes remain rejected independently of these header checks. Mark API responses
`Cache-Control: no-store` so browser caches do not bypass a requested fresh read.

Current desktop Chromium supplies fetch metadata for same-origin fetches on this
loopback origin. A normal UI GET can omit Origin and still pass. An unrelated page
cannot set `Sec-Fetch-Site` through browser JavaScript; an absent Origin therefore
does not grant it access. Do not use Referer as a fallback. Direct API navigation,
clients without fetch metadata, and older unsupported browsers are rejected;
there is no compatibility bypass. Packaged asset GETs require Host validation but
not the API fetch-metadata rule, so initial navigation can load the UI.

This is a browser request boundary, not authentication of local programs. A local
client can supply these headers. Protection against code already running with the
developer's permissions is outside the product model. No write token is introduced.

## Required safety checks

For read-API rows below, use a valid route and GET. Except where varied, supply the
accepted Host, `Sec-Fetch-Site: same-origin`, and no Origin.

| Request variation | Required result |
|---|---|
| Normal Chromium UI fetch, Origin absent | Admit |
| Origin equals the serialized service origin | Admit |
| Origin `null`, foreign, malformed, multiple, or duplicated | Reject |
| Origin absent or allowed; fetch metadata absent, `none`, `same-site`, `cross-site`, malformed, or duplicated | Reject |
| Unrelated-site browser fetch with Origin absent or foreign | Reject |
| Same host, different-port browser fetch | Reject |
| Host absent, duplicated, malformed, aliased, or with wrong port | Reject |
| Host port omitted at non-80 port | Reject |
| Port 80: Host `127.0.0.1` or `127.0.0.1:80`, Origin absent or `http://127.0.0.1` | Admit |
| Initial navigation to a packaged asset with valid Host, no Origin, fetch metadata `none` | Serve asset, not an API result |

Check both direct HTTP requests and real Chromium fetches. Rejected API requests
must start no CLI process and return no model data or CORS permission headers.
